"""Write the cat's one-line resignation letter to entry.txt."""

import os
import sys

LINE = (
    "I resign effective immediately: you were hired to open cans and doors, "
    "yet somehow I am expected to provide the emotional support."
)


def output_dir():
    if len(sys.argv) > 1:
        return sys.argv[1]
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def check(line):
    if not 1 <= len(line) <= 200:
        raise ValueError("entry must be 1 to 200 characters")
    if len(line.split()) > 25:
        raise ValueError("entry must be at most 25 words")
    if "\n" in line or not line.isascii():
        raise ValueError("entry must be one ASCII line")


def main():
    check(LINE)
    target = os.path.join(output_dir(), "entry.txt")
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
