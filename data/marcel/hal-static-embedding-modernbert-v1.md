# marcel/hal-static-embedding-modernbert-v1

## Resumen

HAL (Hashed Additive Lookup) es un modelo de embeddings de texto estático destilado de `lightonai/modernbert-embed-large` (1024 dimensiones). Lo desarrolla el usuario marcel y se publica bajo licencia Apache 2.0. A diferencia de un transformer, no realiza inferencia neuronal en tiempo de ejecución: convierte el texto en un vector disperso de características hasheadas (palabras y n-gramas de caracteres) y acumula filas `int8` de una tabla de embeddings precalculada. Esto elimina el tokenizador, el vocabulario y los tokens desconocidos, operando directamente sobre bytes UTF-8.

El modelo resuelve el problema del coste de inferencia en búsqueda semántica y similitud de frases a gran escala. Frente a un transformer de 395M parámetros como su profesor, HAL alcanza un 92,1% de su rendimiento medio en una suite de 7 tareas MTEB (0,7370 frente a 0,8000) con un motor Rust que procesa más de 600.000 frases por segundo en CPU, sin GPU. Además supera a `bekko-static-embedding-v1` (0,7370 frente a 0,7277) siendo algo más pequeño (395 MB frente a 410 MB) y alcanza el 95,1% de `all-MiniLM-L6-v2`, superándolo en recuperación densa sobre SciFact (0,6465 frente a 0,6451).

Es relevante ahora porque ofrece una alternativa 100% Apache 2.0, entrenada sobre un corpus estrictamente libre de licencias no comerciales, para pipelines de recuperación y deduplicación donde el coste por consulta o la latencia son críticos. El modelo está pensado exclusivamente para inglés y su uso es de extracción de características (feature-extraction) y similitud de frases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Static embedding por hashed additive lookup (sin transformer, sin tokenizador) |
| Parametros totales | No disponible (tabla de buckets: 868.352 buckets; rank 448; proyeccion 448x1024) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (sin ventana de atencion; depende de la longitud del texto de entrada) |
| Tipos de cuantizacion | Tabla `q_table` en int8, `row_scales` en fp16, `proj_v` en fp16, `idf_scale` y `mean_offset` en fp32 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura no es un transformer. Dado un texto UTF-8, el modelo extrae palabras normalizadas (ASCII en minusculas, UTF-8 no ASCII preservado, etiquetas HTML eliminadas) y calcula cinco flujos de hashing con FNV-1a de 64 bits y SplitMix64 sobre tablas de buckets de potencia de dos: 262.144 unigramas, 262.144 bigramas, 65.536 trigramas, 16.384 cuatrigramas y 262.144 n-gramas de caracteres de longitud 3 a 5, sumando 868.352 buckets. Cada bucket activo se pondera con TF sublineal (`1 + ln(tf)`) multiplicado por IDF suavizado (`IDF^0.75`, controlado por `idf_scale`), se normaliza L2 el vector disperso y se acumulan las filas `int8` correspondientes (rango 448) escaladas por `row_scales`. Finalmente se proyecta con `proj_v` (448x1024), se suma `mean_offset` y se normaliza L2 el embedding resultante de 1024 dimensiones.

El entrenamiento es una destilacion en dos etapas desde el profesor `lightonai/modernbert-embed-large` sobre un corpus de 550.000 documentos y consultas estrictamente limpio comercialmente (sin datasets NC): AllNLI, Sentence Compression (Apache 2.0), PubMedQA (MIT) y Natural Questions (CC-BY-SA 3.0), con prefijos `search_document:` y `search_query:`. La etapa 1 es una regresion Ridge en forma cerrada sobre GPU-CSR (`alpha=0.10`, `rank=448`); la etapa 2 es destilacion directa por similitud coseno (`lr=1.2e-3`, 4 epocas). Los dos modelos se combinan con un model soup (0,55 x Ridge + 0,45 x Coseno) y se aplica cuantizacion simetrica int8 por fila. El autor declara que la investigacion se realizo con asistencia de IA (Gemini 4 Neon) y cita como inspiracion Model2Vec, Engram y fastText.

## Capacidades

- Generacion de embeddings de texto de 1024 dimensiones para similitud de frases y recuperacion semantica.
- Extraccion de caracteristicas (feature-extraction) sin tokenizador ni vocabulario; no produce tokens `[UNK]`.
- Procesamiento directo de bytes UTF-8 con eliminacion de etiquetas HTML y normalizacion de mayusculas ASCII.
- Dos backends de inferencia: `hal_stdlib.py` (solo biblioteca estandar de Python, mapea `model.safetensors` con `mmap`, sin dependencias pip) y `hal_rust.py` (Rust compilado con `rustc -O3` via `ctypes`, solo `std`).
- Rendimiento en CPU: aproximadamente 386 frases/s con el backend Python y mas de 600.000 frases/s con el backend Rust.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio: es un codificador estatico de frases.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Busqueda semantica a gran escala: indexar y consultar millones de documentos en CPU con el backend Rust a mas de 600.000 frases/s, evitando el coste de GPU de un transformer y manteniendo un 92,1% del rendimiento del profesor en la suite MTEB de 7 tareas.
- Deduplicacion y near-duplicate detection en pipelines de datos: calcular embeddings de 1024 dimensiones por documento y agrupar por similitud coseno con un coste de memoria de 395 MB y sin dependencias externas.
- Clasificacion y clustering de textos cortos: usar los embeddings como caracteristicas de entrada para clasificadores lineales o k-means en tareas como Bank77, donde el modelo obtiene 0,9112.
- Recuperacion densa en dominios cientificos: el modelo supera a `all-MiniLM-L6-v2` en SciFact (0,6465 frente a 0,6451), por lo que es adecuado para busqueda sobre literatura cientifica en ingles.
- Filtrado y enrutamiento de consultas en produccion: dado su bajo coste por frase, puede usarse como primera etapa de recuperacion (retrieval previo) antes de un reranker mas costoso.
- Despliegue en entornos restringidos: el backend de biblioteca estandar de Python permite ejecutar el modelo en sistemas sin permisos de instalacion de paquetes ni compilador, mapeando directamente el archivo safetensors.
- Moderacion y agrupacion de tickets de soporte: agrupar incidencias por similitud semantica en ingles con latencia despreciable en CPU.

## Benchmarks y rendimiento

Resultados de la suite zero-shot de 7 tareas MTEB publicados en la model card:

| Modelo | Tipo / licencia | Tamano | STS-B | SICK-R | STS12 | STS15 | Bank77 | SciFact | TwSemAP | Media 7 tareas |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `modernbert-embed-large` (profesor) | Transformer 395M (Apache 2.0) | No disponible | 0,8267 | 0,7671 | 0,7420 | 0,8738 | 0,9454 | 0,6993 | 0,7454 | 0,8000 |
| `all-MiniLM-L6-v2` | Transformer 22M (Apache 2.0) | 91 MB | 0,8203 | 0,7758 | 0,7237 | 0,8539 | 0,9295 | 0,6451 | 0,6786 | 0,7753 |
| `hal-static-embedding-modernbert-v1` | Static lookup (Apache 2.0) | 395 MB | 0,7648 | 0,7079 | 0,6817 | 0,8295 | 0,9112 | 0,6465 | 0,6170 | 0,7370 |
| `bekko-static-embedding-v1` | Static oficial | 410 MB | 0,7824 | 0,6467 | 0,6659 | 0,8231 | 0,9204 | 0,6693 | 0,5864 | 0,7277 |
| `hal-static-embedding-granite-v1` | Static lookup (Apache 2.0) | 384 MB | 0,7588 | 0,6687 | 0,6735 | 0,8268 | 0,8778 | 0,5610 | 0,5758 | 0,7061 |

Throughput declarado: aproximadamente 386 frases/s con el backend Python estandar y mas de 600.000 frases/s con el backend Rust en CPU. No se publican datos de latencia por frase ni de rendimiento en GPU.

## Requisitos de hardware

- VRAM estimada: no aplica; la inferencia es en CPU y el modelo ocupa 395 MB en disco (tabla int8 mas escalas y proyeccion en fp16/fp32).
- GPU recomendadas: no aplica; el modelo no usa GPU para inferencia.
- Cabe en cualquier equipo consumer: el backend Python mapea el safetensors con `mmap`, por lo que la memoria residente puede ser inferior al tamano total del archivo.
- Opciones de despliegue: `hal_stdlib.py` (solo biblioteca estandar de Python, sin pip) y `hal_rust.py` (Rust compilado con `rustc -O3` via `ctypes`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 386 frases/s en Python y mas de 600.000 frases/s en Rust, medidos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media 7 tareas MTEB | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hal-static-embedding-modernbert-v1` | No disponible (static lookup, 395 MB) | No disponible | 0,7370 | Apache 2.0 | Hugging Face |
| `bekko-static-embedding-v1` | No disponible (static, 410 MB) | No disponible | 0,7277 | No disponible | Hugging Face |
| `all-MiniLM-L6-v2` | 22M | No disponible | 0,7753 | Apache 2.0 | Hugging Face |
| `modernbert-embed-large` (profesor) | 395M | No disponible | 0,8000 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta evaluado y previsiblemente sera bajo.
- Al ser un modelo estatico, no captura contexto dependiente de la posicion ni dependencias sintacticas de largo alcance; el orden de las palabras solo se refleja parcialmente mediante n-gramas.
- Riesgo de colisiones de hashing en los buckets, que puede introducir ruido en las representaciones de vocabulario poco frecuente.
- No es un modelo generativo: no produce texto, no razona, no ejecuta codigo ni soporta tool calling.
- No se han publicado evaluaciones de sesgo ni de robustez frente a texto adversarial.
- Aunque la licencia es Apache 2.0 y el corpus se declara limpio comercialmente, el autor indica que la investigacion se realizo con asistencia de IA; conviene revisar la procedencia de los datos antes de un uso en produccion regulada.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de los resultados publicados.

## Enlaces

- Hugging Face: https://huggingface.co/marcel/hal-static-embedding-modernbert-v1
- Modelo base (profesor): https://huggingface.co/lightonai/modernbert-embed-large
- Model2Vec (inspiracion): https://github.com/MinishLab/model2vec
- fastText (inspiracion): https://fasttext.cc/
