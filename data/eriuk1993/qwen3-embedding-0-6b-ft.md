# Eriuk1993/qwen3-embedding-0.6b-ft

## Resumen

Eriuk1993/qwen3-embedding-0.6b-ft es un modelo de embeddings de frases (sentence transformer) afinado a partir de la familia Qwen3-Embedding, concretamente sobre una base de aproximadamente 596 millones de parámetros. Lo desarrolla el usuario Eriuk1993 y está pensado para recuperación de información (retrieval) sobre documentación técnica de la migración de CUDA a Ascend NPU con torch_npu. El problema que aborda es la baja precisión de las búsquedas léxicas clásicas (BM25) en dominios muy específicos: al añadir este modelo como recuperador denso dentro de un pipeline híbrido, el autor reporta mejoras de Recall@1 del 64,0 % al 84,5 % sobre un conjunto de 200 consultas reservadas.

El modelo se entrenó con 1.300 tripletas contrastivas de documentación CUDA → torch_npu durante 3 épocas y 246 pasos en una Huawei Ascend 910C en bf16, con una pérdida final de 0,03703. Genera embeddings de 1024 dimensiones con similitud coseno y admite secuencias de hasta 32.768 tokens, lo que lo hace adecuado para fragmentos de documentación largos y contextos de código.

Es relevante ahora porque demuestra un caso práctico de ajuste fino de un modelo de embeddings open source para un dominio vertical (documentación de aceleradores NPU) usando hardware no NVIDIA, y porque se publica junto a un generador complementario (qwen3-4b-raft-lora) y un repositorio con el pipeline completo, lo que facilita su reproducción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3Model (feature-extraction) + Pooling lasttoken, empaquetado como SentenceTransformer |
| Parametros totales | 595.776.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (longitud maxima de secuencia) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria sentence-transformers) |
| Dimension de salida | 1024 |
| Funcion de similitud | coseno |
| Modalidad | texto |
| Tamano del repo | 1,2 GB |

## Arquitectura y entrenamiento

El modelo es un sentence transformer construido sobre el backbone Qwen3Model en modo feature-extraction (se extrae el last_hidden_state) seguido de una capa de pooling de tipo lasttoken que produce un vector de 1024 dimensiones. La similitud se calcula por coseno. Se entrenó con la pérdida MultipleNegativesRankingLoss (InfoNCE con negativos en el lote), técnica estándar en recuperación densa y referenciada en los papers arXiv:1908.10084 (Sentence-BERT) y arXiv:1807.03748 (contrastive learning).

El conjunto de entrenamiento consta de 1.300 tripletas contrastivas extraídas de documentación sobre la migración de CUDA a torch_npu (pares consulta-documento relevante-negativo). El ajuste se realizó en una Huawei Ascend 910C en bf16 durante 3 épocas y 246 pasos, con un tiempo total de 299,5 segundos y una pérdida de entrenamiento final de 0,03703. No se documentan detalles sobre el dataset de preentrenamiento del modelo base ni sobre técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación densa (pipeline sentence-similarity).
- Extracción de características (feature-extraction) a nivel de frase y de fragmento largo, hasta 32.768 tokens.
- Recuperación de documentación técnica y de código, con especial énfasis en el dominio CUDA → torch_npu / Ascend.
- Integración en pipelines híbridos de búsqueda combinando FTS5 BM25 con recuperación vectorial.
- Compatible con text-embeddings-inference y con endpoints de Hugging Face (tag endpoints_compatible).
- Soporte de tool calling, agentes, visión o audio: no disponible (el modelo es exclusivamente de embeddings de texto).

## Casos de uso

- Búsqueda semántica en documentación técnica interna: indexar fragmentos de manuales de torch_npu y recuperar los pasajes relevantes para una consulta en lenguaje natural, aprovechando el contexto de 32.768 tokens para trozos largos.
- Recuperación híbrida en asistentes de soporte: combinar BM25 con este modelo denso para mejorar el Recall@1, tal como reporta el autor (de 0,6400 a 0,8450 sobre 200 consultas de evaluación).
- RAG sobre repositorios de código y guías de migración: usar los embeddings para seleccionar los fragmentos de código y notas de API que alimentan a un generador (por ejemplo, el modelo complementario qwen3-4b-raft-lora).
- Deduplicación y agrupación de incidencias: calcular similitud coseno entre tickets o mensajes de error para agrupar casos equivalentes y detectar duplicados.
- Motor de búsqueda para portales de documentación de aceleradores: desplegar el modelo con text-embeddings-inference para servir consultas de baja latencia sobre miles de fragmentos.
- Clasificación y enrutado por similitud: asignar consultas a categorías predefinidas comparando el embedding de la consulta con prototipos de cada categoría.
- Evaluación de calidad de documentación: detectar secciones redundantes o mal alineadas midiendo la distancia entre embeddings de documentos relacionados.

## Benchmarks y rendimiento

Resultados de recuperación medidos por el autor sobre 200 consultas reservadas y 3.582 fragmentos:

| Modo | Recall@1 | Recall@5 | MRR@5 |
|---|---|---|---|
| FTS5 BM25 (baseline) | 0,6400 | 0,8100 | 0,7149 |
| Híbrido (FTS5 + qwen3-embedding-0.6b-ft) | 0,8450 (+32,0 %) | 0,9400 (+16,0 %) | 0,8847 (+23,8 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, MTEB, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: en torno a 1,2-1,5 GB solo para los pesos; con overhead de activaciones y batch, se recomienda al menos 4 GB.
- En cuantización de 8 bits cabría en GPUs de 2-4 GB; en 4 bits, en menos de 1,5 GB (no documentado por el autor).
- GPUs recomendadas: cualquier GPU con 8 GB o más (RTX 3060, RTX 4060, RTX 4090, A100, H100); el modelo base es lo bastante pequeño para GPUs de consumo.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 6-8 GB o más.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference, vLLM (soporte de embeddings), llama.cpp (si se convierte a GGUF), Ollama (si se empaqueta), Hugging Face Inference Endpoints.
- Latencia y throughput: no disponibles; el autor no publica mediciones de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Eriuk1993/qwen3-embedding-0.6b-ft | 595,8 M | 32.768 | 1024 | no disponible | Hugging Face (0 descargas) |
| Qwen3-Embedding-0.6B (base) | ~0,6 B | 32.768 | 1024 | Apache 2.0 (según la familia Qwen3) | Hugging Face, ampliamente usado |
| BGE-M3 | ~568 M | 8.192 | 1024 | MIT | Hugging Face, muy extendido |
| E5-large-v2 | ~335 M | 512 | 1024 | MIT | Hugging Face |

La comparativa de rendimiento frente a estas alternativas no está disponible en la información proporcionada; el único dato medido es la mejora frente a BM25 en el dominio específico del autor.

## Limitaciones y advertencias

- El ajuste fino se realizó sobre solo 1.300 tripletas de un dominio muy concreto (CUDA → torch_npu); el rendimiento fuera de ese dominio puede degradarse frente al modelo base.
- No se documentan sesgos conocidos ni evaluación multilingüe; los idiomas soportados figuran como no disponibles.
- Riesgo de alucinación no aplicable directamente (es un modelo de embeddings, no generativo), pero sí riesgo de recuperar pasajes irrelevantes si la consulta cae fuera de la distribución de entrenamiento.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor o al modelo base.
- Repositorio con 0 descargas y 0 likes: no hay validación comunitaria ni mantenimiento demostrado.
- El contexto de 32.768 tokens es el máximo del backbone, pero el pooling lasttoken puede no representar bien documentos muy largos; conviene fragmentar.
- Para producción se recomienda validar con un conjunto de evaluación propio antes de sustituir un recuperador existente.

## Enlaces

- Hugging Face: https://huggingface.co/Eriuk1993/qwen3-embedding-0.6b-ft
- Repositorio del pipeline: https://github.com/opusceo/cann-research
- Espejo en AtomGit: https://atomgit.com/gcw_NydHJIdP/cann-research
- Modelo generador complementario: https://huggingface.co/Eriuk1993/qwen3-4b-raft-lora
- Documentación de Sentence Transformers: https://sbert.net
- Repositorio de Sentence Transformers: https://github.com/huggingface/sentence-transformers
- Paper Sentence-BERT (arXiv:1908.10084): https://arxiv.org/abs/1908.10084
- Paper de aprendizaje contrastivo (arXiv:1807.03748): https://arxiv.org/abs/1807.03748
