# 班級：[行銷三甲]
# 姓名：[林芷緹]
# 學號：[D1382724]

ads = [
    {"campaign": " A_Search ", "impressions": 1000,
     "clicks": 30, "cost": 600, "orders": 6},
    {"campaign": "B_Social", "impressions": 2000,
     "clicks": 40, "cost": 600, "orders": 3},
    {"campaign": "C_Video", "impressions": 0,
     "clicks": 0, "cost": 0, "orders": 0},
    {"campaign": "D_Email", "impressions": 500,
     "clicks": 20, "cost": 200, "orders": 0},
    {"campaign": "E_Retarget", "impressions": 1000,
     "clicks": 40, "cost": 900, "orders": 6},
    {"campaign": "F_Event", "impressions": 1000,
     "clicks": 0, "cost": 0, "orders": 0},
]

CTR_MIN = 0.03
CPA_LIMIT = 100


def calc_metrics(impressions, clicks, cost, orders):
    """計算單筆或整體的 CTR 與 CPA，分母為 0 時回傳 None。"""
    ctr = (clicks / impressions) if impressions > 0 else None
    cpa = (cost / orders) if orders > 0 else None
    return ctr, cpa


def decide(impressions, ctr, cpa, ctr_min=0.03, cpa_limit=100):
    """依序判斷投放建議，回傳四種建議之一。"""
    if impressions == 0:
        return "尚無曝光"
    elif ctr is not None and ctr >= ctr_min and cpa is not None and cpa <= cpa_limit:
        return "加碼"
    elif ctr is not None and ctr >= ctr_min:
        return "觀察轉換"
    else:
        return "換素材"


def run_analysis(test_name, data, ctr_min=0.03, cpa_limit=100):
    """執行單組廣告資料分析與摘要輸出。"""
    print(f"=== {test_name} (CTR_MIN={ctr_min}, CPA_LIMIT={cpa_limit}) ===")

    # 每次測試皆重新初始化名單、分類計數與加總變數
    boost_list = []
    counts = {
        "尚無曝光": 0,
        "加碼": 0,
        "觀察轉換": 0,
        "換素材": 0
    }
    total_impressions = 0
    total_clicks = 0
    total_cost = 0
    total_orders = 0

    for item in data:
        # 1. 另存清理後的名稱，不更動原始 ads
        clean_name = item["campaign"].strip().lower()
        imp = item["impressions"]
        clk = item["clicks"]
        cost = item["cost"]
        orders = item["orders"]

        # 2 & 3. 呼叫函式計算指標與投放建議（比較前不四捨五入）
        ctr, cpa = calc_metrics(imp, clk, cost, orders)
        advice = decide(imp, ctr, cpa, ctr_min=ctr_min, cpa_limit=cpa_limit)

        # 4. 格式化單筆輸出
        ctr_str = f"{ctr * 100:.2f}%" if ctr is not None else "NA"
        cpa_str = f"{cpa:.2f}" if cpa is not None else "NA"
        print(f"{clean_name}  CTR={ctr_str}  CPA={cpa_str}  建議={advice}")

        # 5. 更新名單、計數與總數
        if advice == "加碼":
            boost_list.append(clean_name)
        counts[advice] += 1

        total_impressions += imp
        total_clicks += clk
        total_cost += cost
        total_orders += orders

    # 6. 計算整體指標（以加總資料計算）
    overall_ctr, overall_cpa = calc_metrics(
        total_impressions, total_clicks, total_cost, total_orders
    )
    overall_ctr_str = f"{overall_ctr * 100:.2f}%" if overall_ctr is not None else "NA"
    overall_cpa_str = f"{overall_cpa:.2f}" if overall_cpa is not None else "NA"

    # 印出整體摘要
    print("--- 整體摘要 ---")
    print(
        f"廣告數：{len(data)} 支（"
        f"尚無曝光：{counts['尚無曝光']} 支、"
        f"加碼：{counts['加碼']} 支、"
        f"觀察轉換：{counts['觀察轉換']} 支、"
        f"換素材：{counts['換素材']} 支）"
    )
    print(f"加碼名單：{boost_list}")
    print(
        f"四項總數：總曝光={total_impressions}, 總點擊={total_clicks}, "
        f"總花費={total_cost}, 總訂單={total_orders}"
    )
    print(f"整體指標：整體 CTR={overall_ctr_str}, 整體 CPA={overall_cpa_str}")
    print()


# 執行四組必要測試
run_analysis("測試一", ads, ctr_min=CTR_MIN, cpa_limit=CPA_LIMIT)
run_analysis("測試二", ads, ctr_min=0.04, cpa_limit=CPA_LIMIT)
run_analysis("測試三", [ads[2]], ctr_min=CTR_MIN, cpa_limit=CPA_LIMIT)
run_analysis("測試四", [], ctr_min=CTR_MIN, cpa_limit=CPA_LIMIT)
