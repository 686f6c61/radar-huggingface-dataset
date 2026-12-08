# allenai/specter3-base

## Resumen

SPECTER3-base es un modelo de embeddings de texto especializado en literatura científica y patentes, desarrollado por Ai2 (Allen Institute for AI) como sucesor de SPECTER2 en el marco del proyecto SciRepEval. Se trata de un bi-encoder denso de 596 millones de parámetros (0,6B) construido sobre microsoft/harrier-oss-v1-0.6b, una arquitectura Qwen3 de 28 capas, que produce un único vector L2-normalizado de 1.024 dimensiones por entrada, comparable mediante similitud coseno.

El modelo resuelve el problema de la recuperación semántica en dominios científicos: búsqueda de artículos y pasajes, recomendación de citas, coincidencia entre patentes, desambiguación de autores y enlace de entidades biomédicas. Frente a los embedders de propósito general, SPECTER3-base se ajusta finamente sobre tareas específicas de SPECTER-Bench con datos procedentes de Semantic Scholar, registros de Asta y patentes, lo que lo hace relevante para sistemas de RAG y motores de búsqueda académica que necesitan representaciones precisas en este dominio.

La familia SPECTER3 consta de cuatro modelos (small de 270M, base de 0,6B, large de 4B y late de interacción tardía), todos publicados bajo licencia Apache 2.0 con fecha de diciembre de 2026. La variante base aquí descrita equilibra tamaño y calidad, admite representaciones Matryoshka (truncables a 512 y 256 dimensiones) y binarización, y entrena con hasta 4.096 tokens aunque puede leer documentos completos de hasta 32K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bi-encoder denso (Qwen3, 28 capas) |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Entrenamiento hasta 4.096 tokens; lectura de documentos hasta 32K tokens |
| Tipos de cuantizacion | no disponible (pesos safetensors; admite truncado Matryoshka a 1.024, 512 y 256 dims y binarizacion) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria sentence-transformers) |

## Arquitectura y entrenamiento

SPECTER3-base es un bi-encoder denso basado en Qwen3 de 28 capas (modelo base microsoft/harrier-oss-v1-0.6b). Cada texto se codifica de forma independiente, lo que permite embeber cada documento una sola vez e indexarlo; la salida es un vector L2-normalizado de 1.024 dimensiones obtenido mediante last-token pooling y comparado por similitud coseno. Incorpora aprendizaje de representaciones Matryoshka, de modo que el vector puede truncarse a 512 o 256 dimensiones y renormalizarse, o binarizarse (signo) y compararse por distancia de Hamming para reducir el índice.

El ajuste fino se realiza sobre tareas de SPECTER-Bench: consultas del asistente de investigación Asta (citas textuales, papers, afirmaciones, descripciones abstractivas), citas, búsqueda en Semantic Scholar, citas de patentes, PatentMatch, QASPER, enlace de entidades BELB y desambiguación de autores S2AND. La pérdida es contrastiva InfoNCE con 10 negativos duros por ejemplo más negativos en lote, sobre filas limpiadas por un filtro de falsos negativos; en la mayoría de tareas el modelo también aprende de las puntuaciones del reranker cross-encoder zerank-2 mediante destilación KL, entrenando solo con filas que el profesor ordena correctamente. El entrenamiento denso consiste en una época (1.682 actualizaciones) con temperatura 0,05 e inputs de hasta 4.096 tokens. Para tareas asimétricas, la consulta se prefija con una instrucción breve en lenguaje natural, mientras que los documentos y entradas simétricas no llevan instrucción.

## Capacidades

- Generación de embeddings de texto para artículos científicos (título y resumen, o texto completo), pasajes, patentes y consultas.
- Recuperación semántica y búsqueda de papers o pasajes relevantes para una consulta.
- Recomendación de artículos relacionados y de citas (paper-to-paper similarity).
- Coincidencia entre patentes y citas de patentes.
- Coincidencia de papers con revisores y agrupación de papers por autor (desambiguación S2AND).
- Enlace de menciones de entidades biomédicas (BELB).
- Soporte de instrucciones de tarea para consultas asimétricas.
- Representaciones Matryoshka truncables y binarizables para indexación eficiente.
- Capacidades multilingües: limitadas al inglés.
- No soporta tool calling, agentes ni razonamiento multi-paso; es un modelo de embeddings, no generativo.

## Casos de uso

- Motor de búsqueda académica: indexar millones de artículos con un vector de 1.024 dimensiones por paper y recuperar los más relevantes ante una consulta, aprovechando el entrenamiento específico sobre búsqueda de Semantic Scholar y consultas de Asta.
- RAG sobre literatura científica: embeber pasajes de papers una sola vez y recuperar los fragmentos pertinentes para aumentar las respuestas de un LLM en dominios de investigación, con vectores truncables a 256 dimensiones para reducir el índice.
- Recomendación de artículos relacionados: calcular similitud paper-to-paper sin instrucción de tarea, reutilizando el mismo embedding de cada documento en múltiples tareas.
- Búsqueda y análisis de patentes: emparejar patentes con citas y detectar similitud entre documentos de patentes mediante el ajuste sobre PatentMatch y citas de patentes.
- Asignación de revisores: emparejar manuscritos con revisores potenciales comparando embeddings de papers y perfiles, apoyándose en la capacidad de leer documentos completos de hasta 32K tokens.
- Desambiguación de autores: agrupar publicaciones del mismo autor mediante distancias entre embeddings, usando el ajuste sobre S2AND.
- Enlace de entidades biomédicas: vincular menciones en textos biomédicos a entidades normalizadas mediante el ajuste sobre BELB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia una evaluación sobre SPECTER-Bench y enlaza un tech report (https://allenai.org/papers/specter3), pero no incluye cifras concretas en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en fp16 para los pesos (596M parámetros); en fp32, unos 2,4 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en fp16; A100, H100 o L40S para indexación a gran escala.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares con 6 GB o más.
- Opciones de despliegue: sentence-transformers (librería nativa), así como integración en pipelines de recuperación con FAISS, Qdrant, Milvus o pgvector para el índice vectorial.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension de salida | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| SPECTER3-base | 0,6B | 1.024 (Matryoshka 1.024/512/256) | 4.096 entrenamiento, 32K lectura | Apache 2.0 | Denso, científico |
| SPECTER3-small | 270M | 640 (Matryoshka 640/512/256) | no disponible | Apache 2.0 | Denso, científico |
| SPECTER3-large | 4B | 2.560 (Matryoshka) | no disponible | Apache 2.0 | Denso, científico |
| SPECTER3-late | 0,6B | 128 por token (multi-vector) | 8.192 | Apache 2.0 | Interacción tardía |

Las alternativas de propósito general (por ejemplo, embedders densos de 0,6B como el propio harrier-oss-v1-0.6b del que deriva) no están documentadas con cifras en la información disponible. La comparativa más directa es dentro de la propia familia SPECTER3, donde la variante base ofrece un equilibrio entre tamaño (0,6B) y dimensión de salida (1.024) frente a la small (270M, 640 dims) y la large (4B, 2.560 dims).

## Limitaciones y advertencias

- El modelo está entrenado y evaluado únicamente en inglés; su rendimiento en otros idiomas no está garantizado.
- Está diseñado específicamente para literatura científica y patentes; no es un embedder de propósito general y puede degradarse en dominios ajenos.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Riesgo de alucinación no aplica directamente (no genera texto), pero los embeddings pueden producir recuperaciones erróneas si el dominio se aleja del entrenamiento.
- La model card advierte que SPECTER3-small (Gemma 3) debe ejecutarse con atención eager; con SDPA por defecto, lotes de textos de distinta longitud producen embeddings corruptos. Esta advertencia no afecta a la variante base, pero conviene verificar la configuración de atención.
- Aunque la licencia es Apache 2.0, la model card indica que está destinado a uso de investigación y educativo conforme a las Responsible Use Guidelines de Ai2; conviene revisar dichas directrices antes de un despliegue comercial.
- El truncado Matryoshka y la binarización reducen la calidad de recuperación; deben validarse en el dominio concreto antes de usarse en producción.

## Enlaces

- Hugging Face: https://huggingface.co/allenai/specter3-base
- Colección SPECTER3: https://huggingface.co/collections/allenai/specter3
- Paper / tech report: https://allenai.org/papers/specter3
- Modelo base: https://huggingface.co/microsoft/harrier-oss-v1-0.6b
- Modelo base de SPECTER3-small: https://huggingface.co/microsoft/harrier-oss-v1-270m
- Modelo base de SPECTER3-large: https://huggingface.co/Octen/Octen-Embedding-4B
- Modelo base de SPECTER3-late: https://huggingface.co/perplexity-ai/pplx-embed-v2-late-0.6b
- Responsible Use Guidelines de Ai2: https://allenai.org/responsible-use
- Dataset de evaluación: https://huggingface.co/datasets/allenai/specter-bench
