# minhquang24/embedding_finetuned

## Resumen

`minhquang24/embedding_finetuned` es un modelo de embeddings de frases (sentence embeddings) en vietnamita, obtenido mediante ajuste fino del modelo base `bkai-foundation-models/vietnamese-bi-encoder` (una arquitectura RoBERTa de tipo bi-encoder, con 134.998.272 parámetros). El autor es el usuario de Hugging Face `minhquang24` y el modelo está publicado bajo licencia Apache 2.0.

El modelo resuelve tareas de similitud semántica y recuperación de información (information retrieval) sobre texto legal vietnamita, como se deduce de los ejemplos de la model card (artículos de decretos, decisiones administrativas y normativa). Se entrenó con 57.371 ejemplos y una combinación de funciones de pérdida `MatryoshkaLoss` y `MultipleNegativesRankingLoss`, lo que permite generar embeddings de dimensión reducible (truncables) sin reentrenar.

Es relevante porque cubre un nicho poco servido: búsqueda semántica y RAG en vietnamita sobre dominios jurídicos y administrativos, con un modelo compacto (0,5 GB en el repositorio) y compatible con el ecosistema `sentence-transformers` y endpoints de Hugging Face. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un experimento reciente y no validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (bi-encoder, `sentence-transformers`) |
| Parametros totales | 134.998.272 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | vietnamita (`vi`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dependencia principal | `sentence-transformers` |
| Modelo base | `bkai-foundation-models/vietnamese-bi-encoder` |
| Tamano del repositorio | 0,5 GB |
| Tarea declarada | `sentence-similarity`, `feature-extraction` |
| Dataset de entrenamiento | 57.371 ejemplos (`dataset_size:57371`) |
| Funciones de perdida | `MatryoshkaLoss`, `MultipleNegativesRankingLoss` |

## Arquitectura y entrenamiento

El modelo es un bi-encoder basado en RoBERTa, heredado de `bkai-foundation-models/vietnamese-bi-encoder`. Un bi-encoder codifica cada texto (consulta y documento) de forma independiente en un vector denso; la similitud se calcula por producto escalar o similitud coseno. Esta arquitectura permite precomputar los embeddings de la colección de documentos y hacer búsqueda por vecino más cercano, lo que la hace adecuada para recuperación a gran escala.

El ajuste fino se realizó con 57.371 ejemplos y dos funciones de pérdida combinadas: `MultipleNegativesRankingLoss` (pérdida contrastiva con negativos en el lote, estándar en recuperación densa) y `MatryoshkaLoss` (entrenamiento con dimensiones anidadas que permite truncar el embedding a dimensiones menores, como 768, 512, 256 o 128, con degradación controlada). La model card declara resultados para la dimensión 768 (`dim 768`), lo que confirma que el embedding completo tiene 768 dimensiones. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables a un modelo de embeddings).

## Capacidades

- Generación de embeddings densos de frases y documentos en vietnamita.
- Similitud semántica entre pares de textos (consulta-documento, frase-frase).
- Recuperación de información (information retrieval) sobre corpus legales y administrativos vietnamitas.
- Extracción de características (`feature-extraction`) para pipelines de clasificación o clustering posteriores.
- Embeddings truncables (Matryoshka) a dimensiones menores que la completa (768), útil para reducir coste de almacenamiento y latencia en búsqueda vectorial.
- Compatible con `sentence-transformers` y con los endpoints de inferencia de Hugging Face (`endpoints_compatible`).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo de embeddings, no un modelo generativo.
- No soporta visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Búsqueda semántica en bases de normativa vietnamita: indexar artículos de decretos y decisiones administrativas como embeddings y recuperar los fragmentos más relevantes ante una consulta en lenguaje natural, usando similitud coseno sobre los vectores precomputados.
- RAG (retrieval-augmented generation) para asistentes legales en vietnamita: el modelo actúa como recuperador que alimenta a un LLM generativo con los artículos pertinentes; su ventaja es que codifica consultas y documentos por separado, permitiendo indexar el corpus una sola vez.
- Duplicados y near-duplicates en corpus documentales: detectar artículos o cláusulas casi idénticas entre versiones de normativa mediante umbrales de similitud coseno.
- Clustering y organización de expedientes: agrupar documentos legales por temática a partir de los embeddings y un algoritmo de clustering (k-means, HDBSCAN).
- Filtrado y enrutamiento de consultas ciudadanas: clasificar una consulta entrante y dirigirla al departamento o normativa correspondiente comparando su embedding con prototipos por categoría.
- Evaluación de similitud entre preguntas y respuestas de un FAQ administrativo: puntuar pares pregunta-respuesta para control de calidad o para construir un sistema de FAQ con recuperación semántica.
- Reducción de dimensión para despliegue en producción: gracias a `MatryoshkaLoss`, truncar los embeddings a 256 o 128 dimensiones para reducir el tamaño del índice vectorial y la latencia de búsqueda, a costa de cierta pérdida de precisión.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`), para la tarea de Information Retrieval y el conjunto `dim 768`:

| Metrica | Valor |
|---|---|
| Cosine Accuracy@1 | 0,3765 |
| Cosine Accuracy@3 | 0,4960 |
| Cosine Accuracy@5 | 0,5676 |
| Cosine Accuracy@10 | 0,7325 |
| Cosine Precision@1 | 0,3765 |
| Cosine Precision@3 | 0,1653 |
| Cosine Precision@5 | 0,1135 |
| Cosine Precision@10 | 0,0733 |
| Cosine Recall@1 | 0,3765 |
| Cosine Recall@3 | 0,4960 |
| Cosine Recall@5 | 0,5676 |
| Cosine Recall@10 | 0,7325 |

El listado de métricas del `model-index` está truncado en la información disponible; no se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K (no aplicables a un modelo de embeddings). Tampoco se han publicado comparativas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-0,6 GB en fp32 para los 135 M de parámetros (0,54 GB de pesos), más overhead de activaciones; en fp16 alrededor de 0,3 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; funciona en RTX 3060, RTX 4090, A100, H100, T4, etc. Para indexación masiva conviene una GPU con buen throughput de batch (A100/H100 o RTX 4090).
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: `sentence-transformers` (biblioteca nativa), Hugging Face Inference Endpoints (`endpoints_compatible`), y exportación a ONNX o a formatos compatibles con servidores de embeddings (TEI, vLLM con soporte de embedding, etc.). No se documenta soporte GGUF en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| `minhquang24/embedding_finetuned` | 135 M | no disponible | vi | Apache 2.0 | Fine-tune de `vietnamese-bi-encoder` con MatryoshkaLoss, orientado a dominio legal |
| `bkai-foundation-models/vietnamese-bi-encoder` | ~135 M (modelo base) | no disponible | vi | no disponible | Modelo base sin el ajuste fino; referencia directa |
| `keepitreal/vietnamese-sbert` | no disponible | no disponible | vi | no disponible | SBERT vietnamita de uso común en la comunidad |
| `VoVanPhuc/sup-SimCSE-VietNamese-phobert-base` | no disponible | no disponible | vi | no disponible | SimCSE vietnamita basado en PhoBERT |

La comparativa se limita a modelos de embeddings en vietnamita; no se dispone de datos de rendimiento de los alternativos en la información proporcionada para comparar numéricamente. La ventaja diferencial de este modelo es el ajuste específico sobre corpus legal y el soporte de embeddings truncables (Matryoshka), ausente en los alternativos listados.

## Limitaciones y advertencias

- Modelo de embeddings, no generativo: no produce texto, no soporta tool calling ni razonamiento; no debe usarse como LLM.
- Entrenado únicamente en vietnamita (`vi`); el rendimiento en otros idiomas no está garantizado ni documentado.
- El ajuste fino se realizó sobre 57.371 ejemplos de dominio legal; puede degradarse fuera de ese dominio (texto coloquial, técnico no jurídico, otros idiomas).
- Los resultados de benchmarks son declarados por el autor y están marcados como no verificados (`verified: false`); el `model-index` está truncado y no se dispone de la evaluación completa.
- 0 descargas y 0 likes: modelo sin validación por la comunidad, sin evidencia externa de calidad.
- Riesgo de sesgo heredado del corpus legal vietnamita y del modelo base; no se documentan análisis de sesgo.
- La longitud máxima de contexto no está documentada; conviene verificar la `max_seq_length` configurada en el tokenizer antes de indexar documentos largos (los textos legales de la model card son muy extensos y pueden requerir troceado).
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; revisar las obligaciones de la licencia del modelo base `bkai-foundation-models/vietnamese-bi-encoder`, cuyo término no se detalla en la información disponible.
- En producción, la calidad de la recuperación depende del troceado (chunking) de los documentos y del umbral de similitud; no hay guía publicada al respecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minhquang24/embedding_finetuned
- Modelo base: https://huggingface.co/bkai-foundation-models/vietnamese-bi-encoder
- Paper de Sentence-BERT (arXiv:1908.10084): https://arxiv.org/abs/1908.10084
- Paper de Matryoshka Representation Learning (arXiv:2205.13147): https://arxiv.org/abs/2205.13147
- Paper de RoBERTa (arXiv:1705.00652, referencia citada en los tags): https://arxiv.org/abs/1705.00652
- Documentación de `sentence-transformers`: https://www.sbert.net/
