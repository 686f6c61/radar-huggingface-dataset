# ai-babai/giga-embeddings-0826-480m-onnx

## Resumen

Giga Embeddings 480M 0826 es un modelo de embeddings de texto bilingüe (ruso e inglés) desarrollado originalmente por ai-sage y distribuido en este repositorio por ai-babai como una conversión a ONNX Runtime con soporte para FastEmbed. Con 480 millones de parámetros, genera vectores densos de 1024 dimensiones diseñados para búsqueda semántica, recuperación de información y similitud entre frases. El modelo base es `ai-sage/Giga-Embeddings-instruct-480M-0826`, un encoder bidireccional derivado de la familia Qwen3 y entrenado con instrucciones para tareas de retrieval.

La relevancia de esta conversión concreta radica en su orientación a despliegue en CPU: ofrece dos perfiles (FP32 y Q8) que permiten elegir entre máxima fidelidad numérica y menor huella de disco y memoria, con una interfaz estandarizada vía ONNX Runtime y FastEmbed. El perfil Q8 reduce el peso del grafo a 0,92 GB frente a 1,94 GB del FP32, manteniendo la misma calidad de recuperación medida en los conjuntos de evaluación publicados.

El modelo está pensado para pipelines de búsqueda semántica y RAG en entornos donde no hay GPU disponible, con soporte de instrucciones en las consultas y una ventana de hasta 8192 tokens. La licencia MIT declarada por el autor original facilita su uso comercial, y la integración con FastEmbed simplifica la incorporación a sistemas existentes sin necesidad de código de inferencia personalizado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional (familia Qwen3, `qwen3_bidirec`) |
| Parámetros totales | 480 M |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantización | FP32 (expansión desde BF16 original) y Q8 (pesos simétricos int8 en grupos de 32, con vocabulario, activaciones y salida en FP32) |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx` FP32 de 1,94 GB; `model_q8.onnx` + `model_q8.data` de 0,92 GB) |
| Dimensión de embedding | 1024 |
| Pooling | media sobre tokens válidos + normalización L2 |
| Tamaño del repo | 2,9 GB |
| Librería de inferencia | onnxruntime (integrado con FastEmbed) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer bidireccional de 480 millones de parámetros, derivado de la arquitectura Qwen3 y adaptado para producir embeddings de frase mediante pooling de media sobre la última capa oculta y normalización L2. El grafo ONNX acepta `input_ids` y `attention_mask` de tipo int64 con dimensiones de batch y secuencia dinámicas, hasta 8192 tokens, y devuelve un `last_hidden_state` de forma `[batch, tokens, 1024]` en FP32. La conversión a ONNX preserva el comportamiento del checkpoint BF16 original, y el perfil Q8 emplea el operador `com.microsoft::MatMulNBits` de ONNX Runtime para las proyecciones de atención y MLP.

El entrenamiento original, descrito en el paper de Giga-Embeddings (Kolodin et al., 2026), sigue un esquema de embeddings con instrucciones: se aplica un prefijo de tarea únicamente a las consultas, mientras que los documentos se pasan sin modificar. No se dispone en la información proporcionada del número exacto de tokens de entrenamiento, la composición del dataset ni los detalles de RLHF o DPO. La innovación técnica destacable en esta distribución es la cuantización Q8 por grupos de 32 con vocabulario y activaciones en FP32, que reduce el tamaño a menos de la mitad sin degradación medible en los benchmarks de recuperación publicados.

## Capacidades

- Generación de embeddings de texto de 1024 dimensiones para similitud semántica y retrieval.
- Búsqueda semántica bilingüe ruso-inglés con consultas y documentos en ambos idiomas.
- Soporte de instrucciones en la consulta (`Instruct: {tarea}\nQuery: {pregunta}`) para adaptar el embedding a la tarea de recuperación.
- Embeddings de pasajes sin instrucción, con pooling de media y normalización L2 integrados en el flujo de FastEmbed.
- Procesamiento de secuencias largas de hasta 8192 tokens, adecuado para pasajes extensos.
- Inferencia en CPU mediante ONNX Runtime, con proveedores de ejecución configurables.
- Integración con FastEmbed 0.9.1 mediante la API de modelos personalizados.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento explícito; es un encoder puro de embeddings.

## Casos de uso

- Búsqueda semántica en corpus rusos: indexación de documentos con `passage_embed` y consulta con `query_embed` aplicando la instrucción de retrieval; el soporte nativo de ruso y la ventana de 8192 tokens permiten manejar artículos completos sin truncar agresivamente.
- RAG sobre documentación interna: generación de embeddings para un almacén vectorial en entornos sin GPU, usando el perfil Q8 para reducir el consumo de disco y memoria en servidores CPU estándar.
- Deduplicación y clustering de textos: cálculo de similitud coseno entre embeddings normalizados para agrupar noticias, tickets o reseñas duplicadas en ruso e inglés.
- Motor de búsqueda para atención al cliente: recuperación de artículos de ayuda relevantes a partir de consultas de usuarios en ruso, con latencia p50 de 67 ms en FP32 sobre un Xeon Gold 6342 con ocho hilos.
- Filtrado de candidatos en pipelines de moderación o clasificación: uso del encoder como extractor de características congeladas para un clasificador ligero posterior.
- Evaluación de similitud entre frases en tareas de QA y paráfrasis, aprovechando la normalización L2 para comparaciones directas con producto escalar.
- Despliegue en dispositivos de borde o contenedores ligeros: el perfil Q8 de 0,92 GB cabe en imágenes Docker modestas y funciona con `CPUExecutionProvider` sin dependencias de CUDA.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre subconjuntos de test congelados, 64 consultas y 512 documentos por dataset, truncación a 512 tokens. nDCG@10 mide la recuperación ordenada frente a las etiquetas de relevancia. La latencia es extremo a extremo para una consulta de 41 tokens en Intel Xeon Gold 6342, ocho hilos de CPU, cuatro calentamientos y 20 mediciones.

| Perfil | RuBQ nDCG@10 | SciFact nDCG@10 | CPU p50 / p95 (ms) |
|---|---:|---:|---:|
| BF16 (original) | 0,9763 | 0,8708 | no disponible |
| FP32 (ONNX) | 0,9763 | 0,8733 | 67 / 83 |
| Q8 (ONNX) | 0,9763 | 0,8740 | 229 / 253 |

El perfil Q8 iguala la calidad de recuperación del FP32 en RuBQ y la supera marginalmente en SciFact, a costa de una latencia aproximadamente 3,4 veces mayor en CPU (229 ms frente a 67 ms en p50). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, lo cual es esperable al tratarse de un modelo de embeddings y no generativo.

## Requisitos de hardware

- VRAM: no aplica en el flujo principal, ya que el modelo está diseñado para inferencia en CPU con ONNX Runtime.
- Memoria RAM estimada: en torno a 2-3 GB para el perfil FP32 y 1-1,5 GB para Q8, incluyendo tokenizer y buffers de activación.
- GPU recomendadas: no se documentan; el modelo puede ejecutarse con `CUDAExecutionProvider` de ONNX Runtime si se dispone de GPU, pero no hay datos de rendimiento publicados en GPU.
- Cabe en cualquier CPU de consumo moderno; no requiere GPU dedicada. El perfil Q8 está pensado para equipos con disco y RAM limitados.
- Opciones de despliegue: ONNX Runtime (directo o vía FastEmbed 0.9.1), con `CPUExecutionProvider` como configuración de referencia. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia medida: 67 ms p50 / 83 ms p95 (FP32) y 229 ms p50 / 253 ms p95 (Q8) para una consulta de 41 tokens en Xeon Gold 6342 con ocho hilos. No se publican datos de throughput para lotes grandes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dimensión | Idiomas | Licencia | Formato |
|---|---|---:|---:|---|---|---|
| Giga Embeddings 480M 0826 (este) | 480 M | 8192 | 1024 | ru, en | MIT | ONNX FP32/Q8 |
| Giga Embeddings 3B 0826 (ONNX, mismo autor) | 3 B | no disponible en la información | no disponible | ru, en | MIT | ONNX |
| Giga Embeddings 480M 0826 (GGUF, mismo autor) | 480 M | 8192 | 1024 | ru, en | MIT | GGUF |
| Giga Embeddings instruct 480M 0826 (original ai-sage) | 480 M | 8192 | 1024 | ru, en | MIT | safetensors (BF16) |

No se dispone en la información proporcionada de datos de benchmarks de los modelos alternativos para una comparación cuantitativa de rendimiento. Las variantes del mismo autor (3B ONNX y 480M GGUF) comparten familia y licencia, pero difieren en tamaño y formato de despliegue.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en embeddings: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- Cobertura lingüística limitada a ruso e inglés; el rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- La instrucción debe aplicarse solo a las consultas; aplicarla también a los documentos altera los embeddings y degrada la recuperación.
- Es necesario usar el mismo perfil (FP32 o Q8) al construir el índice y al consultarlo; mezclar perfiles puede introducir inconsistencias numéricas.
- El perfil Q8 es notablemente más lento en CPU que FP32 (229 ms frente a 67 ms p50), por lo que conviene elegirlo por ahorro de disco o memoria, no por latencia.
- Los benchmarks publicados se limitan a RuBQ y SciFact con subconjuntos congelados de 64 consultas y 512 documentos; no hay evaluación en MTEB completo ni en dominios especializados.
- Riesgo de alucinación no aplica directamente al ser un encoder, pero los embeddings pueden recuperar pasajes semánticamente próximos pero factualmente irrelevantes si el corpus es ruidoso.
- No se documentan sesgos específicos del modelo en la información disponible; al derivar de Qwen3 y entrenarse con datos web, es previsible que herede sesgos de ese corpus.
- La licencia MIT la declara ai-sage para el modelo original en la revisión `2d0c1a92`; conviene revisar `LICENSE` y `THIRD_PARTY_NOTICES.md` del repositorio antes de un uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ai-babai/giga-embeddings-0826-480m-onnx
- Modelo base original: https://huggingface.co/ai-sage/Giga-Embeddings-instruct-480M-0826
- Revisión del checkpoint original: https://huggingface.co/ai-sage/Giga-Embeddings-instruct-480M-0826/tree/2d0c1a92716eef0e5b6972df85b5883eb5b4f57a
- Variante ONNX 3B del mismo autor: https://huggingface.co/ai-babai/giga-embeddings-0826-3b-onnx
- Variante GGUF del mismo autor: https://huggingface.co/ai-babai/giga-embeddings-0826-480m-gguf
- Paper de Giga-Embeddings (Kolodin et al., 2026): https://arxiv.org/abs/2608.23806
- Dataset RuBQ retrieval: https://huggingface.co/datasets/ai-forever/rubq-retrieval
- Dataset SciFact (MTEB): https://huggingface.co/datasets/mteb/scifact
- Manifiesto del repositorio: https://huggingface.co/ai-babai/giga-embeddings-0826-480m-onnx/blob/main/manifest.json
- Sumas SHA-256: https://huggingface.co/ai-babai/giga-embeddings-0826-480m-onnx/blob/main/SHA256SUMS
