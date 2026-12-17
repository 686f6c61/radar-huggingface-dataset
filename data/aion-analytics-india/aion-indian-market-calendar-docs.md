# aion-analytics-india/aion-indian-market-calendar-docs

## Resumen

`aion-analytics-india/aion-indian-market-calendar-docs` no es un modelo de inteligencia artificial, sino el repositorio de documentacion y descubrimiento en Hugging Face de un paquete Python llamado `aion-indian-market-calendar`, publicado por la organizacion AION Analytics India. El propio README indica de forma explicita que el repositorio "no aloja un modelo, pesos de modelo ni un servicio de inferencia". Su funcion es servir de superficie de documentacion para el software distribuido en PyPI y GitHub.

El paquete resuelve un problema de dominio financiero concreto: determinar dias de negociacion programados, festivos de liquidacion soportados, fases intradiarias y vencimientos selectos de derivados en los mercados indios, sin necesidad de clave de API. La version documentada es la 1.8.1 (publicada en PyPI el 3 de diciembre de 2026), con datos de calendario empaquetados que cubren hasta el 31 de diciembre de 2026 (dataset 2026.12.03.1). La licencia MIT cubre el paquete y esta documentacion, pero no ningun modelo alojado ni metodologia asociada.

Es relevante ahora porque la version 1.8.0 corrigio defectos de correccion reproducibles en la 1.7.1 (fechas no cubiertas que devolvian respuestas de negociacion asumidas, helpers de fecha con zona horaria que podian seleccionar el dia IST incorrecto y respuestas erroneas en sesiones continuas/Muhurat y refresco de datos cargados), y porque la 1.8.1 amplio el rango de datos empaquetados del 25 al 31 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es un paquete Python) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT (limitada al paquete en GitHub/PyPI y a esta documentacion; no cubre modelos ni pesos) |
| Formato de pesos | no disponible (no aloja pesos; distribucion como wheel y sdist de Python en PyPI) |

Datos adicionales del repositorio:

| Campo | Valor |
|---|---|
| ID en Hugging Face | aion-analytics-india/aion-indian-market-calendar-docs |
| Autor | aion-analytics-india |
| Tags | python, market-calendar, india, en, license:mit, region:us |
| Descargas | 0 |
| Likes | 0 |
| Pipeline | no disponible |
| Creado | 2026-07-02T06:01:19.000Z |
| Actualizado | 2026-12-06T05:29:18.000Z |
| Version documentada | 1.8.1 (release 1.8.0 el 15 de noviembre de 2026; 1.8.1 en PyPI el 3 de diciembre de 2026) |
| Revision canonica sincronizada | 46f401e176362dba4824961131b1ada71a541cc6 |

## Arquitectura y entrenamiento

No aplica en el sentido habitual de una ficha de modelo: no hay arquitectura de red neuronal, ni dataset de entrenamiento, ni fases de RLHF o DPO. El artefacto es software determinista escrito en Python que encapsula reglas de calendario de mercado. Su "fuente de verdad" son los avisos de las bolsas, que el README declara autoritativos frente a los datos empaquetados.

Tecnicamente, el diseno relevante es el siguiente: el paquete incluye un dataset de calendario versionado (2026.12.03.1 en la 1.8.1) con festivos, sesiones y eventos; expone helpers de fecha conscientes de zona horaria que normalizan a IST antes de seleccionar el dia de negociacion; y aplica una politica de fallo cerrado (fail closed) que lanza `ValueError` ante fechas no soportadas en lugar de asumir que el mercado esta abierto. Distingue sesiones de negociacion continua, subastas de cierre y ventanas Muhurat confirmadas de NSE, y separa los horarios y festivos del segmento NSE CDS INR (pares `USDINR`, `EURINR`, `GBPINR` y `JPYINR`, con horario 09:00-17:00 IST en las sesiones aplicables) del segmento de renta variable de NSE. La actualizacion de datos verificada es visible para lectores de calendario ya cargados, de modo que una actualizacion aceptada de la bolsa no requiere reinstalar el wheel. La version 1.8.0 incorpora componentes de actualizacion opt-in probados pero no activados en produccion.

## Capacidades

- Consulta de dias de negociacion programados en India y de festivos de liquidacion soportados.
- Determinacion de fases intradiarias (negociacion continua, subasta de cierre, ventanas Muhurat confirmadas de NSE).
- Calculo de vencimientos selectos de derivados.
- Normalizacion de timestamps con zona horaria a IST antes de resolver la fecha de calendario.
- Fallo cerrado ante fechas desconocidas o fuera de cobertura, en lugar de devolver una respuesta de mercado abierto asumida.
- Separacion de calendarios y horarios entre NSE equity y NSE CDS INR.
- Refresco de datos verificable sin reinstalar el paquete.
- No requiere clave de API.
- No es un feed de estado de bolsa en vivo, ni una interfaz de broker, ni un servicio de ejecucion de ordenes, ni una garantia de cumplimiento normativo.

## Casos de uso

- Planificacion de jobs de liquidacion y cierre contable: el paquete permite saber si una fecha concreta es dia de negociacion o festivo de liquidacion en India antes de programar procesos batch, evitando ejecuciones en dias cerrados.
- Validacion de fechas en pipelines de datos de mercado: al fallar cerrado con `ValueError` ante fechas fuera de cobertura (por ejemplo, 2027-01-26), evita que un ETL ingiera datos etiquetados como sesion abierta cuando el calendario no lo confirma.
- Enrutado de ordenes y alertas por fase de sesion: distinguir negociacion continua de subasta de cierre y de ventana Muhurat permite decidir si una orden puede enviarse o debe encolarse, sin asumir que "sesion activa" implica emparejamiento continuo normal.
- Sistemas multi-zona horaria: la normalizacion a IST de timestamps conscientes de zona evita seleccionar el dia de negociacion indio equivocado en servicios desplegados en UTC u otras zonas.
- Tratamiento diferenciado de divisas: el calendario separado de NSE CDS INR con horario 09:00-17:00 IST para `USDINR`, `EURINR`, `GBPINR` y `JPYINR` sirve para programar coberturas y valoraciones de pares de divisas sin mezclarlas con el calendario de renta variable.
- Generacion de informes regulatorios y auditoria: disponer de un calendario versionado y determinista con historial de correcciones (advisory de nueve casos de la 1.8.0) facilita reproducir por que una fecha se considero habil o inhabil en un informe pasado.
- Integracion en herramientas de desarrollo asistido por LLM: el repositorio publica un indice de descubrimiento `llms.txt` para que agentes y asistentes localicen la documentacion y la API del paquete.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No aplica: el artefacto no es un modelo de IA y no hay metricas de MMLU, HumanEval, GSM8K ni similares. El unico dato de calidad mencionado es la correccion de defectos de la 1.7.1 en la 1.8.0, documentada en un advisory de nueve casos, sin cifras de rendimiento asociadas.

## Requisitos de hardware

- VRAM: no aplica; es un paquete Python sin inferencia ni pesos.
- GPU: no requiere GPU. Funciona en CPU.
- Cabe en cualquier entorno con interprete de Python; el README no especifica version minima de Python en la informacion disponible.
- Despliegue: instalacion mediante `python -m pip install --upgrade aion-indian-market-calendar` en el interprete que ejecuta la aplicacion; reinicio y revalidacion bajo el procedimiento de despliegue propio del usuario.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Actualizaciones: la 1.8.0 incluye componentes de actualizacion opt-in probados pero no activados en produccion; `pip install` normal no activa actualizaciones de codigo desatendidas y PyPI/pip no puede notificar a instalaciones previas.

## Comparativa con modelos similares

No disponible. No se han proporcionado alternativas comparables en la informacion recibida. Los resultados de la busqueda web devuelven contenido no relacionado (el videojuego AION de Gameforge, AION 2 de NCSoft y la entrada "Aion" de Wikipedia), que no constituye una comparativa valida con este paquete.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, codigo ni razonamiento; cualquier evaluacion como modelo seria un error de categoria.
- No es un feed de estado de bolsa en vivo, ni una interfaz de broker, ni un servicio de ejecucion de ordenes, ni una garantia de cumplimiento; los avisos de las bolsas siguen siendo la fuente autoritativa.
- Cobertura de datos limitada: los datos empaquetados de la 1.8.1 llegan hasta el 31 de diciembre de 2026; no se incluyen datos de 2027 y las fechas fuera de rango se rechazan con `ValueError`.
- Riesgo de version desactualizada: instalaciones de la 1.7.1 o anteriores contienen defectos de correccion reproducidos (fechas no cubiertas devueltas como habiles, seleccion incorrecta de fecha IST con helpers conscientes de zona, respuestas erroneas en sesiones continuas/Muhurat y refresco de datos cargados); es necesario actualizar y repetir las comprobaciones criticas de calendario.
- Las instalaciones que nunca refrescan datos no reciben la ampliacion de rango de la 1.8.1 sin actualizar el paquete.
- No hay notificacion push a instaladores previos: solo suscriptores de releases de GitHub y del feed RSS de PyPI reciben avisos.
- Ambito de la licencia MIT restringido al paquete en GitHub/PyPI y a esta documentacion; no cubre ningun modelo alojado, pesos ni metodologia de AION.
- Idioma de la documentacion: solo ingles.
- Repositorio en Hugging Face con 0 descargas y 0 likes en el momento de la consulta; la sincronizacion con la fuente canonica se realizo el 6 de diciembre de 2026 sobre la revision 46f401e176362dba4824961131b1ada71a541cc6.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aion-analytics-india/aion-indian-market-calendar-docs
- Organizacion en Hugging Face: https://huggingface.co/aion-analytics-india
- Codigo fuente canonico en GitHub: https://github.com/AION-Analytics-India/aion-indian-market-calendar
- Commit sincronizado (46f401e17636): https://github.com/AION-Analytics-India/aion-indian-market-calendar/commit/46f401e176362dba4824961131b1ada71a541cc6
- Release 1.8.0 en GitHub: https://github.com/AION-Analytics-India/aion-indian-market-calendar/releases/tag/v1.8.0
- Paquete en PyPI (1.8.0): https://pypi.org/project/aion-indian-market-calendar/1.8.0/
- Feed RSS de releases en PyPI: https://pypi.org/rss/project/aion-indian-market-calendar/releases.xml
- Pagina de producto: https://aionanalytics.in/open-source/indian-market-calendar
- Datos compartidos de calendario: https://github.com/AION-Analytics-India/aion-market-calendar-data
- Issues del proyecto: https://github.com/AION-Analytics-India/aion-indian-market-calendar/issues
- Seguimiento de notificaciones de actualizacion (issue 7): https://github.com/AION-Analytics-India/aion-indian-market-calendar/issues/7
- Advisory de correccion 1.8.0 (relativo al repositorio): docs/CORRECTNESS_ADVISORY_1_8_0.md
- Historial de cambios (relativo al repositorio): CHANGELOG.md
- Indice de descubrimiento para LLM (relativo al repositorio): llms.txt
