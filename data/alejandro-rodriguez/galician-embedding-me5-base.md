# alejandro-rodriguez/galician-embedding-me5-base

## Resumen

`galician-embedding-me5-base` es un modelo de embeddings de frases especializado en recuperación densa (dense retrieval) sobre texto legal y administrativo en gallego. Lo desarrolla el autor independiente alejandro-rodriguez como un fine-tuning de `intfloat/multilingual-e5-base` (278 millones de parámetros, arquitectura XLM-RoBERTa), entrenado sobre pares pregunta-pasaje en gallego extraídos del Diario Oficial de Galicia (DOG), boletines provinciales y debates del Parlamento de Galicia, además de pares legales y administrativos traducidos automáticamente desde el español.

La versión publicada, etiquetada `v0.2-mix`, es una interpolación de pesos (WiSE-FT): cada tensor es 0,9 veces el modelo fine-tuneado (run 4) más 0,1 veces el modelo base, sin entrenamiento adicional. El resultado es un encoder de 278M de parámetros que produce vectores densos para similitud semántica y que, según la model card, alcanza 0,832 de MRR@3 en el benchmark DOG-RAG, por encima de BM25 (0,782) y de `BAAI/bge-m3` (0,740) en ese conjunto concreto.

Su relevancia radica en cubrir un nicho poco atendido: recuperación de información en gallego sobre documentación oficial, donde los modelos multilingües genéricos rinden peor. Además, a diferencia del modelo base E5, no requiere prefijos `query:` ni `passage:`, lo que simplifica su integración en pipelines RAG existentes. La licencia MIT facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder), fine-tuning de `intfloat/multilingual-e5-base` |
| Parametros totales | 278.043.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no especificada en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF u otras) |
| Idiomas soportados | gallego (`gl`) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension de embedding | no disponible |
| Libreria | sentence-transformers (>= 6.2) |
| Tamano del repositorio | 2,2 GB |
| Version evaluada | v0.2-mix (interpolacion 0,9 x run 4 + 0,1 x multilingual-e5-base) |

## Arquitectura y entrenamiento

El modelo parte de `intfloat/multilingual-e5-base`, un encoder transformer de la familia XLM-RoBERTa con 278M de parámetros. El fine-tuning se realizó sobre pares pregunta-pasaje en gallego: preguntas sintéticas generadas sobre el Diario Oficial de Galicia, dos boletines provinciales y debates del Parlamento de Galicia, más pares legales y administrativos traducidos automáticamente desde el español. Los datasets citados en la model card son `SINAI/ALIA-es-legal-administrative-triplets` y `proxectonos/corpus_dominio_legal_administrativo_tmp`.

La versión `v0.2-mix` no añade entrenamiento: aplica interpolación de pesos WiSE-FT (Wortsman et al., 2022) entre el checkpoint del run 4 y el modelo base con proporción 0,9/0,1. Según el autor, este retroceso parcial hacia el modelo base recupera parte del rendimiento perdido en pasajes cortos (noticias y respuestas WebFAQ) sin degradar el resultado en DOG-RAG. El modelo no usa prefijos `query:`/`passage:`, a diferencia del E5 original, por lo que las consultas y los pasajes se codifican tal cual. Se publica un reranker complementario entrenado con los mismos datos: `alejandro-rodriguez/galician-reranker-me5-base`.

## Capacidades

- Generación de embeddings densos de frases y pasajes para similitud semántica y recuperación.
- Recuperación de información (dense retrieval) sobre texto legal y administrativo en gallego.
- Codificación de consultas y pasajes sin prefijos especiales, compatible con pipelines que llaman a `encode()` directamente.
- Integración con `sentence-transformers` (>= 6.2) y con Text Embeddings Inference (tag `text-embeddings-inference`).
- Funcionamiento en CPU y GPU; en CPU (Apple M5, 4 hilos, fp32) codifica una consulta en ~13 ms y pasajes a ~18/s; en GPU MPS, ~8 ms y ~40/s.
- No dispone de capacidades generativas, de razonamiento, tool calling, visión ni audio: es exclusivamente un encoder de embeddings.

## Casos de uso

- Búsqueda semántica en el Diario Oficial de Galicia: indexar los documentos del DOG en chunks de 250 palabras y usar el modelo para recuperar los fragmentos relevantes ante consultas ciudadanas sobre plazos, ayudas o normativa, aprovechando su MRR@3 de 0,832 en DOG-RAG.
- Asistente RAG para atención al ciudadano en gallego: integrar el modelo como retriever en un pipeline RAG que alimente a un LLM generador con pasajes legales recuperados, reduciendo respuestas incorrectas sobre trámites administrativos.
- Búsqueda en debates parlamentarios: recuperar intervenciones relevantes del Parlamento de Galicia por similitud semántica para periodistas, investigadores o sistemas de seguimiento político.
- Clasificación y deduplicación de documentación administrativa: usar los embeddings para agrupar resoluciones o expedientes similares y detectar duplicados en archivos legales.
- Evaluación de sistemas RAG en gallego: el modelo y el repositorio `nos-rag-eval` permiten construir líneas base de recuperación sobre corpus oficiales y comparar configuraciones (solo denso, híbrido con BM25, con reranker).
- Búsqueda en boletines provinciales: aplicar el modelo a los corpus de los boletines provinciales incluidos en el entrenamiento para consultas sobre normativa local.
- Sistemas de FAQ administrativas: aunque el autor reporta un rendimiento inferior en respuestas WebFAQ (unos 8 puntos por debajo de bge-m3), el modelo puede usarse como retriever inicial en pipelines con reranker para compensar.

## Benchmarks y rendimiento

Evaluación en `proxectonos/dog-rag`: 502 preguntas (917 paráfrasis) sobre 122 documentos del DOG, con un índice de 36.318 chunks de 250 palabras (solapamiento de 50) procedentes de 2.661 documentos. Métricas a nivel de documento, top 10 recuperados y top 3 conservados.

| Retriever | Reranker | P@3 | R@3 | MRR | nDCG@10 |
|---|---|---|---|---|---|
| este modelo, v0.2-mix | ninguno | 0,586 | 0,923 | 0,832 | 0,889 |
| run 4 | ninguno | 0,587 | 0,925 | 0,830 | 0,887 |
| híbrido BM25 + run 4 | ninguno | 0,581 | 0,917 | 0,834 | 0,890 |
| v0.1-run3 | ninguno | 0,566 | 0,901 | 0,808 | 0,874 |
| BAAI/bge-m3 | BAAI/bge-reranker-v2-m3 | 0,534 | no disponible | 0,807 (en texto de la card) | no disponible |

Otros resultados de MRR@3 en DOG-RAG citados en la model card:

| Modelo | MRR@3 |
|---|---|
| v0.2-mix (este modelo) | 0,832 |
| BM25 | 0,782 |
| Alibaba-NLP/gte-multilingual-base | 0,778 |
| BAAI/bge-m3 | 0,740 |
| multilingual-e5-base sin entrenar (con prefijos) | 0,724 |
| multilingual-e5-base sin entrenar (sin prefijos) | 0,701 |

Según el autor, el modelo es más débil que bge-m3 en pasajes cortos: 4-6 puntos por detrás en párrafos de noticias y unos 8 puntos por detrás en respuestas WebFAQ. En un segundo conjunto de test más pequeño (DOG 2025) vuelve a superar a BM25 pero no se distingue de bge-m3 ni del pipeline de dos modelos. En el conjunto de desarrollo (454 preguntas sintéticas sobre DOG 2024), v0.2-mix obtiene 0,450 de MRR@10.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el autor indica un pico de memoria inferior a 3 GB en inferencia.
- GPU recomendadas: no se especifican modelos concretos; el autor reporta mediciones en Apple M5 (CPU y GPU MPS).
- Cabe en GPU de consumo: sí, con un pico inferior a 3 GB es compatible con cualquier GPU con al menos 4 GB de VRAM.
- Despliegue: `sentence-transformers` (>= 6.2), Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints compatibles; no se documentan variantes GGUF ni soporte para llama.cpp u Ollama.
- Latencia y throughput medidos por el autor: en CPU (Apple M5, 4 hilos, fp32) ~13 ms por consulta y ~18 pasajes/s (chunks de 250 palabras, batch 32); en GPU MPS ~8 ms por consulta y ~40 pasajes/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MRR@3 DOG-RAG | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| galician-embedding-me5-base (v0.2-mix) | 278M | no disponible | 0,832 | MIT | Hugging Face |
| BAAI/bge-m3 | no disponible en la informacion | no disponible | 0,740 | no disponible en la informacion | Hugging Face |
| Alibaba-NLP/gte-multilingual-base | no disponible en la informacion | no disponible | 0,778 | no disponible en la informacion | Hugging Face |
| multilingual-e5-base (base sin entrenar) | 278M | no disponible | 0,724 (con prefijos) / 0,701 (sin prefijos) | MIT (modelo base) | Hugging Face |
| BM25 (línea base léxica) | no aplica | no aplica | 0,782 | no aplica | no aplica |

El modelo supera a bge-m3 y a gte-multilingual-base en DOG-RAG, aunque el autor advierte que es peor en pasajes cortos (noticias y WebFAQ). Frente a su modelo base sin entrenar, la mejora es de más de 0,1 puntos de MRR@3 en el conjunto DOG-RAG.

## Limitaciones y advertencias

- Rendimiento inferior a `BAAI/bge-m3` en pasajes cortos: 4-6 puntos por detrás en párrafos de noticias y unos 8 puntos en respuestas WebFAQ.
- En el segundo conjunto de test (DOG 2025) no se distingue estadísticamente de bge-m3 ni del pipeline bge-m3 + reranker.
- La evaluación principal se basa en preguntas generadas por DeepSeek-V3 y revisadas por hablantes nativos; los resultados pueden no trasladarse a consultas reales de usuarios.
- El modelo está especializado en gallego y en dominio legal-administrativo; su rendimiento fuera de ese dominio o en otros idiomas no está documentado.
- La model card no documenta sesgos, riesgos de alucinación (es un encoder, no genera texto) ni límites de longitud de contexto.
- Licencia MIT: permite uso comercial sin restricciones documentadas, pero conviene verificar las condiciones de los datasets de entrenamiento citados.
- La versión `v0.2-mix` es una interpolación de pesos sin entrenamiento adicional; el autor indica que no se puede distinguir de run 4 y run 5 en DOG-RAG, y la eligió por su comportamiento en noticias y WebFAQ.
- El modelo no requiere prefijos `query:`/`passage:`, pero si se usa con pipelines diseñados para E5 con prefijos, el comportamiento puede degradarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alejandro-rodriguez/galician-embedding-me5-base
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-base
- Reranker complementario: https://huggingface.co/alejandro-rodriguez/galician-reranker-me5-base
- Repositorio de codigo (entrenamiento, evaluacion y analisis): https://github.com/alejandrorodriguezalvarez884-dot/galician-retrieval
- Repositorio de evaluacion RAG: https://github.com/proxectonos/nos-rag-eval
- Dataset DOG-RAG: https://huggingface.co/datasets/proxectonos/dog-rag
- Dataset de corpus legal-administrativo: https://huggingface.co/datasets/proxectonos/corpus_dominio_legal_administrativo_tmp
- Dataset de triplets legales: https://huggingface.co/datasets/SINAI/ALIA-es-legal-administrative-triplets
- Preprint (Zenodo, 2026): https://doi.org/10.5281/zenodo.24985743
- Paper WiSE-FT: https://arxiv.org/abs/2109.01903
- Referencia arXiv citada en tags: https://arxiv.org/abs/2402.05672
