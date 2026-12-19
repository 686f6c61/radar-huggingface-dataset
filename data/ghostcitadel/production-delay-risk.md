# ghostcitadel/production-delay-risk

## Resumen

`ghostcitadel/production-delay-risk` es un clasificador binario basado en LightGBM, un modelo de gradient boosting sobre datos tabulares, publicado por el usuario `ghostcitadel` bajo licencia Apache 2.0. Su proposito es estimar, en el momento de liberar una orden de fabricacion (manufacturing order), si esa orden incumplira la fecha de finalizacion comprometida. Se entrena desde cero sobre datos sinteticos de fabricacion generados en el entorno "The Last Bolt", por lo que es una herramienta de investigacion y educacion, no un sistema para plantas reales.

El modelo no es una red neuronal ni un modelo de lenguaje: es un Booster de LightGBM serializado en texto (`delay_risk_lgbm.txt`) acompanado de una lista de caracteristicas en `features.json`. Trabaja con 10 variables disponibles en el instante de liberacion de la orden (cantidad, plazo, WIP abierto, tiempo de inactividad de maquinas en 14 dias, tasa de puntualidad en 30 dias, dia de la semana, mes, etapa de producto nuevo, dias desde la introduccion y codigo de familia). La prevalencia de la clase positiva (retraso) es aproximadamente 0,87, lo que convierte el problema en uno muy desbalanceado hacia el retraso.

Su relevancia es metodologica: sirve como ejemplo reproducible de prediccion de riesgo de retraso en planificacion de produccion, con metricas detalladas, exclusion explicita de ordenes sin actividad MES y canceladas, y comparacion frente a lineas base (regresion logistica y heuristica de carga de trabajo).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting de arboles de decision (LightGBM) |
| Parametros totales | no disponible (no aplica; modelo de arboles) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada tabular de 10 caracteristicas) |
| Tipos de cuantizacion | no disponible (no aplica a LightGBM) |
| Idiomas soportados | no disponible (no aplica; modelo tabular) |
| Licencia | Apache 2.0 |
| Formato de pesos | Texto plano de LightGBM (`delay_risk_lgbm.txt`) + `features.json` |

## Arquitectura y entrenamiento

El modelo es un clasificador binario LightGBM entrenado desde cero sobre datos sinteticos de fabricacion del entorno "The Last Bolt". La variable objetivo es el incumplimiento de la fecha de finalizacion planificada por el APS (`planned_end` por orden de fabricacion), no la fecha prometida por el ERP, que resulta uniformemente generosa (solo un 0,05 % de retrasos). La prevalencia de la clase positiva es aproximadamente 0,87.

Los datos de entrenamiento provienen de las semillas 1 y 2, con una division cronologica 70/15 de entrenamiento y validacion dentro de cada semilla. La evaluacion se realiza sobre la semilla 3, una simulacion independiente. Se excluyen del entrenamiento las ordenes sin actividad MES (414, 371 y 384 por semilla) y las ordenes canceladas o censuradas, que se reportan en el JSON de metricas.

Las 10 caracteristicas, todas disponibles en el momento de liberacion de la orden, son: `qty`, `lead_days`, `open_wip` (ordenes de fabricacion inacabadas en el sistema), `down_14d` (tiempo de inactividad de maquinas en los ultimos 14 dias), `ontime_30d` (cuota de puntualidad reciente), `dow`, `month`, `new_product_stage`, `days_since_intro` y `family_code`. Las tres caracteristicas con mayor ganancia son `open_wip`, `dow` y `qty`.

## Capacidades

- Clasificacion binaria tabular: estima la probabilidad de que una orden de fabricacion incumpla su fecha de finalizacion planificada.
- Prediccion en el momento de liberacion de la orden, usando solo caracteristicas conocidas en ese instante (sin fuga de informacion futura).
- Salida de probabilidad calibrada (Brier 0,078 en el conjunto de test), apta para umbralizacion segun el coste de falsos positivos y falsos negativos.
- Evaluacion desagregada por familia de producto (AUC 0,90-0,93) y por etapa de producto (antes de introduccion 0,946; despues 0,902).
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues: es un modelo tabular puro.
- Inferencia mediante la API de LightGBM en Python (`lgb.Booster` y `model.predict`).

## Casos de uso

- Priorizacion de ordenes en planificacion: al liberar cada orden de fabricacion, el modelo devuelve una probabilidad de retraso que permite reordenar la cola de produccion y asignar recursos a las ordenes con mayor riesgo, usando `open_wip` y `down_14d` como senales de saturacion.
- Aviso temprano a clientes internos: con un umbral de probabilidad ajustado (por ejemplo, 0,5, donde la precision es 0,886 y el recall 0,997), el equipo de planificacion puede notificar a ventas o logistica antes de que el retraso se materialice.
- Analisis de sensibilidad a la carga de trabajo: simulando variaciones en `open_wip` y `qty`, se puede estudiar como cambia el riesgo de retraso y fijar limites de WIP por familia de producto.
- Investigacion academica sobre planificacion de produccion: el modelo y sus metricas (ROC-AUC 0,922, PR-AUC 0,988) sirven como referencia reproducible frente a lineas base como la regresion logistica (0,886) o la heuristica de carga de trabajo (0,639 de exactitud).
- Evaluacion de impacto de productos nuevos: comparando la AUC antes (0,946) y despues (0,902) de la introduccion de un producto, se puede medir cuanto degrada la incertidumbre la etapa `new_product_stage`.
- Integracion en pipelines de datos tabulares: al ser un Booster de LightGBM en texto plano, se puede cargar en servicios de Python, batch scoring o notebooks sin dependencias de GPU.
- Docencia en machine learning aplicado a manufactura: el caso ilustra el tratamiento de clases desbalanceadas (prevalencia 0,87), la exclusion de ordenes censuradas y la eleccion documentada de la definicion de plazo.

## Benchmarks y rendimiento

| Metrica | Valor (test, semilla 3) | Referencia |
|---|---|---|
| ROC-AUC | 0,922 | Validacion cronologica: 0,850; regresion logistica: 0,886 |
| PR-AUC | 0,988 | no disponible |
| Brier | 0,078 | no disponible |
| Precision (umbral 0,5) | 0,886 | no disponible |
| Recall (umbral 0,5) | 0,997 | no disponible |
| F1 (umbral 0,5) | 0,939 | no disponible |
| AUC por familia | 0,90-0,93 | no disponible |
| AUC antes de introduccion | 0,946 | no disponible |
| AUC despues de introduccion | 0,902 | no disponible |
| Exactitud de heuristica de carga | no disponible | 0,639 |

## Requisitos de hardware

- VRAM: no aplica; LightGBM en inferencia sobre 10 caracteristicas tabulares funciona en CPU y consume del orden de megabytes de memoria RAM.
- GPU recomendadas: no se requiere GPU; cualquier CPU moderna es suficiente.
- Cabe en GPU consumer: si, aunque no es necesario; el modelo se ejecuta en CPU sin penalizacion relevante.
- Opciones de despliegue: libreria `lightgbm` de Python (`lgb.Booster(model_file=...)`), integrable en servicios de scoring batch o en linea; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; para un Booster de LightGBM con 10 caracteristicas se espera latencia de microsegundos a milisegundos por fila en CPU, pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ghostcitadel/production-delay-risk | LightGBM tabular | no disponible | no aplica | ROC-AUC 0,922; PR-AUC 0,988 | Apache 2.0 | Hugging Face |
| Regresion logistica (linea base del autor) | Modelo lineal | no disponible | no aplica | ROC-AUC 0,886 | no disponible | Referencia en la model card |
| Heuristica de carga de trabajo (linea base del autor) | Regla | no aplica | no aplica | Exactitud 0,639 | no disponible | Referencia en la model card |

No se dispone de comparativas frente a otros modelos publicados de prediccion de retrasos en manufactura en la informacion proporcionada.

## Limitaciones y advertencias

- La etiqueta mide adherencia al calendario (`planned_end` del APS), no lateness economico; un retraso puede no tener impacto economico y viceversa.
- Entorno simulado cerrado: los datos provienen de "The Last Bolt", por lo que el modelo no es una herramienta para plantas reales y su transferencia a datos reales no esta validada.
- Las caracteristicas son asociaciones predictivas, no estimaciones causales; no deben interpretarse como relaciones causa-efecto.
- La calibracion se degrada en la region de baja probabilidad (segun la figura 6 citada en la model card).
- Prevalencia muy alta de la clase positiva (aproximadamente 0,87): las metricas de exactitud pueden ser enganosas y conviene usar ROC-AUC, PR-AUC y Brier.
- Exclusion de ordenes sin actividad MES y de ordenes canceladas o censuradas: el modelo no cubre esos casos.
- Sin soporte multilingue, de vision, de audio ni de agentes; no es un modelo de lenguaje.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el autor declara explicitamente que el uso previsto es investigacion y educacion en el entorno sintetico.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en produccion ni soporte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ghostcitadel/production-delay-risk
