# flintglass/PrismEmbed-4B

## Resumen

PrismEmbed-4B es un modelo de embeddings de recuperación densa (dense retrieval) desarrollado por flintglass, un proyecto independiente que publica una pila de modelos orientados a RAG y agentes bajo licencia Apache-2.0. Se construye mediante fine-tuning con LoRA sobre Qwen/Qwen3-Embedding-4B, un transformer decoder de 4.021.774.336 parámetros (4B) con 32K tokens de contexto y soporte para más de 100 idiomas. El modelo resuelve el problema de la recuperación de documentos largos en pipelines RAG, donde los embeddings base suelen degradarse en documentos de 2K a 6K tokens.

La propuesta diferencial es triple: entrenamiento con datos estrictamente permisibles para uso comercial (sin MS MARCO, sin CC-BY-NC ni destilación de APIs propietarias), soporte Matryoshka (MRL) para truncar vectores de 2560d a 1024d, 512d, 256d y 128d sin reentrenar, y una mejora sustancial en recuperación de documentos largos. Según la model card, alcanza un 65,18 % de NDCG@10 en la media de 7 benchmarks zero-shot, superando al modelo base en +2,09 puntos y a BAAI/bge-m3 en +8,28 puntos.

Es relevante ahora porque ofrece una alternativa Apache-2.0 con procedencia comercial limpia para sistemas RAG en producción, con compatibilidad drop-in con SentenceTransformer y llama.cpp, y con cuantizaciones GGUF publicadas en un repositorio separado. El modelo se publicó el 2 de diciembre de 2026 y acumula 21 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3) con pooling de último token, fine-tuning LoRA |
| Parametros totales | 4.021.774.336 (4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K tokens |
| Tipos de cuantizacion | GGUF F16, Q8_0, Q4_K_M (repo separado); BF16 en safetensors |
| Idiomas soportados | Inglés y multilingüe (más de 100 idiomas según el modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-Embedding-4B, un transformer decoder de 4B parámetros con 2560 dimensiones de embedding y 32K de contexto. El fine-tuning se realizó con LoRA de rango r=32, con los adaptadores fusionados limpiamente a BF16 tras el entrenamiento. La función de pérdida combina InfoNCE con all-gather entre GPUs, destilación listwise por KL divergence desde Qwen/Qwen3-Reranker-4B como profesor, y una pérdida Matryoshka aplicada a las dimensiones 2560/1024/512/256/128. Posteriormente se aplicó un model soup WiSE-FT con alpha=0.45 para estabilizar el rendimiento frente al modelo base.

Los datos de entrenamiento proceden de un corpus de contexto largo estrictamente permisible para uso comercial: cero MS MARCO, cero CC-BY-NC y cero destilación de APIs propietarias. Esta decisión de procedencia es una de las innovaciones destacables del modelo, ya que muchos embeddings de recuperación populares arrastran datos con restricciones comerciales. El pooling es de último token, idéntico al del modelo base, lo que garantiza compatibilidad drop-in con SentenceTransformer (prompt_name="query") y con llama.cpp (--pooling last).

## Capacidades

- Generación de embeddings de texto para recuperación densa, con normalización L2 opcional.
- Recuperación multilingüe: evaluación en Mr.TyDi con 11 idiomas y soporte declarado de más de 100 idiomas heredado del modelo base.
- Contexto largo: ventana de 32K tokens, con mejora específica en documentos de 2K a 6K tokens (LongDoc-8K).
- Matryoshka Representation Learning: truncado de vectores a 2560d, 1024d, 512d, 256d y 128d con calidad decreciente pero competitiva.
- Compatibilidad drop-in con SentenceTransformer y llama.cpp (pooling de último token).
- Soporte de cuantización GGUF para inferencia local en CPU y GPU.
- Orientado a RAG: pensado para indexación y búsqueda en bases de datos vectoriales.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso por sí mismo; su función es exclusivamente feature-extraction.

## Casos de uso

- Recuperación en pipelines RAG de documentación técnica: indexar manuales y artículos con el modelo en 2560d o truncado a 512d, reduciendo el uso de RAM en la base vectorial hasta 5 veces sin perder calidad frente al modelo base completo.
- Búsqueda semántica multilingüe: usar el modelo para consultas y documentos en distintos idiomas gracias al soporte de más de 100 lenguas y a los resultados en Mr.TyDi (96,96 % NDCG@10 en la media de 11 idiomas).
- Recuperación de documentos largos: indexar contratos, informes o artículos de 2K a 6K tokens, donde el modelo mejora al base en +15,96 puntos en LongDoc-8K (85,98 % frente a 70,02 %).
- Atención al cliente con base de conocimiento: combinar el modelo con un LLM generativo para recuperar fragmentos relevantes de FAQs y tickets históricos, aprovechando el contexto de 32K para chunks grandes.
- Despliegue en entornos con recursos limitados: usar la cuantización Q4_K_M del repositorio GGUF con llama.cpp u Ollama para servir embeddings en CPU o en GPUs de consumo.
- Sistemas de recomendación de contenido: generar embeddings de artículos y perfiles de usuario para similitud coseno, con truncado a 128d para búsqueda aproximada de baja latencia.
- Deduplicación y clustering de documentos: calcular embeddings normalizados y agrupar por similitud, usando la versión 512d para reducir el coste de almacenamiento.

## Benchmarks y rendimiento

Resultados de recuperación densa zero-shot con corpus completo y NDCG@10 (%), max_length=4096, según la model card:

| Modelo | Params | Dim | Ctx | SciFact | NFCorpus | FiQA | ArguAna | TREC-COVID | BEIR-5 | Mr.TyDi (11L) | LongDoc-8K | All-7 Avg | MRL 512d | MRL 256d | MRL 128d |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BAAI/bge-m3 | 568M | 1024 | 8K | 61,97 | 31,34 | 34,48 | 46,99 | 62,87 | 47,53 | 88,11 | 72,51 | 56,90 | — | 51,05 | 45,39 |
| Qwen3-Embedding-0.6B | 600M | 1024 | 32K | 66,86 | 34,72 | 35,41 | 46,35 | 75,31 | 51,73 | 92,84 | 66,23 | 59,67 | — | 57,03 | 54,49 |
| PrismEmbed-0.6B | 600M | 1024 | 32K | 68,07 | 34,89 | 34,90 | 45,68 | 71,72 | 51,05 | 94,01 | 82,45 | 61,67 | 60,64 | 58,70 | 55,44 |
| Qwen3-Embedding-4B (base) | 4B | 2560 | 32K | 72,73 | 37,29 | 40,27 | 48,37 | 76,49 | 55,03 | 96,47 | 70,02 | 63,09 | 61,35 | 58,98 | 55,76 |
| PrismEmbed-4B | 4B | 2560 | 32K | 73,41 | 37,23 | 39,92 | 47,91 | 74,88 | 54,67 | 96,96 | 85,98 | 65,18 | 63,44 | 61,00 | 57,56 |
| Delta vs base 4B | — | — | — | +0,68 | -0,06 | -0,35 | -0,46 | -1,61 | -0,36 | +0,49 | +15,96 | +2,09 | +2,09 | +2,02 | +1,80 |

Barrido completo Matryoshka en All-7 NDCG@10: 2560d: 65,18 % · 1024d: 64,63 % · 512d: 63,44 % · 256d: 61,00 % · 128d: 57,56 %. Destaca que con 512d el modelo supera al base completo en 2560d (63,44 % frente a 63,09 %) y que con 128d supera a bge-m3 en 1024d (57,56 % frente a 56,90 %).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB solo para pesos (4B × 2 bytes), más overhead de activaciones y contexto; se recomienda al menos 12-16 GB para lotes moderados.
- VRAM en GGUF: Q8_0 en torno a 4,5 GB, Q4_K_M en torno a 2,5-3 GB, F16 en torno a 8 GB.
- GPU recomendadas: A100 40/80 GB o H100 para indexación masiva en BF16; RTX 4090 (24 GB) para inferencia y lotes grandes; RTX 3090/4080 (16-24 GB) para uso individual.
- Cabe en GPU de consumo: sí, con cuantizaciones Q8_0 o Q4_K_M en GPUs de 8 GB o más; en CPU mediante llama.cpp.
- Opciones de despliegue: sentence-transformers (Python), llama.cpp (llama-embedding, llama-server --embedding), Ollama, Text Embeddings Inference (tag text-embeddings-inference), endpoints compatibles.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Params | Dim | Contexto | All-7 NDCG@10 | MRL 512d | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---|---|
| PrismEmbed-4B | 4B | 2560 | 32K | 65,18 | 63,44 | Apache-2.0 | Hugging Face, GGUF |
| Qwen3-Embedding-4B | 4B | 2560 | 32K | 63,09 | 61,35 | Apache-2.0 | Hugging Face |
| Qwen3-Embedding-0.6B | 600M | 1024 | 32K | 59,67 | — | Apache-2.0 | Hugging Face |
| BAAI/bge-m3 | 568M | 1024 | 8K | 56,90 | — | MIT | Hugging Face |
| PrismEmbed-0.6B | 600M | 1024 | 32K | 61,67 | 60,64 | Apache-2.0 | Hugging Face |

La ventaja principal de PrismEmbed-4B frente a Qwen3-Embedding-4B es la recuperación de documentos largos (+15,96 puntos en LongDoc-8K) y la mejora global de +2,09 puntos, con un coste mínimo en algunos benchmarks específicos (FiQA -0,35, TREC-COVID -1,61). Frente a bge-m3, la mejora es de +8,28 puntos globales y de +13,47 en LongDoc-8K, aunque bge-m3 tiene menor tamaño (568M) y licencia MIT.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para chat, razonamiento, código ni tool calling; solo produce embeddings.
- Riesgo de sesgo heredado del corpus de entrenamiento y del modelo base Qwen3, no evaluado en la model card.
- El rendimiento en idiomas distintos del inglés y de los 11 evaluados en Mr.TyDi no está verificado empíricamente.
- En TREC-COVID pierde 1,61 puntos frente al base; en FiQA y ArguAna también retrocede ligeramente, por lo que en dominios biomédicos o argumentativos conviene validar antes de sustituir el base.
- La licencia Apache-2.0 permite uso comercial, pero la model card no detalla la composición exacta del corpus de entrenamiento más allá de declarar ausencia de MS MARCO, CC-BY-NC y destilación de APIs propietarias.
- El truncado Matryoshka degrada la calidad de forma progresiva: a 128d se pierden 7,62 puntos frente a 2560d.
- El modelo se publicó en diciembre de 2026 y tiene 21 descargas y 0 likes, por lo que la validación comunitaria es todavía muy limitada.
- No se han publicado latencias ni throughput en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismEmbed-4B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismEmbed-4B-GGUF
- Colección Flintglass Prism Open Agent and RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-4B
- Modelo profesor (reranker): https://huggingface.co/Qwen/Qwen3-Reranker-4B
- Modelo relacionado PrismEmbed-0.6B: https://huggingface.co/flintglass/PrismEmbed-0.6B
- Modelo relacionado PrismVerify-4B: https://huggingface.co/flintglass/PrismVerify-4B
- Modelo relacionado PrismParse-4B: https://huggingface.co/flintglass/PrismParse-4B
