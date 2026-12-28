# aion-analytics-india/aion-indian-market-calendar-docs

## Resumen

`aion-indian-market-calendar-docs` no es un modelo de inteligencia artificial: es un repositorio de documentación espejo en Hugging Face para el paquete Python `aion-indian-market-calendar`, publicado por la organización aion-analytics-india. El paquete implementa una librería MIT para consultar días de negociación programados, festivos de liquidación (settlement holidays), fases intradía y vencimientos seleccionados de derivados en los mercados indios (NSE, NSE Clearing, BSE y MCX). La model card indica explícitamente que este repositorio no aloja pesos, modelos ni servicio de inferencia: es una superficie de documentación y descubrimiento sincronizada desde GitHub con cada release.

La versión documentada es la 1.8.3 (publicada en PyPI el 26 de diciembre de 2026, sincronizada con la revisión `0fb30a13ae94` del repositorio canónico) y cubre el rango 1 de enero de 2026 a 31 de diciembre de 2027, con datos de los circulares de festivos 2027 de NSE, NSE Clearing, BSE y MCX fechados el 22 y 23 de diciembre de 2026. El proyecto es relevante para desarrolladores fintech y de infraestructura de trading en India porque ofrece una fuente de datos de calendario determinista y sin dependencias de red, con refresco automático verificado por hash en instalaciones online y funcionamiento offline mediante datos empaquetados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: es un paquete de software Python, no un modelo de red neuronal |
| Parametros totales | No aplica (no contiene pesos ni parametros entrenados) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Ingles (`en`, segun metadata de Hugging Face); la salida son fechas, fases y estados de mercado, no texto libre |
| Licencia | MIT (cubre el paquete en GitHub y PyPI y esta documentacion; no cubre modelos alojados, pesos ni metodologia de AION, que no estan incluidos) |
| Formato de pesos | No aplica: distribucion como paquete Python instalable via PyPI (`python -m pip install aion-indian-market-calendar`) con datos de calendario empaquetados |

Datos adicionales: Python 3.10 o superior (probado en 3.10 a 3.15); release actual 1.8.3; cobertura temporal 2026-01-01 a 2027-12-31; sin API key, cuenta ni conexion de red obligatoria; refresco de datos online verificado por hash, como maximo una vez al dia. Fechas fuera del rango cubierto lanzan `ValueError`.

## Arquitectura y entrenamiento

No procede: `aion-indian-market-calendar-docs` no es un modelo entrenado ni contiene una arquitectura de red neuronal, pesos ni dataset de aprendizaje. El repositorio recoge documentacion sincronizada con cada release del paquete Python homonimo, cuyo codigo canonico reside en `https://github.com/AION-Analytics-India/aion-indian-market-calendar`. La "arquitectura" tecnica del paquete es una libreria de utilidades con API publica de funciones (`IndiaMarketCalendar`, `get_market_phase`, `is_trading_day`, `is_settlement_day`, `get_expiry_day`) y datos de calendario embebidos en el propio paquete.

El mecanismo de actualizacion es distinto del control de versiones del software: los datos de calendario pueden refrescarse automaticamente en instalaciones online (chequeo diario con verificacion por hash) sin ejecutar `pip` ni instalar codigo Python, y el modo offline (`AION_IN_CALENDAR_OFFLINE=1`) nunca refresca. Las notas de la release 1.8.3 indican que versiones anteriores a 1.8.0 (retiradas de PyPI) pueden dar respuestas incorrectas para 2027 y deben actualizarse; 1.8.0 y 1.8.1 reciben los datos de 2027 pero sus funciones `IndiaMarketCalendar()`, `is_market_open` y `next_trading_day` rechazan fechas de 2027 con `ValueError`.

## Capacidades

- Consulta de dias de negociacion programados por segmento (`is_trading_day`) para NSE y BSE equity cash, NSE y BSE equity derivatives, NSE currency derivatives, interest rate derivatives, corporate bonds y NSE Clearing.
- Consulta de festivos de liquidacion (`is_settlement_day`, `settlement_holidays`).
- Determinacion de fases intradia (`get_market_phase`, `is_market_open`) con soporte de horario de verano e invierno de EE. UU. en MCX (cierre a las 23:30 en verano y 23:55 en invierno).
- Calculo de vencimientos de derivados (`get_expiry_day`), con vencimientos semanales y diarios de indice como NIFTY.
- Modelado de sesiones especiales: Muhurat Trading, sesiones solo de manana o solo de tarde en MCX/NSE commodity derivatives, y cierres totales en festivos de intercambio.
- Funcionamiento offline sin API key ni red mediante datos embebidos en el paquete.
- Refresco automatico de datos online con verificacion por hash, como maximo una vez al dia, desacoplado de la actualizacion del software.
- No incluye: generacion de texto, razonamiento, generacion de codigo, matematica generativa, vision, audio, tool calling de LLM, agentes ni capacidades multilingues de lenguaje natural.

## Casos de uso

- Planificacion de jobs batch de liquidacion: utilidades de contabilidad o back-office pueden llamar a `is_settlement_day` antes de programar ejecuciones para evitar procesar en festivos de liquidacion de NSE Clearing.
- Backtesting de estrategias intradia: `get_market_phase` permite segmentar velas y filtrar fases validas (pre-open, continuo, cierre) por mercado y dia, con deteccion correcta de cambios de horario estacional en MCX.
- Enrutado de ordenes por segmento: un gateway interno puede usar `is_market_open` para rechazar o encolar peticiones en funcion del mercado objetivo (CDS, NSE, BSE, MCX) sin depender de una API externa.
- Gestion de vencimientos de derivados: `get_expiry_day` facilita el calculo de fechas de expiracion semanales de NIFTY y otros indices para generacion de contratos, alertas de rollover y reportes regulatorios.
- Monitorizacion operativa de infraestructura de trading: procesos de healthcheck que distinguen entre cierre programado y caida anomala de un feed, usando un calendario determinista sin coste de red.
- Entornos aislados o air-gapped: la instalacion offline (`AION_IN_CALENDAR_OFFLINE=1`) permite a entidades reguladas operar sin salida a Internet con los datos de 2026-2027 empaquetados.
- Aplicaciones de cumplimiento y auditoria: registro de por que una fecha concreta se considero habil o festiva, con datos trazables a circulares de intercambio (NSE, NSE Clearing, BSE, MCX) de diciembre de 2026.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. AION Indian Market Calendar es una libreria de datos y utilidades, no un modelo evaluable con MMLU, HumanEval, GSM8K u otros benchmarks publicados.

## Requisitos de hardware

- VRAM: no aplica (no hay inferencia de modelo ni pesos). Consumo de memoria tipico de un proceso Python con datos de calendario embebidos; no se ha publicado una cifra concreta en la informacion disponible.
- GPU: no requiere GPU. Cualquier CPU capaz de ejecutar Python 3.10-3.15 es suficiente.
- Fit en consumer GPU: no aplica; no es un modelo de IA.
- Opciones de despliegue: distribucion via PyPI (`python -m pip install aion-indian-market-calendar`); sin servidores de inferencia, sin vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se han publicado mediciones; las operaciones son consultas de estructuras de datos en memoria.

## Comparativa con modelos similares

| Elemento | aion-indian-market-calendar | Librerias de calendario bursatil genericas (p. ej. exchange_calendars) | pandas_market_calendars |
|---|---|---|---|
| Tipo | Paquete Python con datos de mercado indios por segmento y fase | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada |
| Parametros / pesos | No aplica | No aplica | No aplica |
| Cobertura temporal conocida | 2026-01-01 a 2027-12-31 | No disponible | No disponible |
| Licencia | MIT | No disponible | No disponible |
| Disponibilidad | PyPI, GitHub y mirror en Hugging Face | No disponible | No disponible |

Advertencia: la comparativa se limita a elementos verificables de la model card; no se dispone de datos de rendimiento ni de licencia de las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un servicio de inferencia; el repositorio en Hugging Face es solo documentacion y no contiene pesos.
- El paquete no es un feed de estado de intercambio en vivo, ni una interfaz de broker, ni un servicio de ejecucion de ordenes, ni garantia de cumplimiento; los circulares de los intercambios siguen siendo la fuente autoritativa.
- Cobertura temporal acotada a 2026-2027; cualquier fecha fuera del rango lanza `ValueError` en lugar de estimar.
- En 1.8.3 falta el horario del Muhurat Trading del 29 de octubre de 2027 (anunciado por NSE, BSE y MCX pero sin timings notificados): `muhurat_session`, `is_muhurat_trading` y las preguntas de dia de negociacion de NSE F&O para esa fecha lanzan `ValueError`.
- Las sesiones especiales del 1 de febrero de 2027 (Union Budget) no estan cargadas todavia; se anadiran a los datos compartidos cuando los intercambios las notifiquen.
- Las versiones anteriores a 1.8.0, retiradas de PyPI, pueden devolver respuestas incorrectas para 2027; las 1.8.0 y 1.8.1 reciben los datos pero ciertas funciones rechazan 2027 con `ValueError`. Es necesario estar en 1.8.3.
- Las instalaciones con `AION_IN_CALENDAR_OFFLINE=1` no reciben refrescos automaticos y requieren actualizacion manual.
- El licenciamiento MIT cubre el paquete y esta documentacion; no cubre modelos, pesos ni metodologia de AION, que no se distribuyen aqui.
- Los resultados de busqueda web sobre "AION" se refieren a videojuegos (Gameforge, NCSoft, AION 2) y no guardan relacion con este paquete; no deben tomarse como referencias del proyecto.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/aion-analytics-india/aion-indian-market-calendar-docs
- Hugging Face (pagina principal del paquete): https://huggingface.co/aion-analytics-india/aion-indian-market-calendar
- Organizacion en Hugging Face: https://huggingface.co/aion-analytics-india
- Repositorio GitHub canonico: https://github.com/AION-Analytics-India/aion-indian-market-calendar
- Revision sincronizada (commit): https://github.com/AION-Analytics-India/aion-indian-market-calendar/commit/0fb30a13ae94f8e5776d5d8cbeacce6b9b7af7a0
- PyPI: https://pypi.org/project/aion-indian-market-calendar/
