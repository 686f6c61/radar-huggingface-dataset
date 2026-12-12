# allenai/specter3-small

## Resumen

SPECTER3-small es un modelo de embeddings de texto desarrollado por Ai2 (Allen Institute for AI) como parte de la familia SPECTER3, sucesora de SPECTER2/SciRepEval. Se trata de un bi-encoder denso de 268 millones de parámetros, afinado a partir de `microsoft/harrier-oss-v1-270m` (arquitectura Gemma 3 de 18 capas), especializado en recuperación de información sobre literatura científica y patentes. Genera un único vector L2-normalizado de 640 dimensiones por entrada, con soporte de representación Matryoshka (640, 512 y 256 dimensiones) y binarización.

El modelo resuelve el problema de la búsqueda semántica y el emparejamiento en dominios científicos: recuperación de pasajes y artículos para una consulta, similitud paper-to-paper, citas, enlaces de entidades y desambiguación de autores. Está entrenado sobre datos de Semantic Scholar, logs de Asta y datasets externos, con etiquetado asistido por modelos de ranking y evaluación, y se publica junto con datos, código, benchmarks y un informe técnico.

Es relevante porque ofrece una alternativa compacta (270M) dentro de una familia que abarca desde 0,6B hasta 4B, además de un modelo de interacción tardía (multi-vector). Su licencia Apache 2.0 y su tamaño reducido lo hacen viable para despliegues con recursos limitados, siempre que el caso de uso sea literatura científica o de patentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Bi-encoder transformer denso (Gemma 3, 18 capas), pooling del último token |
| Parámetros totales | 268.098.176 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenado hasta 4.096 tokens; lee documentos completos de hasta 32K tokens |
| Tipos de cuantización | Binarización de embeddings (signo, distancia Hamming); Matryoshka a 640, 512 y 256 dimensiones; cuantizaciones de pesos no especificadas |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería sentence-transformers) |

## Arquitectura y entrenamiento

SPECTER3-small es un bi-encoder denso construido sobre Gemma 3 (18 capas, 270M de parámetros). Cada texto se codifica de forma independiente, de modo que los documentos se embeben una sola vez y se indexan; la comparación se realiza por similitud coseno sobre el vector resultante (pooling del último token, L2-normalizado). Incorpora aprendizaje de representación Matryoshka, lo que permite truncar el vector a 512 o 256 dimensiones y renormalizarlo, o binarizarlo y comparar por distancia Hamming para reducir el índice.

El entrenamiento parte de tareas de SPECTER-Bench: consultas del asistente de investigación Asta (citas textuales, papers, afirmaciones, descripciones abstractivas), citas, búsqueda en Semantic Scholar, citas de patentes, PatentMatch, QASPER, enlace de entidades BELB y desambiguación de autores S2AND. La pérdida es contrastiva InfoNCE con 10 negativos duros por ejemplo más negativos in-batch, sobre filas limpias mediante un filtro de falsos negativos. En la mayoría de tareas el modelo también aprende de las puntuaciones del reranker cross-encoder zerank-2 mediante destilación KL, entrenando solo con filas que el profesor ordena correctamente. Se realizó una época (1.682 actualizaciones), temperatura 0,05 e inputs de hasta 4.096 tokens. Para tareas asimétricas, la consulta se prefija con una instrucción breve en lenguaje natural; los documentos y entradas simétricas no llevan instrucción, de modo que cada paper se embebe una vez y se reutiliza entre tareas.

Nota técnica relevante: SPECTER3-small debe ejecutarse con atención eager; con la atención SDPA por defecto, los lotes de textos de distinta longitud producen embeddings corruptos.

## Capacidades

- Generación de embeddings de texto para recuperación semántica de artículos, pasajes, patentes y consultas.
- Similitud paper-to-paper para recomendación de literatura relacionada.
- Recuperación asimétrica consulta-documento mediante instrucciones de tarea en la consulta.
- Soporte de representación Matryoshka: vectores de 640, 512 y 256 dimensiones con renormalización.
- Binarización de embeddings para índices compactos comparados por distancia Hamming.
- Procesamiento de documentos largos de hasta 32K tokens en inferencia (entrenado a 4.096).
- Cobertura de tareas de enlace de entidades y desambiguación de autores (BELB, S2AND).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un modelo de embeddings, no generativo.

## Casos de uso

- Búsqueda semántica de literatura científica: indexar un corpus de papers una sola vez (cada documento se embebe de forma independiente) y recuperar los más relevantes para una consulta con instrucción de tarea, usando similitud coseno sobre vectores de 640 dimensiones.
- Recomendación de artículos relacionados: embeber cada paper (título y abstract o texto completo) sin instrucción y calcular similitud paper-to-paper para sugerir lecturas afines.
- RAG sobre literatura científica: usar el modelo como recuperador en pipelines de generación aumentada, alimentando pasajes recuperados a un LLM para responder preguntas de investigación.
- Gestión de citas y referencias: identificar papers citantes y citados mediante embeddings de citas y búsqueda en Semantic Scholar.
- Emparejamiento paper-revisor: agrupar y asignar manuscritos a revisores según similitud temática, aprovechando la ventana de hasta 32K tokens para leer documentos completos.
- Búsqueda en patentes: recuperación y emparejamiento de patentes mediante los datos de citas de patentes y PatentMatch incluidos en el entrenamiento.
- Enlace de entidades y desambiguación de autores: resolver menciones de entidades (BELB) y agrupar publicaciones por autor (S2AND) en bases de datos bibliográficas.
- Despliegue con índice reducido: para corpus masivos, truncar a 256 dimensiones o binarizar los vectores y usar distancia Hamming, reduciendo el coste de almacenamiento y búsqueda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una sección de evaluación y el dataset `allenai/specter-bench`, pero no incluye cifras concretas (MMLU, HumanEval, GSM8K u otras) en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 0,6 GB solo para pesos (268M parámetros); en fp32, alrededor de 1,1 GB. Con overhead de activaciones y lotes, se recomienda al menos 2-4 GB.
- GPU recomendadas: cualquier GPU con 4 GB o más; una RTX 4090, A100 o H100 ofrecen margen amplio para lotes grandes y alto throughput.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070, RTX 4090 y similares con 4 GB o más de VRAM.
- Opciones de despliegue: sentence-transformers, Text Embeddings Inference (TEI), endpoints compatibles; el tag `text-embeddings-inference` y `endpoints_compatible` indica soporte para infraestructura de serving de embeddings.
- Latencia y throughput: no disponibles en la información proporcionada.
- Advertencia de despliegue: debe configurarse atención eager en lugar de SDPA para evitar embeddings corruptos con lotes de longitudes variables.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dimensiones de salida | Licencia | Notas |
|---|---|---|---|---|---|
| SPECTER3-small | 270M | 4.096 entrenamiento / 32K inferencia | 640 (Matryoshka 640/512/256) | Apache 2.0 | Base Gemma 3, denso |
| SPECTER3-base | 0,6B | 4.096 entrenamiento | 1.024 (Matryoshka 1.024/512/256) | Apache 2.0 | Base Qwen3, denso |
| SPECTER3-large | 4B | 4.096 entrenamiento | 2.560 (Matryoshka 2.560/1.024/512/256) | Apache 2.0 | Base Qwen3, denso |
| SPECTER3-late | 0,6B | 8.192 | 128 por token (multi-vector) | Apache 2.0 | Base Qwen3.5, interacción tardía, MaxSim |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre literatura científica y patentes, puede heredar sesgos de esos corpus.
- Riesgo de alucinación: no aplica directamente al ser un modelo de embeddings, pero los vectores pueden producir recuperaciones irrelevantes si el dominio de consulta se aleja del científico o de patentes.
- Limitaciones de idioma: solo inglés; el rendimiento en otros idiomas no está garantizado.
- Limitaciones de dominio: diseñado para publicaciones científicas y patentes, no como modelo de embeddings de propósito general.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero Ai2 indica que está pensado para investigación y educación conforme a sus Responsible Use Guidelines.
- Caveat de producción: es obligatorio usar atención eager; con SDPA por defecto los embeddings se corrompen en lotes de longitudes variables.
- La longitud de entrenamiento es de 4.096 tokens; aunque puede leer documentos de hasta 32K, el comportamiento más allá de la ventana de entrenamiento no está garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/allenai/specter3-small
- Colección SPECTER3: https://huggingface.co/collections/allenai/specter3
- Paper: https://allenai.org/papers/specter3
- Modelo base: https://huggingface.co/microsoft/harrier-oss-v1-270m
- Dataset de evaluación: https://huggingface.co/datasets/allenai/specter-bench
- Responsible Use Guidelines: https://allenai.org/responsible-use
- Demo: no disponible
