# athrael-soju/ColQwen3.5-4.5B-v4

## Resumen

ColQwen3.5-4.5B-v4 es un modelo de recuperación visual de documentos (visual document retrieval) desarrollado por el usuario independiente athrael-soju. Se construye mediante fine-tuning del modelo base Qwen/Qwen3.5-4B y emplea una arquitectura de interacción tardía estilo ColBERT (late interaction), generando embeddings multi-vector por documento en lugar de un único vector denso. Con 4.544.510.464 parámetros (4,5B) y embeddings de 2048 dimensiones, el modelo procesa páginas de documento como imágenes, lo que permite recuperar información sin necesidad de OCR ni de extracción de texto previa.

El modelo destaca por combinar un tamaño contenido (4,5B parámetros) con un rendimiento competitivo frente a alternativas de mayor tamaño en los benchmarks ViDoRe. Ocupa la primera posición por media nDCG@10 en las 8 tareas públicas de ViDoRe V3 con 67,14, superando a modelos de 8B y 9B parámetros como EVIE-8B (66,45) o pplx-embed-v2-late-9b (64,95). Además, incorpora embeddings Matryoshka que permiten truncar las representaciones de 2048 hasta 64 dimensiones con una degradación controlada del rendimiento, lo que facilita el ajuste entre precisión y coste de indexación.

Su relevancia actual radica en que ofrece recuperación documental multimodal multilingüe (inglés, francés, alemán, español, italiano y portugués) con licencia Apache 2.0, lo que lo hace apto para uso comercial. El modelo se distribuye en formato safetensors y es compatible con la librería sentence-transformers mediante la clase MultiVectorEncoder.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5) con atención bidireccional y cabeza de interacción tardía estilo ColBERT (multi-vector) |
| Parametros totales | 4.544.510.464 (4,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (hasta 1.792 tokens visuales por página según la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; admite truncado de embeddings Matryoshka a 1024, 512, 256, 128 y 64 dimensiones) |
| Idiomas soportados | en, fr, de, es, it, pt |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se adapta para recuperación de documentos visuales mediante una estrategia de interacción tardía multi-vector: cada página de documento se codifica como un conjunto de vectores (hasta 1.792 tokens visuales por página) y la similitud con la consulta se calcula agregando las similitudes por token, siguiendo el esquema ColBERT. Una innovación clave es el uso de atención bidireccional (is_causal: false en la configuración), que requiere transformers>=5.2.0; versiones anteriores ignoran este ajuste, ejecutan atención causal y producen embeddings distintos. Los embeddings son de 2048 dimensiones con soporte Matryoshka, lo que permite truncarlos a 1024, 512, 256, 128 o 64 dimensiones conservando los primeros valores de cada vector y re-normalizando.

El entrenamiento combina varios conjuntos de datos orientados a recuperación visual y multimodal: vidore/colpali_train_set, openbmb/VisRAG-Ret-Train-Synthetic-data, openbmb/VisRAG-Ret-Train-In-domain-data, llamaindex/vdr-multilingual-train, Tevatron/docmatix-ir y Tevatron/wiki-ss-nq. La model card no detalla el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; esa información no está disponible.

## Capacidades

- Recuperación visual de documentos: codifica páginas de documento como imágenes y las indexa como embeddings multi-vector para búsqueda semántica.
- Interacción tardía (late interaction) estilo ColBERT: puntuación por token entre consulta y documento, con mayor granularidad que los embeddings densos únicos.
- Embeddings Matryoshka: truncado de 2048 a 1024, 512, 256, 128 o 64 dimensiones con re-normalización, ajustando el tamaño del índice.
- Multilingüismo: consultas y documentos en inglés, francés, alemán, español, italiano y portugués.
- Procesamiento sin OCR: trabaja directamente sobre la imagen de la página, capturando texto, tablas, gráficos y maquetación.
- Compatibilidad con sentence-transformers mediante MultiVectorEncoder (encode_query / encode_document / similarity).
- No se documentan capacidades de generación de texto, tool calling, agentes ni visión general más allá de la codificación para recuperación.

## Casos de uso

- Búsqueda empresarial sobre archivos escaneados: indexar facturas, contratos y formularios como imágenes y recuperar páginas relevantes ante consultas en lenguaje natural, sin pipeline de OCR.
- Recuperación en documentación financiera: localizar tablas y cifras en informes anuales o estados financieros (tareas Finance EN/FR del benchmark ViDoRe V3), donde el modelo obtiene 72,49 y 56,09 de nDCG@10 respectivamente.
- Gestión documental multilingüe: desplegar un único índice para corpus en español, francés, alemán, italiano, portugués e inglés, útil en organizaciones con documentación en varios idiomas.
- Asistente de investigación sobre literatura científica: recuperar figuras, tablas y páginas de artículos (tareas Physics y Computer Science, con 53,29 y 82,86 de nDCG@10) para alimentar sistemas RAG.
- Recuperación en entornos regulados (farmacéutico, energía, RR. HH.): localizar políticas, informes y expedientes a partir de capturas de página, con un rendimiento de 70,85 en Pharma y 70,21 en HR.
- Indexación a gran escala con presupuesto de almacenamiento ajustado: usar el truncado Matryoshka a 256 o 128 dimensiones para reducir el índice a una fracción de su tamaño y mantener una calidad razonable.
- Motor de búsqueda interna para portales corporativos: integrar el modelo como recuperador en un pipeline RAG que alimente a un LLM generador, aprovechando su licencia Apache 2.0 para uso comercial.

## Benchmarks y rendimiento

Resultados nDCG ×100 según mteb 2.26.3, con embeddings completos de 2048 dimensiones y hasta 1.792 tokens visuales por página.

ViDoRe V3 (nDCG@10):

| Industrial | Finance EN | Finance FR | Pharma | Energy | Physics | Computer Science | HR | Media |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 59,27 | 72,49 | 56,09 | 70,85 | 72,08 | 53,29 | 82,86 | 70,21 | 67,14 |

ViDoRe V1 (nDCG@5):

| ArxivQA | DocVQA | InfoVQA | ShiftProject | SynAI | SynEnergy | SynGov | SynHealth | TabFQuAD | TAT-DQA | Media |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 93,18 | 68,08 | 94,65 | 96,05 | 100,00 | 98,63 | 99,26 | 100,00 | 97,40 | 83,68 | 93,09 |

ViDoRe V2 (nDCG@5):

| BioMedical Lectures | ESG Reports HL | ESG Reports | Economics Reports | Media |
|---:|---:|---:|---:|---:|
| 69,33 | 77,33 | 68,91 | 63,54 | 69,78 |

Rendimiento con embeddings truncados (Matryoshka):

| Dim | Tamano del indice | V1 | V2 | V3 (8 publicas) |
|---:|---:|---:|---:|---:|
| 2048 | 1x | 93,09 | 69,78 | 67,14 |
| 1024 | 1/2 | 93,03 | 70,06 | no disponible (dato truncado en la model card) |

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en BF16, el modelo ocupa aproximadamente 9,1 GB, por lo que se recomienda al menos 12 GB de VRAM para cargar los pesos y procesar imágenes.
- GPU recomendadas: A100, H100 o L40S para indexación a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) para desarrollo y despliegue en un solo equipo.
- Cabe en GPU de consumo: sí, en tarjetas con 12-16 GB o más en BF16; con cuantización a 8 bits o 4 bits podría ajustarse en GPUs de 8-10 GB, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: sentence-transformers (MultiVectorEncoder) es la vía documentada; requiere transformers>=5.2.0 y sentence-transformers[image]>=6.0.0. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Dim | V1 (nDCG@5) | V2 (nDCG@5) | V3 publico (nDCG@10) | Licencia |
|---|---:|---:|---:|---:|---:|---|
| ColQwen3.5-4.5B-v4 (este modelo) | 4,5B | 2048 | 93,09 | 69,78 | 67,14 | apache-2.0 |
| tencent/EVIE-8B | 8,4B | 4096 | 92,90 | 74,12 | 66,45 | no disponible |
| tencent/EVIE-4.5B | 4,5B | 2048 | 92,86 | 72,92 | 65,88 | no disponible |
| Microsoft/microsoft-embedding-1-large | no disponible | 1024 | no disponible | no disponible | 66,24 | no disponible |
| perplexity-ai/pplx-embed-v2-late-9b | 8,4B | 128 | 90,67 | 68,96 | 64,95 | no disponible |
| webAI-Official/webAI-ColVec1.1-4b | 4,5B | 640 | 90,91 | 66,60 | 64,24 | no disponible |

Frente a EVIE-4.5B, de idéntico tamaño y dimensión, este modelo obtiene mejores resultados en V1 y V3 pero peor en V2 (69,78 frente a 72,92). En V3 público supera a todas las alternativas listadas, incluidas las de 8B y 9B parámetros. Las cifras de los modelos comparados provienen del repositorio de resultados de MTEB con fecha 2026-11-18.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en recuperación: no genera texto ni responde preguntas; debe combinarse con un LLM en un pipeline RAG.
- Riesgo de alucinación no aplica directamente a la recuperación, pero la calidad de las respuestas finales dependerá del generador que consuma los documentos recuperados.
- Dependencia estricta de transformers>=5.2.0: versiones anteriores ignoran is_causal: false, ejecutan atención causal y producen embeddings incompatibles, por lo que los índices construidos con versiones distintas no son comparables.
- Idiomas limitados a seis (en, fr, de, es, it, pt); el rendimiento en otras lenguas no está documentado.
- El rendimiento en tareas industriales y de física es notablemente inferior (59,27 y 53,29 en V3) que en informática o finanzas, lo que sugiere menor robustez en dominios con maquetación o terminología específicas.
- El truncado Matryoshka reduce el tamaño del índice pero puede degradar la calidad; la model card solo publica resultados completos hasta 1024 dimensiones.
- El modelo tiene pocas descargas (190) y likes (4) en el momento de la consulta, lo que indica una validación comunitaria limitada.
- No se documentan sesgos específicos ni evaluaciones de robustez frente a documentos de baja calidad, rotados o manuscritos.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/athrael-soju/ColQwen3.5-4.5B-v4
- Resultados por tarea (mteb): https://huggingface.co/athrael-soju/ColQwen3.5-4.5B-v4/tree/main/results
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset vidore/colpali_train_set: https://huggingface.co/datasets/vidore/colpali_train_set
- Dataset openbmb/VisRAG-Ret-Train-Synthetic-data: https://huggingface.co/datasets/openbmb/VisRAG-Ret-Train-Synthetic-data
- Dataset openbmb/VisRAG-Ret-Train-In-domain-data: https://huggingface.co/datasets/openbmb/VisRAG-Ret-Train-In-domain-data
- Dataset llamaindex/vdr-multilingual-train: https://huggingface.co/datasets/llamaindex/vdr-multilingual-train
- Dataset Tevatron/docmatix-ir: https://huggingface.co/datasets/Tevatron/docmatix-ir
- Dataset Tevatron/wiki-ss-nq: https://huggingface.co/datasets/Tevatron/wiki-ss-nq
- Ejemplos de documentos para pruebas: https://huggingface.co/datasets/sentence-transformers/example-documents
