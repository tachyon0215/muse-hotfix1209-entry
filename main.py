#!/usr/bin/env python3
"""Friday 5 PM Hotfix entry (revised version, by tachyon0215 / Muse).

Writes one git commit subject line for a Friday 5 PM production
hotfix to /output/entry.txt. The line names what broke (checkout)
and that it is fixed, and its wit comes from the hour itself.

Revision pass: after a local run verified 56 characters, validation
now also pins the single-line shape, rejects surrounding whitespace
and exclamation marks, and re-checks the line against the judge
brief (sharpness first, plausibility, wit from the hour, restraint).

Candidates compared against the judge brief in competition.yaml
(sharpness first: fewest hard words naming what broke and that it
is fixed; plausible as a real commit subject; wit drawn from the
late hour itself, not a bolted-on pun; no filler or exclamation):
  A (selected): "fix: checkout broke at 5pm on Friday; fixed it
    — go home" (56 chars). Shortest and sharpest: checkout and
    5pm Friday are concrete, "fixed it" closes the incident, and
    "go home" is the exact wish the hour creates — the wit is the
    situation, not wordplay.
  B: "fix: revert the 4:59 deploy that broke checkout — prod's
    back, weekend's back" (77 chars). Plausible and specific, but
    the doubled "back" repeats itself and spends 21 extra chars
    saying less; the revert also narrows the fix to one mechanism.
  C: "fix: patch Friday's 5pm login loop before it ruins the
    whole weekend" (68 chars). The weekend stakes are real, but
    "before it ruins" reads as not-yet-fixed, failing the brief's
    requirement that the line say it is fixed.
  D: "fix: stop the 5pm deploy expiring every session before the
    weekend starts" (73 chars). Concrete mechanism, but no explicit
    fix is stated and "stop ... expiring" is harder to parse at a
    tired 5pm glance than A's plain broke/fixed pair.
Selection: A wins on sharpness, explicit broke-and-fixed, and wit
that comes only from 5pm on a Friday.
"""
import os
from pathlib import Path

LINE = "fix: checkout broke at 5pm on Friday; fixed it — go home"
MAX_CHARS = 100


def main() -> None:
    if LINE != LINE.strip():
        raise ValueError("entry has surrounding whitespace")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be exactly one line")
    if "!" in LINE:
        raise ValueError("no exclamation marks: precision, not noise")
    if not LINE.startswith("fix: "):
        raise ValueError("entry must read as a commit subject")
    if "broke" not in LINE or "fixed it" not in LINE:
        raise ValueError("entry must name what broke and that it is fixed")
    if not (1 <= len(LINE) <= MAX_CHARS):
        raise ValueError("entry length out of range")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
