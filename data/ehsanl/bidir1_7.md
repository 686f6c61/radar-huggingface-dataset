# Ehsanl/bidir1_7

## Resumen

Ehsanl/bidir1_7 es un modelo de embeddings de frases (sentence transformer) construido mediante fine-tuning supervisado sobre BidirLM/BidirLM-1.7B-Embedding. Lo publica el usuario Ehsanl en Hugging Face y su propósito es la similitud semántica y la extracción de características densas: convierte textos en vectores de 1.720.574.976 parámetros totales (1,7 mil millones) para tareas de recuperación de información y ranking. El modelo está entrenado con un dataset de 1.045.580 ejemplos y combina dos funciones de pérdida, WeightedMultiPositiveCachedLoss y MultipleNegativesRankingLoss.

El modelo parte de un backbone BidirLM, una familia de modelos de lenguaje bidireccionales, y lo adapta al paradigma de sentence-transformers, lo que lo hace utilizable directamente con la librería homónima para codificar frases y documentos. Su evaluación declarada se centra en un conjunto de validación de dominio legal (legal val) bajo la tarea rank-zero-ir, con métricas de precisión, recall, MRR, NDCG y MAP a distintos cortes.

Es relevante ahora porque los embeddings de gran tamaño con backbone de 1,7B compiten con alternativas como los modelos de la familia E5 o GTE en tareas de recuperación densa, y porque el acceso está restringido (gated), lo que obliga a aceptar condiciones antes de descargarlo. No obstante, la información pública disponible es escasa: no se declaran licencia, idiomas ni detalles del dataset de entrenamiento más allá del tamaño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional (base BidirLM/BidirLM-1.7B-Embedding) con cabeza de sentence-transformers |
| Parámetros totales | 1.720.574.976 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; el repo incluye custom_code) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Dimensión de embedding | no disponible |
| Función de pérdida | WeightedMultiPositiveCachedLoss y MultipleNegativesRankingLoss |
| Tamaño del dataset de entrenamiento | 1.045.580 ejemplos |
| Tamaño del repositorio | 20,7 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo es un sentence transformer derivado de BidirLM-1.7B-Embedding, un backbone de 1,7 mil millones de parámetros con atención bidireccional. Sobre ese backbone se aplica un entrenamiento supervisado (la etiqueta generated_from_trainer lo confirma) que produce embeddings densos para similitud semántica. La combinación de dos funciones de pérdida, WeightedMultiPositiveCachedLoss y MultipleNegativesRankingLoss, sugiere un régimen de entrenamiento con múltiples positivos por consulta y negativos en batch, típico de la recuperación densa moderna; el sufijo "Cached" indica que se cachean representaciones para acelerar el cálculo de la pérdida.

El dataset de entrenamiento contiene 1.045.580 ejemplos, aunque no se especifica su composición, dominio ni proporción de idiomas. La evaluación declarada se realiza sobre un conjunto de validación legal, lo que apunta a que el corpus de entrenamiento o al menos la evaluación está orientado a documentos jurídicos. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal; el repositorio incluye código personalizado (custom_code) necesario para cargar el modelo con sentence-transformers.

## Capacidades

- Generación de embeddings de frases y documentos para similitud semántica.
- Extracción de características densas (feature-extraction) para pipelines de NLP.
- Recuperación de información densa (dense retrieval) y ranking de pasajes.
- Búsqueda semántica sobre corpus legales, según el conjunto de validación declarado.
- Integración nativa con la librería sentence-transformers mediante encode y similitud coseno.
- Compatible con endpoints de Hugging Face (endpoints_compatible).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (es un modelo de embeddings, no generativo).
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio, thinking mode): no disponible.

## Casos de uso

- Búsqueda semántica en repositorios jurídicos: el modelo se entrenó y evalúa sobre un conjunto legal, por lo que puede indexar sentencias, contratos y normativa y recuperar pasajes relevantes ante una consulta en lenguaje natural mediante similitud coseno.
- Motor de recuperación en sistemas RAG: al ser un sentence transformer de 1,7B, genera embeddings de alta dimensionalidad que pueden alimentar un índice vectorial y servir como primer etapa de recuperación antes de un LLM generativo.
- Deduplicación y clustering de documentos: agrupando embeddings de artículos o expedientes se detectan duplicados y se organizan colecciones temáticamente sin etiquetas previas.
- Recomendación de contenido: comparando el embedding de un documento con el perfil de un usuario se pueden sugerir lecturas o expedientes afines en portales de contenido.
- Clasificación zero-shot por similitud: comparando el embedding de un texto con embeddings de descripciones de categorías se puede clasificar sin entrenamiento adicional específico.
- Detección de similitud y plagio: el modelo permite calcular distancias entre pares de textos largos para señalar coincidencias semánticas en revisión editorial o académica.
- Filtrado de candidatos en pipelines de anotación: pre-seleccionar pares texto-texto candidatos para revisión humana reduce el coste de anotación en proyectos de datos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index, sobre el conjunto de validación legal (legal val) y la tarea rank-zero-ir. No están verificados de forma independiente.

| Métrica | Valor |
|---|---|
| Cosine Accuracy@1 | 0,496 |
| Cosine Accuracy@5 | 0,752 |
| Cosine Accuracy@10 | 0,826 |
| Cosine Precision@1 | 0,496 |
| Cosine Precision@10 | 0,1484 |
| Cosine Recall@1 | 0,2702 |
| Cosine Recall@10 | 0,6139 |
| Cosine NDCG@10 | 0,5222 |
| Cosine MRR@10 | 0,6052 |
| Cosine MAP@100 | 0,4419 |

No se han publicado resultados en otros benchmarks estándar (MMLU, HumanEval, GSM8K, MTEB) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 3,5 GB solo para pesos, más memoria para activaciones y el tokenizador; en la práctica, entre 6 y 8 GB para lotes pequeños.
- VRAM estimada en cuantización de 8 bits: aproximadamente 2 GB de pesos; en 4 bits, alrededor de 1 GB, aunque la cuantización de un modelo de embeddings puede degradar la calidad de los vectores.
- GPU recomendadas: A100 o H100 para indexación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para desarrollo y servir cargas moderadas.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM en fp16; en 4 u 8 bits, en tarjetas de 4-6 GB.
- Opciones de despliegue: sentence-transformers (nativo), Hugging Face Inference Endpoints (el modelo está marcado como endpoints_compatible), Text Embeddings Inference (TEI) para servir embeddings a escala, y ONNX Runtime si se exporta. vLLM y llama.cpp no son la vía natural para un modelo de embeddings de este tipo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ehsanl/bidir1_7 | 1,72B | no disponible | no disponible | gated en Hugging Face | Evaluación declarada en dominio legal |
| BidirLM/BidirLM-1.7B-Embedding | 1,72B | no disponible | no disponible | público (modelo base) | Backbone sin el fine-tuning de este modelo |
| Alternativas de embeddings de 1-2B (por ejemplo, familia E5 o GTE) | 1-2B | variable | variable | públicas | No se dispone de datos comparativos verificados en la información proporcionada |

No se dispone de una comparación cuantitativa fiable con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor; riesgo legal para producción.
- Idiomas no declarados: no se puede garantizar el rendimiento en castellano ni en otros idiomas distintos del corpus de entrenamiento.
- Sesgos desconocidos: no se documenta la composición del dataset, por lo que no se pueden evaluar sesgos de dominio, género o geografía.
- Riesgo de alucinación: bajo en el sentido generativo (no genera texto), pero los embeddings pueden producir similitudes espurias en dominios alejados del corpus legal de entrenamiento.
- Evaluación no verificada: todas las métricas del model-index están marcadas como no verificadas y solo cubren un conjunto legal.
- Longitud de contexto no documentada: limita el uso con documentos largos sin troceado previo.
- Repositorio de 20,7 GB y dependencia de custom_code: la carga requiere confiar en el código remoto del autor y disponer de espacio de almacenamiento considerable.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de adopción por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ehsanl/bidir1_7
- Modelo base: https://huggingface.co/BidirLM/BidirLM-1.7B-Embedding
- Paper de Sentence-BERT (arxiv:1908.10084): https://arxiv.org/abs/1908.10084
- Paper de MultipleNegativesRankingLoss (arxiv:2101.06983): https://arxiv.org/abs/2101.06983
- Paper de SimCSE (arxiv:1807.03748): https://arxiv.org/abs/1807.03748
- Librería sentence-transformers: https://www.sbert.net/
