# neelan/adv-fin-ml-baselines

## Resumen

`adv-fin-ml-baselines` es un repositorio de checkpoints de líneas base (baselines) de scikit-learn para aprendizaje automático financiero, publicados por el autor neelan como material reproducible del proyecto `neeland/adv_fin_ml`. No es un modelo generativo ni una red neuronal profunda: son clasificadores tabulares (Random Forest y variantes de bagging) serializados con joblib, entrenados sobre barras de dólar del perpetuo DOGE/USDT de Binance (9.662.943 operaciones agregadas en 6.000 barras de dólar).

Su propósito es metodológico y de diagnóstico, no de explotación. Los checkpoints sirven para demostrar dos fenómenos descritos en *Advances in Financial Machine Learning* (AFML): la inflación de la precisión out-of-bag cuando las etiquetas se solapan (capítulo 6) y la necesidad de validación cruzada purgada `PurgedKFold` (capítulo 7). El autor declara explícitamente que ninguno de estos baselines conserva alfa operativo tras aplicar 10 pb de comisiones taker ida y vuelta.

El repositorio ocupa 0,0 GB, no tiene descargas ni likes, y se publica bajo licencia MIT con fecha de creación en diciembre de 2026. Es relevante para investigadores cuantitativos que necesitan referencias honestas y reproducibles de validación antes de entrenar modelos más complejos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Random Forest y bagging sobre clasificadores base de scikit-learn (modelos tabulares) |
| Parámetros totales | No disponible (no es una red neuronal; no hay recuento de parámetros) |
| Parámetros activos | No aplica |
| Longitud de contexto | No disponible (clasificación tabular por barra, sin ventana de contexto) |
| Tipos de cuantización | No disponible (checkpoints en joblib, sin cuantización) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | joblib (serialización de scikit-learn) |

## Arquitectura y entrenamiento

Los checkpoints son ensambles de árboles de decisión implementados con scikit-learn y serializados en formato joblib. El repositorio contiene tres artefactos principales: `ch03_meta_labeler_rf.joblib` (etiquetador meta del capítulo 3, 1.598 filas), `ch06_rf_default.joblib` (Random Forest por defecto del capítulo 6, 2.775 filas) y `ch06_bagged_uniqueness.joblib` (bagging con ponderación por unicidad, 2.775 filas). El promedio de unicidad de las etiquetas en los conjuntos del capítulo 6 es de 0,0396, lo que indica un solapamiento severo entre etiquetas.

Los datos de entrenamiento proceden de `Obliviongt/binance-futures-aggtrades`: 9.662.943 operaciones agregadas del perpetuo DOGE/USDT convertidas en 6.000 barras de dólar. La evaluación se realiza estrictamente con `PurgedKFold` de 5 pliegues, eliminando las muestras solapadas entre entrenamiento y test. No hay información sobre RLHF, DPO ni técnicas de ajuste fino; el entrenamiento es supervisado clásico sobre características de barras.

## Capacidades

- Clasificación tabular binaria o multiclase sobre características derivadas de barras de dólar (precio, volumen, desequilibrio de flujo, etc.).
- Etiquetado meta (meta-labeling) para filtrar señales primarias de trading.
- Diagnóstico de solapamiento de etiquetas mediante el cálculo de unicidad media.
- Evaluación con validación cruzada purgada (`PurgedKFold`) para evitar fuga de información.
- Generación de métricas comparativas entre precisión OOB y precisión purgada.
- No dispone de generación de texto, razonamiento, código, visión, tool calling, capacidades de agente ni soporte multilingüe.

## Casos de uso

- Auditoría de pipelines de validación: el modelo permite comparar la precisión OOB (0,7695 en el RF por defecto) frente a la precisión purgada (0,5467) y cuantificar la brecha de +0,2228 puntos que introduce el solapamiento de etiquetas. Es adecuado porque reproduce exactamente el experimento del capítulo 6 de AFML.
- Diseño de esquemas de meta-etiquetado: `ch03_meta_labeler_rf.joblib` sirve como referencia para implementar un meta-etiquetador que decida cuándo aceptar una señal primaria, con una precisión purgada de 0,5119 como línea base.
- Corrección de sesgo por unicidad: `ch06_bagged_uniqueness.joblib` demuestra cómo ponderar muestras por su unicidad reduce la brecha OOB-purgada de +0,2228 a +0,0383, útil para calibrar técnicas de bagging en series financieras.
- Benchmarking de modelos cuantitativos: el repositorio incluye `gift_eval_config_template.json` conforme al esquema de PR de Salesforce/GIFT-Eval, lo que permite usar estos checkpoints como referencia tabular antes de evaluar modelos de forecasting probabilístico como Kronos-base, Chronos-Bolt o TimesFM.
- Investigación académica reproducible: los datos de entrada (Binance AggTrades) y los scripts del proyecto `neeland/adv_fin_ml` permiten replicar los resultados y verificar las cifras de `metrics.json`.
- Detección de fugas de información en backtests: comparar la precisión OOB inflada con la purgada ayuda a identificar cuándo un backtest aparentemente rentable se debe a fuga por etiquetas solapadas.
- Docencia en machine learning financiero: los tres checkpoints cubren las etapas clave de AFML (meta-labeling, bagging por unicidad, validación purgada) y sirven como material didáctico con métricas verificables.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Checkpoint | Filas | Unicidad media | Precisión OOB | Precisión Purged 5-Fold | Brecha OOB − Purged | Neg Log-Loss purgado |
|---|---:|---:|---:|---:|---:|---:|
| `ch03_meta_labeler_rf.joblib` | 1.598 | – | – | 0,5119 | – | −0,6930 |
| `ch06_rf_default.joblib` | 2.775 | 0,0396 | 0,7695 | 0,5467 | +0,2228 | −0,7410 |
| `ch06_bagged_uniqueness.joblib` | 2.775 | 0,0396 | 0,5918 | 0,5535 | +0,0383 | −0,6864 |

Tarea: clasificación tabular AFML (meta-etiquetado financiero y diagnóstico de etiquetas solapadas). Conjunto de datos: Binance DOGE/USDT Perpetual AggTrades.

## Requisitos de hardware

- VRAM: no aplica; son modelos de scikit-learn que se ejecutan en CPU.
- GPU recomendadas: no aplica; no requieren GPU.
- Cabe en cualquier equipo: los checkpoints joblib ocupan pocos kilobytes o megabytes y pueden cargarse en un portátil convencional.
- Opciones de despliegue: carga directa con `joblib.load` en Python y ejecución con scikit-learn. No hay soporte para vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; al tratarse de Random Forests sobre conjuntos de 1.598 a 2.775 filas, la inferencia es de milisegundos por lote en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Precisión purgada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `adv-fin-ml-baselines` | Random Forest / bagging tabular | No aplica | No aplica | 0,5119 – 0,5535 | MIT | Hugging Face |
| `NeoQuasar/Kronos-base` | Forecasting probabilístico de series temporales | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| `amazon/chronos-bolt-base` | Forecasting probabilístico de series temporales | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| `google/timesfm-2.0-500m-pytorch` | Forecasting probabilístico de series temporales | ~500 M | No disponible | No disponible | No disponible | Hugging Face |

La comparación directa no es homogénea: los tres modelos alternativos son modelos de forecasting de series temporales evaluados en suites multi-dataset (GIFT-Eval, FinVerse), mientras que `adv-fin-ml-baselines` es un clasificador tabular de un solo activo. El propio autor advierte de esta diferencia y recomienda evaluar los checkpoints de forecasting antes de enviar un PR externo a esas leaderboards.

## Limitaciones y advertencias

- El autor declara que ninguno de los baselines conserva alfa operativo tras 10 pb de comisiones taker ida y vuelta; no deben usarse para trading real.
- La precisión purgada ronda el 0,51 – 0,55, apenas por encima del azar en un problema binario, lo que indica capacidad predictiva muy limitada.
- El solapamiento de etiquetas (unicidad media 0,0396) infla gravemente la precisión OOB; cualquier métrica OOB debe tratarse con cautela.
- Entrenado sobre un único activo (DOGE/USDT perpetuo) y un único período; la generalización a otros activos o regímenes de mercado no está demostrada.
- No hay información sobre sesgos, distribución de clases ni composición detallada del dataset de entrenamiento.
- La licencia MIT permite uso comercial, pero el valor práctico del modelo es metodológico y no de producción.
- Los resultados del `model-index` están marcados como no verificados (`verified: false`).
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de validación por parte de la comunidad.
- No dispone de capacidades de lenguaje, visión ni agentes; no es adecuado para tareas fuera de la clasificación tabular financiera.

## Enlaces

- Hugging Face: https://huggingface.co/neelan/adv-fin-ml-baselines
- Repositorio del proyecto: https://github.com/neeland/adv_fin_ml
- Dataset de entrenamiento: https://huggingface.co/datasets/Obliviongt/binance-futures-aggtrades
- Dataset de benchmarks: https://huggingface.co/datasets/neelan/adv-fin-ml-benchmarks
- GIFT-Eval (Salesforce): https://huggingface.co/spaces/Salesforce/GIFT-Eval
- FinVerse (LG AI Research): https://huggingface.co/spaces/LG-AI-Research/FinVerse
