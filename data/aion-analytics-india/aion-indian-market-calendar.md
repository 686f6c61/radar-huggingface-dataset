# aion-analytics-india/aion-indian-market-calendar

## Resumen

`aion-indian-market-calendar` no es un modelo de inteligencia artificial, sino un paquete de software Python con licencia MIT publicado en PyPI que proporciona un calendario de mercados financieros indios: días de negociación programados, festivos de liquidación soportados, fases intradiarias y vencimientos seleccionados de derivados para los segmentos NSE, BSE y MCX. Lo mantiene la organizacion `aion-analytics-india` y su codigo canonico reside en GitHub, no en Hugging Face: este repositorio actua solo como superficie de documentacion y descubrimiento.

La version actual, 1.8.3 (publicada el 26 de diciembre de 2026), cubre del 1 de enero de 2026 al 31 de diciembre de 2027 con datos de los circulares de festivos de NSE, NSE Clearing, BSE y MCX de los dias 22 y 23 de diciembre de 2026. No requiere clave de API ni conexion de red: los datos del calendario se distribuyen dentro del paquete y las instalaciones online reciben refrescos diarios verificados por hash. Es relevante para desarrolladores de sistemas de backtesting, planificacion de liquidez y automatizacion de procesos operativos que necesitan distinguir entre dia de negociacion y dia de liquidacion en los mercados indios sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (paquete de software Python, no es un modelo de IA) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | mit |
| Formato de pesos | no disponible (distribuido como paquete Python en PyPI) |

Datos adicionales del paquete: version 1.8.3, libreria `aion-indian-market-calendar`, compatibilidad con Python 3.10 a 3.15, cobertura de fechas del 1 de enero de 2026 al 31 de diciembre de 2027, sin dependencia de clave de API ni de red.

## Arquitectura y entrenamiento

No aplica: no se trata de un modelo de aprendizaje automatico. El paquete expone una libreria Python con funciones y clases como `IndiaMarketCalendar`, `get_market_phase`, `is_trading_day`, `is_settlement_day`, `get_expiry_day` e `is_market_open`, que consultan datos de calendario embebidos. Las consultas sobre fechas fuera del rango cubierto lanzan `ValueError` en lugar de inferir.

El diseno separa software y datos: los refrescos de datos son automaticos en instalaciones online (como maximo una vez al dia, con verificacion de hash) y las actualizaciones de codigo Python quedan bajo control del usuario (`pip` nunca se ejecuta automaticamente). Con `AION_IN_CALENDAR_OFFLINE=1` el paquete funciona solo con los datos embebidos.

## Capacidades

- Determinacion de dias de negociacion por segmento: NSE y BSE equity cash y derivatives, NSE currency, interest rate derivatives y corporate bonds, MCX y NSE commodity derivatives.
- Determinacion de dias de liquidacion (`is_settlement_day`) siguiendo los festivos de NSE Clearing.
- Consulta de fase de mercado por timestamp con zona horaria `+05:30` (`get_market_phase`), incluyendo sesiones especiales como Muhurat Trading y cierres por horario de verano o invierno de EE. UU. en MCX (cierre a las 23:30 o 23:55).
- Calculo de vencimientos de derivados (`get_expiry_day`), incluidas expiraciones semanales (por ejemplo, NIFTY semanal en martes).
- Consulta generica de mercado abierto (`is_market_open`) por mercado y timestamp.
- Datos de 2027 incluidos en el paquete: cierres entre semana de NSE y BSE equity (10 fechas), currency derivatives, IRD y bonos corporativos (14 fechas), liquidacion de NSE Clearing (las mismas 14) y comportamiento de MCX y commodity derivatives (cierres completos, solo sesion de manana el 1 de enero y solo sesion de tarde en 8 fechas).
- No requiere API key, cuenta ni red; funciona offline con los datos embebidos.
- Nota sobre Muhurat Trading de 29 de octubre de 2027: las funciones `muhurat_session` e `is_muhurat_trading` lanzan `ValueError` hasta que los mercados notifiquen los horarios.

## Casos de uso

- Backtesting de estrategias en acciones y derivados indios: el paquete permite excluir festivos, dias de liquidacion y sesiones especiales al generar series temporales, evitando contar dias en los que el mercado estuvo cerrado o con horario reducido.
- Planificacion de tesoreria y liquidaciones: `is_settlement_day` distingue entre dia de negociacion y dia de liquidacion en NSE Clearing, lo que es critico para calcular fechas valor de operaciones en renta variable y derivados.
- Automatizacion de procesos batch fuera de horario: `get_market_phase` e `is_market_open` permiten programar trabajos (descargas de datos, conciliaciones, envio de ordenes) solo cuando el mercado esta en fase `CONTINUOUS`, `PRE_OPEN` o sesion especial, y no en `CLOSED`.
- Calculo de vencimientos semanales y mensuales: `get_expiry_day` resuelve la fecha exacta de expiracion de NIFTY y otros subyacentes, util para lanzar procesos de rollover o para reportes regulatorios.
- Logica de negocio para fintech y brokers: integrar la libreria en un backend de Python para validar si un timestamp es negociable antes de aceptar ordenes o de mostrar precios en tiempo real, con la advertencia de que no es un feed de estado en vivo.
- Gestion de riesgos en derivados de materias primas (MCX): conocer los dias con cierre completo (26 de enero, 26 de marzo y 29 de octubre de 2027) y con sesion vespertina reducida (10 de marzo, 22 de marzo, 14 de abril, 15 de abril, 19 de abril, 17 de mayo y 16 de junio) permite ajustar margenes y exposiciones intradia.
- Programacion de reporting regulatorio y auditoria: las fechas de festivos de liquidacion y de sesiones especiales como el 1 de enero (solo sesion de manana en MCX) afectan el calendario de presentacion de informes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica GPU ni VRAM: es un paquete Python puro que se ejecuta en CPU.
- Compatibilidad: Python 3.10 a 3.15 (probado en ese rango).
- Instalacion: `python -m pip install aion-indian-market-calendar`; sin dependencias de red para el uso basico, porque los datos del calendario van embebidos.
- Despliegue: libreria Python importable en servidores, contenedores o entornos serverless; no requiere servicios de inferencia (vLLM, llama.cpp, Ollama o TGI no aplican).
- Funcionamiento offline: `AION_IN_CALENDAR_OFFLINE=1` desactiva el refresco diario de datos; las instalaciones online realizan como maximo un refresco verificado por hash al dia.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No es un modelo de IA; la comparativa mas apropiada se hace con librerias de calendario de mercados:

| Libreria | Licencia | Cobertura | Dependencia de red | Notas |
|---|---|---|---|---|
| aion-indian-market-calendar 1.8.3 | MIT | India: NSE, BSE, MCX (2026-2027) | No (datos embebidos) | Paquete Python puro, refresco diario opcional |
| exchange_calendars | Apache 2.0 (segun conocimiento general, no verificado en esta busqueda) | Multiples exchanges internacionales, incluido NSE/XBOM | No | Calendarios de negociacion, no de liquidacion ni fases intradiarias |
| pandas_market_calendars | MIT (segun conocimiento general, no verificado) | Multiples exchanges | No | Enfocada en planning de semanas y horarios de sesion |
| Modelos de IA comparables | no disponible | no disponible | no disponible | El repositorio no aloja modelos ni pesos |

## Limitaciones y advertencias

- No es un feed de estado en vivo, ni interfaz de broker, ni servicio de ejecucion de ordenes, ni garantia de cumplimiento normativo; los circulares de los exchanges siguen siendo la fuente autoritativa.
- Las fechas fuera del rango cubierto (1 de enero de 2026 a 31 de diciembre de 2027) lanzan `ValueError` en lugar de intentar inferir.
- Para el 29 de octubre de 2027 (Muhurat Trading), `muhurat_session` e `is_muhurat_trading` lanzan `ValueError` hasta que los exchanges notifiquen los horarios.
- El 1 de febrero de 2027 (Union Budget) puede tener cambios de sesion no incorporados todavia; los datos se anadiran cuando se notifiquen.
- No cubre: BSE currency, debt y commodity; NSE debt, mutual fund y SLBS; horarios por contrato (las materias primas agricolas cierran antes por la tarde).
- Riesgo de desactualizacion si se usa en modo offline (`AION_IN_CALENDAR_OFFLINE=1`): las actualizaciones de datos no se aplican y el usuario debe actualizar el paquete manualmente.
- Las versiones anteriores a 1.8.0 fueron retiradas de PyPI y pueden dar respuestas incorrectas para 2027; las 1.8.0 y 1.8.1 aceptan los datos de 2027 pero sus `IndiaMarketCalendar()`, `is_market_open` y `next_trading_day` siguen limitados a 2026. Se recomienda 1.8.3.
- La licencia MIT cubre el paquete y la documentacion publicada; no cubre ningun modelo o metodologia de AION.
- El repositorio de Hugging Face no aloja modelo, pesos ni servicio de inferencia: es unicamente un espejo documental; la implementacion canonica y las issues estan en GitHub.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aion-analytics-india/aion-indian-market-calendar
- Organizacion en Hugging Face: https://huggingface.co/aion-analytics-india
- Repositorio canonico en GitHub: https://github.com/AION-Analytics-India/aion-indian-market-calendar
- Commit fuente de la sincronizacion: https://github.com/AION-Analytics-India/aion-indian-market-calendar/commit/4b4a7ba2f924b972e5cae28db1b1b90444b4c3e9
- Paquete PyPI: `aion-indian-market-calendar` (version 1.8.3, publicada el 26 de diciembre de 2026)
