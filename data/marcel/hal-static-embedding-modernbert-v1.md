# marcel/hal-static-embedding-modernbert-v1

## Resumen

HAL (Hashed Additive Lookup) es un modelo de embeddings de texto estático destilado de `lightonai/modernbert-embed-large`, un transformer de 395 millones de parámetros. El modelo resultante abandona por completo la arquitectura transformer en inferencia: no tiene tokenizador, no tiene vocabulario y no usa atención. En su lugar, opera directamente sobre bytes UTF-8, aplicando hashing FNV-1a sobre n-gramas de palabras y caracteres para construir un vector disperso que se proyecta a un embedding denso de 1024 dimensiones. Lo desarrolla el usuario `marcel` en Hugging Face, con licencia Apache 2.0 y un corpus estrictamente libre de datasets con restricciones no comerciales.

La relevancia del modelo está en su perfil de rendimiento: alcanza una media de 0,7361 en una suite MTEB de siete tareas, superando al modelo estático `bekko-static-embedding-v1` (0,7277) y quedando al 94,9 % de `all-MiniLM-L6-v2` (0,7753), pero con una velocidad de inferencia muy superior. El backend en Rust incluido procesa más de 600.000 frases por segundo en CPU, y el backend en Python puro, sin dependencias, alcanza unas 386 frases por segundo. El repositorio ocupa 0,4 GB y el modelo tiene 391.218.176 parámetros según los pesos en safetensors.

Es un modelo pensado para escenarios donde el coste de inferencia y el despliegue importan más que la calidad puntera: búsqueda semántica a gran escala, deduplicación, filtrado previo en pipelines de recuperación y sistemas embebidos. La model card indica que es investigación asistida por IA, generada con Gemini 4 Neon, y que está inspirado en Model2Vec, Engram y fastText.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Static embedding con hashed additive lookup (sin transformer en inferencia); destilado de un transformer ModernBERT |
| Parametros totales | 391.218.176 (según safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo estático, sin ventana de atención; procesa texto de longitud arbitraria mediante n-gramas) |
| Tipos de cuantizacion | Tabla `q_table` en int8, `row_scales` en fp16, `proj_v` en fp16, `idf_scale` y `mean_offset` en fp32; el repo incluye etiqueta 8-bit |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) |
| Dimension del embedding | 1024 |
| Buckets de hashing | 868.352 en total (262k uni, 262k bi, 65k tri, 16k four, 262k char 3–5-grams) |
| Rango de proyección | 448 |
| Modelo base (teacher) | `lightonai/modernbert-embed-large` |
| Tamano del repositorio | 0,4 GB |
| Backends de inferencia | `hal_stdlib.py` (Python estándar, sin dependencias) y `hal_rust.py` (Rust compilado con `rustc -O3` vía ctypes) |

## Arquitectura y entrenamiento

La arquitectura de inferencia no es un transformer. Dado un texto UTF-8, el modelo extrae porciones de bytes correspondientes a palabras normalizadas (ASCII en minúsculas, UTF-8 no ASCII preservado, etiquetas HTML eliminadas). A continuación aplica hashing de 64 bits FNV-1a con mezcla SplitMix64 sobre cinco flujos de n-gramas: palabras unigramas, bigramas, trigramas, cuatrogramas y n-gramas de caracteres de 3 a 5. Cada bucket activo se pondera con TF sublineal (`1 + ln(tf)`) multiplicado por un IDF suavizado elevado a 0,75, se normaliza L2 el vector disperso y se acumulan las filas int8 correspondientes (rango 448) escaladas por `row_scales`. Finalmente se proyecta con `proj_v` (448 × 1024), se suma `mean_offset` y se normaliza L2 el embedding resultante de 1024 dimensiones.

El entrenamiento es una destilación en dos etapas desde `lightonai/modernbert-embed-large` sobre un corpus de 534.500 documentos y consultas estrictamente libres de licencias no comerciales: AllNLI, Sentence Compression (Apache 2.0), PubMedQA (MIT, con prefijos `search_document:` y `search_query:`) y Natural Questions (CC-BY-SA 3.0). La etapa 1 es una regresión Ridge en forma cerrada sobre GPU con representación CSR (`alpha=0.10`, `rank=448`); la etapa 2 es una destilación directa de coseno (`lr=1.2e-3`, 4 épocas). Ambas se combinan mediante un model soup ponderado (0,55 × Ridge + 0,45 × coseno) y se cuantiza simétricamente por fila a int8. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de embeddings de frases y documentos de 1024 dimensiones para similitud semántica y recuperación densa.
- Extracción de características (`feature-extraction`) y similitud entre frases (`sentence-similarity`).
- Funcionamiento sin tokenizador: procesa bytes UTF-8 directamente, sin fichero de vocabulario y sin tokens `[UNK]`.
- Inferencia en CPU a muy alta velocidad: más de 600.000 frases por segundo con el backend Rust y unas 386 frases por segundo con el backend Python estándar.
- Despliegue sin dependencias: el backend Python solo usa la biblioteca estándar y mapea `model.safetensors` con `mmap`.
- Capacidades multilingües: limitadas al inglés según la model card.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un codificador estático, no un modelo generativo.
- No dispone de modo de razonamiento (thinking), visión ni audio.

## Casos de uso

- Búsqueda semántica a gran escala: indexar millones de documentos y consultas en un vector store usando los embeddings de 1024 dimensiones; el throughput de más de 600.000 frases por segundo en CPU permite reindexar corpus completos en minutos sin GPU.
- Deduplicación de datasets: comparar embeddings de pares de documentos para detectar near-duplicates en corpus de entrenamiento; la velocidad del backend Rust hace viable procesar colecciones de decenas de millones de registros en una sola máquina.
- Filtrado previo en pipelines RAG: usar HAL como primera etapa de recuperación barata sobre un corpus amplio y reservar un re-ranker o un modelo transformer más pesado para la etapa final, reduciendo el coste computacional del sistema.
- Clasificación y clustering de textos: agrupar tickets de soporte, reseñas o noticias por similitud de embedding con k-means o clasificadores lineales, aprovechando que el modelo no requiere GPU.
- Sistemas embebidos y edge computing: desplegar el backend Python estándar en entornos sin pip ni dependencias externas, o el backend Rust en dispositivos con CPU limitada, para tareas de similitud en local.
- Detección de similitud en tiempo real: calcular similitud coseno entre consultas y documentos en servicios de baja latencia, dado que la inferencia es una acumulación de filas y una proyección matricial de 448 × 1024.
- Recuperación científica: la model card destaca que supera a `all-MiniLM-L6-v2` en SciFact (0,6516 frente a 0,6451), por lo que es adecuado para búsqueda densa en literatura científica en inglés.

## Benchmarks y rendimiento

Resultados de la suite MTEB de siete tareas publicados en la model card:

| Modelo | Tipo / licencia | Tamano | STS-B | SICK-R | STS12 | STS15 | Bank77 | SciFact | TwSemAP | Media 7 tareas |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `modernbert-embed-large` (teacher) | Transformer 395M (Apache 2.0) | — | 0,8267 | 0,7671 | 0,7420 | 0,8738 | 0,9454 | 0,6993 | 0,7454 | 0,8000 |
| `all-MiniLM-L6-v2` | Transformer 22M (Apache 2.0) | 91 MB | 0,8203 | 0,7758 | 0,7237 | 0,8539 | 0,9295 | 0,6451 | 0,6786 | 0,7753 |
| `hal-static-embedding-modernbert-v1` | Static lookup (Apache 2.0) | 395 MB | 0,7633 | 0,7081 | 0,6807 | 0,8293 | 0,9064 | 0,6516 | 0,6135 | 0,7361 |
| `bekko-static-embedding-v1` | Static oficial | 410 MB | 0,7824 | 0,6467 | 0,6659 | 0,8231 | 0,9204 | 0,6693 | 0,5864 | 0,7277 |
| `hal-static-embedding-granite-v1` | Static lookup (Apache 2.0) | 384 MB | 0,7588 | 0,6687 | 0,6735 | 0,8268 | 0,8778 | 0,5610 | 0,5758 | 0,7061 |

Throughput declarado en la model card: más de 600.000 frases por segundo con el backend Rust en CPU y aproximadamente 386 frases por segundo con el backend Python estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo está diseñado para ejecutarse en CPU.
- GPU recomendadas: no se requiere GPU; no se han publicado datos de inferencia en GPU.
- Cabe en cualquier GPU de consumo, pero no es necesario usarla; también cabe en CPU de un solo núcleo y en entornos sin acelerador.
- Opciones de despliegue: `hal_stdlib.py` (Python estándar, sin dependencias, mapea `model.safetensors` con `mmap`) y `hal_rust.py` (Rust compilado con `rustc -O3`, invocado vía ctypes). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: más de 600.000 frases por segundo en CPU con el backend Rust; aproximadamente 386 frases por segundo con el backend Python estándar. El repositorio ocupa 0,4 GB y los pesos caben en memoria RAM sin problema.
- Almacenamiento: 0,4 GB de repositorio, con pesos int8 y fp16 que reducen el espacio frente a un transformer equivalente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (media 7 tareas MTEB) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hal-static-embedding-modernbert-v1` | 391M (static lookup) | No aplica | 0,7361 | Apache 2.0 | Hugging Face, con backends Python y Rust |
| `bekko-static-embedding-v1` | No disponible | No aplica | 0,7277 | No disponible en la información | Hugging Face |
| `all-MiniLM-L6-v2` | 22M (transformer) | No disponible | 0,7753 | Apache 2.0 | Hugging Face, ampliamente integrado en sentence-transformers |
| `hal-static-embedding-granite-v1` | No disponible | No aplica | 0,7061 | Apache 2.0 | Hugging Face |
| `modernbert-embed-large` (teacher) | 395M (transformer) | No disponible | 0,8000 | Apache 2.0 | Hugging Face |

HAL supera al modelo estático oficial `bekko-static-embedding-v1` en la media de siete tareas y en SciFact, con menor tamaño de repositorio. Frente a `all-MiniLM-L6-v2`, un transformer de 22 millones de parámetros, queda por debajo en calidad global pero lo supera en SciFact y ofrece un throughput en CPU muy superior. Frente a su teacher, la pérdida de calidad es de aproximadamente 6,4 puntos en la media de la suite.

## Limitaciones y advertencias

- Solo soporta inglés; el rendimiento en otros idiomas no está evaluado y probablemente sea deficiente.
- Al ser un modelo estático sin atención, no captura dependencias de largo alcance ni contexto sintáctico complejo; la calidad en tareas de razonamiento semántico fino es inferior a la de un transformer.
- La media MTEB de 0,7361 queda por debajo de `all-MiniLM-L6-v2` (0,7753) y de `modernbert-embed-large` (0,8000), por lo que no es adecuado como reemplazo directo en aplicaciones que exijan máxima calidad.
- El hashing puede producir colisiones entre n-gramas distintos; la model card no documenta la tasa de colisión ni su impacto.
- La model card indica que es investigación asistida por IA generada con Gemini 4 Neon; conviene validar los resultados de forma independiente antes de usarlo en producción.
- El corpus de entrenamiento está limitado a AllNLI, Sentence Compression, PubMedQA y Natural Questions; dominios muy alejados de estos pueden degradar la calidad.
- Licencia Apache 2.0: permite uso comercial, pero se debe conservar el aviso de licencia y atribución correspondiente.
- No dispone de tool calling, agentes, visión, audio ni modo de razonamiento; no debe usarse como modelo generativo.
- El modelo tiene 13 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/marcel/hal-static-embedding-modernbert-v1
- Modelo base (teacher): https://huggingface.co/lightonai/modernbert-embed-large
- Model2Vec (inspiración): https://github.com/MinishLab/model2vec
- fastText (inspiración): https://fasttext.cc/
