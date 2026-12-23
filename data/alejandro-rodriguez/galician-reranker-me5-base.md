# alejandro-rodriguez/galician-reranker-me5-base

## Resumen

`galician-reranker-me5-base` es un cross-encoder de reordenamiento (reranker) especializado en gallego para texto legal y administrativo, desarrollado por Alejandro Rodríguez. Se obtiene por ajuste fino (destilación) de `intfloat/multilingual-e5-base` (278 millones de parámetros) y recibe como entrada un par pregunta-pasaje, devolviendo una puntuación de relevancia entre 0 y 1. Su función es reordenar el top 10 de un recuperador de primera etapa (BM25 o un retriever multilingüe general) antes de pasar los resultados a un generador o lector.

El modelo se destila a partir de `BAAI/bge-reranker-v2-m3` (568 millones de parámetros) sobre preguntas en gallego relativas al Diario Oficial de Galicia (DOG), dos boletines provinciales y debates del Parlamento de Galicia, además de pares legales y administrativos traducidos automáticamente desde el español. En una GPU L4 reordena los 9.170 pares de test en 28 segundos, frente a los 77 segundos del modelo profesor.

Su relevancia actual radica en cubrir el vacío de rerankers específicos para gallego en el dominio administrativo con una licencia permisiva (MIT) y un tamaño que cabe holgadamente en GPU de consumo, aunque el propio autor advierte que las ventajas frente a alternativas multilingües no son estadísticamente significativas y que no aporta mejora sobre un retriever denso en gallego.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en transformer XLM-RoBERTa (fine-tune de `intfloat/multilingual-e5-base`) |
| Parámetros totales | 278.044.417 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (pregunta y pasaje concatenados, con truncado) |
| Tipos de cuantización | no disponible (pesos en safetensors; admite cuantización estándar de transformers) |
| Idiomas soportados | gallego (gl) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un cross-encoder de 278 millones de parámetros construido sobre `intfloat/multilingual-e5-base`, una arquitectura XLM-RoBERTa. A diferencia de un bi-encoder, procesa conjuntamente la pregunta y el pasaje, produciendo un logit que se transforma en puntuación de relevancia mediante una función sigmoide configurada en `config_sentence_transformers.json`. No requiere prefijos ni instrucciones especiales y trunca la concatenación pregunta-pasaje a 512 tokens.

El entrenamiento consistió en destilación desde `BAAI/bge-reranker-v2-m3` utilizando preguntas en gallego sobre el DOG, boletines provinciales y debates parlamentarios, junto con pares legales y administrativos traducidos automáticamente del español. Los conjuntos de datos citados son `SINAI/ALIA-es-legal-administrative-triplets` y `proxectonos/corpus_dominio_legal_administrativo_tmp`. No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Reordenamiento de pasajes: dada una pregunta y una lista de candidatos, devuelve puntuaciones de relevancia entre 0 y 1 y reordena los resultados.
- Puntuación de pares pregunta-pasaje mediante `model.predict` o `model.rank` de la librería `sentence-transformers`.
- Especialización en dominio legal y administrativo en gallego (DOG, boletines provinciales, Parlamento de Galicia).
- Integración con pipelines RAG de dos etapas: recuperador de primera etapa (BM25 o denso) seguido de reranking.
- Compatibilidad con Text Embeddings Inference (TEI) y endpoints compatibles, según las etiquetas del repositorio.
- Sin modo de razonamiento explícito ni etiquetas think.
- No dispone de capacidades de generación de texto, visión, audio ni tool calling: es exclusivamente un modelo de ranking.

## Casos de uso

- Búsqueda documental en el Diario Oficial de Galicia: reordenar los 10 primeros resultados de BM25 sobre un corpus de resoluciones y anuncios para que las consultas ciudadanas sobre plazos, ayudas o requisitos devuelvan primero los fragmentos pertinentes.
- Asistentes de atención al ciudadano en gallego: como segunda etapa de un sistema RAG que responde preguntas sobre trámites administrativos, mejorando la precisión de las citas legales antes de que el generador redacte la respuesta.
- Recuperación aumentada en sistemas jurídicos internos: priorizar pasajes relevantes de boletines provinciales y debates parlamentarios para abogados o gestores que consultan normativa autonómica.
- Evaluación de recuperadores: usar las puntuaciones del modelo como referencia para medir la calidad de un retriever de primera etapa en corpus gallegos, comparando el orden antes y después del reranking.
- Pipelines de búsqueda semántica multilingüe con foco en gallego: reordenar resultados de un retriever multilingüe general (por ejemplo, bge-m3) cuando la consulta está en gallego y el corpus es administrativo.
- Sistemas de FAQ y bases de conocimiento legales: puntuar pares pregunta-respuesta para filtrar candidatos antes de servir la respuesta al usuario final.
- Investigación en PLN de bajo recurso: servir como modelo de referencia para experimentos de destilación y reranking en gallego, con código de entrenamiento y evaluación publicado.

## Benchmarks y rendimiento

Evaluación sobre `proxectonos/dog-rag`: 502 preguntas (917 paráfrasis) sobre 122 documentos del DOG, índice de 36.318 fragmentos de 250 palabras con solapamiento de 50, recuperación top 10 en primera etapa, métricas a nivel de documento (P@3, R@3, MRR).

Sobre top 10 de BM25:

| Reranker | Parámetros | Licencia | P@3 | R@3 | MRR |
|---|---|---|---|---|---|
| Este modelo | 278M | MIT | 0.553 | 0.894 | 0.804 |
| BAAI/bge-reranker-v2-m3 | 568M | Apache-2.0 | 0.546 | 0.886 | 0.800 |
| Alibaba-NLP/gte-multilingual-reranker-base | 306M | Apache-2.0 | 0.536 | 0.896 | 0.795 |
| jinaai/jina-reranker-v3 (solo referencia) | 0.6B | CC BY-NC 4.0 | 0.541 | 0.881 | 0.789 |
| Ninguno (orden BM25) | — | — | 0.519 | 0.878 | 0.780 |
| mixedbread-ai/mxbai-rerank-base-v2 | 494M | Apache-2.0 | 0.522 | 0.858 | 0.760 |
| Qwen/Qwen3-Reranker-0.6B | 596M | Apache-2.0 | 0.515 | 0.865 | 0.751 |

Sobre top 10 de bge-m3:

| Reranker | P@3 | R@3 | MRR |
|---|---|---|---|
| BAAI/bge-reranker-v2-m3 | 0.534 | 0.899 | 0.807 |
| Este modelo | 0.546 | 0.895 | 0.805 |
| jinaai/jina-reranker-v3 (solo referencia) | 0.499 | 0.864 | 0.772 |
| Qwen/Qwen3-Reranker-0.6B | 0.498 | 0.852 | 0.742 |
| Ninguno (orden bge-m3) | 0.500 | 0.846 | 0.740 |

Notas del autor: las diferencias frente a bge-reranker-v2-m3 no son significativas; con `alejandro-rodriguez/galician-embedding-me5-base` como primera etapa el MRR baja de 0.833 a 0.816; en un segundo conjunto de test más pequeño el modelo queda por detrás de bge-reranker-v2-m3 (BM25 top 10: 0.744 frente a 0.801). El modelo y bge-reranker-v2-m3 se evaluaron en la misma ejecución sobre una NVIDIA L4 en fp16; el resto se evaluó en Kaggle T4 con ligeras diferencias en la lista de candidatos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en fp16 (278M parámetros); menos de 1 GB en cuantizaciones de 8 bits o 4 bits.
- GPU recomendadas: NVIDIA L4 (el autor reporta 9.170 pares reordenados en 28 segundos en fp16), T4, A100, H100.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4090, entre otras).
- Opciones de despliegue: `sentence-transformers` (CrossEncoder), Text Embeddings Inference (TEI), endpoints compatibles; también puede servirse con frameworks estándar de transformers.
- Latencia y throughput: en una L4, 9.170 pares en 28 segundos (aproximadamente 327 pares por segundo) en fp16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MRR (BM25 top 10, DOG-RAG) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo | 278M | 512 tokens | 0.804 | MIT | Hugging Face |
| BAAI/bge-reranker-v2-m3 | 568M | no disponible | 0.800 | Apache-2.0 | Hugging Face |
| Alibaba-NLP/gte-multilingual-reranker-base | 306M | no disponible | 0.795 | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-Reranker-0.6B | 596M | no disponible | 0.751 | Apache-2.0 | Hugging Face |
| mixedbread-ai/mxbai-rerank-base-v2 | 494M | no disponible | 0.760 | Apache-2.0 | Hugging Face |

La ventaja diferencial es el tamaño (la mitad que bge-reranker-v2-m3) y la licencia MIT, junto con el ajuste específico al dominio legal-administrativo gallego. Las diferencias de rendimiento frente a las alternativas multilingües no son estadísticamente significativas según el autor.

## Limitaciones y advertencias

- Las ventajas sobre bge-reranker-v2-m3 en DOG-RAG no son significativas y no se trasladan a un segundo conjunto de test, donde queda por detrás (0.744 frente a 0.801 en MRR).
- No aporta mejora sobre el retriever denso en gallego `alejandro-rodriguez/galician-embedding-me5-base`: el MRR baja de 0.833 a 0.816. Debe usarse para reordenar BM25 o un retriever multilingüe general.
- Ventana de contexto limitada a 512 tokens para la concatenación pregunta-pasaje, lo que puede truncar documentos largos.
- Entrenado exclusivamente en gallego y en dominio legal-administrativo; el rendimiento fuera de ese dominio o idioma no está documentado.
- Riesgo de alucinación no aplica directamente (no genera texto), pero las puntuaciones pueden ser poco fiables en consultas fuera de distribución.
- Licencia MIT: permite uso comercial sin restricciones significativas, aunque el modelo base `intfloat/multilingual-e5-base` tiene su propia licencia que conviene verificar.
- El modelo se encuentra en estado v0.1-rerank1, con 34 descargas y sin validación externa más allá de la evaluación del autor.

## Enlaces

- Hugging Face: https://huggingface.co/alejandro-rodriguez/galician-reranker-me5-base
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-base
- Modelo profesor: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Retriever denso en gallego: https://huggingface.co/alejandro-rodriguez/galician-embedding-me5-base
- Código de entrenamiento y evaluación: https://github.com/alejandrorodriguezalvarez884-dot/galician-retrieval
- Preprint (Zenodo): https://doi.org/10.5281/zenodo.24985743
- Dataset de evaluación: https://huggingface.co/datasets/proxectonos/dog-rag
- Corpus legal-administrativo: https://huggingface.co/datasets/proxectonos/corpus_dominio_legal_administrativo_tmp
- Dataset de tripletas legales: https://huggingface.co/datasets/SINAI/ALIA-es-legal-administrative-triplets
- Repositorio de evaluación: https://github.com/proxectonos/nos-rag-eval
- arXiv citado en las etiquetas: https://arxiv.org/abs/2402.05672
