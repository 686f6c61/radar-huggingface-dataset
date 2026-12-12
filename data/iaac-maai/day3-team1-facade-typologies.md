# iaac-maai/day3-team1-facade-typologies

## Resumen

`iaac-maai/day3-team1-facade-typologies` es un pipeline de scikit-learn (`StandardScaler` + `KMeans`, k = 6) que asigna edificios de Nueva York incluidos en el programa FISP (Facade Inspection & Safety Program, Local Law 11) a una de seis tipologías de fachada. El modelo combina la composición material de la fachada con el historial de inspecciones quinquenales para agrupar los edificios en categorías operativas, de modo que el Department of Buildings (DOB), consultores de fachada y planificadores de rehabilitación puedan organizar un programa por tipo de edificio.

No es un modelo de lenguaje ni una red neuronal: es un clustering no supervisado clásico entrenado sobre 15.763 edificios (agregados a partir de 67.659 expedientes limpios) con 13 variables de entrada derivadas de los informes FISP de los ciclos 6 a 10. El modelo se distribuye como un objeto `model.joblib` que contiene el pipeline completo, con licencia MIT, y se creó como trabajo de curso para la asignatura AI Methods I del programa IAAC MaAI 2026/27.

Su relevancia es acotada y muy específica: no predice inspecciones futuras ni emite juicios de seguridad, sino que estructura el parque edificado en tipologías interpretables (ladrillo plano de bajo riesgo, terracota y piedra de preguerra, hormigón y ladrillo de posguerra, fachadas de ladrillo reiteradamente inseguras, muros cortina de vidrio y metal, y fachadas sin material declarado) para priorizar recursos de inspección y reparación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de scikit-learn: `StandardScaler` + `KMeans` (clustering no supervisado) |
| Parametros totales | No aplica (modelo de clustering; 6 centroides en un espacio de 13 dimensiones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica (no hay pesos neuronales; el artefacto es un `model.joblib`) |
| Idiomas soportados | No disponible (los datos de entrada son categoricos y numericos, no texto libre) |
| Licencia | MIT |
| Formato de pesos | `model.joblib` (pipeline de scikit-learn serializado con joblib) |

Otros hiperparametros y datos de entorno:

| Parametro | Valor |
|---|---|
| Numero de clusters (k) | 6 |
| `n_init` | 50 |
| `random_state` | 42 |
| Preprocesamiento | `StandardScaler` sobre las 13 variables; `log_penalty` ya viene como `log10(total penalty + 1)` |
| Asignacion de nuevos edificios | `model.predict()` (centroide mas cercano) |
| Versiones de librerias | Python 3.14.6, scikit-learn 1.9.1, pandas 3.1.0, numpy 2.5.4, joblib 1.6.0 |
| Tamano del repositorio | 0.0 GB |
| Descargas / likes | 0 / 1 |
| Fecha de creacion | 2026-10-31 |
| Fecha de actualizacion | 2026-11-16 |

## Arquitectura y entrenamiento

La arquitectura es un pipeline determinista de dos etapas. Primero, `StandardScaler` estandariza las 13 variables de entrada (proporciones de informes UNSAFE y SWARMP, seguimientos por ciclo, logaritmo de la penalizacion total, numero de ciclos, numero de materiales y siete indicadores binarios de material). Despues, `KMeans` con k = 6, `n_init=50` y `random_state=42` agrupa cada edificio por distancia euclidiana al centroide mas cercano. No hay fases de entrenamiento neuronal ni ajuste fino: el modelo se ajusta una sola vez sobre el conjunto completo y la asignacion de nuevos edificios se hace con `.predict()`.

Los datos de entrenamiento provienen de DOB NOW: Safety – Facades Compliance Filings (NYC Department of Buildings), con licencia NYC Open Data. El proceso de limpieza partio de 87.483 expedientes y dejo 67.659, que se agregaron por edificio (BIN) hasta 15.763 filas. La cobertura es Nueva York, edificios de mas de 6 plantas, ciclos FISP 6 a 10 (aproximadamente 2004–2026), descargados el 2026-10-23. El ano de construccion, el numero de plantas y el distrito no se usaron como entradas: provienen de PLUTO y sirvieron solo para validar e interpretar los nombres de los clusters. No se aplico RLHF, DPO ni ninguna tecnica de alineacion, por tratarse de aprendizaje no supervisado.

## Capacidades

- Agrupacion no supervisada de edificios FISP en seis tipologias de fachada interpretables.
- Asignacion de edificios nuevos a un cluster existente mediante `predict()` sobre el centroide mas cercano.
- Manejo de 13 variables numericas y binarias derivadas de historiales de inspeccion y composicion material.
- Segmentacion de carteras de edificios por tipo de fachada para planificacion de programas.
- Identificacion del grupo de fachadas de ladrillo reiteradamente inseguras (cluster 4) para priorizar actuaciones de enforcement.
- Distincion de muros cortina modernos de vidrio y metal (cluster 5) frente a fabricas de ladrillo y terracota.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo generativo.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Planificacion de programas de inspeccion: el DOB puede agrupar su cartera por tipologia y disenar guias de inspeccion especificas para terracota y piedra de preguerra (cluster 2, 20,7% de los datos, 88% en Manhattan) frente a muros cortina de vidrio y metal (cluster 5, 8,7%).
- Priorizacion de enforcement: el cluster 4 (14,9% de los edificios, con proporcion UNSAFE de 0,68 y penalizacion mediana de 119.000 USD) permite listar los edificios reiteradamente inseguros del Bronx y el alto Manhattan para actuaciones dirigidas.
- Especificaciones de reparacion por material: al conocer la mezcla material de cada grupo, los consultores pueden redactar pliegos de reparacion adaptados a ladrillo, terracota, piedra natural, hormigon, stucco/EIFS, vidrio o metal.
- Segmentacion de carteras de gestores inmobiliarios: un propietario con varios edificios puede clasificar su portfolio y detectar que porcentaje cae en el grupo de bajo riesgo (cluster 1, 38,4%, ladrillo plano) frente a grupos con mas seguimientos por ciclo.
- Analisis de calidad de datos: el cluster 0 (6,5%, sin material declarado en el 49% de los casos) senala edificios con informes incompletos, lo que permite dirigir esfuerzos de depuracion de expedientes antes de usarlos en modelos posteriores.
- Investigacion urbana y docencia: el pipeline y el dataset clusterizado (15.763 edificios) sirven como caso reproducible para ensenar clustering, ingenieria de variables y validacion con fuentes externas como PLUTO.
- Planificacion de rehabilitacion energetica y de fachada: la separacion entre fabricas de preguerra y muros cortina de posguerra ayuda a estimar costes y soluciones tecnicas por tipologia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad de clustering (silhouette, Davies-Bouldin, inercia) ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM: no aplica; el modelo no usa GPU. El artefacto `model.joblib` ocupa practicamente nada y se carga en memoria RAM.
- CPU: cualquier procesador moderno es suficiente; el coste de `predict()` sobre miles de filas es del orden de milisegundos a pocos segundos.
- GPU recomendadas: ninguna. No se requiere A100, H100 ni RTX 4090.
- Cabe en cualquier equipo de consumo, incluidos portatiles basicos y entornos de CI.
- Opciones de despliegue: carga directa con `joblib.load()` en Python 3.14.6 con scikit-learn 1.9.1, pandas 3.1.0 y numpy 2.5.4; integracion en scripts, notebooks o APIs ligeras (FastAPI, Flask). No aplica vLLM, llama.cpp, Ollama ni TGI, que son para modelos neuronales.
- Latencia y throughput: no disponibles de forma oficial; por la naturaleza del algoritmo, la inferencia es de baja latencia y alto throughput en CPU.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros modelos de clustering de fachadas o de edificios FISP con los que comparar parametros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- No predice la proxima inspeccion: los clusters describen el pasado; para esa pregunta el autor remite a su modelo del Day 2.
- No emite juicios de ingenieria ni de seguridad: un edificio clasificado como de bajo riesgo sigue necesitando su inspeccion.
- Solo cubre edificios FISP de mas de 6 plantas, en Nueva York, con historial en los ciclos 6 a 10.
- Requiere al menos un informe FISP inicial para calcular las proporciones; los edificios sin historial de inspeccion quedan fuera.
- El cluster 0 es en parte un grupo de calidad de datos (49% sin material declarado), no una tipologia constructiva real.
- Los nombres de los clusters se validaron con variables externas (ano, plantas, distrito) que no forman parte de las entradas; un edificio nuevo puede quedar mal etiquetado si sus datos de entrada son incompletos.
- Riesgo de sesgo geografico: los clusters 2 y 5 concentran el 88% y el 77% en Manhattan, y el cluster 4 se asocia al Bronx y al alto Manhattan.
- Licencia MIT para el codigo y el modelo, pero los datos subyacentes estan sujetos a los NYC Terms of Use; conviene revisar las condiciones de reutilizacion de los datos de DOB NOW.
- Dependencia fuerte de versiones concretas de librerias (scikit-learn 1.9.1, pandas 3.1.0, numpy 2.5.4); cargar el `joblib` con versiones distintas puede producir avisos o incompatibilidades.
- No es un modelo de lenguaje: no procesa texto libre, no responde preguntas y no admite instrucciones en lenguaje natural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iaac-maai/day3-team1-facade-typologies
- Dataset clusterizado: https://huggingface.co/datasets/iaac-maai/day3-team1-nyc-facade-typologies
- Repositorio GitHub del analisis completo: https://github.com/iaac-maai/group1_day3_assignment
- Dataset original DOB NOW: Safety – Facades Compliance Filings: https://data.cityofnewyork.us/d/xubg-57si
- Terminos de uso de NYC Open Data: https://www.nyc.gov/home/terms-of-use.page
