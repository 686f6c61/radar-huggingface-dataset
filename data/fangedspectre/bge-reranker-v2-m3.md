# FangedSpectre/bge-reranker-v2-m3

## Resumen

`FangedSpectre/bge-reranker-v2-m3` es una réplica (mirror) subida por el usuario FangedSpectre del modelo `BAAI/bge-reranker-v2-m3`, un reranker cross-encoder multilingüe desarrollado por el grupo BAAI (Beijing Academy of Artificial Intelligence) dentro del proyecto FlagEmbedding. El modelo resuelve un problema concreto de los sistemas RAG (Retrieval-Augmented Generation): reordenar de forma precisa los documentos recuperados por un retriever vectorial, puntuando la relevancia real de cada pasaje respecto a una consulta.

A diferencia de un modelo de embeddings, el reranker recibe conjuntamente la consulta y el pasaje, y devuelve directamente una puntuación de similitud (que puede normalizarse a [0,1] mediante una función sigmoide) en lugar de generar vectores independientes. Está construido sobre el backbone `bge-m3` (familia XLM-RoBERTa), con 567.755.777 parámetros totales y licencia Apache 2.0, lo que lo hace adecuado para despliegue comercial.

Su relevancia actual radica en que combina buen rendimiento multilingüe con un coste de inferencia relativamente bajo, siendo una pieza estándar en pipelines de búsqueda híbrida y RAG de producción. La copia aquí listada tiene muy poca tracción (18 descargas, 0 likes), por lo que se recomienda usar el repositorio oficial de BAAI como referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en XLM-RoBERTa (backbone `bge-m3`), clasificación de secuencias |
| Parametros totales | 567.755.777 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el backbone `bge-m3` soporta hasta 8192 tokens, pero no se confirma para este reranker) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se puede cuantizar a fp16/bf16 según la documentación de uso) |
| Idiomas soportados | Multilingüe |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `sentence-transformers`; compatible con `transformers` y `text-embeddings-inference`) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder de clasificación de texto construido sobre el backbone `bge-m3`, que pertenece a la familia XLM-RoBERTa. Recibe como entrada el par (consulta, pasaje) concatenado y produce una única puntuación de relevancia por par, en lugar de embeddings separados. Las puntuaciones pueden transformarse a un rango [0,1] aplicando una sigmoide (`normalize=True` en FlagEmbedding).

Los detalles concretos del entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO o técnicas de negativos duros) no están disponibles en la información proporcionada. La model card remite al repositorio FlagEmbedding para más detalles sobre el proceso de entrenamiento y ajuste fino. Los papers citados en los tags (`arxiv:2312.15503` y `arxiv:2402.03216`) corresponden a los trabajos asociados a la familia BGE-M3 y a los rerankers v2.

## Capacidades

- Puntuación de relevancia consulta-pasaje en modo cross-encoder (no genera embeddings).
- Capacidad multilingüe (el modelo está etiquetado como `multilingual`).
- Salida de puntuación normalizable a [0,1] mediante sigmoide.
- Integración con `sentence-transformers`, `transformers` y `text-embeddings-inference`.
- Uso como componente de reordenación en pipelines de recuperación (RAG, búsqueda híbrida).
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Reordenación en pipelines RAG: tras una primera recuperación vectorial (por ejemplo, con `bge-m3` embeddings), el reranker puntúa cada pasaje frente a la consulta del usuario y se conservan los N mejores antes de pasarlos al LLM generador. Es adecuado porque el cross-encoder captura interacciones consulta-pasaje que el bi-encoder no modela.
- Búsqueda híbrida en producción: combinación de resultados de BM25 y búsqueda densa, usando el reranker como etapa final de fusión y ordenación por relevancia.
- Atención al cliente con base de conocimiento: selección de los fragmentos más relevantes de una FAQ o documentación interna antes de generar una respuesta, reduciendo alucinaciones al alimentar al LLM con contexto pertinente.
- Sistemas de búsqueda multilingües: al estar etiquetado como multilingüe, permite reordenar consultas y documentos en distintos idiomas dentro de una misma base documental.
- Filtrado de resultados en motores de búsqueda internos: puntuación de candidatos para descartar pasajes irrelevantes antes de mostrarlos al usuario.
- Evaluación de calidad de recuperación: uso del score como métrica auxiliar para comparar configuraciones de retrievers o ajustar umbrales de relevancia.
- Deduplicación y ordenación de respuestas candidatas en sistemas de preguntas y respuestas sobre documentación técnica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluida en la información proporcionada no incluye la sección de evaluación con cifras concretas (la sección "Evaluation" aparece referenciada pero sin datos). Se recomienda consultar el repositorio oficial de FlagEmbedding y la model card de `BAAI/bge-reranker-v2-m3` para obtener métricas (por ejemplo, nDCG@10 en conjuntos multilingües como MIRACL).

## Requisitos de hardware

- VRAM estimada para inferencia: con 567,7 M de parámetros, aproximadamente 2,3 GB en fp32, ~1,2 GB en fp16/bf16 y menos de 1 GB con cuantización de 8 bits. El tamaño del repo (2,3 GB) es coherente con pesos en fp32.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre para fp16; tarjetas como RTX 3060, RTX 4090, A100 o H100 son suficientes y sobradas.
- Cabe en GPU de consumo: sí, en GPU consumer de gama media y alta (RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPUs con 4 GB o más en fp16.
- Opciones de despliegue: `FlagEmbedding` (FlagReranker), `sentence-transformers`, `transformers`, `text-embeddings-inference` (TEI), y servidores compatibles con la API de Hugging Face Endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La model card indica que `use_fp16=True` acelera el cálculo con una ligera degradación de rendimiento.

## Comparativa con modelos similares

| Modelo | Backbone | Parámetros | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| FangedSpectre/bge-reranker-v2-m3 (esta copia) | bge-m3 | 567,7 M | Multilingüe | apache-2.0 | Mirror no oficial, 18 descargas |
| BAAI/bge-reranker-v2-m3 | bge-m3 | ~568 M | Multilingüe | apache-2.0 | Repositorio oficial de referencia |
| BAAI/bge-reranker-base | xlm-roberta-base | no disponible | Chino e inglés | apache-2.0 | Reranker ligero, rápido |
| BAAI/bge-reranker-large | xlm-roberta-large | no disponible | Chino e inglés | apache-2.0 | Reranker ligero, rápido |
| BAAI/bge-reranker-v2-gemma | gemma-2b | no disponible | Multilingüe | no disponible en la información | Reranker basado en LLM, mejor rendimiento |
| BAAI/bge-reranker-v2-minicpm-layerwise | MiniCPM-2B-dpo-bf16 | no disponible | Multilingüe | no disponible en la información | Permite seleccionar capas (8-40) para acelerar inferencia |

La copia de FangedSpectre es funcionalmente idéntica al modelo oficial `BAAI/bge-reranker-v2-m3`; la diferencia relevante es la trazabilidad y el soporte, no la arquitectura.

## Limitaciones y advertencias

- Es una copia no oficial (mirror) subida por un usuario tercero; se recomienda usar el repositorio oficial de BAAI para garantizar integridad y soporte.
- No es un modelo generativo: no puede responder preguntas, solo puntuar pares consulta-pasaje.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de puntuaciones mal calibradas fuera de la distribución de entrenamiento.
- La longitud máxima de contexto no está confirmada en la información proporcionada; pasajes muy largos pueden truncarse.
- Aunque está etiquetado como multilingüe, el rendimiento puede variar entre idiomas; no hay métricas por idioma en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base `bge-m3` y de los datasets de entrenamiento.
- En producción, el coste de inferencia escala con el número de pares consulta-pasaje a puntuar; es necesario limitar el número de candidatos enviados al reranker.

## Enlaces

- Hugging Face (esta copia): https://huggingface.co/FangedSpectre/bge-reranker-v2-m3
- Repositorio oficial del modelo: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Backbone bge-m3: https://huggingface.co/BAAI/bge-m3
- Repositorio FlagEmbedding: https://github.com/FlagOpen/FlagEmbedding/tree/master
- Paper BGE-M3: https://arxiv.org/abs/2402.03216
- Paper BGE (referenciado en tags): https://arxiv.org/abs/2312.15503
- Modelo base xlm-roberta-base: https://huggingface.co/xlm-roberta-base
- Modelo base xlm-roberta-large: https://huggingface.co/FacebookAI/xlm-roberta-large
- Reranker v2 gemma: https://huggingface.co/BAAI/bge-reranker-v2-gemma
- Reranker v2 minicpm layerwise: https://huggingface.co/BAAI/bge-reranker-v2-minicpm-layerwise
- MiniCPM-2B-dpo-bf16: https://huggingface.co/openbmb/MiniCPM-2B-dpo-bf16
