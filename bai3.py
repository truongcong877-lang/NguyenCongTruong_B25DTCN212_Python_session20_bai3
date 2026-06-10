import logging

logging.basicConfig(
    filename='tournament_app.log',
    level=logging.INFO,
    format='[%(asctime)s] - [%(levelname)s] - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S',
    encoding='utf-8'
)

matches = [
    {
        "match_id": "M01",
        "team_a": "T1",
        "team_b": "GenG",
        "score_a": 2,
        "score_b": 1,
        "status": "Completed"
    },
    {
        "match_id": "M02",
        "team_a": "JDG",
        "team_b": "BLG",
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    }
]


def display_matches(match_list):
    logging.info("User viewed the match list.")
    
    if not match_list:
        print("\nHiện chưa có trận đấu nào trong hệ thống.")
        return

    print("\n--- LỊCH THI ĐẤU & KẾT QUẢ ---")
    print(f"{'Mã trận':<8} | {'Đội A':<15} | {'Đội B':<15} | {'Tỷ số':<7} | Trạng thái")
    print("-" * 70)
    
    for match in match_list:
        try:
            match_id = match["match_id"]
            team_a = match["team_a"]
            team_b = match["team_b"]
            score_a = match["score_a"]
            score_b = match["score_b"]
            status = match["status"]
            
            score_str = f"{score_a}-{score_b}"
            print(f"{match_id:<8} | {team_a:<15} | {team_b:<15} | {score_str:<7} | {status}")
        except KeyError as e:
            logging.error(f"Dữ liệu trận đấu thiếu key: {e}")
            print(f"[Lỗi dữ liệu] Không thể hiển thị một số thông tin do thiếu trường {e}")


def add_match(match_list):
    print("\n--- THÊM TRẬN ĐẤU MỚI ---")
    
    while True:
        match_id = input("Nhập mã trận đấu: ").strip()
        if not match_id:
            print("Mã trận đấu không được để trống.")
            logging.warning("User tried to add a match with empty match ID.")
            continue
        
        is_duplicate = any(m.get("match_id") == match_id for m in match_list)
        if is_duplicate:
            print(f"Lỗi: Mã trận đấu {match_id} đã tồn tại.")
            logging.warning(f"Match ID {match_id} already exists.")
            continue
        break

    while True:
        team_a = input("Nhập tên Đội A: ").strip()
        if not team_a:
            print("Tên đội không được để trống.")
            logging.warning("User tried to add a match with empty team name.")
            continue
        break

    while True:
        team_b = input("Nhập tên Đội B: ").strip()
        if not team_b:
            print("Tên đội không được để trống.")
            logging.warning("User tried to add a match with empty team name.")
            continue
        break

    new_match = {
        "match_id": match_id,
        "team_a": team_a,
        "team_b": team_b,
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    }
    match_list.append(new_match)
    print(f"\nThành công: Đã thêm trận đấu {match_id}.")
    logging.info(f"Match {match_id} added successfully")


def update_score(match_list):
    print("\n--- CẬP NHẬT TỶ SỐ TRẬN ĐẤU ---")
    match_id = input("Nhập mã trận đấu cần cập nhật: ").strip()
    
    target_match = None
    for match in match_list:
        if match.get("match_id") == match_id:
            target_match = match
            break
            
    if not target_match:
        print(f"Không tìm thấy trận đấu mang mã {match_id}.")
        logging.warning(f"User tried to update non-existing match {match_id}")
        return

    print(f"\nTrận đấu: {target_match['team_a']} vs {target_match['team_b']} ({target_match['status']})")

    while True:
        try:
            score_a_input = input("Nhập điểm Đội A: ").strip()
            score_a = int(score_a_input)
            if score_a < 0:
                print("Điểm số phải lớn hơn hoặc bằng 0.")
                logging.error(f"Negative score input detected: {score_a}")
                continue
            break
        except ValueError as e:
            print("Điểm số phải là số nguyên. Vui lòng nhập lại.")
            logging.error(f"Invalid score input. Error: {e}")

    while True:
        try:
            score_b_input = input("Nhập điểm Đội B: ").strip()
            score_b = int(score_b_input)
            if score_b < 0:
                print("Điểm số phải lớn hơn hoặc bằng 0.")
                logging.error(f"Negative score input detected: {score_b}")
                continue
            break
        except ValueError as e:
            print("Điểm số phải là số nguyên. Vui lòng nhập lại.")
            logging.error(f"Invalid score input. Error: {e}")

    status = "Completed"
    if score_a == 0 and score_b == 0:
        while True:
            confirm = input("Tỷ số đang là 0-0. Trọng tài có xác nhận trận đã hoàn thành không? (y/n): ").strip().lower()
            if confirm == 'y':
                status = "Completed"
                break
            elif confirm == 'n':
                status = "Pending"
                break
            else:
                print("Vui lòng chỉ nhập 'y' hoặc 'n'.")

    target_match["score_a"] = score_a
    target_match["score_b"] = score_b
    target_match["status"] = status

    print(f"\nThành công: Đã cập nhật tỷ số trận đấu {match_id}.")
    logging.info(f"Match {match_id} score updated successfully")


def determine_winner(match):
    if match.get("status") == "Pending":
        return "Not Started"
    
    try:
        score_a = match["score_a"]
        score_b = match["score_b"]
        
        if score_a > score_b:
            return match["team_a"]
        elif score_b > score_a:
            return match["team_b"]
        else:
            return "Draw"
    except KeyError:
        return "Data Error"


def generate_report(match_list):
    print("\n--- BÁO CÁO THỐNG KÊ GIẢI ĐẤU ---")
    completed_count = 0
    
    for match in match_list:
        if match.get("status") == "Completed":
            winner = determine_winner(match)
            print(f"{match['match_id']}: {match['team_a']} {match['score_a']}-{match['score_b']} {match['team_b']} | Kết quả: {winner}")
            completed_count += 1
            
    if completed_count == 0:
        print("Chưa có trận đấu nào hoàn thành.")
        
    print(f"\nTổng số trận đã hoàn thành: {completed_count}")
    logging.info("User generated tournament report.")


while True:
    print("\n===== HỆ THỐNG QUẢN LÝ GIẢI ĐẤU RIKKEI ESPORTS =====")
    print("1. Hiển thị lịch thi đấu & Kết quả")
    print("2. Thêm trận đấu mới")
    print("3. Cập nhật tỷ số trận đấu")
    print("4. Báo cáo thống kê")
    print("5. Thoát chương trình")
    print("==================================================")
    
    choice = input("Chọn chức năng (1-5): ").strip()
    
    if choice == "1":
        display_matches(matches)
    elif choice == "2":
        add_match(matches)
    elif choice == "3":
        update_score(matches)
    elif choice == "4":
        generate_report(matches)
    elif choice == "5":
        print("\nCảm ơn bạn đã sử dụng hệ thống! Tạm biệt.")
        logging.info("System shutdown successfully.")
        break
    else:
        print("\nLựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 5.")
        logging.warning("Invalid menu choice selected")