"""EPS pension estimator. Simplified/illustrative, not EPFO advice."""
from dataclasses import dataclass

WAGE_CAP = 15000

@dataclass
class Member:
    avg_monthly_wage: float
    service_years: float
    retirement_age: int = 58
    higher_pension: bool = False
    def validate(self):
        if self.avg_monthly_wage <= 0 or self.service_years < 0: raise ValueError("invalid input")
        if not 50 <= self.retirement_age <= 60: raise ValueError("EPS pension age 50-60")

def pensionable_service(years):
    counted = years + (2 if years >= 20 else 0)
    return min(counted, 35)

def monthly_pension(member):
    member.validate()
    salary = member.avg_monthly_wage if member.higher_pension else min(member.avg_monthly_wage, WAGE_CAP)
    service = pensionable_service(member.service_years)
    pension = salary * service / 70
    if member.retirement_age < 58:
        pension *= (1 - 0.04) ** (58 - member.retirement_age)
    if member.retirement_age > 58:
        pension *= 1 + 0.04 * (member.retirement_age - 58)
    eligible = member.service_years >= 10
    return {"pensionable_salary": salary, "counted_service": service,
            "monthly": pension if eligible else 0.0, "eligible": eligible,
            "yearly": pension * 12 if eligible else 0.0}

def withdrawal_benefit(service_years, avg_wage):
    factors = {1:1.02,2:1.99,3:2.98,4:3.99,5:5.02,6:6.07,7:7.13,8:8.22,9:9.33}
    return avg_wage * factors.get(int(service_years), 0)

def inr(x): return f"Rs {x:,.0f}"

def demo():
    cases = [("Standard cap, 30 yrs, age 58", Member(45000, 30, 58)),
             ("Standard cap, 30 yrs, age 55", Member(45000, 30, 55)),
             ("Higher pension, 30 yrs", Member(45000, 30, 58, True)),
             ("Short service, 7 yrs", Member(30000, 7, 58))]
    print("=== EPS Pension Estimator ===")
    for label, member in cases:
        r = monthly_pension(member)
        print(f"{label}: salary counted {inr(r['pensionable_salary'])}, service {r['counted_service']} yrs, "
              f"pension {inr(r['monthly'])}/month")
        if not r["eligible"]:
            print(f"   Not pension-eligible (<10 yrs); withdrawal benefit approx "
                  f"{inr(withdrawal_benefit(member.service_years, min(member.avg_monthly_wage, WAGE_CAP)))}")
    print("- Minimum pension and widow/children pension rules are separate; check EPFO records.")
    print("- Higher pension needs joint option/eligibility and arrears adjustment.")

if __name__ == "__main__":
    demo()


# ---------------------------------------------------------------------------
# Practical checklist and reporting helpers
# ---------------------------------------------------------------------------
CHECKLIST = [
    "Verify service history on EPFO portal",
    "Merge old PF accounts before retiring",
    "Check date of birth and bank details",
    "Understand widow and children pension rules",
    "Keep UAN active and KYC updated",
]

def print_checklist():
    """Print the practical checklist for this tool."""
    print("\nPractical checklist:")
    for index, item in enumerate(CHECKLIST, start=1):
        print(f"  {index}. {item}")

def checklist_progress(done_indexes):
    """Return completion percentage for checklist items marked done."""
    if not CHECKLIST:
        return 100.0
    done = {i for i in done_indexes if 1 <= i <= len(CHECKLIST)}
    return len(done) / len(CHECKLIST) * 100

def validate_positive(label, value):
    """Shared validation helper for future extensions of this tool."""
    if value is None or value <= 0:
        raise ValueError(f"{label} must be positive")
    return value

if __name__ == "__main__":
    print_checklist()
    print(f"Checklist progress (first 2 done): {checklist_progress([1, 2]):.0f}%")
