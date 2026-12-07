# Dumi2025/hdfs-line-anomaly-distilbert-base-uncased

## Resumen

El modelo `hdfs-line-anomaly-distilbert-base-uncased` es un clasificador de texto basado en DistilBERT afinado para la deteccion de anomalias a nivel de linea en logs del sistema de ficheros distribuido HDFS (Hadoop Distributed File System). Lo desarrolla el usuario Dumi2025 y se publica en Hugging Face con pipeline `text-classification`. El problema que resuelve es concreto: dado un par formado por una linea de log y un resumen del bloque al que pertenece, el modelo predice si esa linea corresponde a un bloque normal (etiqueta 0) o anomalo (etiqueta 1), heredando la etiqueta oficial del bloque HDFS_v1.

La relevancia tecnica del modelo esta en su formulacion como clasificacion de pares de frases: no evalua la linea de forma aislada, sino enriquecida con un resumen de contexto del bloque (las distintas plantillas de mensaje del bloque con sus recuentos). Segun la model card, esta decision dispara el rendimiento: el F1 de anomalia pasa de 0,0520 en linea aislada a 0,9515 con contexto de bloque, y el ROC-AUC de 0,5381 a 0,9990. Es, por tanto, un ejemplo de como el contexto de sesion es determinante en deteccion de anomalias sobre logs.

El modelo es pequeno (66.955.010 parametros, unos 0,3 GB en el repositorio) y se apoya en `distilbert/distilbert-base-uncased`, lo que lo hace ligero para despliegue en CPU o GPU de consumo. La informacion disponible no incluye licencia, idiomas declarados ni resultados de benchmarks fuera de la validacion cruzada reportada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas, afinado para clasificacion de pares de frases) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT base admite hasta 512 tokens de entrada, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (modelo base `distilbert-base-uncased`, orientado a ingles; no declarado por el autor) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | distilbert/distilbert-base-uncased |
| Tarea | Clasificacion de texto binaria (0 = Normal, 1 = Anomalia) |
| Entrada | Par de frases `(linea de log, resumen de bloque)` |
| Umbral de decision | 0,5000 (`anomaly_threshold` en config.json) |
| Dataset | LogHub HDFS_v1, 20.000 bloques muestreados |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo es un DistilBERT (`distilbert-base-uncased`) con la cabeza de clasificacion adaptada a una tarea binaria sobre pares de frases. La entrada se construye con dos segmentos: la linea de log a evaluar y un resumen del bloque al que pertenece. Antes de la tokenizacion, el pipeline de preprocesado sustituye identificadores de bloque, direcciones IP y numeros largos por los tokens `BLK`, `IP` y `N` respectivamente; el resumen de bloque lista cada plantilla de mensaje del bloque una sola vez acompanada de su recuento (formato `3x mensaje ; ...`). La etiqueta asignada a cada linea es la etiqueta oficial del bloque HDFS_v1, heredada por todas sus lineas.

El entrenamiento consistio en un fine-tuning completo durante 2,0 epocas, con batch de 16, learning rate de 5e-05 y precision bf16, ejecutado en una NVIDIA RTX PRO 4500 Blackwell (RunPod) bajo el identificador de ejecucion `distilbert-hdfs-linectx-42` el 2026-11-11. La model card no documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; se trata de un ajuste supervisado estandar sobre el dataset LogHub HDFS_v1 (20.000 bloques muestreados). La innovacion tecnica destacable no esta en la arquitectura, sino en la ingenieria de la entrada: la incorporacion del resumen de contexto del bloque como segundo segmento del par.

## Capacidades

- Clasificacion binaria de lineas de log HDFS en normal o anomalo, con etiqueta heredada del bloque.
- Clasificacion de pares de frases: aprovecha el resumen de contexto del bloque para desambiguar lineas que aisladas serian normales.
- Preprocesado integrado de entidades: normalizacion de IDs de bloque, IPs y numeros largos a tokens genericos.
- Deteccion de anomalias a nivel de linea dentro de un flujo de logs, con umbral de decision configurable (0,5 por defecto).
- No soporta tool calling ni function calling: es un clasificador, no un modelo generativo.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- Capacidades multilingues: no disponibles; el modelo base es uncased en ingles y la tarea es especifica de logs HDFS.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Monitorizacion de clusters HDFS en produccion: el modelo se integra en el pipeline de recoleccion de logs para clasificar cada linea como normal o anomalia, usando el resumen del bloque como contexto; es adecuado porque su F1 de anomalia con contexto (0,9515) supera ampliamente el de la linea aislada (0,0520).
- Alertado temprano de fallos de bloque: al heredar la etiqueta del bloque, permite detectar bloques anomalos antes de que se materialicen en fallos visibles, con recall de anomalia de 0,9967.
- Triaje de logs en sistemas de observabilidad: se puede desplegar como etapa previa a un sistema de alertas para reducir el ruido, filtrando lineas normales y derivando solo las anomalas a revision humana.
- Analisis forense de incidentes: dado un bloque sospechoso, el modelo clasifica cada una de sus lineas para localizar las plantillas de mensaje que disparan la anomalia, gracias al resumen de contexto que lista cada mensaje con su recuento.
- Validacion de pipelines de datos: en entornos de ingenieria de datos, se puede usar para verificar que los bloques escritos por jobs ETL no presentan patrones anomalos antes de publicarlos.
- Benchmark interno de deteccion de anomalias: sirve como linea base ligera (0,3 GB, 66,9 M de parametros) para comparar con modelos mas grandes o con enfoques sin contexto de bloque en tareas de log anomaly detection.
- Clasificacion en CPU o GPU de consumo: por su tamano, es viable en entornos con recursos limitados, por ejemplo en el propio nodo de datos o en un contenedor junto al agente de logs.

## Benchmarks y rendimiento

Resultados reportados por el autor en validacion cruzada de 5 folds por bloque, a nivel de linea de log y con umbral de decision de 0,5:

| Metrica | Con contexto de bloque | Linea aislada |
|---|---|---|
| F1 anomalia | 0,9515 | 0,0520 |
| Precision anomalia | 0,9102 | 0,0272 |
| Recall anomalia | 0,9967 | 0,5958 |
| ROC-AUC | 0,9990 | 0,5381 |
| IC 95 % del F1 (bootstrap por bloque) | [0,9227, 0,9724] | no disponible |

Todas las puntuaciones estan agregadas sobre los cinco folds de test al umbral almacenado de 0,5. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un clasificador de logs.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,3 GB en fp32 para los pesos (66,9 M de parametros), con overhead adicional de activaciones y tokenizador; cabe holgadamente en cualquier GPU moderna.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En GPU, cualquier modelo consumer es suficiente (RTX 3060, RTX 4090, etc.). El autor entreno en una NVIDIA RTX PRO 4500 Blackwell, pero la inferencia no necesita ese hardware.
- Cabe en GPU de consumo: si, en cualquier GPU consumer con al menos 1-2 GB de VRAM libre, e incluso en CPU.
- Opciones de despliegue: transformers (PyTorch), pipelines de Hugging Face, ONNX Runtime, y servidores de inferencia ligeros como TorchServe o FastAPI con transformers. No se documenta soporte especifico para vLLM, llama.cpp u Ollama (son herramientas orientadas a modelos generativos, no a este clasificador).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera baja latencia en CPU y alta en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas con otros modelos de deteccion de anomalias en logs HDFS en la informacion proporcionada. Como referencia estructural, se compara con su modelo base:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hdfs-line-anomaly-distilbert-base-uncased | 66,9 M | no disponible | Clasificacion de lineas de log HDFS con contexto de bloque | no disponible | Hugging Face |
| distilbert-base-uncased | 66,9 M | 512 tokens (estandar) | Modelo base de lenguaje enmascarado | Apache 2.0 (segun el modelo original) | Hugging Face |
| Alternativas de log anomaly detection | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen en la informacion disponible otros modelos comparables de la misma categoria con los que establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo esta entrenado exclusivamente sobre logs HDFS_v1; no se espera que generalice a otros sistemas de logs sin reentrenamiento.
- Dependencia critica del contexto de bloque: sin el resumen de bloque, el rendimiento cae drasticamente (F1 de 0,9515 a 0,0520), por lo que el pipeline de preprocesado es imprescindible.
- Riesgo de alucinacion: al ser un clasificador, no genera texto; el riesgo equivalente es la clasificacion erronea de lineas normales como anomalas (falsos positivos, precision de 0,9102) o viceversa.
- Sesgos conocidos: no documentados por el autor; el modelo hereda los sesgos del dataset HDFS_v1 y del corpus de entrenamiento de DistilBERT.
- Limitaciones de idioma: el modelo base es uncased en ingles y la tarea es especifica de logs en ingles; no se declaran idiomas soportados.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es un caveat importante para produccion.
- Umbral de decision fijado en 0,5: puede requerir recalibracion segun el coste relativo de falsos positivos y falsos negativos en cada entorno.
- Datos de validacion limitados: 20.000 bloques muestreados y validacion cruzada de 5 folds; no hay evaluacion en un conjunto de test independiente ni en produccion.
- Fecha de creacion y actualizacion en el futuro (2026): conviene verificar la procedencia y la vigencia del repositorio antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dumi2025/hdfs-line-anomaly-distilbert-base-uncased
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset LogHub HDFS_v1 (DOI): https://doi.org/10.5281/zenodo.8196385
