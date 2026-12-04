# flintglass/PrismEmbed-Large

## Resumen

PrismEmbed-Large es un modelo de embeddings bi-encoder de 395 millones de parámetros desarrollado por flintglass, construido sobre el backbone `answerdotai/ModernBERT-large`. Su propósito es generar representaciones vectoriales densas para búsqueda semántica y recuperación aumentada por generación (RAG), con una ventana de contexto nativa de 8.192 tokens y dimensiones Matryoshka truncables a 1024, 512, 256 y 128. Su rasgo diferencial es que se ha entrenado sin usar el corpus MS MARCO, lo que el autor presenta como una garantía de seguridad comercial completa bajo licencia Apache-2.0.

El modelo está diseñado como un reemplazo directo en una línea para `sentence-transformers` y `onnxruntime`, sin prefijos de prompt obligatorios ni plantillas de instrucción. Incluye exportaciones ONNX pregeneradas en FP32 e INT8, lo que facilita su despliegue en CPU. Está orientado a inglés y compite directamente con embeddings de mayor tamaño como `BAAI/bge-m3` (568M) y `Qwen/Qwen3-Embedding-0.6B` (600M) en tareas de recuperación densa.

La relevancia actual del modelo reside en su propuesta de equilibrio entre tamaño, contexto largo y limpieza de licencia de los datos de entrenamiento, un aspecto cada vez más vigilado en entornos corporativos que necesitan demostrar procedencia lícita de los datasets usados en sus pipelines de recuperación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-large), bi-encoder con mean pooling y normalización L2 |
| Parametros totales | 394.781.696 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (RoPE nativo) |
| Tipos de cuantizacion | FP32, INT8 per-channel QUInt8 (ONNX); pesos PyTorch en safetensors |
| Idiomas soportados | Inglés (english-first) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 e INT8) |

## Arquitectura y entrenamiento

El modelo emplea un encoder ModernBERT-large con atención bidireccional, positional encoding rotatorio (RoPE) que permite extrapolar a 8.192 tokens, y una cabeza de embedding con mean pooling seguida de normalización L2. La dimensión de salida es 1024, con truncamiento Matryoshka a 512, 256 y 128 sin necesidad de reentrenar. No requiere prefijos de prompt, lo que simplifica su integración en pipelines existentes.

El entrenamiento se realizó en dos etapas. La primera consistió en preentrenamiento contrastivo bidireccional con InfoNCE simétrico y pérdida Matryoshka multiescala sobre 580.710 pares, durante 2 épocas, usando exclusivamente datasets Apache-2.0, MIT y CC-BY-4.0 (`allenai/gooaq` 350K, `qiaojin/PubMedQA` 115.6K, `miracl/miracl` 74.8K en 16 idiomas, `mr-tydi` 18.2K, `ServiceNow/repliqa` 13.7K y `Shitao/MLDR` 8.5K). La segunda etapa aplicó InfoNCE con negativos duros y destilación KL desde un teacher cross-encoder `Qwen/Qwen3-Reranker-4B` sobre 105.558 grupos de 8 documentos, en contextos de 1.024 a 8.192 tokens y para todos los prefijos Matryoshka. El autor declara deduplicación SHA-256 estricta contra los siete benchmarks de evaluación para evitar fuga de datos.

## Capacidades

- Generación de embeddings de frases y documentos para similitud semántica y recuperación densa.
- Recuperación de contexto largo: ventana nativa de 8.192 tokens, útil para documentos extensos y pasajes multi-párrafo.
- Dimensiones Matryoshka truncables (1024/512/256/128) que permiten reducir el tamaño de los índices vectoriales sin reentrenar.
- Sin prefijos de prompt: funciona como drop-in en `sentence-transformers` sin plantillas de instrucción.
- Exportación ONNX FP32 e INT8 con paridad coseno de 1.0000 y 0.9958 respectivamente frente a PyTorch.
- Compatible con Text Embeddings Inference (TEI) y endpoints de Hugging Face.
- Soporte de búsqueda multilingüe limitado: el modelo es english-first, aunque parte de los datos de entrenamiento incluyen colecciones multilingües (MIRACL, Mr.TyDi, MLDR).
- No soporta tool calling, agentes, visión ni audio: es un modelo puramente de extracción de características.

## Casos de uso

- RAG sobre documentación técnica extensa: con 8.192 tokens de contexto puede indexar secciones completas de manuales o papers sin trocear en pasajes pequeños, reduciendo la pérdida de contexto en la recuperación.
- Búsqueda semántica en bases de conocimiento corporativas: el truncamiento Matryoshka a 128 dimensiones permite índices vectoriales 8 veces más pequeños que con 1024 dimensiones, abaratando el almacenamiento y la latencia de búsqueda en producción.
- Deduplicación y clustering de documentos: la similitud coseno sobre embeddings normalizados permite agrupar documentos casi idénticos en corpus grandes con un coste de inferencia moderado.
- Moderación y filtrado de contenido: comparación semántica de textos entrantes contra catálogos de referencia para detectar duplicados o contenido similar.
- Segunda etapa de reranking ligero: combinado con un reranker cross-encoder como `PrismRerank-Large`, el bi-encoder actúa como primera etapa de recuperación rápida sobre millones de documentos.
- Despliegue en CPU sin GPU: las exportaciones ONNX INT8 (1.317 MB) permiten servir el modelo en entornos sin acelerador, con latencia declarada de 531 ms por pasaje de 256 tokens a 4 hilos.
- Búsqueda en corpus científicos y biomédicos: el modelo rinde especialmente bien en SciFact (62,97 NDCG@10), lo que lo hace adecuado para recuperación de literatura científica.

## Benchmarks y rendimiento

Resultados NDCG@10 en recuperación densa zero-shot sobre corpus completo, según la model card del autor:

| Modelo | Parametros | Dim | Ctx max | SciFact | NFCorpus | FiQA | ArguAna | TREC-COVID | BEIR-5 Avg | Mr.TyDi | LongDoc-8K | All-7 Avg | MRL 128d |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| all-MiniLM-L6-v2 | 22M | 384 | 256 | 62,30 | 29,47 | 28,77 | 35,70 | 50,77 | 41,40 | 23,76 | 59,98 | 41,54 | 37,05 |
| multilingual-e5-small | 118M | 384 | 512 | 64,84 | 31,03 | 28,32 | 29,86 | 64,63 | 43,74 | 96,89 | 62,72 | 54,04 | 44,04 |
| BAAI/bge-m3 | 568M | 1024 | 8.192 | 61,97 | 31,45 | 32,83 | 39,44 | 62,87 | 45,71 | 97,26 | 72,51 | 56,90 | 45,39 |
| Qwen3-Embedding-0.6B | 600M | 1024 | 32K | 66,86 | 34,72 | 35,41 | 46,35 | 75,31 | 51,73 | 92,84 | 66,23 | 59,67 | 54,49 |
| PrismEmbed-Small | 140M | 384 | 8.192 | 52,42 | 21,56 | 20,79 | 34,00 | 56,07 | 36,97 | 89,99 | 70,72 | 49,36 | 46,51 |
| PrismEmbed-Multilingual | 307M | 768 | 8.192 | 57,07 | 27,55 | 23,38 | 35,73 | 63,50 | 41,45 | 91,57 | 75,54 | 53,48 | 48,19 |
| **PrismEmbed-Large** | **395M** | **1024** | **8.192** | **62,97** | **25,59** | **28,15** | **37,13** | **61,68** | **43,10** | **76,84** | **70,79** | **51,88** | **48,33** |

El modelo destaca en SciFact (mejor que bge-m3), en BEIR-5 frente a all-MiniLM-L6-v2 (43,10 vs 41,40) y en LongDoc-8K frente a Qwen3-Embedding-0.6B (70,79 vs 66,23). En Mr.TyDi queda por debajo de los modelos multilingües, coherente con su enfoque english-first. En la métrica Matryoshka a 128 dimensiones alcanza 48,33, superando a bge-m3 (45,39) y all-MiniLM-L6-v2 (37,05).

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,6 GB de pesos más activaciones; en la práctica cabe holgadamente en GPUs consumer de 8 GB.
- VRAM estimada en INT8 ONNX: alrededor de 1,3 GB, ejecutable en CPU sin GPU.
- GPU recomendadas: RTX 4090, A100, H100 para alto throughput en batch; cualquier GPU con 8 GB o más para uso individual.
- Cabe en GPU consumer: sí, en modelos como RTX 3060, RTX 4060, RTX 4090 y superiores.
- Opciones de despliegue: `sentence-transformers`, `onnxruntime`, Text Embeddings Inference (TEI), endpoints de Hugging Face, `transformers` con `AutoModel`.
- Latencia declarada: 531 ms por pasaje de 256 tokens en CPU con 4 hilos usando ONNX INT8. Throughput en GPU no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Dim | Ctx max | All-7 Avg | MRL 128d | Licencia | MS MARCO |
|---|---:|---:|---:|---:|---:|---|---|
| PrismEmbed-Large | 395M | 1024 | 8.192 | 51,88 | 48,33 | Apache-2.0 | No |
| BAAI/bge-m3 | 568M | 1024 | 8.192 | 56,90 | 45,39 | MIT | Sí |
| Qwen3-Embedding-0.6B | 600M | 1024 | 32K | 59,67 | 54,49 | Apache-2.0 | Mixto |
| multilingual-e5-small | 118M | 384 | 512 | 54,04 | 44,04 | MIT | Mixto |

PrismEmbed-Large ofrece un promedio All-7 inferior a bge-m3 y Qwen3-Embedding-0.6B, pero con menor número de parámetros y sin MS MARCO. Su ventaja se concentra en SciFact y en la métrica Matryoshka a 128 dimensiones, donde supera a bge-m3. Para cargas multilingües, los modelos de la familia PrismEmbed-Multilingual o bge-m3 son más adecuados.

## Limitaciones y advertencias

- Modelo english-first: el rendimiento en recuperación multilingüe (Mr.TyDi 76,84) es notablemente inferior al de modelos específicamente multilingües.
- Riesgo de alucinación no aplica directamente al ser un modelo de embeddings, pero la recuperación puede devolver pasajes semánticamente próximos pero factualmente irrelevantes en dominios muy especializados.
- Sesgos potenciales heredados de los datasets de entrenamiento (GooQA, PubMedQA, MIRACL, Mr.TyDi, etc.), no evaluados explícitamente en la model card.
- Aunque la licencia es Apache-2.0 y el autor declara ausencia de MS MARCO, la verificación independiente de la procedencia de todos los datasets no está disponible en la información proporcionada.
- El truncamiento Matryoshka a 128 dimensiones reduce la precisión frente a 1024; conviene validar la pérdida en el dominio concreto antes de adoptarlo en producción.
- Sin soporte de tool calling, agentes ni modalidades adicionales: es exclusivamente un extractor de características.
- El modelo es reciente (creado en noviembre de 2026) y cuenta con muy pocas descargas y likes, por lo que la validación comunitaria es todavía escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismEmbed-Large
- Demo en CPU (ONNX INT8 + Matryoshka Explorer): https://huggingface.co/spaces/flintglass/PrismEmbed-Demo
- PrismEmbed-Multilingual: https://huggingface.co/flintglass/PrismEmbed-Multilingual
- PrismEmbed-Small: https://huggingface.co/flintglass/PrismEmbed-Small
- PrismRerank-Large: https://huggingface.co/flintglass/PrismRerank-Large
- PrismRerank-Multilingual: https://huggingface.co/flintglass/PrismRerank-Multilingual
- PrismRerank-Small: https://huggingface.co/flintglass/PrismRerank-Small
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
