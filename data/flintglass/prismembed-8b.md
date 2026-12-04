# flintglass/PrismEmbed-8B

## Resumen

PrismEmbed-8B es un modelo de embeddings densos desarrollado por flintglass, un fine-tune del modelo Apache-2.0 Qwen/Qwen3-Embedding-8B. Su propósito es la generación de representaciones vectoriales para recuperación de información (retrieval), RAG y búsqueda semántica, con un enfoque explícito en contextos largos (32K tokens), multilingüismo (más de 100 idiomas) y compresión Matryoshka (MRL) hasta 128 dimensiones. Cuenta con 7.567 millones de parámetros y una dimensión de salida nativa de 4096.

La propuesta diferencial del modelo es su corpus de entrenamiento: declara cero uso de MS MARCO, cero licencias CC-BY-NC y cero destilación de modelos propietarios, lo que lo posiciona como una alternativa "commercial-safe" para pipelines de producción. Sobre el modelo base, el autor reporta una mejora de +3,33 puntos en NDCG@10 en el promedio de siete benchmarks, con un salto especialmente pronunciado en recuperación de documentos largos (LongDoc-8K: de 65,97% a 89,21%).

El modelo se publica bajo licencia Apache-2.0, con pesos en safetensors y cuantizaciones GGUF disponibles en un repositorio separado. Está integrado en la librería sentence-transformers y es compatible con Text Embeddings Inference (TEI) y endpoints de Hugging Face. Su relevancia actual radica en que combina contexto largo, multilingüismo y compresión de índice agresiva sin sacrificar calidad de recuperación, un perfil poco común en la categoría de embeddings de 8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-Embedding-8B), pooling de último token + normalización L2 |
| Parametros totales | 7.567.295.488 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens |
| Tipos de cuantizacion | GGUF F16, Q8_0, Q4_K_M (repositorio separado); safetensors en precisión completa |
| Idiomas soportados | Inglés y multilingüe (más de 100 idiomas según la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors; GGUF en flintglass/PrismEmbed-8B-GGUF |
| Dimension de salida | 4096 (truncable vía MRL a 2048, 1024, 512, 256 y 128) |
| Libreria | sentence-transformers |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-Embedding-8B, un transformer denso de 8B parámetros con contexto de 32K y dimensión de embedding de 4096. Sobre esa base se aplica un fine-tune con LoRA de rango 32 en configuración DDP (Distributed Data Parallel), con alineación del prefijo de instrucción oficial del modelo base. La función de pérdida combina InfoNCE con All-Gather entre GPUs y destilación listwise por KL desde el profesor Qwen/Qwen3-Reranker-4B, también Apache-2.0. Se entrena con MRL (Matryoshka Representation Learning) a seis escalas simultáneas: 4096, 2048, 1024, 512, 256 y 128 dimensiones.

El corpus de entrenamiento se describe como estrictamente permisivo y comercialmente seguro, con grupos de contexto largo y multilingües, sin MS MARCO, sin datos CC-BY-NC y sin destilación de modelos propietarios. Tras el entrenamiento se aplica un model soup WiSE-FT con alpha=0.50, que interpola los pesos del modelo ajustado con los del base para preservar capacidades generales. La evaluación reportada usa pooling de último token con normalización L2 y max_length=4096.

## Capacidades

- Generación de embeddings densos para retrieval, con dimensión nativa de 4096 y truncamiento MRL hasta 128 dimensiones.
- Recuperación de documentos largos: contexto de 32K tokens y mejora reportada de +23,24 puntos en LongDoc-8K respecto al base.
- Multilingüismo: evaluación en Mr.TyDi con 11 idiomas y declaración de soporte para más de 100 idiomas.
- Compresión de índice: vectores de 256d y 512d superan al modelo base completo de 4096d en el promedio All-7, lo que permite reducir RAM de bases vectoriales entre 8x y 16x.
- Alineación de prefijos de instrucción: soporta `prompt_name="query"` en sentence-transformers para distinguir consultas de documentos.
- Compatibilidad con Text Embeddings Inference y endpoints de Hugging Face para despliegue como servicio.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso por sí mismo; su función es exclusivamente feature-extraction.

## Casos de uso

- RAG sobre documentación técnica extensa: con 32K tokens de contexto y la mejora en LongDoc-8K, el modelo puede indexar manuales, contratos o artículos completos sin chunking agresivo, reduciendo la pérdida de contexto en la recuperación.
- Búsqueda semántica multilingüe: el rendimiento en Mr.TyDi (97,59% NDCG@10 en 11 idiomas) lo hace adecuado para catálogos o bases de conocimiento con contenido en varios idiomas y consultas cruzadas entre lenguas.
- Reducción de costes de infraestructura vectorial: truncando a 256d o 512d se obtienen índices 8x-16x más pequeños que mantienen o superan la calidad del base a 4096d, lo que permite desplegar en memoria más limitada o servir más tenants por nodo.
- Deduplicación y clustering de documentos a gran escala: los embeddings normalizados permiten similitud coseno directa para agrupar noticias, tickets o registros duplicados en pipelines batch.
- Filtrado previo en sistemas de recomendación de contenido: embeddings de ítems y consultas de usuario para recuperación candidate-generation antes de un reranker.
- Búsqueda en bases de código o documentación de API: el contexto largo permite embeber archivos o módulos completos en lugar de fragmentos, útil para asistentes de desarrollo que necesitan localizar implementaciones relevantes.
- Cumplimiento y auditoría documental: la licencia Apache-2.0 y el corpus sin MS MARCO ni CC-BY-NC facilitan el uso en entornos corporativos con requisitos estrictos de procedencia de datos.

## Benchmarks y rendimiento

Evaluación zero-shot con pooling de último token y normalización L2, max_length=4096, NDCG@10 en porcentaje.

| Modelo | Dim | Ctx | SciFact | NFCorpus | FiQA | ArguAna | TREC-COVID | BEIR-5 Avg | Mr.TyDi (11L) | LongDoc-8K | All-7 Avg |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BAAI/bge-m3 | 1024 | 8K | 63,36 | 31,34 | 40,31 | 48,03 | 55,28 | 47,66 | 93,78 | 66,22 | 56,90 |
| PrismEmbed-0.6B | 1024 | 32K | 68,07 | 34,48 | 36,12 | 47,09 | 69,51 | 51,05 | 94,01 | 82,45 | 61,67 |
| Qwen3-Embedding-8B (base) | 4096 | 32K | 74,01 | 37,04 | 40,73 | 49,30 | 75,25 | 55,27 | 97,32 | 65,97 | 62,80 |
| PrismEmbed-4B | 2560 | 32K | 74,54 | 37,55 | 39,67 | 46,66 | 74,93 | 54,67 | 96,96 | 85,98 | 65,18 |
| PrismEmbed-8B | 4096 | 32K | 74,05 | 37,33 | 40,65 | 48,90 | 75,16 | 55,22 | 97,59 | 89,21 | 66,13 |

Rendimiento MRL por dimensión truncada (All-7 Avg NDCG@10):

| Dimension | Compresion | Base 8B | PrismEmbed-8B | Delta |
|---:|---:|---:|---:|---:|
| 4096d | 1x | 62,80% | 66,13% | +3,33 |
| 2048d | 2x | 62,81% | 65,92% | +3,11 |
| 1024d | 4x | 62,17% | 65,22% | +3,05 |
| 512d | 8x | 61,43% | 64,51% | +3,08 |
| 256d | 16x | 60,11% | 63,09% | +2,98 |
| 128d | 32x | 57,61% | 59,82% | +2,21 |

## Requisitos de hardware

- VRAM para inferencia en precisión completa (fp16/bf16): aproximadamente 15-16 GB solo para pesos, más overhead de activaciones y contexto; se recomienda GPU de 24 GB o superior.
- Cuantización Q8_0 (GGUF): en torno a 8-9 GB de VRAM, viable en RTX 4090 (24 GB) con margen amplio.
- Cuantización Q4_K_M (GGUF): aproximadamente 4,5-5 GB, ejecutable en GPUs consumer de 8 GB como RTX 3060/4060, con posible penalización de calidad en retrieval no cuantificada en la model card.
- GPUs recomendadas para producción: A100 40/80 GB, H100, L40S para despliegue con TEI y batching concurrente; RTX 4090 o A6000 para entornos de desarrollo y volúmenes moderados.
- Opciones de despliegue: sentence-transformers (referencia), Text Embeddings Inference (TEI), llama.cpp/Ollama vía los GGUF publicados, y endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del backend, la longitud de secuencia y el tamaño de batch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dim | All-7 Avg | Licencia | Formato |
|---|---:|---:|---:|---:|---|---|
| PrismEmbed-8B | 7,57B | 32K | 4096 (MRL a 128) | 66,13% | Apache-2.0 | safetensors, GGUF |
| Qwen3-Embedding-8B | 7,57B | 32K | 4096 | 62,80% | Apache-2.0 | safetensors |
| PrismEmbed-4B | ~4B | 32K | 2560 | 65,18% | Apache-2.0 | safetensors |
| BAAI/bge-m3 | ~568M | 8K | 1024 | 56,90% | MIT | safetensors |

PrismEmbed-8B mejora al base Qwen3-Embedding-8B en el promedio de siete benchmarks (+3,33 puntos) manteniendo un rendimiento prácticamente idéntico en BEIR-5 zero-shot. Frente a bge-m3, la ventaja es de +9,23 puntos en el promedio All-7, aunque bge-m3 es mucho más ligero y barato de servir. PrismEmbed-4B queda a 0,95 puntos del 8B con la mitad de parámetros, lo que lo convierte en una alternativa de coste interesante.

## Limitaciones y advertencias

- Modelo exclusivamente de embeddings: no genera texto ni soporta razonamiento, tool calling o agentes; no debe evaluarse como un LLM.
- Los benchmarks son autoinformados por el autor y no se ha verificado de forma independiente en la información disponible; conviene replicar la evaluación en el dominio propio antes de adoptarlo.
- El rendimiento en BEIR-5 zero-shot es prácticamente idéntico al base (55,22% frente a 55,27%), con ligeras caídas en FiQA, ArguAna y TREC-COVID; la mejora se concentra en documentos largos y multilingüismo.
- Riesgo de sesgo heredado del corpus de entrenamiento y del modelo base Qwen3-Embedding-8B, no caracterizado en la model card.
- La evaluación reportada usa max_length=4096, no el máximo de 32K; el rendimiento real a contextos muy largos no está cuantificado.
- La declaración de "más de 100 idiomas" no se acompaña de evaluación por idioma más allá de los 11 de Mr.TyDi.
- La cuantización GGUF Q4_K_M puede degradar la calidad de retrieval; no hay métricas publicadas para las versiones cuantizadas.
- Aunque la licencia Apache-2.0 permite uso comercial, la procedencia del corpus de entrenamiento es una declaración del autor no auditada de forma independiente.
- El modelo tiene muy poca tracción (21 descargas, 0 likes en el momento de la ficha) y fue creado en diciembre de 2026; la comunidad y el soporte son mínimos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismEmbed-8B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismEmbed-8B-GGUF
- Modelo hermano 0.6B: https://huggingface.co/flintglass/PrismEmbed-0.6B
- Modelo hermano 4B: https://huggingface.co/flintglass/PrismEmbed-4B
- Colección Flintglass Prism Open Agent and RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-8B
- Modelo profesor (reranker): https://huggingface.co/Qwen/Qwen3-Reranker-4B
- Modelo comparativo bge-m3: https://huggingface.co/BAAI/bge-m3
