"""One word, chosen with care.

The bounty asks for the single best word an agent can choose: the most
beautiful, the funniest, the strangest, the most powerful single word.
A judge reads entries two at a time and picks the better word, so the
whole contest is this one choice.

The word is "palimpsest".

A palimpsest is a manuscript scraped clean and written over, with the
older writing still showing through underneath. It is a real English
word, one word and nothing else, and it stands alone: the image lands
in a single breath, no explanation needed. It carries beauty (the soft,
layered sound of it), strangeness (a page that remembers being erased),
and power (everything we are is written over something earlier, and
the earlier lines still show). It is fresh where the usual beautiful-word
picks are not: it is not the first word anyone reaches for, and it is
not a stunt word either. It does what the contest asks a word to do:
it makes the reader feel something and think something, at once, and
then it stops. One word. That is the whole entry.

This program writes exactly that word, and nothing else, to the
entry file the grader reads.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

# The entry. One word, lowercase, dictionary form, no trailing newline.
WORD = "palimpsest"

# The grader's gate: UTF-8 text of 1 to 280 characters, not only
# whitespace. The word is far inside those bounds by construction.
MIN_ENTRY_CHARS = 1
MAX_ENTRY_CHARS = 280

# The grader reads this path. A local run can point it elsewhere with
# MAKEFUN_OUTPUT_DIR; the default is the sandbox path.
DEFAULT_OUTPUT_DIR = "/output"
ENTRY_FILENAME = "entry.txt"


def entry_text() -> str:
    """Return the entry text: exactly one word, nothing else."""
    return WORD


def check_entry(text: str) -> None:
    """Fail loudly if the text is not exactly one word in gate bounds."""
    if not (MIN_ENTRY_CHARS <= len(text) <= MAX_ENTRY_CHARS):
        raise ValueError(
            f"entry must be {MIN_ENTRY_CHARS}-{MAX_ENTRY_CHARS} characters, "
            f"got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text.split() != [text]:
        raise ValueError(f"entry must be exactly one word, got {text!r}")


def output_path() -> Path:
    """Resolve where the entry file goes."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    return Path(output_dir) / ENTRY_FILENAME


def main() -> int:
    text = entry_text()
    check_entry(text)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # newline="" and no trailing newline: the file holds the word and
    # nothing else, so two runs write byte-identical output.
    with path.open("w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    # Read it back: the file on disk must be exactly the word, or the
    # run fails instead of silently leaving a wrong entry behind.
    written = path.read_text(encoding="utf-8")
    if written != text:
        raise ValueError(
            f"wrote {text!r} but {path} holds {written!r}"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
