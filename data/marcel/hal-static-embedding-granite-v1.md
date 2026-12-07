# marcel/hal-static-embedding-granite-v1

## Resumen

`hal-static-embedding-granite-v1` es un modelo de embeddings de texto estático desarrollado por el usuario marcel, destilado del modelo denso `ibm-granite/granite-embedding-311m-multilingual-r2` de IBM. Su nombre proviene de la técnica HAL (Hashed Additive Lookup), un esquema de lookup aditivo con hashing que sustituye la inferencia de un transformer por una suma ponderada de filas de una tabla de embeddings. El resultado es un encoder de 768 dimensiones que funciona directamente sobre bytes UTF-8, sin tokenizador ni vocabulario, con licencia Apache 2.0 y dependencias nulas más allá de la biblioteca estándar de Python.

El modelo resuelve el coste computacional de generar embeddings densos en producción: en lugar de ejecutar un transformer de 311M de parámetros por cada texto, HAL indexa n-gramas de palabras y de caracteres en tablas de buckets precalculadas (983.040 en total) y acumula filas int8. Según la model card, esto permite alcanzar más de 600.000 frases por segundo en CPU con una implementación compilada en Rust, con un arranque de unos 45 ms y un consumo de RAM prácticamente nulo gracias al memory-mapping del fichero safetensors.

Es relevante para escenarios donde el throughput y el coste importan más que la precisión absoluta: búsqueda semántica a gran escala, deduplicación, filtrado previo en pipelines RAG o clasificación ligera. El compromiso es una pérdida de calidad medible frente al modelo profesor: en el subconjunto de 7 tareas MTEB reportado, HAL obtiene una media de 0,7061 frente a 0,7614 del profesor, con un tamaño de repositorio de 384 MB frente a 623 MB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Hashed Additive Lookup (HAL): lookup aditivo de n-gramas con hashing FNV-1a + SplitMix64, sin tokenizador ni transformer |
| Parámetros totales | 379.749.120 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo estático, sin ventana de atención) |
| Tipos de cuantización | Pesos en int8 (`q_table`), `row_scales` y `proj_v` en fp16, `idf_scale` y `mean_offset` en fp32; tag de 8-bit |
| Idiomas soportados | Inglés y multilingüe (texto UTF-8 con n-gramas de bytes; ASCII en minúsculas, no-ASCII preservado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), más `config.json` y `hal_stdlib.py` |
| Dimensión del embedding | 768 |
| Buckets de hashing | 983.040 en total (262k uni, 262k bi, 131k tri, 65k four, 262k char 3–5-gramas) |
| Modelo base (profesor) | `ibm-granite/granite-embedding-311m-multilingual-r2` |
| Tamaño del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

HAL no es un transformer: es un encoder estático que transforma texto crudo en un vector de 768 dimensiones mediante un pipeline determinista. Primero extrae slices de bytes de palabras normalizadas (ASCII en minúsculas, UTF-8 no-ASCII preservado, etiquetas HTML eliminadas). Después hashea cinco flujos de n-gramas (unigramas, bigramas, trigramas, cuatrigramas de palabras y n-gramas de caracteres de 3 a 5) en tablas de buckets de tamaño potencia de dos usando FNV-1a de 64 bits combinado con SplitMix64. Cada bucket activo se pondera con TF sublineal (`1 + ln(tf)`) multiplicado por un IDF suavizado (`IDF^0.75`, parámetro `idf_scale`), se L2-normaliza el vector disperso de features y se acumulan las filas int8 correspondientes escaladas por `row_scales`. Por último, se proyecta con `proj_v` (rango × 768), se suma `mean_offset` y se L2-normaliza el embedding final.

El entrenamiento es una destilación por coseno directo desde el profesor Granite R2 de 311M y 768 dimensiones, con objetivos normalizados y `mean_offset`. El corpus son 150.000 textos equilibrados de múltiples dominios: AllNLI, Quora Duplicates, Sentence Compression, PubMedQA, Natural Questions y SciQ. La optimización se hizo en GPU con `SparseAdam` sobre la función `1 - cos(X W P + b, E_teacher)`, seguida de cuantización simétrica int8 por fila. La model card indica que el desarrollo se realizó con asistencia de IA (Gemini 4 Neon) y se inspira en Model2Vec, Engram y fastText.

## Capacidades

- Generación de embeddings de frases y textos para similitud semántica y feature extraction (pipeline `feature-extraction`, tarea `sentence-similarity`).
- Operación sin tokenizador: procesa bytes UTF-8 directamente, sin fichero de vocabulario y sin tokens `[UNK]`.
- Multilingüe con preservación de bytes no-ASCII, además de inglés con normalización ASCII.
- Inferencia con dependencias nulas: `hal_stdlib.py` usa solo `mmap` y `struct` de la biblioteca estándar de Python.
- Alto throughput en CPU: más de 600.000 frases por segundo con la implementación compilada en Rust (`rustc -O3`).
- Arranque rápido y huella de memoria mínima mediante memory-mapping del safetensors (unos 45 ms de inicio).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio: es exclusivamente un encoder de texto.

## Casos de uso

- Búsqueda semántica a gran escala: indexar millones de documentos con embeddings de 768 dimensiones generados a cientos de miles de frases por segundo en CPU, sin necesidad de GPUs ni de un tokenizador que procese cada consulta.
- Deduplicación de corpus: comparar pares de frases por similitud coseno para eliminar duplicados en datasets de entrenamiento o catálogos, aprovechando el throughput en CPU para lotes masivos.
- Filtrado previo en pipelines RAG: usar HAL como primera etapa de recuperación barata y reservar un modelo denso más pesado para el re-ranking de los candidatos, reduciendo el coste total del pipeline.
- Clasificación ligera y clustering de textos: agrupar tickets de soporte, reseñas o noticias por similitud de embedding sin infraestructura de GPU.
- Despliegue en entornos restringidos: servicios serverless o dispositivos con poca memoria donde no cabe un transformer de 311M, gracias a la inferencia con biblioteca estándar y memory-mapping.
- Prototipado rápido de aplicaciones de similitud: el script `hal_stdlib.py` permite obtener embeddings sin instalar dependencias, útil para demos y validaciones antes de adoptar un modelo mayor.
- Procesamiento por lotes de alto volumen: tareas de etiquetado semántico o enriquecimiento de datos donde el coste por documento es determinante y la pérdida de precisión frente al profesor es aceptable.

## Benchmarks y rendimiento

Subconjunto zero-shot de MTEB reportado en la model card (7 tareas):

| Modelo | Tamaño | STS-B | SICK-R | STS12 | STS15 | Bank77 | SciFact | TwSemAP | Media 7 tareas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `granite-embedding-311m-multilingual-r2` (profesor) | 623 MB | 0,7909 | 0,7079 | 0,7306 | 0,8607 | 0,9220 | 0,6976 | 0,6201 | 0,7614 |
| `hal-static-embedding-granite-v1` (150k, raw) | 384 MB | 0,7588 | 0,6687 | 0,6735 | 0,8268 | 0,8778 | 0,5610 | 0,5758 | 0,7061 |

La mayor degradación se observa en SciFact (0,5610 frente a 0,6976) y TwSemAP (0,5758 frente a 0,6201), tareas de recuperación y similitud de frases cortas; la menor, en STS15 (0,8268 frente a 0,8607). No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está diseñado para inferencia en CPU.
- Memoria: el repositorio ocupa 0,4 GB y la inferencia con `hal_stdlib.py` usa memory-mapping, con consumo de RAM cercano a cero más allá de las páginas accedidas.
- GPU: no necesaria. Cualquier CPU moderna sirve; no se especifican modelos de GPU recomendados.
- Consumer GPU: irrelevante para el despliegue, ya que el cuello de botella es la CPU y el ancho de banda de memoria.
- Opciones de despliegue: `hal_stdlib.py` (solo biblioteca estándar de Python) y `hal_rust.py` compilado con `rustc -O3` para máximo throughput. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: unos 45 ms de arranque y más de 600.000 frases por segundo en CPU con la versión Rust, según la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Dimensión | Licencia | Calidad (media 7 tareas MTEB) |
|---|---|---:|---:|---|---:|
| `hal-static-embedding-granite-v1` | Estático (HAL) | 379,7M | 768 | Apache 2.0 | 0,7061 |
| `ibm-granite/granite-embedding-311m-multilingual-r2` (profesor) | Transformer denso | 311M | 768 | Apache 2.0 | 0,7614 |
| Model2Vec (referencia citada) | Estático (destilado) | No disponible | No disponible | No disponible | No disponible |

La comparación directa disponible es con el modelo profesor: HAL sacrifica unos 5,5 puntos de media en el subconjunto MTEB a cambio de eliminar la tokenización, reducir el tamaño del repositorio y multiplicar el throughput en CPU. No se dispone de datos de benchmarks frente a otras alternativas estáticas en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de calidad frente al profesor: la media en 7 tareas MTEB cae de 0,7614 a 0,7061, con degradación acusada en tareas de recuperación como SciFact.
- Modelo estático: no modela el orden de las palabras más allá de los n-gramas hasheados ni el contexto global; la semántica compleja y las negaciones pueden representarse de forma deficiente.
- Colisiones de hashing: el esquema de buckets fijos puede mezclar n-gramas distintos, lo que introduce ruido en el embedding, especialmente en vocabulario poco frecuente.
- Idiomas: aunque se declara multilingüe, la normalización solo aplica minúsculas a ASCII; el rendimiento en idiomas no latinos o con escrituras complejas no está documentado.
- Sesgos: no se documentan evaluaciones de sesgo; al destilarse de Granite R2, puede heredar los sesgos del corpus del profesor y del corpus de destilación (AllNLI, Quora, PubMedQA, etc.).
- Alucinación: no aplica en el sentido generativo, pero los embeddings pueden producir similitudes espurias en textos fuera de dominio.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica falta de validación por la comunidad.
- Dependencia de scripts propios: la inferencia requiere `hal_stdlib.py` o `hal_rust.py` del repositorio; no hay integración con librerías estándar de embeddings como sentence-transformers.
- Los resultados de benchmarks provienen únicamente de la model card del autor y no han sido replicados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/marcel/hal-static-embedding-granite-v1
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-311m-multilingual-r2
- Implementación Rust: https://github.com/marcelbischoff/static-encoder/blob/autoresearch/dec5/hal_rust.py
- Model2Vec (inspiración): https://github.com/MinishLab/model2vec
- fastText (inspiración): https://fasttext.cc/
