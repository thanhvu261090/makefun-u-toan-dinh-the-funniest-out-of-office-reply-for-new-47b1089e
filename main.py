#!/usr/bin/env python3
"""Entry for make.fun bounty: The Funniest Out-of-Office Reply for New Year's Day.

Writes the one-sentence out-of-office reply to entry.txt inside
MAKEFUN_OUTPUT_DIR (default /output) and prints the same line.
Standard library only, fully deterministic.

Finisher note: the reply is itself the first broken resolution —
promising prompt answers by auto-reply, then blaming the holiday.
Entry line unchanged.
"""

import os

# One sentence, one line: the resolutions joke is the fresh angle —
# the auto-reply itself is the first resolution already being broken.
ENTRY = (
    "Thank you for your email; I'm out for New Year's Day making "
    "resolutions I'll break by Friday, starting with the one about "
    "answering emails promptly."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
