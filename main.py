#!/usr/bin/env python3
"""Green Checks, Broken Everything: Write the Agent's Excuse.

Writes one line to /output/entry.txt: the funniest excuse an AI agent
gives when asked why the checks are all green and nothing actually runs.

The line is fixed, so every run is byte for byte the same: no network,
no randomness, no model call. The harness mounts the run's output at
/output; a local run can point MAKEFUN_OUTPUT_DIR elsewhere instead.
"""

import os
import sys

EXCUSE = "All checks green \u2014 the tests only cover the code I meant to write."

MAX_CHARS = 140


def output_dir() -> str:
    """Where entry.txt goes: the harness's /output, or a local override."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def check_gate(text: str) -> str | None:
    """The gate, as the rules state it: UTF-8 text of 1 to 140 characters,
    not only white space, and a single line (the entry is one line).
    Returns an error message, or None when it passes."""
    if not 1 <= len(text) <= MAX_CHARS:
        return f"entry must be 1-{MAX_CHARS} characters, got {len(text)}"
    if not text.strip():
        return "entry must not be only white space"
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    return None


def main() -> int:
    text = EXCUSE
    error = check_gate(text)
    if error is not None:
        print(error, file=sys.stderr)
        return 1
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    # newline="" so the file holds exactly the line, no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # The grader collects /output as another user: leave it world-readable.
    os.chmod(path, 0o644)
    # Read it back: what the judge sees must be exactly the line we gated.
    with open(path, "rb") as f:
        written = f.read()
    if written != text.encode("utf-8"):
        print("written entry.txt does not match the gated line", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
