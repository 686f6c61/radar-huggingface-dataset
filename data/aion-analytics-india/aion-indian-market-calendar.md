# aion-analytics-india/aion-indian-market-calendar

## Resumen

`aion-indian-market-calendar` no es un modelo de IA, sino un paquete de software Python publicado bajo licencia MIT por la organizacion AION Analytics India. Proporciona datos de calendario bursatil para los mercados indios (NSE, BSE y MCX): dias de negociacion programados, festivos de liquidacion admitidos, fases intradia y vencimientos de derivados seleccionados. La version mas reciente documentada es la 1.8.1, publicada en PyPI el 3 de diciembre de 2026, con datos de calendario que cubren hasta el 31 de diciembre de 2026.

El repositorio de Hugging Face actua unicamente como superficie de documentacion y descubrimiento del paquete; no aloja pesos, no contiene un modelo entrenado y no ofrece servicio de inferencia. La implementacion canonica y el seguimiento de incidencias residen en GitHub. No requiere clave de API y no constituye un feed de estado bursatil en vivo, una interfaz de broker ni un servicio de ejecucion de ordenes.

Es relevante para desarrolladores que construyen sistemas financieros sobre mercados indios, ya que centraliza la logica de calendario (sesiones continuas, subastas de cierre, ventanas Muhurat de NSE, horarios de pares INR en NSE CDS) que de otro modo habria que replicar manualmente con riesgo de errores. La version 1.8.0 corrigio defectos de correccion reproducibles de la 1.7.1, incluido el tratamiento silencioso de fechas futuras desconocidas como dias abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es una libreria Python) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | en (documentacion y etiquetas en ingles) |
| Licencia | MIT (cubre el paquete en GitHub y PyPI y esta documentacion; no cubre modelos alojados de AION, pesos ni metodologia, que no se incluyen) |
| Formato de pesos | no disponible (no hay pesos; distribucion como wheel y sdist de Python via PyPI) |

## Arquitectura y entrenamiento

No aplica: el artefacto no es un modelo entrenado. Se trata de una libreria Python (`library_name: aion-indian-market-calendar`) distribuida como wheel y source distribution en PyPI, con datos de calendario empaquetados y un mecanismo de refresco de datos independiente de la instalacion del software. La version 1.8.1 incluye el dataset 2026.12.03.1, con cobertura hasta el 31 de diciembre de 2026.

Entre los cambios tecnicos de la rama 1.8.0 destacan: fallo cerrado ante fechas no soportadas o cobertura incompleta del calendario (una fecha futura desconocida no se trata como abierta de forma silenciosa); normalizacion de timestamps con zona horaria a IST antes de seleccionar la fecha de negociacion; distincion entre negociacion continua, subasta de cierre y ventanas Muhurat confirmadas de NSE; visibilidad del refresco de datos verificado para lectores de calendario ya cargados; y separacion de horarios y festivos de pares INR en NSE CDS respecto al segmento de renta variable de NSE (`USDINR`, `EURINR`, `GBPINR`, `JPYINR`: 09:00-17:00 IST en las sesiones aplicables). La version 1.8.0 incluye componentes opt-in de actualizacion probados pero no activados en produccion.

## Capacidades

- Consulta de dias de negociacion programados para NSE, BSE y MCX.
- Determinacion de festivos de liquidacion admitidos.
- Identificacion de fases intradia (negociacion continua, subasta de cierre, ventanas Muhurat de NSE).
- Consulta de vencimientos de derivados seleccionados.
- Normalizacion de timestamps con zona horaria a IST para seleccionar la fecha de negociacion correcta.
- Fallo cerrado ante fechas fuera de cobertura o no soportadas.
- Refresco de datos verificado visible para lectores ya cargados, sin requerir una nueva wheel.
- Horarios especificos de pares INR en NSE CDS diferenciados del segmento de renta variable.
- No requiere clave de API.
- No incluye tool calling, agentes, vision, audio ni modo de razonamiento (no aplica).

## Casos de uso

- Planificacion de jobs de datos de mercado: un pipeline ETL puede consultar si una fecha concreta es dia de negociacion antes de lanzar la ingesta, evitando ejecuciones en festivos o fines de semana.
- Valoracion y liquidacion de operaciones: el modulo de festivos de liquidacion permite calcular fechas de liquidacion T+1/T+2 correctas en renta variable y derivados indios.
- Gestion de ordenes en sistemas de broker: la distincion entre sesion continua, subasta de cierre y ventana Muhurat evita enviar ordenes en fases donde el matching normal no esta activo.
- Trading de divisas en NSE CDS: los horarios especificos de pares INR (09:00-17:00 IST) permiten programar la logica de cotizacion y cierre de posiciones en el segmento correcto.
- Calculo de vencimientos de derivados: la consulta de expiries seleccionados sirve para programar rollovers y gestion de margenes en contratos de futuros y opciones.
- Backtesting historico: al disponer de un calendario determinista y con fallo cerrado, los backtests no asumen dias abiertos inexistentes y reducen el sesgo por fechas mal clasificadas.
- Validacion en CI/CD: las comprobaciones de calendario pueden integrarse como tests que verifiquen que el entorno de ejecucion usa una version con cobertura suficiente antes de desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una "advisory de correccion de nueve casos" (`docs/CORRECTNESS_ADVISORY_1_8_0.md`) que documenta defectos reproducibles corregidos en 1.8.0, pero no incluye metricas de rendimiento.

## Requisitos de hardware

- No aplica VRAM: es una libreria Python sin inferencia ni pesos.
- Requiere un interprete de Python (version no especificada en la informacion disponible) y el paquete instalado via `pip`.
- No requiere GPU.
- Despliegue mediante `python -m pip install --upgrade aion-indian-market-calendar` en el entorno que ejecuta la aplicacion.
- Latencia y throughput: no disponibles; dependen de la implementacion y del uso del calendario en la aplicacion anfitriona.
- El refresco de datos es independiente de la instalacion del software; las instalaciones que nunca refrescan deben actualizar el paquete para obtener rangos ampliados.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye paquetes comparables de calendario bursatil indio. Las busquedas web devolvieron resultados no relacionados (videojuegos AION de Gameforge/NCSoft y la entrada de Wikipedia sobre el concepto de Aion), sin alternativas tecnicas equiparables.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, no razona, no procesa lenguaje natural ni tiene capacidades cognitivas.
- No es un feed de estado bursatil en vivo, ni una interfaz de broker, ni un servicio de ejecucion de ordenes, ni una garantia de cumplimiento normativo. Los avisos de las bolsas siguen siendo la fuente autoritativa.
- La version 1.7.1 presentaba defectos de correccion reproducibles: algunas fechas no cubiertas devolvian respuestas de negociacion asumidas, los helpers con zona horaria podian seleccionar la fecha IST incorrecta y algunas respuestas sobre sesion continua/Muhurat y refresco de datos cargados eran erroneas. Se recomienda actualizar a 1.8.1 y repetir las comprobaciones criticas de calendario.
- La cobertura de datos empaquetada llega hasta el 31 de diciembre de 2026; no se incluyen datos de 2027. Las fechas fuera de cobertura fallan de forma cerrada.
- La licencia MIT cubre el paquete y su documentacion, pero no cubre modelos alojados de AION, pesos ni metodologia (no incluidos).
- PyPI/pip no puede notificar a instalaciones previas; la 1.7.1 no puede adquirir retroactivamente el comprobador de actualizaciones. Los componentes de actualizacion opt-in de 1.8.0 no estan activados en produccion.
- No se dispone de informacion sobre sesgos, alucinacion o limitaciones de idioma en el sentido habitual de modelos de IA, por no tratarse de uno.

## Enlaces

- Hugging Face: https://huggingface.co/aion-analytics-india/aion-indian-market-calendar
- Organizacion en Hugging Face: https://huggingface.co/aion-analytics-india
- Repositorio canonico en GitHub: https://github.com/AION-Analytics-India/aion-indian-market-calendar
- Commit de sincronizacion (revision 46f401e17636): https://github.com/AION-Analytics-India/aion-indian-market-calendar/commit/46f401e176362dba4824961131b1ada71a541cc6
- Release 1.8.0 en GitHub: https://github.com/AION-Analytics-India/aion-indian-market-calendar/releases/tag/v1.8.0
- PyPI 1.8.0: https://pypi.org/project/aion-indian-market-calendar/1.8.0/
- Feed RSS de releases en PyPI: https://pypi.org/rss/project/aion-indian-market-calendar/releases.xml
- Advisory de correccion 1.8.0: docs/CORRECTNESS_ADVISORY_1_8_0.md (en el repositorio)
- Changelog: CHANGELOG.md (en el repositorio)
- Pagina de producto: https://aionanalytics.in/open-source/indian-market-calendar
- Datos compartidos: https://github.com/AION-Analytics-India/aion-market-calendar-data
- Indice de descubrimiento para LLM: llms.txt (en el repositorio)
- Seguimiento de notificaciones de actualizacion: https://github.com/AION-Analytics-India/aion-indian-market-calendar/issues/7
- Incidencias: https://github.com/AION-Analytics-India/aion-indian-market-calendar/issues
