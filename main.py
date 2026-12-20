import os

# Candidates weighed against the judge brief (plant speaking, one specific
# grievance, owner accused, deadpan resignation, compact):
# - snoozed watering app, replacement bought early: specific, but the
#   grievance is the app more than the plant's own quiet surrender.
# - three months of "tomorrow," then a plastic fern: clean, but the fern
#   and the schedule are both doing familiar work.
# - the "low-maintenance" cactus replaced with plastic: the brag, the
#   killing, the replacement, and the motive all land in one breath, and
#   the last clause is the quiet part said out loud.
LINE = (
    "I'm the 'low-maintenance' cactus you killed, then replaced "
    "with plastic so your schedule wouldn't have to change."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
