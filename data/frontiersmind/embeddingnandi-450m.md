# FrontiersMind/EmbeddingNandi-450M

## Resumen

EmbeddingNandi-450M es un modelo de embeddings de frases desarrollado por FrontiersMind, construido sobre el encoder bidireccional NandiBERT-450M. Su función es convertir texto en vectores densos de 1.024 dimensiones para búsqueda semántica, generación aumentada por recuperación (RAG), agrupamiento y puntuación de similitud. Resuelve el problema de cubrir con un único modelo el inglés, 13 lenguas índicas en escritura nativa (además de texto romanizado como hinglish), árabe, indonesio y malayo, mercados donde los modelos multilingües genéricos suelen degradarse.

Arquitectura de encoder transformer con 28 capas, dimensión oculta de 1.024, atención de consultas agrupadas (8 cabezas de consulta, 2 de clave-valor), QK-norm y SwiGLU. Incorpora vocabulario multilingüe de 100.000 tokens compartido por la familia NandiBERT, almacenado como embedding factorizado de rango 512. El total de parámetros reales en safetensors es de 444.661.760.

Su relevancia actual radica en la ventana de contexto de 32.768 tokens, que permite embeber documentos completos sin trocear, y en el uso de Matryoshka Representation Learning, que permite truncar los vectores a 768, 512, 256 o 128 dimensiones con pérdida controlada. Se publica bajo licencia Apache-2.0 y es cargable con Sentence Transformers y transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer bidireccional (NandiBERT), 28 capas, hidden 1.024, GQA (8 cabezas consulta / 2 clave-valor), QK-norm, SwiGLU |
| Parametros totales | 444.661.760 (445M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible (la model card no documenta cuantizaciones; pesos en safetensors) |
| Idiomas soportados | en, hi, mr, pa, ta, te, kn, ml, bn, gu, as, or, ur, ne, ar, id, ms (mas texto indico romanizado) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 2,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de NandiBERT-450M, un encoder bidireccional de 28 capas y 1.024 dimensiones ocultas con atención de consultas agrupadas que reduce el coste de memoria en entradas largas (8 cabezas de consulta frente a 2 de clave-valor). El vocabulario de 100.000 tokens se guarda como embedding factorizado de rango 512, lo que rebaja el número de parámetros dedicados a la tabla de embeddings. La salida es un vector de 1.024 dimensiones obtenido por mean pooling sobre todos los tokens (incluido el prompt de tarea) seguido de normalización L2, y la comparación se hace con similitud coseno.

El entrenamiento emplea Matryoshka Representation Learning, de modo que el mismo vector puede truncarse a 768, 512, 256 o 128 dimensiones. Los prompts de tarea siguen el formato de EmbeddingGemma (por ejemplo `task: search result | query: `), lo que permite orientar el embedding hacia búsqueda, búsqueda de código, clasificación, agrupamiento o similitud. La model card no detalla el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de ajuste con datos sintéticos o preferencias; esos datos figuran como no disponibles.

## Capacidades

- Generación de embeddings de texto de 1.024 dimensiones con truncamiento Matryoshka a 768, 512, 256 y 128 dimensiones.
- Búsqueda semántica y recuperación de documentos en inglés, 13 lenguas índicas, árabe, indonesio y malayo.
- Procesamiento de texto indico romanizado (hinglish y variantes similares) dentro del mismo espacio vectorial.
- Soporte de prompts de tarea para especializar el vector según el uso (search result, query, classification, clustering, code search).
- Manejo de entradas de hasta 32.768 tokens sin troceado, adecuado para contratos, informes y artículos científicos completos.
- Búsqueda de código (evaluado en MTEB(Code, v1)).
- Puntuación de similitud entre pares de frases, útil para deduplicación y filtrado.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso por sí mismo; su función es exclusivamente de representación.

## Casos de uso

- Búsqueda semántica multilingüe en comercio electrónico: indexar catálogos en inglés e hindi y permitir consultas en cualquiera de los idiomas soportados, aprovechando que consultas y documentos comparten espacio vectorial.
- RAG sobre documentación legal o financiera: embeber contratos completos de hasta 32.000 tokens en una sola pasada, evitando la pérdida de contexto que introduce el troceado.
- Atención al cliente en India: recuperar respuestas de una base de conocimiento a partir de consultas en escritura nativa o en hinglish, con el mismo índice vectorial.
- Deduplicación de corpus masivos: usar los vectores truncados a 128 dimensiones para un filtrado rápido y barato, y recalcular a 1.024 solo los candidatos próximos.
- Búsqueda de código en repositorios internos: emplear el prompt de tarea de code search para localizar fragmentos relevantes a partir de descripciones en lenguaje natural.
- Agrupamiento y análisis de temas en encuestas o reseñas multilingües, con vectores de 256 dimensiones para reducir coste de almacenamiento.
- Filtrado y clasificación de contenido en pipelines de moderación, comparando cada documento contra prototipos de categoría.

## Benchmarks y rendimiento

Resultados de la model card, reevaluados por el autor con MTEB 2.26.19. La media es el promedio de las tres suites.

| Modelo | MTEB(eng, v2) | MTEB(Code, v1) | MTEB(Indic, v1) | Media |
|---|---|---|---|---|
| EmbeddingNandi-450M (445M) | 67,61 | 78,42 | 76,62 | 74,22 |
| EmbeddingGemma 2 (271M) | 67,53 | 78,27 | 68,39 | 71,40 |
| LFM2.5-Embedding-350M (354M) | 60,33 | 44,27 | 34,94 | 46,51 |
| Qwen3-Embedding-0.6B (596M) | 70,09 | 74,88 | 64,10 | 69,69 |
| pplx-embed-v1-0.6b (596M) | 62,01 | 75,21 | 63,83 | 67,02 |
| harrier-oss-v1-270m (268M) | 67,19 | 62,98 | 67,99 | 66,05 |
| multilingual-e5-large-instruct (560M) | 65,74 | 58,49 | 69,64 | 64,62 |

Desglose de MTEB(Indic, v1) por tipo de tarea:

| Modelo | Media (20) | Bitext Mining (2) | Classification (12) | Clustering (1) | Pair Classification (1) | Reranking (1) | Retrieval (2) | STS (1) |
|---|---|---|---|---|---|---|---|---|
| EmbeddingNandi-450M (445M) | 76,62 | 88,85 | 73,66 | 58,64 | 85,19 | 87,03 | 90,89 | 58,04 |
| EmbeddingGemma 2 (271M) | 68,39 | 62,88 | 70,46 | 31,65 | 75,14 | 85,34 | 83,84 | 36,81 |
| LFM2.5-Embedding-350M (354M) | 34,94 | 3,73 | 47,10 | 3,53 | 51,84 | 45,67 | 16,11 | -7,06 |
| Qwen3-Embedding-0.6B (596M) | 64,10 | 67,18 | 62,71 | 40,37 | 75,85 | 83,86 | 78,25 | 38,57 |
| pplx-embed-v1-0.6b (596M) | 63,83 | 68,60 | 62,91 | 26,56 | 64,34 | 86,30 | 83,54 | 40,22 |
| harrier-oss-v1-270m (268M) | 67,99 | 77,84 | 65,91 | 47,39 | 77,54 | 83,05 | 76,99 | 51,19 |
| harrier-oss-v1-0.6b (596M) | 70,64 | 80,32 | 68,59 | 51,45 | 79,50 | 82,48 | 81,23 | 53,26 |

## Requisitos de hardware

- Inferencia en float32: unos 1,8 GB de pesos (445M × 4 bytes), más activaciones; con 4 GB de VRAM se opera con comodidad en secuencias cortas.
- Inferencia en float16 o bfloat16: aproximadamente 0,9 GB de pesos; cabe en cualquier GPU consumer con 8 GB o más.
- En CPU: viable para lotes pequeños; el coste dominante es el procesamiento de secuencias largas, no el tamaño del modelo.
- GPU recomendadas: RTX 4090 o A10 para lotes moderados; A100 o H100 para indexación a gran escala con secuencias de 32K tokens.
- Despliegue: Sentence Transformers, transformers, y servidores de embeddings compatibles (por ejemplo, Text Embeddings Inference o vLLM en modo embedding, este último no confirmado en la model card).
- Throughput y latencia: no disponibles en la información proporcionada; dependen del hardware y de la longitud de secuencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MTEB(Indic) | MTEB(eng, v2) | Licencia |
|---|---|---|---|---|---|
| EmbeddingNandi-450M | 445M | 32.768 | 76,62 | 67,61 | Apache-2.0 |
| EmbeddingGemma 2 | 271M | 8.192 | 68,39 | 67,53 | no disponible en la información |
| Qwen3-Embedding-0.6B | 596M | 32.768 | 64,10 | 70,09 | no disponible en la información |
| harrier-oss-v1-0.6b | 596M | 32.768 | 70,64 | no disponible | no disponible en la información |

EmbeddingNandi-450M destaca en cobertura índica y en código, con ventaja clara sobre EmbeddingGemma 2 y Qwen3-Embedding en MTEB(Indic) pese a tener menos parámetros que Qwen3. En inglés queda ligeramente por debajo de Qwen3-Embedding-0.6B (67,61 frente a 70,09). La licencia Apache-2.0 es la más permisiva de la comparativa.

## Limitaciones y advertencias

- No es un modelo generativo: no puede responder preguntas ni razonar; solo produce representaciones vectoriales.
- Los resultados de benchmarks los ha generado el propio autor; conviene replicarlos de forma independiente antes de decisiones de producción.
- La model card no documenta el volumen ni la composición del corpus de entrenamiento, lo que dificulta auditar sesgos.
- Riesgo de sesgo lingüístico: el rendimiento en lenguas no cubiertas (por ejemplo, lenguas europeas distintas del inglés) no está evaluado y puede degradarse.
- La longitud efectiva de contexto puede ser inferior a los 32.768 tokens en la práctica; no se publican evaluaciones específicas de recuperación a máxima longitud.
- El uso de prompts de tarea es relevante para el rendimiento; omitirlos o usar formatos distintos al de EmbeddingGemma puede reducir la calidad de los vectores.
- El truncamiento Matryoshka introduce pérdida de precisión; validar cada dimensión en el caso de uso concreto.
- Licencia Apache-2.0 permite uso comercial, pero no hay garantías del autor sobre exactitud o idoneidad.
- El informe técnico aparece como "TODO" en la model card, por lo que no existe documentación detallada del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FrontiersMind/EmbeddingNandi-450M
- Modelo base NandiBERT-450M: https://huggingface.co/FrontiersMind/NandiBERT-450M
- Variante compacta EmbeddingNandi-150M: https://huggingface.co/FrontiersMind/EmbeddingNandi-150M
- NandiBERT-150M: https://huggingface.co/FrontiersMind/NandiBERT-150M
- Organización en Hugging Face: https://huggingface.co/FrontiersMind
- GitHub: https://github.com/FrontiersMindAI/
- Blog de lanzamiento: https://www.frontiersmind.ai/blog/embeddingnandi/
- Sitio web: https://www.frontiersmind.ai/
- Librería MTEB: https://github.com/embeddings-benchmark/mteb
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Informe técnico: no disponible (enlace marcado como TODO en la model card)
