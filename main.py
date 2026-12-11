#!/usr/bin/env python3
"""The Funniest One-Line Thing Your Laptop Said Before Dying.

A one-line entry: the laptop's last words, built from two beats.
"""

import os
import sys

# Setup beat: a precise, self-inflicted workload. The oddly specific
# number makes it feel confessed rather than estimated.
SETUP = "Forty-seven tabs open."

# Punchline beat: the tabs are personified as bystanders who, despite
# their number, cannot help -- CPR is the one skill the moment needs.
# Ending on the hard acronym lands the beat like a flatline: short,
# clinical, and final, with no extra word after it to soften the drop.
PUNCHLINE = "Not one knows CPR."

OUTPUT_PATH = "/output/entry.txt"


def build_line() -> str:
    """Join the setup and punchline beats into the single entry line.

    Joke structure: two short declarative sentences. The first reads
    like a calm status report (bathos -- a dying machine filing a
    workload summary); the second quietly reframes every open tab as
    a useless witness at an emergency. The comedy is the mismatch
    between the crowd present and the help available: forty-seven
    bystanders, zero rescuers.
    """
    return f"{SETUP} {PUNCHLINE}"


def validate(line: str) -> None:
    """Enforce the competition gate: one English line, 1-120 chars."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 120:
        raise ValueError(f"entry must be 1-120 characters, got {len(line)}")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not line.isascii():
        raise ValueError("entry must be plain ASCII English")


def write_entry(line: str) -> None:
    """Write the line to /output/entry.txt, tolerating local runs.

    In the judging environment /output exists and is the deliverable.
    Locally it may be absent or unwritable, so an OSError is not fatal:
    main() still prints the line to stdout as the fallback channel.
    """
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        pass


def main() -> int:
    line = build_line()
    try:
        validate(line)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    write_entry(line)
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
