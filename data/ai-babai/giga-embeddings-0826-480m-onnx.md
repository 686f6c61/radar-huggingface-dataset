# ai-babai/giga-embeddings-0826-480m-onnx

## Resumen

Giga Embeddings 480M 0826 · ONNX Runtime / FastEmbed es una conversión a ONNX del encoder de embeddings `ai-sage/Giga-Embeddings-instruct-480M-0826`, publicada por el usuario ai-babai (Maksim Popkov). El modelo original lo desarrolla ai-sage y está orientado a búsqueda semántica y recuperación de información bilingüe ruso-inglés. Esta variante no modifica los pesos en su esencia: los exporta a formato ONNX Runtime y añade una cuantización simétrica de 8 bits (Q8) para reducir el tamaño de descarga y facilitar el despliegue en CPU.

Se trata de un encoder bidireccional de 480 millones de parámetros que genera vectores de 1024 dimensiones, con una ventana de hasta 8192 tokens y pooling por media con normalización L2. Su relevancia actual reside en que permite ejecutar un modelo de embeddings de calidad competitiva (nDCG@10 de 0,9763 en RuBQ y 0,87 en SciFact) íntegramente en CPU mediante FastEmbed y ONNX Runtime, sin necesidad de GPU.

La ficha se centra en la variante ONNX publicada, que hereda la licencia MIT del modelo original y está pensada para pipelines de recuperación semántica en producción sobre hardware convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer bidireccional (etiqueta `qwen3_bidirec`), exportado a grafo ONNX |
| Parametros totales | 480 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 8192 tokens (dimensiones de secuencia dinámicas) |
| Tipos de cuantizacion | FP32 (expansión de los BF16 originales) y Q8 (pesos simétricos de 8 bits en grupos de 32, operador `com.microsoft::MatMulNBits`) |
| Idiomas soportados | ruso (ru) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx` FP32, `model_q8.onnx` + `model_q8.data` Q8); también existe una variante GGUF en otro repositorio del mismo autor |

## Arquitectura y entrenamiento

El modelo base es un encoder transformer bidireccional de 480 millones de parámetros, derivado de la familia Qwen3 (según la etiqueta `qwen3_bidirec`), adaptado para producir representaciones de frases y pasajes. La salida es un `last_hidden_state` de forma `[batch, tokens, 1024]`; el pipeline aplica la máscara de atención, calcula la media sobre los tokens válidos y normaliza L2 cada vector. El modelo original está entrenado como modelo de instrucciones: la instrucción se aplica únicamente a las consultas (prefijo `Instruct: ...\nQuery: ...`), mientras que los documentos se pasan sin modificar.

La conversión a ONNX la realiza ai-babai. El perfil FP32 expande los valores BF16 originales; el perfil Q8 almacena las proyecciones de atención y MLP como pesos simétricos de 8 bits en grupos de 32, manteniendo la tabla de vocabulario, las activaciones y la salida en FP32. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica y recuperación (retrieval) bilingüe ruso-inglés.
- Codificación de consultas y documentos con instrucciones específicas de tarea aplicadas solo a la consulta.
- Similitud semántica entre frases y pasajes mediante producto escalar de vectores normalizados.
- Soporte de lotes dinámicos y secuencias de hasta 8192 tokens en el grafo ONNX.
- Ejecución en CPU mediante FastEmbed con `CPUExecutionProvider`, sin GPU.
- Dos perfiles de precisión intercambiables (FP32 y Q8) con rendimiento de recuperación prácticamente idéntico.
- No dispone de tool calling, capacidades de agente, visión ni audio: es un modelo de embeddings, no generativo.

## Casos de uso

- Búsqueda semántica en documentación corporativa en ruso e inglés: indexar pasajes con `passage_embed` y consultar con `query_embed` aplicando la instrucción de tarea; el contexto de 8192 tokens permite indexar fragmentos largos sin truncar agresivamente.
- Motor de preguntas y respuestas sobre bases de conocimiento (RAG): usar el encoder como recuperador en un pipeline que alimente a un LLM generativo, aprovechando la ventana de 8192 tokens para pasajes extensos.
- Deduplicación y agrupación de textos: calcular embeddings de un corpus y agrupar por similitud coseno para detectar duplicados o near-duplicates en catálogos y bases de datos.
- Clasificación y enrutamiento de tickets de soporte: generar embeddings de las consultas entrantes y asignarlas a categorías o equipos mediante similitud con prototipos, con latencia de decenas de milisegundos en CPU.
- Despliegue en entornos sin GPU: el perfil Q8 (0,92 GB) permite servir un índice de recuperación en servidores CPU convencionales, con latencia p50 de 229 ms para una consulta de 41 tokens en un Xeon Gold 6342 con ocho hilos.
- Filtrado y moderación de contenido: comparar textos contra listas de referencia semántica en lugar de coincidencia exacta, útil en foros y comentarios en ruso.
- Búsqueda en aplicaciones de escritorio o edge con FastEmbed: el perfil FP32 (1,94 GB) o Q8 cabe en memoria de un portátil y no requiere acelerador dedicado.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre subconjuntos de test congelados, 64 consultas y 512 documentos por dataset, truncación a 512 tokens. nDCG@10 mide la recuperación ordenada frente a las etiquetas de relevancia. La latencia es de extremo a extremo para una consulta de 41 tokens en Intel Xeon Gold 6342 con ocho hilos de CPU, cuatro calentamientos y 20 mediciones.

| Perfil | RuBQ nDCG@10 | SciFact nDCG@10 | CPU p50 / p95 (ms) |
|---|---:|---:|---:|
| BF16 (original) | 0,9763 | 0,8708 | no disponible |
| FP32 (ONNX) | 0,9763 | 0,8733 | 67 / 83 |
| Q8 (ONNX) | 0,9763 | 0,8740 | 229 / 253 |

No se han publicado en la información disponible resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K, que no aplican a un modelo de embeddings.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; en CPU, el perfil FP32 ocupa aproximadamente 1,94 GB de pesos y el Q8 unos 0,92 GB, más el espacio de activaciones y el tokenizador (unos 11 MB adicionales).
- GPU recomendadas: no aplica; el modelo está pensado para CPU. Puede ejecutarse en GPU mediante ONNX Runtime con `CUDAExecutionProvider`, pero no se documentan cifras de rendimiento en GPU.
- Compatibilidad con GPU de consumo: irrelevante para el caso de uso principal; en cualquier GPU moderna cabría por tamaño, pero el autor no publica datos al respecto.
- Opciones de despliegue: ONNX Runtime (≥ 1.23) directamente o mediante FastEmbed 0.9.1 con la API de modelos personalizados; existe también una variante GGUF publicada por el mismo autor para llama.cpp/Ollama.
- Latencia y throughput: para una consulta de 41 tokens en un Xeon Gold 6342 con ocho hilos, p50 de 67 ms (FP32) y 229 ms (Q8), con p95 de 83 ms y 253 ms respectivamente. No se publican cifras de throughput por lote.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---:|---|---|---|---|
| Giga Embeddings 480M 0826 (ONNX, este) | 480 M | 8192 | ru, en | MIT | ONNX (FP32, Q8) | nDCG@10 0,9763 en RuBQ; latencia CPU documentada |
| Giga Embeddings 3B 0826 (ONNX, mismo autor) | 3 B | no disponible | ru, en | MIT | ONNX | Versión mayor del mismo modelo; mayor coste de inferencia |
| Giga Embeddings 480M 0826 (GGUF, mismo autor) | 480 M | no disponible | ru, en | MIT | GGUF | Misma base, orientada a llama.cpp |
| Modelo original ai-sage (BF16) | 480 M | 8192 | ru, en | MIT | safetensors/BF16 | Requiere Transformers; referencia de calidad |

No se dispone en la información proporcionada de comparaciones con otros encoders de embeddings de terceros (por ejemplo, familia E5, BGE o multilingual-e5) con cifras verificables, por lo que no se incluyen.

## Limitaciones y advertencias

- Modelo de embeddings, no generativo: no produce texto, razonamiento ni código; su uso se limita a representaciones vectoriales.
- Cobertura lingüística restringida a ruso e inglés; el rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- La instrucción de tarea debe aplicarse solo a las consultas y con el mismo perfil (FP32 o Q8) usado al construir el índice; mezclar perfiles o formatos de instrucción puede degradar la recuperación.
- Riesgo de sesgos heredados del corpus de entrenamiento del modelo original, no documentados en la información disponible.
- El modelo original está entrenado con datos hasta una fecha no especificada; puede no cubrir terminología o eventos posteriores.
- Aunque la licencia es MIT, conviene verificar las condiciones del modelo base y de los datasets de evaluación (RuBQ, SciFact) si se redistribuyen derivados.
- El perfil Q8 es más lento en CPU que FP32 en las mediciones del autor (229 ms frente a 67 ms p50), pese a ocupar menos memoria; elegir el perfil en función de la restricción dominante (memoria o latencia).
- La información de benchmarks se limita a dos datasets y a un subconjunto reducido (64 consultas, 512 documentos); no debe extrapolarse sin validación propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ai-babai/giga-embeddings-0826-480m-onnx
- Modelo base original: https://huggingface.co/ai-sage/Giga-Embeddings-instruct-480M-0826
- Variante ONNX 3B del mismo autor: https://huggingface.co/ai-babai/giga-embeddings-0826-3b-onnx
- Variante GGUF: https://huggingface.co/ai-babai/giga-embeddings-0826-480m-gguf
- Paper: https://arxiv.org/abs/2608.23806
- Dataset RuBQ: https://huggingface.co/datasets/ai-forever/rubq-retrieval
- Dataset SciFact: https://huggingface.co/datasets/mteb/scifact
- Manifiesto y checksums: https://huggingface.co/ai-babai/giga-embeddings-0826-480m-onnx/blob/main/manifest.json y https://huggingface.co/ai-babai/giga-embeddings-0826-480m-onnx/blob/main/SHA256SUMS
