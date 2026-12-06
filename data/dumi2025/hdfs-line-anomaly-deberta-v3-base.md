# Dumi2025/hdfs-line-anomaly-deberta-v3-base

## Resumen

El modelo `Dumi2025/hdfs-line-anomaly-deberta-v3-base` es un clasificador de texto derivado de `microsoft/deberta-v3-base`, afinado por el usuario Dumi2025 para la deteccion de anomalias a nivel de linea en registros del sistema de ficheros distribuido HDFS (Hadoop Distributed File System). El modelo resuelve un problema concreto y bien delimitado: clasificar cada linea de log como normal o anomala, aprovechando no solo la linea en si, sino tambien un resumen del bloque de ejecucion al que pertenece. Esta combinacion de linea y contexto de bloque es la innovacion principal del modelo, ya que una linea aislada rara vez contiene informacion suficiente para determinar si es anomala.

La arquitectura subyacente es DeBERTa-v3-base, un transformer encoder con 184.423.682 parametros totales, disenado originalmente para comprension del lenguaje natural. El autor lo ha reformulado como un clasificador de pares de secuencias (sentence pair), donde la primera secuencia es la linea de log normalizada y la segunda es el resumen del bloque. El modelo se entrena sobre el corpus LogHub HDFS_v1, con 20.000 bloques muestreados y etiquetas oficiales a nivel de bloque que se heredan a cada linea.

La relevancia de este modelo radica en su rendimiento reportado: con contexto de bloque alcanza un F1 de anomalia de 0,9596 y un ROC-AUC de 0,9993, mientras que sin contexto de bloque el F1 cae a 0,0493. Esta diferencia de casi veinte puntos pone de manifiesto que el contexto estructural es esencial para la deteccion de anomalias en logs. El modelo es, por tanto, un ejemplo practico de como el diseno de la entrada (input engineering) puede ser mas determinante que el propio tamano del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base, con disentangled attention y attention de contenido y posicion) |
| Parametros totales | 184.423.682 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende de la configuracion de DeBERTa-v3-base, tipicamente 512 tokens para pares de secuencias) |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors en fp32; no se documentan cuantizaciones GGUF, ONNX ni int8) |
| Idiomas soportados | No disponible (el modelo esta especializado en logs tecnicos en ingles, pero no se declara cobertura idiomatica) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Modelo base | microsoft/deberta-v3-base |
| Tarea | Text classification (pipeline `text-classification`) |
| Etiquetas | 0 = Normal, 1 = Anomalia |
| Umbral de decision | 0,5000 (`anomaly_threshold` en `config.json`) |
| Tamano del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/deberta-v3-base`, un transformer encoder con atencion disentangled que separa la atencion de contenido y la de posicion relativa, y que incorpora un tokenizador SentencePiece. Sobre esta base, el autor realiza un ajuste fino completo (full fine-tuning), no un ajuste con adaptadores ni LoRA, segun se desprende de la model card. La entrada se formula como un par de secuencias: la primera es la linea de log con normalizacion previa (los identificadores de bloque se sustituyen por `BLK`, las direcciones IP por `IP` y los numeros largos por `N`), y la segunda es un resumen del bloque que lista cada mensaje una vez con su recuento, en el formato `3x mensaje ; ...`. La etiqueta de salida es la etiqueta oficial del bloque HDFS_v1, heredada por cada linea.

El entrenamiento se realizo sobre 20.000 bloques muestreados de LogHub HDFS_v1, con 2,0 epocas, batch de 16, learning rate de 2e-05 y precision fp32, en una NVIDIA RTX PRO 4500 Blackwell (RunPod), con el identificador de ejecucion `deberta-hdfs-linectx-42`. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un clasificador discriminativo. La innovacion tecnica destacable no esta en la arquitectura sino en la formulacion de la entrada: el resumen de bloque actua como contexto comprimido que permite al modelo razonar sobre la secuencia completa de mensajes sin necesidad de procesar el bloque entero como una secuencia larga.

## Capacidades

- Clasificacion binaria de lineas de log como normales o anomalas, con salida de probabilidad y umbral de decision configurable.
- Aprovechamiento de contexto de bloque mediante pares de secuencias (linea + resumen de bloque), lo que mejora drasticamente la deteccion frente a la linea aislada.
- Normalizacion de entidades variables en logs (IDs de bloque, IPs, numeros) para reducir la dispersion del vocabulario.
- Procesamiento de resumenes de bloque con recuentos de mensajes, lo que permite captar patrones de repeticion anomalos.
- No soporta tool calling ni function calling: es un clasificador discriminativo, no un modelo generativo.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues no documentadas; el modelo esta orientado a logs tecnicos, predominantemente en ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Monitorizacion de clusters HDFS en produccion: el modelo puede integrarse en un pipeline de ingesta de logs que, para cada linea nueva, construya el resumen del bloque en curso y consulte al clasificador. Es adecuado porque el contexto de bloque es precisamente lo que dispara el F1 de 0,0493 a 0,9596.
- Deteccion temprana de fallos de disco o nodo: las lineas anomalas de HDFS suelen preceder a fallos de replicacion o perdida de bloques; el modelo permite alertar antes de que el fallo se propague, con un recall de anomalia de 0,9949.
- Analisis forense de incidentes: dado un volcado historico de logs HDFS, el modelo puede etiquetar cada linea y priorizar la revision manual sobre las marcadas como anomalas, reduciendo el volumen de revision.
- Filtrado de ruido en sistemas de observabilidad: antes de enviar logs a un sistema de correlacion o a un SIEM, el modelo puede descartar o marcar lineas anomalas para enriquecer las alertas.
- Investigacion en deteccion de anomalias en logs: sirve como baseline reproducible sobre HDFS_v1 con contexto de bloque, y como ejemplo de input engineering para otros corpus (BGL, Thunderbird, OpenStack).
- Validacion de pipelines de normalizacion: el modelo depende de sustituciones concretas (`BLK`, `IP`, `N`) y de un formato de resumen de bloque especifico; puede usarse para verificar que un pipeline de preprocesado produce entradas compatibles.
- Clasificacion por lotes de bloques historicos: con 184 millones de parametros, el modelo cabe en una GPU consumer y permite reprocesar grandes volumenes de logs en horas, no en dias.

## Benchmarks y rendimiento

Los resultados reportados por el autor corresponden a validacion cruzada de 5 folds por bloque, con puntuaciones agrupadas sobre los cinco folds de test al umbral de decision de 0,5.

| Metrica | Con contexto de bloque | Linea aislada |
|---|---|---|
| F1 de anomalia | 0,9596 | 0,0493 |
| Precision de anomalia | 0,9266 | 0,0253 |
| Recall de anomalia | 0,9949 | 0,9331 |
| ROC-AUC | 0,9993 | 0,5267 |
| IC 95 % del F1 (bootstrap por bloque) | [0,9315, 0,9790] | No disponible |

No se han publicado resultados comparativos con otros modelos (DeepLog, LogAnomaly, LogBERT, etc.) en la informacion disponible. Los datos anteriores son los unicos benchmarks disponibles y provienen exclusivamente de la model card del autor.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,74 GB solo para pesos (184,4 M de parametros a 4 bytes), mas activaciones y buffers; en la practica, entre 1,5 y 3 GB segun longitud de secuencia y tamano de batch.
- VRAM estimada en fp16: aproximadamente 0,37 GB para pesos, con un total practico de 1 a 2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor entreno en una NVIDIA RTX PRO 4500 Blackwell, pero para inferencia es sobredimensionada.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU con suficiente memoria compartida para lotes pequenos.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification`, `text-classification` pipeline, TorchServe, ONNX Runtime (previa conversion), y servicios gestionados de Hugging Face Inference Endpoints. No se documentan pesos GGUF ni soporte nativo en llama.cpp u Ollama, al no ser un modelo generativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al ser un encoder de 184 M de parametros, la latencia por par de secuencias deberia situarse en el orden de milisegundos en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dumi2025/hdfs-line-anomaly-deberta-v3-base | 184,4 M | Par de secuencias (linea + resumen de bloque) | Clasificacion supervisada con contexto de bloque | No disponible | Hugging Face |
| microsoft/deberta-v3-base | 184,4 M | 512 tokens | Modelo base generico de comprension | MIT | Hugging Face |
| LogBERT (referencia) | No disponible | Secuencias de log | Deteccion de anomalias con BERT y prediccion enmascarada | No disponible | Repositorios de investigacion |
| DeepLog (referencia) | No disponible | Ventanas de secuencia | LSTM sobre secuencias de plantillas de log | No disponible | Repositorios de investigacion |

La comparacion con LogBERT y DeepLog es cualitativa: no se dispone de resultados de benchmarks de esos modelos en la informacion proporcionada, por lo que no se pueden contrastar cifras directamente. La ventaja diferencial del modelo de Dumi2025 frente al DeBERTa-v3-base original es la especializacion en el dominio y la incorporacion del resumen de bloque como segunda secuencia; su desventaja es la ausencia de licencia declarada y de documentacion sobre sesgos y limitaciones.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido. Es imprescindible contactar con el autor o consultar el repositorio antes de un despliegue en produccion.
- Dependencia fuerte del preprocesado: el modelo espera sustituciones concretas (`BLK`, `IP`, `N`) y un formato de resumen de bloque especifico (`3x mensaje ; ...`). Un pipeline distinto degradara el rendimiento de forma severa.
- Rendimiento sin contexto de bloque practicamente nulo: el F1 de anomalia cae a 0,0493, por lo que el modelo no es util si no se dispone del resumen del bloque.
- Especializacion estrecha: entrenado solo sobre HDFS_v1; no hay evidencia de generalizacion a otros sistemas (BGL, Thunderbird, OpenStack) ni a otros idiomas.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si de falsos positivos y negativos: la precision de anomalia es 0,9266, lo que implica una tasa de falsos positivos no despreciable en produccion.
- Desbalanceo de clases: el recall alto (0,9949) con precision algo menor sugiere un sesgo hacia la clase anomalia; conviene ajustar el umbral segun el coste relativo de falsos positivos y negativos.
- Sin documentacion de sesgos: no se han publicado analisis de sesgo, robustez adversarial ni comportamiento ante logs malformados.
- Modelo de 2026 con muy pocas descargas (83) y cero likes: no hay validacion independiente de los resultados reportados.
- No es un modelo generativo: no puede explicar sus decisiones en lenguaje natural; para interpretabilidad habria que recurrir a tecnicas externas (SHAP, atencion).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dumi2025/hdfs-line-anomaly-deberta-v3-base
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Corpus LogHub HDFS_v1 (DOI): https://doi.org/10.5281/zenodo.8196385
- Repositorio LogHub: https://github.com/logpai/loghub
- Paper de DeBERTa-v3: https://arxiv.org/abs/2111.09543
