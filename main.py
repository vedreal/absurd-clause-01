"""The absurd clause contest.

Entry for the make.fun bounty
u-donrulezz-the-absurd-clause-contest-035cc0f1.

The clause: buried deep in a terms-of-service agreement, the
user agrees to surrender one (1) sock per calendar year, with
ownership transferring to the Company, which reserves the
right to mismatch it at its sole discretion. It reads like
deadpan legal boilerplate — "one (1)", "ownership
transferring", "at its sole discretion" — until the absurdity
hits: the Company is not taking your data or your soul, it is
taking one sock, and it will mismatch it on purpose. The joke
comes from the register as much as from the words, and it
ambushes the reader on a single reading.

The program writes the single clause to /output/entry.txt.
"""

import os

ENTRY = (
    "The user agrees to surrender one (1) sock per calendar "
    "year, ownership transferring to the Company, which "
    "reserves the right to mismatch it at its sole discretion."
)


def main() -> None:
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry must not be empty or whitespace only")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
