"""The Funniest One-Line Text From Your Cat at 3 A.M. — entry writer.

Angle: bureaucratic incident report. The cat treats being startled awake by
the ice maker as an on-duty accident and files it with total administrative
calm. The joke is the register clash — exact timestamp, exact object, one
cube — against the disproportionate response, and the final two words admit
the embarrassment without ever breaking the official tone. No bowl, rent,
gravity, or face-sitting premise; an ice maker at 3:14 is specific enough
that a crowded field is unlikely to have found the same scene.
"""

import os

# The line is assembled from its three beats so each can be tightened
# independently: the filing header, the incident, the status line.
# Revision pass: cut "a single" to "one" and dropped the comma/colon
# punctuation — 110 -> 103 chars, and the plainer punctuation reads more
# like an actual text while keeping the bureaucratic register.
HEADER = "incident report 3:14am:"
INCIDENT = "the ice maker dropped one cube. i responded with my whole body."
STATUS = "dignity pending"


def build_line() -> str:
    line = f"{HEADER} {INCIDENT} {STATUS}"
    assert "\n" not in line, "entry must be one line"
    assert 1 <= len(line) <= 120, f"entry must be 1-120 chars, got {len(line)}"
    assert line == line.strip(), "entry must not have leading/trailing spaces"
    assert line.strip(), "entry must not be only whitespace"
    return line


def main() -> None:
    line = build_line()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")

    # Read-back self-check: what landed on disk must be exactly the line
    # plus one trailing newline — no extra blank line, no stray spaces,
    # no encoding surprises. Deterministic output, verified byte for byte.
    with open(path, "rb") as handle:
        written = handle.read()
    assert written == (line + "\n").encode("utf-8"), "entry.txt read-back mismatch"
    assert written.count(b"\n") == 1, "entry.txt must end with a single newline"


if __name__ == "__main__":
    main()
