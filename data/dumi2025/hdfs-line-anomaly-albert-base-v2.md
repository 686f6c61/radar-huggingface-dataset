# Dumi2025/hdfs-line-anomaly-albert-base-v2

## Resumen

El modelo `Dumi2025/hdfs-line-anomaly-albert-base-v2` es un ajuste fino de `albert/albert-base-v2` (11.685.122 parámetros) especializado en la detección de anomalías a nivel de línea en logs del sistema de ficheros distribuido HDFS. Lo desarrolla el usuario Dumi2025 y se publica en Hugging Face como un clasificador de texto binario (Normal/Anomalía) que incorpora contexto de bloque: la entrada no es una línea aislada, sino un par de frases formado por la línea de log y un resumen agregado del bloque al que pertenece.

La relevancia del modelo reside en el contraste que documenta su propia model card: evaluado sobre líneas aisladas, el clasificador apenas alcanza un F1 de anomalía de 0.0496, mientras que con el resumen de bloque como segunda frase del par sube a 0.9179. Esto demuestra empíricamente que la información contextual del bloque es la que aporta la señal útil en esta tarea, y convierte al modelo en una pieza interesante para pipelines de análisis de logs que puedan construir ese resumen.

Se trata de un modelo pequeño (ALBERT base), con arquitectura transformer encoder de parámetros compartidos, entrenado sobre 20.000 bloques muestreados de LogHub HDFS_v1. No se dispone de información sobre licencia ni idiomas en los metadatos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ALBERT, capas con parámetros compartidos), fine-tuning completo de clasificación |
| Parametros totales | 11.685.122 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ALBERT base admite hasta 512 tokens, pero no se declara en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican variantes GGUF/ONNX) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | albert/albert-base-v2 |
| Pipeline | text-classification |
| Etiquetas | 0 = Normal, 1 = Anomalía |
| Umbral de decisión | 0.5000 (`anomaly_threshold` en config.json) |

## Arquitectura y entrenamiento

El modelo parte de ALBERT base v2, un transformer encoder que reduce el número de parámetros mediante el uso compartido de pesos entre capas y la factorización de las matrices de embedding. Sobre esa base se realiza un ajuste fino completo para clasificación de secuencias con dos etiquetas. La entrada es un par de frases: la línea de log normalizada (identificadores de bloque, IPs y números largos sustituidos por `BLK`, `IP` y `N`) y un resumen del bloque que lista cada mensaje una sola vez con su recuento, en el formato `3x mensaje ; ...`.

El entrenamiento se llevó a cabo con 20.000 bloques muestreados de LogHub HDFS_v1, con la etiqueta oficial de bloque heredada por cada línea. Los hiperparámetros documentados son: 2.0 épocas, batch de 16, learning rate 3e-05, precisión bf16, sobre una NVIDIA RTX PRO 4500 Blackwell en RunPod (ejecución `albert-hdfs-linectx-42`, 12 de noviembre de 2026). No se menciona uso de RLHF, DPO ni técnicas de decodificación especulativa; es un ajuste supervisado convencional de clasificación.

## Capacidades

- Clasificación binaria de líneas de log HDFS en Normal o Anomalía.
- Detección de anomalías a nivel de línea condicionada por el contexto del bloque (segunda frase del par de entrada).
- Normalización de entidades variables: sustitución de IDs de bloque, IPs y números largos por tokens genéricos.
- Agregación de contexto mediante resumen de mensajes con recuentos por bloque.
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- No se declaran capacidades multilingües, de visión, audio ni modo de razonamiento explícito.
- Salida con probabilidad calibrada contra un umbral configurable (`anomaly_threshold`, por defecto 0.5).

## Casos de uso

- Monitorización de clústeres HDFS en producción: el modelo clasifica cada línea de log como normal o anómala usando el resumen del bloque, lo que permite alertar sobre fallos de replicación o corrupción de bloques con un F1 de anomalía declarado de 0.9179.
- Enriquecimiento de pipelines de observabilidad: integrado tras un parser de logs que construya el par (línea, resumen de bloque), puede añadir una etiqueta de anomalía por línea antes de enviar los eventos a un sistema de alertas como Elasticsearch o Loki.
- Triaje de incidentes: dado que el modelo distingue anomalías a nivel de línea dentro de un bloque etiquetado, permite localizar qué mensajes concretos del bloque son los responsables, útil para reducir el tiempo de diagnóstico.
- Detección de regresiones tras despliegues: al ejecutarse sobre logs históricos y en vivo, puede comparar la tasa de líneas anómalas antes y después de un cambio en el clúster.
- Filtrado previo para revisión humana: con un umbral configurable, se puede subir el umbral para reducir falsos positivos y derivar solo los casos de mayor confianza a un operador.
- Investigación en detección de anomalías en logs: sirve como baseline reproducible (semilla y run documentados) para comparar enfoques de contexto de bloque frente a línea aislada, dado el contraste de métricas publicado.

## Benchmarks y rendimiento

Resultados declarados en la model card, validación cruzada de 5 folds por bloque, métricas agrupadas sobre los folds de test con umbral 0.5:

| Metrica | Con contexto de bloque | Linea aislada |
|---|---|---|
| F1 anomalía | 0.9179 | 0.0496 |
| Precisión anomalía | 0.8522 | 0.0255 |
| Recall anomalía | 0.9945 | 0.8702 |
| ROC-AUC | 0.9990 | 0.5050 |
| IC 95 % F1 (bootstrap por bloque) | [0.8907, 0.9381] | no disponible |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 11,7 M de parámetros; en la práctica, unos pocos cientos de MB incluyendo overhead del runtime.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el entrenamiento se realizó en una NVIDIA RTX PRO 4500 Blackwell, pero la inferencia cabe en GTX 1650, RTX 3060, RTX 4090, A100 o H100 sin problema.
- Cabe en GPU consumer y también en CPU para volúmenes moderados.
- Opciones de despliegue: Hugging Face `transformers` con `AutoModelForSequenceClassification`, `text-classification` pipeline, o exportación a ONNX para servir con `onnxruntime`. No se publican pesos GGUF, por lo que llama.cpp u Ollama requerirían conversión propia.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| Dumi2025/hdfs-line-anomaly-albert-base-v2 | 11,7 M | no disponible | Clasificación de líneas de log HDFS con contexto de bloque | no disponible |
| albert/albert-base-v2 | 11,7 M | 512 tokens (modelo base) | Modelo de lenguaje enmascarado general | Apache 2.0 (modelo base) |
| Modelos de detección de anomalías en logs basados en DeepLog/LogBERT | no disponible | no disponible | Detección de anomalías en secuencias de log | no disponible |

No se dispone de datos de rendimiento de alternativas comparables en la información proporcionada; la comparación se limita a parámetros, contexto declarado y licencia.

## Limitaciones y advertencias

- El modelo depende críticamente del resumen de bloque: sin él, el F1 de anomalía cae a 0.0496, por lo que no es utilizable como clasificador de líneas aisladas.
- Está entrenado exclusivamente sobre HDFS_v1; no se ha validado su transferencia a otros sistemas de logs (Hadoop, Spark, sistemas propietarios).
- La etiqueta de anomalía se hereda del bloque, de modo que todas las líneas de un bloque anómalo se etiquetan como anómalas aunque no todas lo sean individualmente; esto puede inflar el recall y reducir la precisión a nivel de línea.
- La precisión de anomalía (0.8522) implica una tasa de falsos positivos no despreciable; en producción conviene ajustar el umbral según el coste de las alertas.
- No se declara licencia, lo que impide asumir permisos de uso comercial; es necesario contactar con el autor antes de un despliegue productivo.
- No se declaran idiomas soportados ni sesgos conocidos; al operar sobre logs técnicos en inglés, el riesgo de sesgo lingüístico es bajo, pero no está evaluado.
- Riesgo de alucinación no aplica en sentido estricto (es un clasificador), pero sí existe riesgo de sobreconfianza en la probabilidad de anomalía fuera de la distribución de entrenamiento.
- El repositorio ocupa 0.0 GB según los metadatos, lo que sugiere que los pesos pueden no estar completamente subidos o que el tamaño reportado es inexacto; conviene verificar la descarga antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dumi2025/hdfs-line-anomaly-albert-base-v2
- Modelo base: https://huggingface.co/albert/albert-base-v2
- Dataset LogHub HDFS_v1: https://doi.org/10.5281/zenodo.8196385
