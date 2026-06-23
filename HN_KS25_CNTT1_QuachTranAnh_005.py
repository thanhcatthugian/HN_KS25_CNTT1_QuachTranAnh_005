
class Booking:
    def __init__(self,id,customer_name,room_number,room_price,nights,service_fee,discount):
        self.id = id
        self.customer_name  = customer_name 
        self.room_number = room_number
        self.room_price = room_price    
        self.nights  = nights 
        self.service_fee = service_fee
        self.discount = discount
        self.total_rent = self.calculate_total_rent()
        self.rent_type = self.classify_rent()
        pass

    def calculate_total_rent(self):
        total = self.room_price*self.nights+self.service_fee-self.discount
        if total <0:
            total = 0
        return total
    def classify_rent(self):
        if self.calculate_total_rent() < 1000000:
            return "Tiết kiệm"
        elif self.calculate_total_rent() >= 1000000 and self.calculate_total_rent() < 3000000:
            return "Tiêu chuẩn"
        elif self.calculate_total_rent() >= 3000000 and self.calculate_total_rent() < 7000000:
            return "Cao cấp"
        elif self.calculate_total_rent() >= 7000000:
            return "VIP"

class BookingManager:
    def __init__(self):
        self.bookings = [
            Booking("RM001","Nguyen Van A","301",125000,2,12000,36000),
            Booking("RM002","Trần An Nhiên","205",825000,25,125000,75000)
            ]

    def add_booking(self):
        print("--- Thêm đặt phòng mới ---")
        while True:
            found = False
            new_id = input("Nhập mã đặt phòng: ").strip().upper()
            if new_id == "":
                print("Không để trống mã đặt phòng")
            elif not new_id.startswith("RM"):
                print("Mã đặt phòng cần phải bắt đầu bằng RM")
            else:
                for i in self.bookings:
                    if i.id == new_id:
                        found = True
                        print("Mã đặt phòng đã tồn tại")
                if not found:
                    break
        while True:
            new_name = input("Nhập họ tên khách hàng: ").strip().title()   
            if new_name == "":
                print("Họ tên khách hàng không được để trống")
            else:
                break
        while True:
            new_number = input("Nhập số phòng: ").strip().upper() 
            if new_number == "":
                print("Số phòng không được để trống")
            else:
                break
        while True:
            try:
                new_price = int(input("Nhập giá phòng một đêm: "))
            except ValueError:
                print("Giá phòng một đêm cần phải là một số nguyên dương")
            else:
                if new_price<=0:
                    print("Giá phòng một đêm cần phải là một số nguyên dương")
                else:
                    break
        while True:
            try:
                new_nights = int(input("Nhập số đêm thuê: "))
            except ValueError:
                print("Số đêm thuê cần nằm trong khoảng 1 - 365")
            else:
                if new_nights<1 or new_nights > 365:
                    print("Số đêm thuê cần nằm trong khoảng 1 - 365")
                else:
                    break
        while True:
            try:
                new_fee = int(input("Nhập phụ phí dịch vụ: "))
            except ValueError:
                print("Phụ phí dịch vụ cần phải là một số nguyên dương")
            else:
                if new_fee<=0:
                    print("Phụ phí dịch vụ cần phải là một số nguyên dương")
                else:
                    break
        while True:
            try:
                new_discount = int(input("Nhập giảm giá: "))
            except ValueError:
                print("Giảm giá cần phải là một số nguyên dương")
            else:
                if new_discount<=0:
                    print("Giảm giá cần phải là một số nguyên dương")
                else:
                    break
        self.bookings.append(
            Booking(new_id,new_name,new_number,new_price,new_nights,new_fee,new_discount)
        )
        print("Thêm đặt phòng thành công!")
    def show_all(self):
        print("=== Danh sách đặt phòng ===")
        print("=======================================================================")
        if len(self.bookings)==0:
            print("Danh sách đặt phòng đang rỗng!")
        else:
            print("Mã đặt phòng | Họ tên khách hàng    | Số phòng | Giá phòng một đêm | Số đêm thuê | Phụ phí dịch vụ | Giảm giá | Tổng tiền thuê | Phân loại tiền thuê")
            for i in self.bookings:
                print(f"{i.id:<12} | {i.customer_name:<20} | {i.room_number:<8} | {i.room_price:<17,} | {i.nights:<11} | {i.service_fee:<15,} | {i.discount:<8,} | {i.total_rent:<14,} | {i.rent_type:<9}")
        print("=======================================================================")
    def update_booking(self):
        print("--- Cập nhật đặt phòng ---")
        if len(self.bookings)==0:
            print("Danh sách đặt phòng đang rỗng!")
        else:
            while True:
                found = False
                new_id = input("Nhập mã đặt phòng: ").strip().upper()
                if new_id == "":
                    print("Không để trống mã đặt phòng")
                elif not new_id.startswith("RM"):
                    print("Mã đặt phòng cần phải bắt đầu bằng RM")
                else:
                    for i in self.bookings:
                        if i.id == new_id:
                            found = True
                            while True:
                                try:
                                    new_price = int(input("Nhập giá phòng một đêm: "))
                                except ValueError:
                                    print("Giá phòng một đêm cần phải là một số nguyên dương")
                                else:
                                    if new_price<=0:
                                        print("Giá phòng một đêm cần phải là một số nguyên dương")
                                    else:
                                        i.room_price = new_price
                                        break
                            while True:
                                try:
                                    new_nights = int(input("Nhập số đêm thuê: "))
                                except ValueError:
                                    print("Số đêm thuê cần nằm trong khoảng 1 - 365")
                                else:
                                    if new_nights<1 or new_nights > 365:
                                        print("Số đêm thuê cần nằm trong khoảng 1 - 365")
                                    else:
                                        i.nights = new_nights
                                        break
                            while True:
                                try:
                                    new_fee = int(input("Nhập phụ phí dịch vụ: "))
                                except ValueError:
                                    print("Phụ phí dịch vụ cần phải là một số nguyên dương")
                                else:
                                    if new_fee<=0:
                                        print("Phụ phí dịch vụ cần phải là một số nguyên dương")
                                    else:
                                        i.service_fee = new_fee
                                        break
                            while True:
                                try:
                                    new_discount = int(input("Nhập giảm giá: "))
                                except ValueError:
                                    print("Giảm giá cần phải là một số nguyên dương")
                                else:
                                    if new_discount<=0:
                                        print("Giảm giá cần phải là một số nguyên dương")
                                    else:
                                        i.discount = new_discount
                                        break
                            i.total_rent = i.calculate_total_rent()
                            i.rent_type = i.classify_rent()
                    if not found:
                        print("Không tìm thấy đặt phòng cần cập nhật!")
                        break
                    else:
                        print("Cập nhật đặt phòng thành công!")
                        break
    def delete_booking(self):
        print("--- Xóa đặt phòng ---")
        if len(self.bookings)==0:
            print("Danh sách đặt phòng đang rỗng!")
        else:
            while True:
                found = False
                new_id = input("Nhập mã đặt phòng: ").strip().upper()
                if new_id == "":
                    print("Không để trống mã đặt phòng")
                elif not new_id.startswith("RM"):
                    print("Mã đặt phòng cần phải bắt đầu bằng RM")
                else:
                    for i in self.bookings:
                        if i.id == new_id:
                            found = True
                            while True:
                                confirm = input("Bạn có chắc muốn xóa đặt phòng này không? (Y/N): ").strip().upper()
                                if confirm == "":
                                    print("Không để trống lựa chọn này")
                                elif confirm=="Y":
                                    self.bookings.pop(self.bookings.index(i))
                                    print("Xóa đặt phòng thành công!")
                                    break
                                elif confirm=="N":
                                    print("Đã hủy thao tác xóa!")
                                    break
                                else:
                                    print("Lựa chọn không hợp lệ, vui lòng chỉ chọn Y hoặc N")
                    if not found:
                        print("Không tìm thấy đặt phòng cần xóa!")
                        break
                    else:
                        break
    def search_booking_by_customer_name(self):
        while True:
            found = False
            find_name = input("Nhập vào tên khách hàng cần tìm: ").strip().lower()
            if find_name == "":
                print("Không để trống tên khách hàng")
            else:
                for i in self.bookings:
                    if find_name in i.customer_name.lower():
                        found = True
                        print(f"{i.customer_name} - Phòng {i.room_number}")
                if not found:
                    print("Không tìm thấy đặt phòng phù hợp!")
                    break
                else:
                    break
    def search_booking_by_room_number(self):
        while True:
            found = False
            find_number = input("Nhập vào số phòng cần tìm: ").strip().upper()
            if find_number == "":
                print("Không để trống số phòng")
            else:
                for i in self.bookings:
                    if find_number in i.room_number:
                        found = True
                        print(f"{i.customer_name} - Phòng {i.room_number}")
                if not found:
                    print("Không tìm thấy đặt phòng phù hợp!")
                    break
                else:
                    break

booking_manager = BookingManager()

def vice_menu():
    if len(booking_manager.bookings)==0:
        print("Danh sách đặt phòng đang rỗng!")
    else:
        while True:
            try:
                choice = int(input("=========== Tìm kiếm đặt phòng =========\n"
                                "1. Tìm kiếm theo tên khách hàng\n"
                                "2. Tìm kiếm theo số phòng\n"
                                "3. Quay về menu chính\n"
                                "========================================\n"
                                "Nhập lụa chọn của bạn: "
                                ))
            except ValueError:
                print("Lựa chọn không hợp lệ, vui lòng chỉ chọn 1 - 3")
            else:
                match choice:
                    case 1:
                        booking_manager.search_booking_by_customer_name()
                    case 2:
                        booking_manager.search_booking_by_room_number()
                    case 3:
                        print("Quay về menu chính")
                        break
                    case _:
                        print("Lựa chọn không hợp lệ, vui lòng chỉ chọn 1 - 3")
def main_menu():
    while True:
        try:
            decision = int(input("""================ MENU ================
    1. Hiển thị danh sách đặt phòng
    2. Thêm đặt phòng mới
    3. Cập nhật đặt phòng
    4. Xóa đặt phòng
    5. Tìm kiếm đặt phòng
    6. Thoát
    =====================================
    Nhập lựa chọn của bạn: """))
        except ValueError:
            print("Lựa chọn không hợp lệ, vui lòng chỉ chọn 1 - 6")
        else:
            match decision:
                case 1:
                    booking_manager.show_all()
                case 2:
                    booking_manager.add_booking()
                case 3:
                    booking_manager.update_booking()
                case 4:
                    booking_manager.delete_booking()
                case 5:
                    vice_menu()
                case 6:
                    print("Cảm ơn bạn đã sử dụng hệ thống quản lý đặt phòng khách sạn!")
                    break
                case _:
                    print("Lựa chọn không hợp lệ, vui lòng chỉ chọn 1 - 6")

main_menu()