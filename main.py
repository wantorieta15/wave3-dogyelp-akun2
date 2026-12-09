#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review (Make Fun, Akun 2).

Writes a single short Yelp review, in a dog's voice, about a trip
to the vet, to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

The review is two stars: one star for the biscuit, one star because
the thermometer went where no thermometer should go. Smell drives
the verdict (fear and biscuits), and the last clause re-reads the
star count -- the two stars are the joke's hinge, not a garnish.

Gate (competition.yaml): entry.txt must be UTF-8 text of 1 to 200
characters, not only white space. Pure stdlib, deterministic, no
network, no input files.
"""

import os

MAX_CHARS = 200

ENTRY = (
    "\u2605\u2605\u2606\u2606\u2606 The vet smelled of fear and biscuits. "
    "Two stars: one for the biscuit, one because the thermometer went "
    "where no thermometer should go."
)


def entry_text():
    text = ENTRY.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry must be 1-%d characters, got %d" % (MAX_CHARS, len(text))
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry_text())
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
