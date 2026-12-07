# Dumi2025/hdfs-line-anomaly-bert-base-uncased

## Resumen

El modelo `Dumi2025/hdfs-line-anomaly-bert-base-uncased` es un ajuste fino de `google-bert/bert-base-uncased` orientado a la deteccion de anomalias a nivel de linea en logs del sistema de ficheros distribuido HDFS (Hadoop Distributed File System). Lo desarrolla el usuario Dumi2025 y se publica bajo la pipeline `text-classification`, con 109.483.778 parametros totales y un repositorio de 0,4 GB en formato safetensors.

El problema que resuelve es concreto: clasificar cada linea de log como normal (etiqueta 0) o anomalia (etiqueta 1), heredando la etiqueta oficial a nivel de bloque del dataset HDFS_v1 de LogHub. La innovacion principal no esta en la arquitectura, que es un BERT base estandar, sino en la formulacion de la entrada: el modelo recibe un par de secuencias (la linea de log y un resumen del bloque al que pertenece), de modo que dispone de contexto agregado para decidir.

Es relevante porque demuestra que el contexto de bloque es determinante en esta tarea: segun la model card, el F1 de anomalia pasa de 0,0518 en linea aislada a 0,9360 con contexto de bloque, con un ROC-AUC de 0,9979. El entrenamiento se realizo con ajuste fino completo sobre 20.000 bloques muestreados del dataset HDFS_v1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base, ajuste fino completo) |
| Parametros totales | 109.483.778 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de bert-base-uncased, 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (modelo base en ingles; la model card no declara idiomas) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | google-bert/bert-base-uncased |
| Tarea | Clasificacion de texto binaria (normal / anomalia) |
| Etiquetas | 0 = Normal, 1 = Anomaly |
| Umbral de decision | 0,5000 (`anomaly_threshold` en config.json) |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

La arquitectura es un BERT base estandar (encoder transformer de 12 capas, 768 dimensiones ocultas, 12 cabezas de atencion, vocabulario de 30.522 tokens del tokenizer uncased) con una cabeza de clasificacion binaria. El ajuste fino es completo, no basado en adaptadores ni LoRA. La entrada es un par de secuencias `(log line, block summary)`: la linea de log original con IDs de bloque, IPs y numeros largos sustituidos por los tokens `BLK`, `IP` y `N`, y un resumen del bloque que lista cada mensaje una sola vez con su recuento en el formato `3x message ; ...`.

Los datos de entrenamiento proceden del dataset LogHub HDFS_v1 (DOI 10.5281/zenodo.8196385), con 20.000 bloques muestreados. La etiqueta es la oficial del bloque HDFS_v1, heredada por cada linea. La configuracion de entrenamiento fue: 2,0 epocas, batch de 16, learning rate 3e-05, precision bf16, sobre una NVIDIA RTX PRO 4500 Blackwell en RunPod, con identificador de ejecucion `bert-hdfs-linectx-42` y fecha 2026-11-11T08:17:55. No se documentan tecnicas como RLHF, DPO ni decodificacion especulativa, algo esperable en un clasificador encoder.

## Capacidades

- Clasificacion binaria de lineas de log HDFS como normal o anomalia, con salida de probabilidad y umbral configurable.
- Uso de contexto de bloque mediante un resumen agregado de mensajes con recuentos, lo que permite detectar anomalias que solo son visibles a nivel de bloque.
- Normalizacion de entidades variables en logs: sustitucion de IDs de bloque, direcciones IP y numeros largos por tokens genericos.
- Clasificacion a nivel de linea heredando la etiqueta del bloque, lo que facilita la localizacion de la linea culpable dentro de un bloque anomalo.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, vision ni audio.
- Capacidades multilingues: no disponibles; el modelo base es uncased en ingles y la model card no declara soporte de otros idiomas.
- No dispone de modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Monitorizacion de clusters HDFS en produccion: el modelo puede clasificar cada linea de log en tiempo de ingesta y marcar como anomalia las lineas de bloques con patrones sospechosos, usando el resumen de bloque para reducir falsos positivos.
- Deteccion de fallos de replicacion y corrupcion de bloques: al recibir el resumen del bloque, el modelo captura combinaciones de mensajes que aisladamente parecen normales pero que en conjunto indican un fallo, con un recall de anomalia de 0,9948 segun la model card.
- Triaje de alertas en sistemas de observabilidad: integrado como clasificador previo a un sistema de alertas, filtra lineas normales y reduce el volumen de eventos que llegan a los operadores.
- Analisis forense post-incidente: dado un volcado de logs HDFS, el modelo etiqueta linea a linea y permite reconstruir que bloques fueron anomalos y en que momento, gracias a la herencia de etiqueta por bloque.
- Generacion de datasets etiquetados: el modelo puede preetiquetar grandes volumenes de logs HDFS para entrenar o validar otros detectores, con un F1 de anomalia de 0,9360 en validacion cruzada por bloque.
- Investigacion en deteccion de anomalias en logs: sirve como linea base reproducible para comparar formulaciones de entrada (linea aislada frente a contexto de bloque), ya que la model card reporta ambos escenarios.
- Despliegue en pipelines de CI/CD de infraestructura: como paso de validacion en pruebas de integracion de clusters HDFS, detectando patrones anomalos en los logs de los tests antes de promover un despliegue.

## Benchmarks y rendimiento

Resultados reportados en la model card, validacion cruzada de 5 folds por bloque, a nivel de linea y con umbral de decision 0,5:

| Metrica | Con contexto de bloque | Linea aislada |
|---|---|---|
| F1 anomalia | 0,9360 | 0,0518 |
| Precision anomalia | 0,8837 | 0,0272 |
| Recall anomalia | 0,9948 | 0,5299 |
| ROC-AUC | 0,9979 | 0,5294 |
| IC 95 % del F1 (bootstrap por bloque) | [0,9082, 0,9555] | no disponible |

Las puntuaciones se agregan sobre los cinco folds de test con el umbral almacenado de 0,5. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, algo esperable en un clasificador de logs.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,5 GB en fp32 para los pesos (109 millones de parametros), y en torno a 1-2 GB con overhead de activaciones y batch pequeno; en bf16 o fp16 baja a unos 0,25 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; una RTX 4090, A100 o H100 queda sobredimensionada para este modelo. El entrenamiento se realizo en una NVIDIA RTX PRO 4500 Blackwell.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1060 6 GB, RTX 3060, RTX 4060, etc.) e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: transformers con PyTorch, Text Embeddings Inference (TEI) para clasificacion, ONNX Runtime, o exportacion a otros runtimes. No se documentan pesos GGUF para llama.cpp ni Ollama, aunque la conversion seria viable dado el tamano.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera throughput alto en GPU (miles de lineas por segundo con batching), pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dumi2025/hdfs-line-anomaly-bert-base-uncased | 109,5 M | no disponible (BERT base, 512) | Clasificacion linea a linea con contexto de bloque | no disponible | Hugging Face |
| google-bert/bert-base-uncased | 110 M | 512 tokens | Modelo base generico, sin ajuste | Apache 2.0 | Hugging Face |
| LogBERT y variantes de deteccion de anomalias en logs | variable | variable | Deteccion de anomalias en secuencias de log | variable | Repositorios de investigacion |

La comparacion con otros clasificadores especificos de HDFS no esta disponible en la informacion proporcionada. Frente al BERT base original, este modelo anade la cabeza de clasificacion y el ajuste especifico para logs HDFS; frente a enfoques basados en secuencias (LogBERT, DeepLog), la diferencia clave es la formulacion de entrada como par linea-resumen de bloque en lugar de secuencia temporal.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo solo esta entrenado para logs de HDFS_v1; su uso en otros formatos de log o en otros sistemas requiere reentrenamiento.
- Dependencia critica del contexto de bloque: sin el resumen de bloque, el F1 de anomalia cae a 0,0518, por lo que el modelo es practicamente inutil en modo linea aislada.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de desplegarlo en produccion.
- Idiomas no declarados: el modelo base es uncased en ingles y los logs de HDFS estan en ingles; no hay garantia de comportamiento en logs con texto en otros idiomas.
- Riesgo de alucinacion no aplica en el sentido generativo (es un clasificador), pero si existe riesgo de falsos positivos y negativos; la precision de anomalia es 0,8837, lo que implica una tasa de falsos positivos no despreciable.
- Sesgos de dataset: entrenado sobre 20.000 bloques muestreados de HDFS_v1, por lo que puede no representar la distribucion de logs de otros clusters o versiones de Hadoop.
- Sin informacion sobre cuantizaciones ni formatos alternativos: el despliegue en entornos con restricciones de formato (GGUF, ONNX) requiere conversion manual.
- Validacion limitada: 2,0 epocas y un unico run de entrenamiento documentado; no hay informacion sobre estabilidad entre semillas.
- Fecha de creacion inusual (2026-11-11): conviene verificar la procedencia y reproducibilidad del artefacto antes de confiar en el en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dumi2025/hdfs-line-anomaly-bert-base-uncased
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset LogHub HDFS_v1: https://doi.org/10.5281/zenodo.8196385
