# 班級：行銷二甲
# 姓名：翁湘羚
# 學號：D1446639

# 一、題目資料（保持原值不被修改）
ads = [
    {"campaign": " A_Search ", "impressions": 1000, "clicks": 30, "cost": 600, "orders": 6},
    {"campaign": "B_Social", "impressions": 2000, "clicks": 40, "cost": 600, "orders": 3},
    {"campaign": "C_Video", "impressions": 0, "clicks": 0, "cost": 0, "orders": 0},
    {"campaign": "D_Email", "impressions": 500, "clicks": 20, "cost": 200, "orders": 0},
    {"campaign": "E_Retarget", "impressions": 1000, "clicks": 40, "cost": 900, "orders": 6},
    {"campaign": "F_Event", "impressions": 1000, "clicks": 0, "cost": 0, "orders": 0},
]

CTR_MIN = 0.03
CPA_LIMIT = 100


# 二、定義指定函式 1：計算 CTR 與 CPA
def calc_metrics(impressions, clicks, cost, orders):
    ctr = None if impressions == 0 else clicks / impressions
    cpa = None if orders == 0 else cost / orders
    return (ctr, cpa)


# 二、定義指定函式 2：判斷投放建議
def decide(impressions, ctr, cpa, ctr_min=0.03, cpa_limit=100):
    if impressions == 0:
        return "尚無曝光"
    elif ctr >= ctr_min and cpa is not None and cpa <= cpa_limit:
        return "加碼"
    elif ctr >= ctr_min:
        return "觀察轉換"
    else:
        return "換素材"


# 輔助顯示函式：封裝單組測試的完整流程，確保每次變數重新初始化
def run_test(test_name, ad_list, ctr_min=0.03, cpa_limit=100):
    print(f"=== {test_name} (CTR門檻={ctr_min*100:.2f}%, CPA門檻={cpa_limit}) ===")

    # 初始化名單、分類計數與四項總數
    boost_list = []
    counts = {
        "尚無曝光": 0,
        "加碼": 0,
        "觀察轉換": 0,
        "換素材": 0,
    }
    total_imp = 0
    total_clicks = 0
    total_cost = 0
    total_orders = 0

    # 逐筆處理廣告
    for ad in ad_list:
        clean_name = ad["campaign"].strip().lower()
        imp = ad["impressions"]
        clicks = ad["clicks"]
        cost = ad["cost"]
        orders = ad["orders"]

        ctr, cpa = calc_metrics(imp, clicks, cost, orders)
        advice = decide(imp, ctr, cpa, ctr_min=ctr_min, cpa_limit=cpa_limit)

        # 累計統計
        counts[advice] += 1
        if advice == "加碼":
            boost_list.append(clean_name)

        total_imp += imp
        total_clicks += clicks
        total_cost += cost
        total_orders += orders

        # 格式化單筆輸出
        ctr_str = "NA" if ctr is None else f"{ctr * 100:.2f}%"
        cpa_str = "NA" if cpa is None else f"{cpa:.2f}"
        print(f"{clean_name}  CTR={ctr_str}  CPA={cpa_str}  建議={advice}")

    # 計算整體指標（以加總資料計算，不直接平均單筆指標）
    overall_ctr, overall_cpa = calc_metrics(total_imp, total_clicks, total_cost, total_orders)
    overall_ctr_str = "NA" if overall_ctr is None else f"{overall_ctr * 100:.2f}%"
    overall_cpa_str = "NA" if overall_cpa is None else f"{overall_cpa:.2f}"

    # 印出整體摘要
    print("--- 整體摘要 ---")
    print(f"廣告數：{len(ad_list)} 支")
    print(
        f"分類筆數：尚無曝光={counts['尚無曝光']}, 加碼={counts['加碼']}, "
        f"觀察轉換={counts['觀察轉換']}, 換素材={counts['換素材']}"
    )
    print(f"加碼名單：{boost_list}")
    print(
        f"四項總數：總曝光={total_imp}, 總點擊={total_clicks}, "
        f"總花費={total_cost}, 總訂單={total_orders}"
    )
    print(f"整體指標：整體CTR={overall_ctr_str}, 整體CPA={overall_cpa_str}")
    print()


# 五、執行四組必要測試
if __name__ == "__main__":
    # 測試一：完整 ads，CTR_MIN=0.03，CPA_LIMIT=100
    run_test("測試一", ads, ctr_min=CTR_MIN, cpa_limit=CPA_LIMIT)

    # 測試二：完整 ads，只把 CTR_MIN 改為 0.04
    run_test("測試二", ads, ctr_min=0.04, cpa_limit=CPA_LIMIT)

    # 測試三：[ads[2]]，恢復 0.03 與 100
    run_test("測試三", [ads[2]], ctr_min=CTR_MIN, cpa_limit=CPA_LIMIT)

    # 測試四：[]，0.03 與 100
    run_test("測試四", [], ctr_min=CTR_MIN, cpa_limit=CPA_LIMIT)
