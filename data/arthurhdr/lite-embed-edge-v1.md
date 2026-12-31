# arthurhdr/lite-embed-edge-v1

## Resumen

lite-embed-edge-v1 es un modelo de embeddings semánticos bilingüe (portugués de Brasil e inglés) desarrollado por arthurhdr y publicado en diciembre de 2026. Deriva de google/embeddinggemma-300m e intfloat/multilingual-e5-small mediante destilación de conocimiento y un proceso de compresión en tres niveles, y se distribuye únicamente en formato ONNX cuantizado (INT4 e INT8) con proyección Matryoshka (dimensiones de salida 128d y 64d).

El objetivo del modelo es ejecutar búsqueda semántica y recuperación offline en dispositivos de recursos muy limitados: el paquete completo ocupa 17,2 MiB en disco y 34,7 MiB de RAM pico en un contenedor Rust sin Python con un límite duro de 64 MB. Frente a google/embeddinggemma-300m FP32 (1.210,8 MiB en disco), la reducción es de 70,4×, manteniendo un 93,82 % de retención compuesta y un 98,07 % de Mean Recall@5 según las mediciones del autor.

Es relevante ahora porque demuestra que un modelo de embeddings útil para búsqueda híbrida y RAG puede caber en entornos edge con cero swap, con paridad bit-exacta entre implementaciones Python y Rust. El autor recomienda para nuevos proyectos arthurhdr/lite-embed-edge-v2, con licencia Apache-2.0, mayor puntuación MTEB y 18,6 MiB en ONNX INT4; edge-v1 se mantiene por reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de embeddings tipo encoder, derivado por destilación de google/embeddinggemma-300m e intfloat/multilingual-e5-small |
| Parametros totales | No disponible (el modelo base embeddinggemma-300m tiene 300 M de parametros; los parametros del derivado no se detallan) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 y INT8 (ONNX); cabeceras Matryoshka de 128d y 64d |
| Idiomas soportados | Portugues de Brasil (pt) e ingles (en) |
| Licencia | Gemma (license_link: https://ai.google.dev/gemma/terms); el autor indica "MIT + Gemma" en la tabla comparativa |
| Formato de pesos | ONNX (carpetas int4/ e int8/) |
| Dimension de embedding | 128d y 64d (Matryoshka); 128d INT8 = 128 B/vec, 64d INT8 = 64 B/vec |
| Vocabulario | 10.240 tokens Unigram prunado para PT-BR, EN y CLI (0,63 MiB) |
| Tamano del repo | 0,1 GB |
| Libreria | ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder de frases para similitud semántica que produce vectores normalizados de 128 o 64 dimensiones gracias a proyecciones Matryoshka, lo que permite truncar la representación sin reentrenar. Se entrenó mediante destilación de conocimiento tomando como profesores dos modelos base (google/embeddinggemma-300m e intfloat/multilingual-e5-small), seguida de cuantización a INT4 e INT8. La model card no especifica el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO, dato que no está disponible para un modelo de embeddings.

Las innovaciones técnicas destacadas por el autor son el tokenizador Unigram prunado de 10.240 tokens (carga en 11,0 ms en Rust frente a los 1.576 ms de un BPE de 262k, es decir, 143× más rápido en arranque en frío), la paridad bit-exacta entre Python y Rust (mean_cos = 1,00000000, min_cos = 0,99999995, 0 diferencias de 12.800 en 100 sondas adversariales) y la integración en el contenedor Rust sin Python de dicha suite. La evaluación se realizó sobre el conjunto arthurhdr/lite-embed-bench-pt-en (720 muestras, sin solapamiento con los datos de entrenamiento) y sobre 12 tareas oficiales de MTEB v2 (14 subconjuntos, excluyendo Tatoeba).

## Capacidades

- Generación de embeddings de frases para similitud semántica, recuperación y agrupamiento en portugués de Brasil e inglés.
- Dimensiones configurables por Matryoshka: 128d y 64d, con cuantización INT4 o INT8.
- Búsqueda semántica offline en entornos restringidos (contenedor de 64 MB, cero swap, sin dependencia de Python).
- Tokenización rápida mediante vocabulario Unigram prunado optimizado para PT-BR, EN y comandos CLI.
- Paridad exacta entre inferencia en Rust y en Python con ONNX Runtime.
- Inferencia en CPU de un solo hilo (evaluada a 1 thread y BS=1).

## Casos de uso

- Búsqueda semántica embebida en aplicaciones de escritorio o móviles: el modelo ocupa 17,2 MiB en disco y 34,7 MiB de RAM, por lo que puede incluirse en un binario Rust para búsqueda de notas, correos o documentos sin conexión.
- Asistentes de línea de comandos con memoria semántica: el tokenizador prunado de 10.240 tokens carga en 11,0 ms, adecuado para herramientas CLI que necesitan arranque instantáneo y recuperación de comandos previos.
- RAG ligero en dispositivos edge: con 98,9 % de Recall@5 en la tarea de RAG medida por el autor, sirve para recuperar fragmentos de documentos localmente sin GPU ni servicio en la nube.
- Deduplicación y agrupamiento de textos bilingües PT-BR/EN: los embeddings de 64d permiten almacenar 64 B por vector, útil para agrupar grandes colecciones de correos o tickets en memoria.
- Filtrado de spam o clasificación por similitud en servicios de bajo presupuesto: el cálculo de similitud coseno sobre vectores de 128 B permite procesar lotes con poca CPU.
- Sistemas de recomendación basados en contenido en aplicaciones de noticias o catálogos: la ventana de 128d reduce el almacenamiento en un 24× respecto a vectores FP32 de 384d y permite indexación en memoria de miles de ítems.
- Detección de duplicados en pipelines de datos de entrenamiento a gran escala: combinado con una base vectorial ligera y procesamiento en Rust, se pueden lanzar millones de comparaciones en CPU.

## Benchmarks y rendimiento

Las métricas internas del autor se midieron con 1 hilo, BS=1 y Docker con cgroups de 64 MB, sobre el conjunto propio lite-embed-bench-pt-en (720 muestras):

| Variante | Disco | RAM pico | Cold-start | p50 en caliente | IOT R@1/R@5 | CLI NDCG@10/R@5 | RAG NDCG@10/R@5 | STS (rho) | Retencion comp. |
|---|---|---|---|---|---|---|---|---|---|
| BASE-00 (embeddinggemma-300m) | 1.210,8 MiB | 1.639,5 MiB | 7.911,4 ms | 128,3 ms | 91,5 % / 99,5 % | 96,3 % / 97,5 % | 98,7 % / 100,0 % | 88,79 | 100,0 % |
| T2-RS-I4-128-V3 (INT4 128d) | 17,2 MiB | 34,7 MiB | 83,2 ms | 15,7 ms | 82,5 % / 98,0 % | 89,7 % / 94,4 % | 94,0 % / 98,9 % | 85,83 | 93,82 % |
| T2-RS-I4-64-V3 (INT4 64d) | 17,2 MiB | 34,7 MiB | 83,2 ms | 15,7 ms | 75,0 % / 95,5 % | 84,6 % / 92,5 % | 90,1 % / 96,1 % | 82,65 | 88,56 % |
| T2-RS-I8-128-V3 (INT8 128d) | 26,2 MiB | 45,6 MiB | 84,6 ms | 8,1 ms | 82,5 % / 97,5 % | 88,1 % / 94,4 % | 92,9 % / 98,3 % | 85,43 | 92,99 % |

Evaluación pública MTEB v2 (12 tareas oficiales, 14 subconjuntos, Tatoeba excluida, mteb==2.28.16, 1 hilo CPU):

| Modelo | Licencia | Disco | RSS pico (1T) | Cold-start | p50 caliente | PT Avg (6) | XL PT↔EN (2) | EN BEIR (3) | Short-7 Avg | Overall (14) |
|---|---|---|---|---|---|---|---|---|---|---|
| google/embeddinggemma-300m | Gemma | 1.210,8 MiB | 1.226,6 MiB | 8.095 ms | 156,0 ms | 78,65 | 95,58 | 60,67 | 82,72 | 78,86 |
| arthurhdr/lite-embed-core-v1 (INT4 256d) | Gemma | 240,4 MiB | 356,3 MiB | 1.665 ms | 63,3 ms | 77,25 | 92,97 | 58,29 | 82,01 | 77,27 |
| intfloat/multilingual-e5-small | MIT | 470,0 MiB | 981,4 MiB | 8.260 ms | 33,7 ms | 72,06 | 87,17 | 45,96 | 72,31 | 68,78 |
| ibm-granite/granite-embedding-107m-multilingual | Apache-2.0 | 217,6 MiB | 946,5 MiB | 7.685 ms | 54,4 ms | 67,96 | 88,68 | 47,01 | 69,02 | 67,26 |
| lite-embed-edge-v1 (INT4 128d) | MIT + Gemma | 17,2 MiB | 34,7 MiB | 83,2 ms | 15,7 ms | 69,37 | 80,07 | 36,72 | 72,80 | 64,55 |
| lite-embed-edge-v1 (INT8 128d) | MIT + Gemma | 26,2 MiB | 45,6 MiB | 84,6 ms | 8,1 ms | 68,72 | 79,42 | 35,44 | 72,50 | 63,86 |
| paraphrase-multilingual-MiniLM-L12-v2 | Apache-2.0 | 476,4 MiB | 917,4 MiB | 7.037 ms | 30,3 ms | 66,77 | 80,84 | 29,01 | 72,90 | 62,27 |
| lite-embed-edge-v1 (INT4 64d MRL) | MIT + Gemma | 17,2 MiB | 34,7 MiB | 83,2 ms | 15,7 ms | 66,58 | 69,68 | 29,69 | 70,32 | 59,65 |
| BAAI/bge-small-en-v1.5 (EN) | MIT | 128,2 MiB | 682,7 MiB | 5.874 ms | 35,8 ms | 54,57 | 51,22 | 54,87 | 65,78 | 59,49 |
| static-similarity-mrl-multilingual-v1 | Apache-2.0 | 416,1 MiB | 952,9 MiB | 4.911 ms | 0,3 ms | 58,52 | 70,83 | 38,82 | 65,57 | 58,71 |
| all-MiniLM-L6-v2 (EN) | Apache-2.0 | 87,4 MiB | 627,1 MiB | 6.025 ms | 16,4 ms | 50,27 | 43,77 | 48,80 | 64,06 | 54,61 |

## Requisitos de hardware

- Memoria: 34,7 MiB de RAM pico en la variante INT4 y 45,6 MiB en INT8, medidos en Docker con límite de 64 MB y cero swap. Requisitos mínimos comerciales: 64 MB de memoria disponible.
- GPU: no requiere GPU; todo el benchmarking se hizo en CPU de un solo hilo (0,5 vCPU en el contenedor). Cualquier GPU moderna o incluso sin GPU (solo CPU) sirve.
- GPU de consumo: no aplica; el modelo cabe en cualquier equipo, incluidos Raspberry Pi o microcontroladores con memoria suficiente.
- Despliegue: ONNX Runtime en Rust (recomendado por el autor) o en Python; el paquete se distribuye como carpeta int4/ o int8/.
- Latencia: arranque en frío de 83,2 ms (INT4) o 84,6 ms (INT8); latencia p50 en caliente de 15,7 ms (INT4) y 8,1 ms (INT8) con 1 hilo y batch 1.
- Rendimiento: tokenizador cargando en 11,0 ms en Rust (frente a 1.576 ms del BPE de 262k).
- Almacenamiento de vectores: 128 B/vec en 128d INT8 y 64 B/vec en 64d INT8.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Licencia | Overall MTEB 14 | Tamano en disco |
|---|---|---|---|---|---|
| lite-embed-edge-v1 (INT4 128d) | no disponible | 128d (Matryoshka) | Gemma / MIT + Gemma | 64,55 | 17,2 MiB |
| intfloat/multilingual-e5-small | ~118 M | 384d | MIT | 68,78 | 470,0 MiB |
| paraphrase-multilingual-MiniLM-L12-v2 | ~118 M | 384d | Apache-2.0 | 62,27 | 476,4 MiB |
| BAAI/bge-small-en-v1.5 (solo EN) | ~33 M | 384d | MIT | 59,49 | 128,2 MiB |
| all-MiniLM-L6-v2 (solo EN) | ~23 M | 384d | Apache-2.0 | 54,61 | 87,4 MiB |

La comparativa deja claro que lite-embed-edge-v1 no busca liderar la tabla MTEB, sino ofrecer la mejor relación calidad-tamaño en el rango de decenas de MiB. Frente a multilingual-e5-small pierde entre 4 y 4,5 puntos de Overall, pero ocupa 27× menos disco. Frente a MiniLM queda 10 puntos por encima con 5× menos tamaño.

## Limitaciones y advertencias

- Sesgos: no se han publicado análisis de sesgos; por su entrenamiento en PT-BR e inglés presenta sesgos propios de los corpus de esos idiomas y de los modelos profesores.
- Alucinación: al ser un modelo de embeddings no genera texto, por lo que no produce alucinaciones lingüísticas, pero sí puede devolver similitudes irrelevantes en dominios fuera de los datos de entrenamiento.
- Cobertura lingüística: solo portugués de Brasil e inglés. No se han evaluado otros idiomas, y las métricas EN BEIR son relativamente bajas (36,72), inferiores a referencias monolingües como bge-small-en-v1.5 (54,87).
- Longitud de contexto: no disponible en la información proporcionada; conviene verificar la longitud máxima de secuencia antes de procesar documentos largos.
- Licencia: hereda los términos Gemma (no es Apache-2.0 ni MIT puro a pesar de la nomenclatura "MIT + Gemma" de la tabla). Para uso comercial es necesario revisar los términos de Google. Para quien priorice una licencia permisiva, el autor recomienda lite-embed-edge-v2 con Apache-2.0.
- Estado del modelo: el propio autor indica que hay una generación más nueva (v2) con mayor calidad y menor tamaño; edge-v1 está en mantenimiento solo para reproducibilidad.
- Reputación del repo: 0 descargas y 0 likes registrados, y modelo creado hace menos de una semana; conviene validar en producción.
- Producción: las mediciones se hicieron con 1 hilo y batch 1; no se han publicado resultados con batching grande ni con GPU, por lo que el throughput en producción real queda por verificar.
- Cuantización: la variante INT4 pierde entre 0,8 y 0,9 puntos de Overall MTEB frente a INT8, y la proyección 64d pierde unos 4,9 puntos adicionales frente a 128d.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arthurhdr/lite-embed-edge-v1
- Modelo recomendado de nueva generación: https://huggingface.co/arthurhdr/lite-embed-edge-v2
- Variante GGUF de v2: https://huggingface.co/arthurhdr/lite-embed-edge-v2-GGUF
- Suite lite-embedding-agent: https://github.com/arthurhdr/lite-embedding-agent
- Dataset de evaluación: https://huggingface.co/datasets/arthurhdr/lite-embed-bench-pt-en
- Modelo previo de la serie: https://huggingface.co/arthurhdr/lite-embed-core-v1
- Términos de licencia Gemma: https://ai.google.dev/gemma/terms
- Modelo base (profesor): https://huggingface.co/google/embeddinggemma-300m
- Modelo base (profesor): https://huggingface.co/intfloat/multilingual-e5-small
