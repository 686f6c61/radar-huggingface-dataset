# flintglass/PrismEmbed-0.6B

## Resumen

PrismEmbed-0.6B es un modelo de embeddings de texto desarrollado por flintglass, construido mediante fine-tuning del modelo Apache-2.0 Qwen/Qwen3-Embedding-0.6B. Su proposito es servir como encoder denso para recuperacion de informacion (RAG) con soporte de contexto largo (32K tokens), mas de 100 idiomas y dimensiones Matryoshka (MRL) que permiten truncar el vector de 1024 a 512, 256 o 128 dimensiones manteniendo buena calidad de recuperacion.

El modelo se entrena con InfoNCE multi-GPU y destilacion listwise desde Qwen/Qwen3-Reranker-4B sobre 50.000 grupos de contexto largo (300.000 pares) estrictamente permisivos, sin MS MARCO ni datos con licencias no comerciales. Segun la model card, supera al modelo base en +2,00 puntos de media NDCG@10 en siete benchmarks de recuperacion zero-shot, con una mejora especialmente marcada en documentos largos (LongDoc-8K: 82,45% frente a 66,23% del base).

Con 595.776.512 parametros y un repositorio de 1,2 GB, es un modelo de tamano contenido que puede desplegarse en GPU de consumo y en CPU mediante cuantizaciones GGUF. Es relevante para equipos que necesitan un encoder de recuperacion comercialmente seguro, con contexto largo y compatible de forma directa con el ecosistema sentence-transformers y llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-Embedding-0.6B), pooling de ultimo token, salida densa normalizada |
| Parametros totales | 595.776.512 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K tokens |
| Tipos de cuantizacion | safetensors (FP32/BF16 segun repo), GGUF F16, Q8_0 y Q4_K_M |
| Idiomas soportados | en y multilingue (mas de 100 idiomas segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors; GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-Embedding-0.6B, un transformer decoder-only adaptado a embeddings con pooling de ultimo token y prompts de tarea (por ejemplo, `prompt_name="query"`). Sobre esa base, flintglass aplica un entrenamiento con InfoNCE con todos los negativos recolectados entre GPUs (cross-GPU all-gathered InfoNCE), combinado con destilacion KL listwise desde Qwen/Qwen3-Reranker-4B, que actua como teacher. El corpus de entrenamiento son 50.000 grupos de contexto largo (300.000 pares) de procedencia permisiva, sin MS MARCO, sin CC-BY-NC y sin destilacion de APIs propietarias.

Se incorpora una perdida Matryoshka (MRL) que entrena las dimensiones 1024, 512, 256 y 128 de forma anidada, de modo que los prefijos del vector conservan calidad de recuperacion. Ademas, se aplica un model soup WiSE-FT con alpha=0.85 para combinar los pesos ajustados con los originales y preservar capacidades del modelo base. El resultado es un encoder compatible de forma directa con sentence-transformers y con `llama.cpp --pooling last`.

## Capacidades

- Generacion de embeddings de texto para recuperacion densa (dense retrieval) y busqueda semantica.
- Soporte de contexto largo de hasta 32K tokens, adecuado para documentos extensos.
- Dimensiones Matryoshka: vectores de 1024, 512, 256 y 128 dimensiones con degradacion controlada.
- Capacidades multilingues (mas de 100 idiomas segun la model card), con evaluacion reportada en Mr.TyDi de 11 idiomas.
- Soporte de prompts de tarea para consultas (`prompt_name="query"`).
- Compatibilidad directa con sentence-transformers y con el formato de pooling de Qwen3-Embedding.
- Soporte de inferencia local via llama.cpp y Ollama mediante GGUF.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso por si mismo.
- No dispone de capacidades de vision ni audio.

## Casos de uso

- RAG sobre documentacion tecnica extensa: el contexto de 32K tokens y la mejora en LongDoc-8K permiten indexar fragmentos largos sin trocear en exceso, reduciendo la perdida de contexto en la recuperacion.
- Busqueda semantica multilingue: con soporte de mas de 100 idiomas, se puede usar para recuperar documentos en un idioma desde consultas en otro dentro de un mismo indice.
- Indices vectoriales con presupuesto de memoria ajustado: el truncado MRL a 256d o 128d reduce el tamano del indice entre 4x y 8x con una caida de calidad medida (58,70% y 55,44% de NDCG@10 medio en All-7).
- Atencion al cliente con base de conocimiento: recuperacion de articulos y respuestas frecuentes en conversaciones multi-turno, usando el encoder para seleccionar contexto antes de pasarlo a un LLM generativo.
- Busqueda en corpus cientifico y biomedico: los resultados en SciFact (68,07%) y NFCorpus (34,89%) lo hacen adecuado para recuperacion de literatura, combinado con un reranker como PrismRerank-0.6B.
- Despliegue en entornos sin GPU: las cuantizaciones GGUF F16, Q8_0 y Q4_K_M permiten ejecutar el encoder en CPU con llama.cpp u Ollama para pipelines de indexacion por lotes.
- Deduplicacion y clustering de documentos: los embeddings normalizados sirven para agrupar documentos similares y detectar duplicados en grandes colecciones.

## Benchmarks y rendimiento

Resultados de recuperacion densa zero-shot con NDCG@10 sobre corpus completo (max_length=4096), segun la model card:

| Modelo | Params | Dim | Ctx | SciFact | NFCorpus | FiQA | ArguAna | TREC-COVID | BEIR-5 | Mr.TyDi (11L) | LongDoc-8K | All-7 Avg | MRL 256d | MRL 128d |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| all-MiniLM-L6-v2 | 22M | 384 | 512 | 62,30 | 29,47 | 28,77 | 35,70 | 50,77 | 41,40 | 23,76 | 59,98 | 41,54 | 39,85 | 37,05 |
| BAAI/bge-m3 | 568M | 1024 | 8K | 61,97 | 31,34 | 34,48 | 46,99 | 62,87 | 47,53 | 88,11 | 72,51 | 56,90 | 51,05 | 45,39 |
| Qwen/Qwen3-Embedding-0.6B (base) | 600M | 1024 | 32K | 66,86 | 34,72 | 35,41 | 46,35 | 75,31 | 51,73 | 92,84 | 66,23 | 59,67 | 57,03 | 54,49 |
| flintglass/PrismEmbed-0.6B | 600M | 1024 | 32K | 68,07 | 34,89 | 34,90 | 45,68 | 71,72 | 51,05 | 94,01 | 82,45 | 61,67 | 58,70 | 55,44 |

Barrido Matryoshka completo (All-7 NDCG@10): 1024d: 61,67% · 512d: 60,64% · 256d: 58,70% · 128d: 55,44%.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1,2 GB de pesos mas overhead de activaciones; en la practica cabe en GPU con 4 GB o mas.
- VRAM estimada en GGUF Q8_0: alrededor de 0,6-0,7 GB; en Q4_K_M: alrededor de 0,4 GB.
- GPU recomendadas: cualquier GPU moderna con al menos 4-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, A100, H100). Para indexacion a gran escala, A100/H100 permiten mayor throughput por lote.
- Cabe en GPU de consumo: si, en practicamente todas las GPU dedicadas actuales e incluso en iGPU con cuantizacion Q4_K_M.
- Opciones de despliegue: sentence-transformers, Text Embeddings Inference (TEI), llama.cpp (`llama-embedding`, `llama-server --embedding`), Ollama mediante GGUF, y endpoints compatibles.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Params | Dim | Contexto | All-7 NDCG@10 | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| flintglass/PrismEmbed-0.6B | 600M | 1024 (MRL 128-1024) | 32K | 61,67% | apache-2.0 | Hugging Face, GGUF |
| Qwen/Qwen3-Embedding-0.6B | 600M | 1024 | 32K | 59,67% | apache-2.0 | Hugging Face |
| BAAI/bge-m3 | 568M | 1024 | 8K | 56,90% | MIT | Hugging Face |
| all-MiniLM-L6-v2 | 22M | 384 | 512 | 41,54% | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo no es generativo: solo produce embeddings; no responde preguntas ni ejecuta tareas de agente por si mismo.
- Riesgo de sesgo heredado del corpus de entrenamiento y del modelo base Qwen3-Embedding-0.6B; no se documentan analisis de sesgo especificos.
- Como encoder de recuperacion, puede devolver documentos semanticamente proximos pero factualmente irrelevantes; se recomienda combinar con un reranker (por ejemplo, PrismRerank-0.6B) en produccion.
- El truncado MRL a 128d reduce la calidad de recuperacion (55,44% frente a 61,67% en 1024d); conviene validar el umbral segun el caso de uso.
- La evaluacion reportada es zero-shot sobre siete benchmarks; el rendimiento en dominios muy especializados (juridico, medico, codigo) no esta documentado.
- El modelo tiene muy pocas descargas (21) y ninguna valoracion en el momento de la consulta, por lo que la validacion independiente es limitada.
- La licencia Apache-2.0 permite uso comercial, pero el autor declara que el corpus de entrenamiento es permisivo; no se aporta auditoria detallada de las fuentes.
- El contexto maximo de 32K implica coste cuadratico en atencion; para documentos muy largos conviene trocear y agregar resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismEmbed-0.6B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismEmbed-0.6B-GGUF
- Reranker asociado: https://huggingface.co/flintglass/PrismRerank-0.6B
- Coleccion Flintglass Prism Open Agent and RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Teacher (reranker): https://huggingface.co/Qwen/Qwen3-Reranker-4B
