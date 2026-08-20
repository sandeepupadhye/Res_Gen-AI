import csv
import json
from math import isnan

csv_path = r"d:\Git Demo\Res_Gen-AI\Credit_Card.csv"

total = 0
default_count = 0
sum_limit = 0.0
sum_avg_bill = 0.0

with open(csv_path, newline='', encoding='utf-8') as f:
    reader = csv.reader(f)
    header = next(reader)
    # find indices
    try:
        idx_limit = header.index('LIMIT_BAL')
        bill_idxs = [header.index(f'BILL_AMT{i}') for i in range(1,7)]
        idx_default = header.index('default.payment.next.month')
    except ValueError:
        # fallback to known positions if header differs
        idx_limit = 1
        bill_idxs = list(range(11,17))
        idx_default = len(header)-1

    for row in reader:
        if not row:
            continue
        total += 1
        try:
            limit = float(row[idx_limit])
        except Exception:
            limit = 0.0
        sum_limit += limit
        bills = []
        for bi in bill_idxs:
            try:
                bills.append(float(row[bi]))
            except Exception:
                bills.append(0.0)
        avg_bill = sum(bills)/6.0
        sum_avg_bill += avg_bill
        try:
            d = int(float(row[idx_default]))
        except Exception:
            d = 0
        if d == 1:
            default_count += 1

# compute KPIs
if total == 0:
    print(json.dumps({"error":"no rows"}))
else:
    avg_limit = sum_limit/total
    avg_monthly_bill = sum_avg_bill/total
    default_rate = (default_count/total)*100
    utilization_pct = (avg_monthly_bill/avg_limit)*100 if avg_limit else 0.0

    out = {
        "total_accounts": total,
        "default_count": default_count,
        "default_rate_pct": round(default_rate,2),
        "avg_credit_limit": round(avg_limit),
        "avg_monthly_bill": round(avg_monthly_bill),
        "utilization_pct": round(utilization_pct,2)
    }
    print(json.dumps(out))
