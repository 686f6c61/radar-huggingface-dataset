# arunjmisra2273/pump-early-warning-cnn1d

## Resumen

`arunjmisra2273/pump-early-warning-cnn1d` es un autoencoder de convolución unidimensional (1D-CNN AE) de aproximadamente 85 000 parámetros, exportado a ONNX con un tamaño de 319,4 KB. Lo publica el usuario `arunjmisra2273` y está orientado a la detección temprana de anomalías en telemetría de bombas de agua industriales, dentro del ámbito del mantenimiento predictivo y el IoT industrial. El modelo se entrenó exclusivamente con datos sanos (`NORMAL`) del Kaggle Water Pump Sensor dataset, usando 49 sensores activos y ventanas deslizantes de 60 minutos.

La propuesta es relevante porque ofrece inferencia sin dependencia de PyTorch (solo ONNX Runtime) con un coste de cómputo muy bajo: 7,18 segundos de CPU para 58 días de telemetría en la evaluación del autor. El modelo se presenta como ganador de una comparativa cronológica de cuatro modelos (PCA SPE+T², Isolation Forest, MLP Denoising Autoencoder y este 1D-CNN AE), con capacidad de detectar los dos fallos del conjunto de test bloqueado (B6 y B7) con 71,70 h y 39,45 h de antelación respectivamente. Incluye un paquete de servicio con calibración de Health Score 0-100, atribución de causa raíz por sensor y un endpoint FastAPI para ventanas de streaming de 60 minutos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder 1D-CNN (conv1d) |
| Parametros totales | ~85 000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de 60 minutos (49 sensores x 60 pasos temporales) |
| Tipos de cuantizacion | no disponible (ONNX float32) |
| Idiomas soportados | no aplica (modelo de series temporales) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`, 319,4 KB) |
| Libreria | onnxruntime |
| Entrada | Tensor `input` de forma `(batch, 49, 60)`, float32 |
| Salida | Tensor `output` de forma `(batch, 49, 60)`, float32 (ventana reconstruida) |
| Metrica declarada | recall |

## Arquitectura y entrenamiento

El modelo es un autoencoder convolucional 1D que reconstruye ventanas de 60 minutos de 49 canales de sensores. La puntuación de anomalía se obtiene como el error cuadrático medio de reconstrucción sobre la matriz `(49, 60)`, que después se transforma en un Health Score de 0 a 100 mediante un calibrador (`z = (mse - p50) / scale`, EMA causal con `span=10`, `health = 100 * exp(-k * max(0, z_smooth))` y alerta cuando `health < 65` durante 30 minutos consecutivos). La atribución de causa raíz se calcula como el MSE por sensor promediado en el eje temporal, devolviendo los tres sensores principales.

El entrenamiento se realizó solo con datos sanos (`NORMAL`) del Kaggle Water Pump Sensor dataset, con una división estrictamente cronológica y sin fuga de datos: 60 995 secuencias limpias de 60 minutos para entrenamiento (2018-04-01 a 2018-05-20, excluyendo los fallos B1-B3 y buffers de 24 h previos y 6 h posteriores), validación sobre B4-B5 (2018-05-21 a 2018-07-04) para calibrar el Health Score y seleccionar el modelo, y test bloqueado sobre B6-B7 más 37,4 días de cola sana (2018-07-05 a 2018-08-31). El preprocesado usa escalado mediana/IQR con recorte a `[-50, 50]`, `ffill(limit=15)` e imputación por mediana como respaldo. No se especifican en la información disponible el número total de tokens ni detalles de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Detección de anomalías en series temporales multivariante (49 canales, ventanas de 60 minutos).
- Mantenimiento predictivo con alertas tempranas: detección de fallos con antelación de decenas de horas (71,70 h y 39,45 h en los fallos B6 y B7 del test bloqueado).
- Puntuación continua de salud (Health Score 0-100) con suavizado EMA y persistencia configurable.
- Atribución de causa raíz por sensor (Top-3 sensores responsables del aumento de error de reconstrucción).
- Replay de CSV históricos mediante `pump_engine` (`replay_csv` con submuestreo configurable).
- Scoring en streaming de ventanas recientes de hasta 60 minutos mediante endpoint FastAPI (`score_latest_window`).
- Inferencia autónoma con ONNX Runtime sin dependencia de PyTorch.
- Gestión automática de canales con datos faltantes (ignora `sensor_15`, `sensor_50` y `sensor_51` si están presentes).
- No dispone de capacidades de generación de texto, razonamiento, código, visión, tool calling ni multilingüismo, por tratarse de un modelo numérico de series temporales.

## Casos de uso

- Monitorización en tiempo real de bombas industriales: el modelo se integra en un endpoint FastAPI que recibe las últimas 60 filas de telemetría (49 sensores) y devuelve un Health Score 0-100 con alerta cuando cae por debajo de 65 durante 30 minutos consecutivos, permitiendo actuar antes de un fallo catastrófico.
- Planificación de mantenimiento preventivo: usando el lead time observado (71,70 h y 39,45 h en los fallos B6 y B7 del test bloqueado), el equipo de mantenimiento puede programar intervenciones con días de margen en lugar de reaccionar a la avería.
- Diagnóstico de causa raíz: la atribución Top-3 por sensor (MSE por canal promediado en 60 minutos) permite orientar al técnico hacia los sensores concretos que están desviándose, reduciendo el tiempo de inspección.
- Análisis post-mortem de históricos: la función `replay_csv` con submuestreo (por ejemplo, `downsample_minutes=15`) permite reproducir meses de telemetría en segundos de CPU (7,18 s para 58 días en la evaluación del autor) para revisar episodios de degradación pasados.
- Despliegue en entornos industriales con recursos limitados: al ser un modelo ONNX de 319,4 KB y ~85k parámetros sin PyTorch, puede ejecutarse en gateways de borde, PLC industriales o contenedores pequeños, con un coste de cómputo mínimo.
- Integración con sistemas CMMS: los episodios detectados (timestamp de inicio, Health Score mínimo, sensores de onset) pueden volcarse a tickets de mantenimiento; el repositorio incluye un ejemplo de logs CMMS simulados (`sample_pump_repair_logs.csv`) para prototipar la integración.
- Evaluación comparativa de flotas: al ser determinista y ligero, permite ejecutar scoring sobre telemetría de múltiples bombas en paralelo para priorizar las unidades con mayor degradación.

## Benchmarks y rendimiento

Resultados de la comparativa cronológica de cuatro modelos publicada por el autor (validación B4-B5 y test bloqueado B6-B7):

| Modelo | Val detectados (B4-B5) | FA/sem val (estable) | Test detectados (B6-B7) | Lead B6 (h) | Lead B7 (h) | FA/sem test (estable) | CPU 58d (s) | Tamano (KB) |
|---|---|---|---|---|---|---|---|---|
| ML-1: PCA (SPE + T²) | 1/2 | 0,21 (0,00) | 0/2 | fallo | fallo | 0,54 (0,27) | 0,70 | 1 449,7 |
| ML-2: Isolation Forest | 1/2 | 0,00 (0,00) | 0/2 | fallo | fallo | 0,27 (0,14) | 93,95 | 2 676,1 |
| DL-1: MLP Denoising AE | 1/2 | 0,00 (0,00) | 0/2 | fallo | fallo | 0,27 (0,14) | 0,56 | 1 482,1 |
| DL-2: 1D-CNN AE (este modelo) | 2/2 | 0,85 (0,43) | 2/2 | 71,70 | 39,45 | 2,43 (2,16) | 7,18 | 319,4 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) porque no aplican a este tipo de modelo. La única métrica declarada en la model card es recall.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~85k parámetros y 319,4 KB en ONNX, el modelo cabe en cualquier GPU o CPU moderna. La inferencia puede ejecutarse íntegramente en CPU.
- GPU recomendadas: no se especifican; el modelo está diseñado para ejecutarse en CPU (7,18 s para 58 días de telemetría en la evaluación del autor). Cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 4090, A100, H100) aceleraría la inferencia, pero no es necesaria.
- Cabe en cualquier GPU de consumidor, y también en dispositivos sin GPU (gateways industriales, Raspberry Pi o contenedores pequeños).
- Opciones de despliegue: ONNX Runtime (librería declarada), paquete `pump-engine` instalable desde GitHub, endpoint FastAPI incluido en el bundle de servicio, y uso directo del tensor ONNX sin la librería.
- Latencia y throughput estimados: no disponibles de forma explícita; el dato de 7,18 s de CPU para 58 días de telemetría (con submuestreo configurable) sugiere un throughput muy alto por ventana individual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento (test B6-B7) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1D-CNN AE (este modelo) | ~85k | 49 sensores x 60 min | 2/2 detectados, lead 71,70 h / 39,45 h, FA 2,43/sem | MIT | Hugging Face + GitHub |
| PCA (SPE + T²) | no aplica (estadístico) | 49 sensores | 0/2 detectados, FA 0,54/sem | no disponible | incluido en el benchmark del autor |
| Isolation Forest | no disponible | 49 sensores | 0/2 detectados, FA 0,27/sem | no disponible | incluido en el benchmark del autor |
| MLP Denoising AE | no disponible | 49 sensores | 0/2 detectados, FA 0,27/sem | no disponible | incluido en el benchmark del autor |

Los tres modelos alternativos se incluyen en la comparativa del propio autor sobre el mismo dataset y la misma división cronológica. No se dispone de comparación con modelos externos de detección de anomalías en series temporales.

## Limitaciones y advertencias

- Deriva tras la gran revisión: el fallo B5 (2018-06-28) requirió una revisión mayor de 139,8 h inmediatamente antes de la ventana de test. El desplazamiento de la línea base entre julio y agosto redujo el Health Score mediano normal de ~95 a 83,57, lo que provocó 2,43 falsas alarmas por semana (2,16 en estado estable). En producción es necesario recalibrar `raw_scaler` y los percentiles del calibrador (`p50`, `scale`) con telemetría `NORMAL` reciente tras cada revisión.
- Tasa de falsas alarmas relativamente alta: 2,43 FA/semana en test (2,16 en estado estable) frente a 0,27-0,54 de los modelos alternativos, aunque estos últimos no detectaron ninguno de los dos fallos.
- Canales descartados: `sensor_15` (100 % nulos), `sensor_50` y `sensor_51` (caídas de varias semanas) se ignoran automáticamente; si la telemetría de producción no sigue ese esquema de 49 canales, el modelo no es aplicable directamente.
- Dependencia del preprocesado: el modelo requiere escalado mediana/IQR con recorte a `[-50, 50]`, `ffill(limit=15)` e imputación por mediana; una implementación incorrecta del pipeline degrada gravemente las puntuaciones.
- Los logs CMMS incluidos (`demo_data/sample_pump_repair_logs.csv`) son sintéticos (`synthetic_cmms_demo_record = true`) y no provienen del dataset original de Kaggle; no deben usarse como evidencia de mantenimiento real.
- Sesgos conocidos: no disponibles; el entrenamiento solo con datos `NORMAL` de una única bomba implica que el modelo no ha visto otros equipos ni otras condiciones operativas, por lo que la generalización a otras instalaciones no está validada.
- Riesgo de alucinación: no aplica (modelo numérico de reconstrucción, no generativo).
- Licencia MIT: permite uso comercial y modificación, siempre que se conserve el aviso de copyright y la licencia.
- Número de descargas y likes en Hugging Face: 0 en el momento de la consulta, lo que indica que no hay validación comunitaria independiente del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/arunjmisra2273/pump-early-warning-cnn1d
- Repositorio de código y pipeline completo: https://github.com/arunjmisra2273/pump-early-warning
- Dataset original (Kaggle Water Pump Sensor dataset): https://www.kaggle.com/nphantawee/pump-sensor-data
- Instalación del paquete `pump-engine`: `pip install "git+https://github.com/arunjmisra2273/pump-early-warning.git"`
