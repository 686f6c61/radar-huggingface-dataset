# Dumi2025/hdfs-line-anomaly-electra-base-discriminator

## Resumen

El modelo `hdfs-line-anomaly-electra-base-discriminator` es un clasificador de texto derivado de `google/electra-base-discriminator`, afinado por el usuario Dumi2025 para la deteccion de anomalias a nivel de linea en logs del sistema de ficheros distribuido HDFS (Hadoop Distributed File System). Resuelve un problema clasico de operacion de sistemas: identificar lineas de log anomalas dentro de bloques de ejecucion, tarea en la que el contexto del bloque resulta determinante.

El modelo recibe como entrada un par de frases `(linea de log, resumen del bloque)` y emite una clasificacion binaria: 0 para normal y 1 para anomalia, heredando la etiqueta oficial a nivel de bloque del dataset HDFS_v1 de LogHub. La innovacion principal no esta en la arquitectura, que es la de ELECTRA base estandar, sino en el planteamiento de la entrada: en lugar de clasificar lineas aisladas, incorpora un resumen agregado del bloque de ejecucion, lo que dispara el rendimiento de forma dramatica.

Con 109,48 millones de parametros, un repositorio de 0,4 GB y pesos en safetensors, el modelo es ligero y desplegable en hardware modesto. Su relevancia actual radica en la brecha de rendimiento documentada entre clasificar con contexto de bloque (F1 de anomalia 0,9387) y clasificar lineas aisladas (F1 0,0594), lo que demuestra que el contexto estructural es imprescindible en este dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ELECTRA base discriminator) |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de ELECTRA base, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponibles (dominio especifico de logs, no es multilingue general) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | google/electra-base-discriminator |
| Pipeline | text-classification |
| Etiquetas | 0 = Normal, 1 = Anomalia |
| Umbral de decision | 0,5000 (`anomaly_threshold` en config.json) |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

La arquitectura es la de ELECTRA base discriminator: un transformer encoder con aproximadamente 109 millones de parametros, preentrenado originalmente por Google con el objetivo de deteccion de tokens reemplazados (replaced token detection), y reutilizado aqui como clasificador de secuencias. El modelo se ha afinado completamente (full fine-tuning) sobre un subconjunto de 20.000 bloques muestreados del dataset LogHub HDFS_v1.

El entrenamiento se realizo durante 2,0 epocas, con tamano de lote 16, tasa de aprendizaje 5e-05, precision bf16 y sobre una GPU NVIDIA RTX PRO 4500 Blackwell (RunPod), en la ejecucion identificada como `electra-hdfs-linectx-42` con fecha 2026-11-12T02:46:19. La innovacion tecnica central es el preprocesado de la entrada: los identificadores de bloque, IPs y numeros largos se sustituyen por los tokens `BLK`, `IP` y `N`, y el resumen del bloque enumera cada mensaje una sola vez con su recuento en el formato `3x mensaje ; ...`. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, algo esperable en un clasificador.

## Capacidades

- Clasificacion binaria de lineas de log como normales o anomalas en el dominio HDFS.
- Deteccion de anomalias con contexto de bloque mediante pares de frases (linea, resumen del bloque).
- Normalizacion de entidades variables (IDs de bloque, IPs, numeros) a traves de tokens especiales.
- Manejo de resumenes de bloque con recuento de mensajes repetidos.
- Inferencia a nivel de linea con etiqueta heredada del bloque.
- No dispone de generacion de texto, razonamiento general, codigo, matematicas ni vision.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingues no documentadas; el modelo esta especializado en mensajes de log de HDFS.

## Casos de uso

- Monitorizacion de clusters Hadoop en produccion: el modelo clasifica cada linea de log de HDFS como normal o anomala, permitiendo generar alertas tempranas sobre fallos de bloques o replicacion. Su F1 de anomalia de 0,9387 con contexto de bloque lo hace adecuado para este escenario.
- Triaje de incidentes en sistemas de ficheros distribuidos: integrado en un pipeline que agrupa lineas por bloque y construye el resumen `Nx mensaje ; ...`, permite priorizar bloques con alta probabilidad de anomalia antes de que un operador humano revise los logs completos.
- Deteccion de fallos silenciosos en pipelines de datos: al heredar la etiqueta oficial a nivel de bloque, el modelo puede senalar lineas aparentemente inocuas que forman parte de un bloque anomalo, algo que un clasificador de linea aislada no detectaria (F1 de 0,0594 en ese regimen).
- Automatizacion de la revision de logs en CI/CD de infraestructura: el modelo puede ejecutarse como paso de validacion tras despliegues de servicios sobre HDFS, comparando el patron de logs con el comportamiento normal aprendido.
- Investigacion en deteccion de anomalias en logs: sirve como linea base reproducible sobre HDFS_v1 con validacion cruzada de 5 folds por bloque, util para comparar nuevas tecnicas de incorporacion de contexto.
- Filtrado previo en sistemas de observabilidad: dado su tamano reducido (0,4 GB), puede desplegarse junto al recolector de logs para descartar lineas normales y reenviar solo candidatas anomalas a sistemas de analisis mas costosos.
- Analisis forense post-incidente: permite reconstruir que lineas de un bloque fallido se clasificaron como anomalas, apoyando la causa raiz en auditorias de sistemas distribuidos.

## Benchmarks y rendimiento

Resultados de validacion cruzada de 5 folds por bloque, a nivel de linea de log, con umbral de decision 0,5 (datos de la model card):

| Metrica | Con contexto de bloque | Linea aislada |
|---|---|---|
| f1_anomaly | 0,9387 | 0,0594 |
| precision_anomaly | 0,8898 | 0,0318 |
| recall_anomaly | 0,9932 | 0,4408 |
| roc_auc | 0,9969 | 0,5508 |
| F1 IC 95 % (bootstrap por bloque) | [0,9094, 0,9611] | no disponible |

Las puntuaciones se agregan sobre los cinco folds de test al umbral almacenado de 0,5. No se proporcionan comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 109 millones de parametros en bf16, el peso ronda los 0,22 GB; con overhead de activaciones y tokenizador, la inferencia cabe comodamente en menos de 1 GB de VRAM en fp16/bf16.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor entreno en una NVIDIA RTX PRO 4500 Blackwell, pero para inferencia bastan GTX 1660, RTX 3060, RTX 4090 o superiores.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM; tambien puede ejecutarse en CPU con latencia aceptable dado el tamano reducido.
- Opciones de despliegue: transformers (PyTorch) para inferencia directa, ONNX Runtime para optimizacion, y potencialmente llama.cpp u Ollama si se generan pesos GGUF (no documentado por el autor). vLLM y TGI son viables pero sobredimensionados para este tamano.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dumi2025/hdfs-line-anomaly-electra-base-discriminator | 109,48 M | no disponible | Clasificacion de lineas HDFS con contexto de bloque | no disponible | Hugging Face (57 descargas) |
| google/electra-base-discriminator | ~110 M | 512 tokens (estandar ELECTRA) | Clasificacion/generacion general (base) | Apache 2.0 (modelo base) | Hugging Face |
| Modelos de deteccion de anomalias en logs basados en DeepLog / LogAnomaly | variable | variable | Deteccion de anomalias en secuencias de log | variable | Repositorios academicos |

La comparacion directa con alternativas especificas de deteccion de anomalias en HDFS no esta disponible en la informacion proporcionada. El modelo base ELECTRA discriminator se incluye como referencia por ser el punto de partida del afinamiento.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en logs de HDFS_v1; su rendimiento fuera de ese dominio no esta documentado y probablemente sea deficiente.
- La licencia no esta disponible, lo que impide confirmar si el uso comercial esta permitido; debe verificarse antes de cualquier despliegue en produccion.
- El rendimiento depende criticamente del preprocesado de entrada: sin el resumen de bloque en el formato `Nx mensaje ; ...` y sin la sustitucion de `BLK`, `IP` y `N`, el F1 cae de 0,9387 a 0,0594.
- El umbral de decision esta fijado en 0,5; modificar el umbral altera el equilibrio precision-recall y no se han publicado curvas para otros umbrales.
- El sesgo de clase es notable: el recall de anomalia es muy alto (0,9932) pero la precision es menor (0,8898), lo que genera falsos positivos que deben gestionarse en produccion.
- No se documentan sesgos demograficos ni linguisticos, pero al operar sobre logs tecnicos el riesgo de alucinacion es bajo por la naturaleza discriminativa del modelo; aun asi, la clasificacion puede fallar en bloques con mensajes no vistos durante el entrenamiento.
- El modelo se entreno sobre solo 20.000 bloques muestreados, lo que limita la cobertura de patrones poco frecuentes.
- No se documentan limitaciones de contexto mas alla de las heredadas de ELECTRA base; la longitud maxima de secuencia no se confirma en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dumi2025/hdfs-line-anomaly-electra-base-discriminator
- Modelo base: https://huggingface.co/google/electra-base-discriminator
- Dataset LogHub HDFS_v1: https://doi.org/10.5281/zenodo.8196385
- Repositorio LogHub (referencia general): https://github.com/logpai/loghub
