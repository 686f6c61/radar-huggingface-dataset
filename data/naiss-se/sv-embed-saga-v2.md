# naiss-se/sv-embed-saga-v2

## Resumen

`naiss-se/sv-embed-saga-v2` es un modelo de embeddings de texto en sueco y escandinavo, desarrollado por Birger Moëll para la National Academic Infrastructure for Supercomputing in Sweden (NAISS), sobre el trabajo previo de Niclas Hertzberg con `SagaEmbed/saga-embed_v1`. Se trata de un encoder compacto de ~404 millones de parámetros con dimensión nativa de 1024 y soporte de Matryoshka Representation Learning (MRL), lo que permite truncar los vectores a 512, 256, 128 o 64 dimensiones sin reentrenar.

Su relevancia radica en que ofrece una alternativa soberana para RAG y búsqueda semántica en sueco, danés, noruego e inglés, sin necesidad de exportar documentos sensibles a APIs externas. Según la model card, el modelo lidera `SweFaqRetrieval` con 85,56 y obtiene 94,23 en `NorwegianCourtsBitextMining`, posicionándose como la base semántica de la pila de IA sueca de NAISS junto a modelos de decisión y LLMs post-entrenados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | ~404,22 M (394.781.696 según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors y ONNX; la model card menciona uso en fp16) |
| Idiomas soportados | sueco (sv), danés (da), noruego (no), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo se basa en ModernBERT, un encoder transformer con atención optimizada para secuencias largas, y produce embeddings de dimensión nativa 1024 con truncamiento Matryoshka hasta 64 dimensiones. La model card menciona entrenamiento con "prompt-dropout Matryoshka" y fusión en el espacio de pesos (weight-space merging) como innovaciones técnicas destacadas.

Los datos de entrenamiento comprenden 214.150 tripletas suecas de recuperación, cross-lingual, STS y clustering, filtradas con control de calidad ISO 2859-1 y decontaminadas contra MTEB Swedish y EuroEval, excluyendo noticias con copyright, `JO`, `COURTS` y datos personales. A esto se añaden 250.000 muestras de `DDSC/nordic-embedding-training-data`. El modelo se entrenó, según la model card, en un MacBook Pro con chip M5.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación.
- Soporte multilingüe en sueco, danés, noruego e inglés, con especial énfasis en sueco y datos institucionales.
- Matryoshka Representation Learning: vectores truncables a 512, 256, 128 y 64 dimensiones.
- Recuperación asimétrica pregunta-respuesta (evaluado en `SweRiksdagQARetrieval`).
- Clustering y deduplicación de corpus suecos.
- Clasificación de texto (sentimiento, categorías, idioma nórdico).
- Pair classification y bitext mining (`NorwegianCourtsBitextMining`).
- Uso como base para enrutamiento de decisiones de latencia ultrabaja (<10 ms) y recuperación de precedentes por kNN.
- Compatible con Text Embeddings Inference (TEI) y endpoints.

## Casos de uso

- RAG soberano para administración pública sueca: el modelo indexa documentación municipal, académica y sanitaria sin enviar datos sensibles a APIs externas, gracias a su licencia Apache 2.0 y su rendimiento de 85,56 en `SweFaqRetrieval`.
- Búsqueda empresarial multilingüe: con soporte para sv, da, no y en, permite consultas cruzadas entre idiomas nórdicos e inglés en un mismo índice vectorial.
- Enrutamiento de decisiones de latencia ultrabaja: la model card lo describe como Tier-0 de una cascada de decisión de tres niveles, resolviendo más de la mitad de decisiones administrativas de alta confianza en menos de 10 ms antes de invocar un LLM.
- Recuperación de precedentes por kNN sin entrenamiento: indexar 44.000 casos históricos de agencias en 512 dimensiones Matryoshka ocupa solo 43 MB en fp16, con votación kNN en menos de 2 ms (71,6% en el tribunal de apelación ÖNH).
- Clustering y deduplicación de corpus: agrupar documentos suecos para minería de negativos duros o eliminación de duplicados en pipelines de datos.
- Filtrado de seguridad OOD: detectar entradas fuera de distribución antes de invocar un LLM, reduciendo costes y alucinaciones.
- Clasificación de sentimiento y categorías en reseñas o tickets: con 95,30 en `SwedishSentimentClassification.v2`, es adecuado para análisis de opinión en sueco.

## Benchmarks y rendimiento

La model card presenta resultados en `NAISS-SweEmbed v1`, un benchmark interno de 10 tareas abiertas (no integrado aún en MTEB upstream), evaluado en bf16 sobre NVIDIA H200 con `mteb 2.28.6`.

| Rank | Modelo | Params | 10-Task Mean | Retrieval (4) | Clustering (2) | Classification (3) | Pair Clf (1) | SweFaq | SweRiksdagQA | SweAcademic | Sentim.v2 |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | Qwen3-Embedding-8B | 7.567M | 86,41 | 89,36 | 67,59 | 91,64 | 96,53 | 78,08 | 86,78 | 75,76 | 95,30 |
| 2 | Qwen3-Embedding-4B | 4.022M | 83,79 | 86,11 | 63,94 | 90,04 | 95,48 | 72,79 | 86,01 | 71,79 | 92,16 |
| 3 | multilingual-e5-large-instruct | 560M | 82,03 | 85,41 | 61,02 | 87,09 | 95,32 | 75,56 | 81,45 | 64,64 | 97,27 |
| 4 | **sv-embed-saga-v2** | **404M** | **81,62** | **88,28** | 49,23 | 89,70 | 95,53 | **85,56** | 84,6* | no disponible | no disponible |

\*El valor de `SweRiksdagQA` aparece truncado en la información proporcionada; la model card cita 84,67 en el texto descriptivo.

Otros datos citados en la model card: 91,69 en `WikipediaRetrievalMultilingual`, 94,23 en `NorwegianCourtsBitextMining`, y 94,69 de SDB con 0,0070 ECE y 86,11% Macro-F1 al fusionar con `sv-decision-qwen35-4b` en `SwedishDecisionBench v1`.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,8 GB en fp16 para el modelo completo (404M parámetros); ~43 MB para 44.000 vectores indexados en 512 dimensiones Matryoshka en fp16.
- GPU recomendadas: la evaluación oficial se realizó en NVIDIA H200 en bf16; por tamaño, cabe en cualquier GPU con ≥2 GB de VRAM.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y GPUs integradas con suficiente memoria; también en CPU.
- Opciones de despliegue: sentence-transformers, Text Embeddings Inference (TEI), ONNX Runtime, y endpoints compatibles.
- Latencia y throughput: la model card reporta <10 ms para enrutamiento Tier-0 y <2 ms para votación kNN de precedentes; no se publican cifras de throughput de embeddings por segundo.

## Comparativa con modelos similares

| Modelo | Params | Contexto | 10-Task Mean | Retrieval (4) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sv-embed-saga-v2 | 404M | no disponible | 81,62 | 88,28 | Apache 2.0 | Hugging Face |
| Qwen3-Embedding-4B | 4.022M | no disponible | 83,79 | 86,11 | no disponible en la ficha | Hugging Face |
| multilingual-e5-large-instruct | 560M | no disponible | 82,03 | 85,41 | no disponible en la ficha | Hugging Face |
| Qwen3-Embedding-8B | 7.567M | no disponible | 86,41 | 89,36 | no disponible en la ficha | Hugging Face |

El modelo de NAISS es el más pequeño de los cuatro comparados y supera a los dos modelos mayores en recuperación sueca (88,28 frente a 86,11 y 89,36, con diferencia mínima respecto al 8B), aunque queda por debajo en clustering (49,23 frente a 61-67).

## Limitaciones y advertencias

- El benchmark `NAISS-SweEmbed v1` es interno y no está integrado en MTEB upstream; la comparabilidad con resultados públicos de MTEB puede no ser directa.
- Rendimiento inferior en clustering (49,23) frente a modelos más grandes como Qwen3-Embedding o multilingual-e5.
- La longitud máxima de contexto no está documentada en la información disponible, lo que dificulta planificar casos de uso con documentos largos.
- El entrenamiento se realizó con datos filtrados para excluir noticias con copyright, `JO`, `COURTS` y PII, lo que puede limitar el rendimiento en dominios legales o periodísticos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo está optimizado para sueco y nórdico; su rendimiento fuera de esos idiomas no está documentado.
- Riesgo de alucinación no aplica directamente al ser un modelo de embeddings, pero la calidad de la recuperación depende de la calidad del índice y de los datos indexados.
- La model card es la única fuente de benchmarks; no se han verificado de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/naiss-se/sv-embed-saga-v2
- Paper (PDF): https://huggingface.co/naiss-se/sv-embed-saga-v2/blob/main/paper/paper.pdf
- Dataset `swe-riksdag-qa-retrieval`: https://huggingface.co/datasets/naiss-se/swe-riksdag-qa-retrieval
- Dataset `swe-academic-clustering`: https://huggingface.co/datasets/naiss-se/swe-academic-clustering
- Dataset `swedish-decision-bench-v1`: https://huggingface.co/datasets/naiss-se/swedish-decision-bench-v1
- Modelo `sv-decision-qwen35-4b`: https://huggingface.co/naiss-se/sv-decision-qwen35-4b
- Modelo `sv-decision-gemma4-31b`: https://huggingface.co/naiss-se/sv-decision-gemma4-31b
- Modelo base `SagaEmbed/saga-embed_v1`: https://huggingface.co/SagaEmbed/saga-embed_v1
- Perfil del autor previo: https://huggingface.co/nicher92
