# alejandro-rodriguez/galician-reranker-me5-base

## Resumen

galician-reranker-me5-base es un cross-encoder de reordenación (reranker) especializado en gallego para texto legal y administrativo, desarrollado por alejandro-rodriguez. Se obtiene por fine-tuning y destilación a partir de intfloat/multilingual-e5-base, un transformer de 278 millones de parámetros, y su función es recibir un par pregunta-pasaje y devolver una puntuación de relevancia entre 0 y 1 para reordenar los resultados de un recuperador de primera etapa como BM25.

El modelo se destila desde BAAI/bge-reranker-v2-m3 (568M) sobre preguntas en gallego relativas al Diario Oficial de Galicia (DOG), dos boletines provinciales y debates del Parlamento de Galicia, además de pares legales y administrativos traducidos automáticamente desde el español. Su relevancia práctica es doble: por un lado, ofrece una alternativa de la mitad de tamaño que el profesor con rendimiento equivalente sobre BM25 en el conjunto DOG-RAG; por otro, la propia model card documenta con honestidad sus límites, incluyendo que no mejora a un recuperador denso gallego de primera etapa y que pierde frente a bge-reranker-v2-m3 en un segundo conjunto de evaluación.

Se trata de un modelo de nicho (35 descargas en el momento de la ficha), pensado para pipelines RAG sobre normativa gallega, no para uso generalista. La licencia MIT y la compatibilidad con text-embeddings-inference facilitan su despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer cross-encoder (encoder-only, basado en XLM-RoBERTa vía multilingual-e5-base) |
| Parametros totales | 278.044.417 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (pregunta y pasaje concatenados, truncados) |
| Tipos de cuantizacion | no disponible (repo en safetensors fp32/fp16; no se documentan GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | gallego (gl) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Funcion de salida | logit a través de sigmoide (configurado en config_sentence_transformers.json) |
| Modelo base | intfloat/multilingual-e5-base |
| Modelo profesor (destilacion) | BAAI/bge-reranker-v2-m3 |
| Libreria | sentence-transformers >= 6.2 |
| Pipeline | text-ranking |
| Tamano del repo | 1.1 GB |

## Arquitectura y entrenamiento

El modelo es un cross-encoder construido sobre la arquitectura de multilingual-e5-base, que a su vez deriva de XLM-RoBERTa. A diferencia de un bi-encoder, procesa conjuntamente la consulta y el pasaje en una sola pasada del transformer, lo que permite modelar interacciones token a token entre ambos; el coste es que no puede precalcular representaciones y debe evaluar cada par por separado. La salida es un logit único transformado mediante sigmoide para obtener una puntuación de relevancia entre 0 y 1. No requiere prefijos ni instrucciones, y el par completo se trunca a 512 tokens.

El entrenamiento combina destilación desde BAAI/bge-reranker-v2-m3 con datos en gallego: preguntas sobre el DOG, dos boletines provinciales y debates del Parlamento de Galicia, más pares legales y administrativos traducidos automáticamente del español. Los conjuntos de datos citados son SINAI/ALIA-es-legal-administrative-triplets y proxectonos/corpus_dominio_legal_administrativo_tmp. La model card no detalla el número exacto de tokens de entrenamiento ni la composición porcentual del dataset, ni si se aplicaron etapas de RLHF o DPO (no aplicable habitualmente en rerankers). Como referencia de eficiencia, el modelo reordenó los 9.170 pares de test en 28 s sobre una GPU L4, frente a 77 s del profesor.

## Capacidades

- Reordenación de pasajes: asigna una puntuación de relevancia a pares (pregunta, pasaje) para reordenar los resultados de un recuperador de primera etapa.
- Dominio legal y administrativo gallego: entrenado específicamente sobre normativa del DOG, boletines provinciales y debates parlamentarios.
- Integración con sentence-transformers: API `CrossEncoder` con métodos `rank` y `predict`.
- Sin necesidad de prefijos ni instrucciones: la consulta y el pasaje se pasan directamente.
- Salida calibrada entre 0 y 1 mediante sigmoide, apta para umbrales de corte.
- Compatibilidad con text-embeddings-inference y endpoints de Hugging Face.
- Capacidades multilingües: limitadas al gallego; no se documenta rendimiento en otras lenguas.
- No soporta tool calling, agentes, visión ni audio: es un modelo de ranking, no generativo.

## Casos de uso

- RAG sobre normativa gallega: reordenar los 10 mejores fragmentos recuperados por BM25 antes de pasarlos a un generador, mejorando el MRR de 0,780 a 0,804 en el conjunto DOG-RAG. Es el escenario para el que fue diseñado y el que mejor evidencia tiene.
- Asistentes de consulta administrativa: responder preguntas sobre plazos, subvenciones o procedimientos del DOG, donde la precisión del fragmento citado es crítica y un reranker reduce las alucinaciones del generador al filtrar pasajes irrelevantes.
- Búsqueda documental en boletines provinciales: indexar y ordenar resultados de búsqueda sobre corpus legales con vocabulario gallego específico, aprovechando el entrenamiento en ese dominio.
- Análisis de debates parlamentarios: localizar intervenciones relevantes en transcripciones del Parlamento de Galicia para investigación o periodismo.
- Pipelines de cumplimiento normativo: verificar qué resolución o artículo responde a una consulta interna, con umbral de puntuación para descartar pasajes por debajo de un valor de corte.
- Evaluación de recuperadores: usar el modelo como juez de relevancia en experimentos de recuperación, comparando configuraciones de primera etapa sobre un corpus gallego.
- Filtrado previo a generación en entornos con recursos limitados: al tener 278M parámetros, cabe en GPUs modestas y puede desplegarse junto a un recuperador BM25 en el mismo nodo.

## Benchmarks y rendimiento

Evaluación sobre proxectonos/dog-rag: 502 preguntas (917 paráfrasis) sobre 122 documentos del DOG, índice de 36.318 fragmentos de 250 palabras con solapamiento de 50, recuperación top 10 y retención de top 3; P@3, R@3 y MRR a nivel de documento.

Sobre BM25 top 10:

| Reranker | Parametros | Licencia | P@3 | R@3 | MRR |
|---|---|---|---|---|---|
| este modelo | 278M | MIT | 0.553 | 0.894 | 0.804 |
| BAAI/bge-reranker-v2-m3 | 568M | Apache-2.0 | 0.546 | 0.886 | 0.800 |
| Alibaba-NLP/gte-multilingual-reranker-base | 306M | Apache-2.0 | 0.536 | 0.896 | 0.795 |
| jinaai/jina-reranker-v3 (referencia) | 0.6B | CC BY-NC 4.0 | 0.541 | 0.881 | 0.789 |
| ninguno (orden BM25) | | | 0.519 | 0.878 | 0.780 |
| mixedbread-ai/mxbai-rerank-base-v2 | 494M | Apache-2.0 | 0.522 | 0.858 | 0.760 |
| Qwen/Qwen3-Reranker-0.6B | 596M | Apache-2.0 | 0.515 | 0.865 | 0.751 |

Sobre bge-m3 top 10:

| Reranker | P@3 | R@3 | MRR |
|---|---|---|---|
| BAAI/bge-reranker-v2-m3 | 0.534 | 0.899 | 0.807 |
| este modelo | 0.546 | 0.895 | 0.805 |
| jinaai/jina-reranker-v3 (referencia) | 0.499 | 0.864 | 0.772 |
| Qwen/Qwen3-Reranker-0.6B | 0.498 | 0.852 | 0.742 |
| ninguno (orden bge-m3) | 0.500 | 0.846 | 0.740 |

Bootstrap emparejado por preguntas (10.000 muestras), diferencia de MRR e intervalo al 95 %: frente a bge-reranker-v2-m3 sobre BM25 top 10, +0,004 [−0,013, +0,021], p = 0,65; sobre bge-m3 top 10, −0,002 [−0,019, +0,014], p = 0,65 (el valor de p aparece truncado en la model card). Ninguna diferencia es significativa. Sobre un segundo conjunto de prueba (preguntas DOG 2025 revisadas), con BM25 top 10, el modelo obtiene MRR 0,744 frente a 0,801 de bge-reranker-v2-m3, por lo que la equivalencia no se traslada a preguntas de otra fuente. Con el recuperador denso alejandro-rodriguez/galician-embedding-me5-base como primera etapa, el MRR baja de 0,833 a 0,816, es decir, el reranker perjudica en ese caso.

## Requisitos de hardware

- VRAM estimada: en fp16, aproximadamente 0,6 GB para los pesos (278M parámetros); con activaciones y batch, entre 1 y 2 GB según tamaño de lote y longitud de secuencia.
- GPU recomendadas: NVIDIA L4 (usada en la evaluación, fp16), T4, A10, RTX 3090, RTX 4090, A100 y H100; cualquier GPU con al menos 2-4 GB de VRAM puede ejecutarlo.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060, RTX 4090 y similares; también en CPU para volúmenes bajos.
- Opciones de despliegue: sentence-transformers (librería de referencia), text-embeddings-inference, endpoints de Hugging Face; no se documentan despliegues con vLLM, llama.cpp u Ollama (no es un modelo generativo y no hay GGUF oficial).
- Latencia y throughput: 9.170 pares en 28 s sobre una L4 en fp16, aproximadamente 327 pares/s; el profesor tarda 77 s (unos 119 pares/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MRR (BM25 top 10) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| galician-reranker-me5-base | 278M | 512 | 0.804 | MIT | Hugging Face |
| BAAI/bge-reranker-v2-m3 | 568M | 8192 (según model card del original) | 0.800 | Apache-2.0 | Hugging Face |
| Alibaba-NLP/gte-multilingual-reranker-base | 306M | 8192 (según model card del original) | 0.795 | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-Reranker-0.6B | 596M | 32768 (según model card del original) | 0.751 | Apache-2.0 | Hugging Face |

La ventaja competitiva del modelo es el tamaño reducido (278M) con licencia MIT y especialización en gallego; la desventaja es que su ventana de 512 tokens es menor que la de los alternativos multilingües y que su ventaja sobre bge-reranker-v2-m3 no es estadísticamente significativa y desaparece en el segundo conjunto de evaluación.

## Limitaciones y advertencias

- Sesgos: entrenado sobre corpus administrativos y parlamentarios gallegos, puede infrarepresentar registros coloquiales o variantes dialectales; no se documenta un análisis de sesgos.
- Riesgo de alucinación: bajo en sentido estricto (no genera texto), pero puede asignar puntuaciones altas a pasajes léxicamente similares pero jurídicamente irrelevantes; conviene calibrar umbrales con datos propios.
- Limitación de contexto: 512 tokens para la concatenación de pregunta y pasaje; pasajes largos se truncan y pueden perder la parte relevante.
- Limitación de idioma: solo gallego; el rendimiento en español u otras lenguas no está documentado.
- No mejora a un recuperador denso gallego: con galician-embedding-me5-base como primera etapa, el MRR baja de 0,833 a 0,816; la model card recomienda usarlo sobre BM25 o un recuperador multilingüe general.
- Generalización limitada: en el segundo conjunto de prueba pierde frente a bge-reranker-v2-m3 (0,744 frente a 0,801), por lo que la equivalencia en DOG-RAG no se traslada a otras fuentes de preguntas.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero el modelo base multilingual-e5-base tiene licencia MIT y el profesor bge-reranker-v2-m3 es Apache-2.0; conviene verificar la cadena de licencias en producción.
- Madurez: versión v0.1-rerank1 con 35 descargas; no hay garantía de mantenimiento ni de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alejandro-rodriguez/galician-reranker-me5-base
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-base
- Modelo profesor: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Recuperador denso gallego relacionado: https://huggingface.co/alejandro-rodriguez/galician-embedding-me5-base
- Código de entrenamiento y evaluación: https://github.com/alejandrorodriguezalvarez884-dot/galician-retrieval
- Conjunto de evaluación: https://huggingface.co/datasets/proxectonos/dog-rag
- Corpus legal y administrativo: https://huggingface.co/datasets/proxectonos/corpus_dominio_legal_administrativo_tmp
- Conjunto de tripletas: https://huggingface.co/datasets/SINAI/ALIA-es-legal-administrative-triplets
- Marco de evaluación: https://github.com/proxectonos/nos-rag-eval
- Paper de referencia: https://arxiv.org/abs/2402.05672
