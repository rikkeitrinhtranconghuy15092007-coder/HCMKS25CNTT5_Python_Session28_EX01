from abc import ABC, abstractmethod

class BaseEmployee(ABC):
    company_name = "Rikkei Education"
    base_salary_rate = 3000000

    def __init__(self, emp_code, full_name):
        if len(emp_code) != 10 or not emp_code.startswith("RKE"):
            raise ValueError("Ma nhan su sai dinh dang")
        self.emp_code = emp_code
        self._full_name = full_name.strip().upper()
        self.__working_hours = 0

    @property
    def full_name(self):
        return self._full_name

    @full_name.setter
    def full_name(self, value):
        self._full_name = value.strip().upper()

    @property
    def working_hours(self):
        return self.__working_hours

    def _add_working_hours(self, hours):
        if hours <= 0:
            raise ValueError("So gio phai lon hon 0")
        self.__working_hours += hours

    @abstractmethod
    def calculate_salary(self):
        pass

    @abstractmethod
    def update_kpi(self, progress):
        pass

    @staticmethod
    def validate_employee_code(emp_code):
        return len(emp_code) == 10 and emp_code.startswith("RKE")

    @classmethod
    def update_base_salary_rate(cls, new_rate):
        cls.base_salary_rate = new_rate

    # --- CHỖ NÀY BỊ SÓT LÚC NÃY: NẠP CHỒNG TOÁN TỬ ---
    def __add__(self, other):
        if not isinstance(other, BaseEmployee):
            return NotImplemented
        return self.working_hours + other.working_hours

    def __lt__(self, other):
        if not isinstance(other, BaseEmployee):
            return NotImplemented
        return self.working_hours < other.working_hours


class Lecturer(BaseEmployee):
    def __init__(self, emp_code, full_name):
        super().__init__(emp_code, full_name)
        self.teaching_slots = 0

    def conduct_class(self):
        self.teaching_slots += 1
        self._add_working_hours(2)

    def calculate_salary(self):
        return (self.working_hours * self.base_salary_rate) + (self.teaching_slots * 500000)

    def update_kpi(self, progress):
        if progress <= 0:
            raise ValueError("So lieu phai lon hon 0")
        self.teaching_slots += int(progress)


class AdmissionStaff(BaseEmployee):
    def __init__(self, emp_code, full_name):
        super().__init__(emp_code, full_name)
        self.revenue_generated = 0
        self.kpi_target = 100000000

    def calculate_salary(self):
        return (self.working_hours * self.base_salary_rate) + (self.revenue_generated * 0.05)

    def update_kpi(self, progress):
        if progress <= 0:
            raise ValueError("So lieu phai lon hon 0")
        self.revenue_generated += float(progress)


class HybridManager(Lecturer, AdmissionStaff):
    def __init__(self, emp_code, full_name):
        super().__init__(emp_code, full_name)
        self.teaching_slots = 0
        self.revenue_generated = 0

    def update_kpi(self, progress):
        if progress <= 0:
            raise ValueError("So lieu phai lon hon 0")
        if progress < 100:
            self.teaching_slots += int(progress)
        else:
            self.revenue_generated += float(progress)

    def calculate_salary(self):
        luong_cung = self.working_hours * self.base_salary_rate
        tien_day = self.teaching_slots * 500000
        hoa_hong = self.revenue_generated * 0.05
        return luong_cung + tien_day + hoa_hong


class VietcombankCorporateService:
    def transfer_salary(self, employee, amount):
        print(f"VCB chuyen {amount} cho {employee.emp_code}")


class TechcombankCorporateService:
    def transfer_salary(self, employee, amount):
        print(f"TCB chuyen {amount} cho {employee.emp_code}")


def execute_payroll(payment_service, employee, amount):
    if not hasattr(payment_service, "transfer_salary"):
        raise AttributeError("Cong dich vu ngan hang khong hop le")
    payment_service.transfer_salary(employee, amount)   