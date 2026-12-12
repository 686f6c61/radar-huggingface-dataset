# natutubaki/Miidu-Embedding-v0.1

## Resumen

Miidu-Embedding-v0.1 es un modelo de embeddings de texto en japones desarrollado por Natutubaki y publicado el 9 de diciembre de 2026 como vista previa de investigacion. Su rasgo definitorio es que prescinde por completo de tokenizador y de tabla de embeddings de vocabulario: recibe bytes UTF-8 en crudo y produce vectores normalizados de 768 dimensiones. Con 26,4 millones de parametros, se destila a partir de `google/embeddinggemma-2` y esta disenado para cubrir desde frases cortas hasta documentos de longitud arbitraria dentro de un unico espacio de embeddings.

El modelo se organiza en tres componentes: un codificador base jerarquico a nivel de byte llamado Kaname (15,3 M de parametros), un adaptador LoRA para busqueda en textos cortos llamado Saguru (1,4 M) con roles separados de query y documento, y un envoltorio para textos largos llamado Tabanu (9,6 M) que trocea la entrada en bloques fijos de 1.024 bytes y los agrega mediante un transformer de tres capas.

Es relevante porque demuestra que un modelo de embeddings sin vocabulario puede acercarse al rendimiento de su profesor con una decima parte de los parametros: alcanza el 94,1 % de la puntuacion de `embeddinggemma-2` en las 26 tareas estandar de JMTEB (67,52 frente a 71,73). No guarda relacion con la serie MiMo de Xiaomi, pese a la similitud de nombre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador jerarquico a nivel de byte (Kaname) + LoRA de rol query/doc (Saguru) + envoltorio de agregacion por chunks (Tabanu); sin tokenizador ni tabla de embeddings |
| Parametros totales | 26.385.921 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ilimitada en perfil `unbounded` (sin truncamiento); perfiles alternativos `deploy_8k`, `extrap_16k`, `stress_32k` |
| Tipos de cuantizacion | No disponible (pesos en safetensors, inferencia en bf16 segun model card) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 (Copyright 2026 Natutubaki); sujeto ademas a los Gemma Terms of Use por el modelo profesor |
| Formato de pesos | safetensors (tres ficheros: Kaname 61,2 MB, Saguru 5,8 MB, Tabanu 38,6 MB) + `manifest.json` con SHA-256 + `config.json` |

## Arquitectura y entrenamiento

El modelo elimina dos piezas habituales en los sistemas de embeddings: el tokenizador de subpalabras y la matriz de embeddings de vocabulario (`nn.Embedding == 0`, `use_byte_table == False`). En su lugar, Kaname procesa directamente la secuencia de bytes UTF-8 mediante una arquitectura jerarquica. Sobre el se aplica Saguru, un conjunto de LoRA especificos por rol (`query` y `doc`) que se fusionan estaticamente con Kaname en el momento de la carga, lo que permite un modo simetrico (`sym`) para comparacion semantica y modos asimetricos para recuperacion. Para entradas largas, Tabanu divide el texto en chunks fijos de 1.024 bytes y combina sus representaciones con un transformer residual de tres capas (9,6 M de parametros).

El entrenamiento se basa en destilacion de conocimiento desde `google/embeddinggemma-2`. Los datos proceden principalmente de Wikipedia en japones (CC BY-SA 4.0), FineWeb2 (ODC-By 1.0) y Aozora Bunko (dominio publico). La model card no detalla el numero de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO; esa informacion no esta disponible. La evaluacion se realizo sobre JMTEB v1 (28 tareas) en una NVIDIA L4 de Google Colab con bf16 y perfil `unbounded`.

## Capacidades

- Generacion de embeddings de texto japones con salida de 768 dimensiones L2-normalizada.
- Procesamiento sin tokenizador: entrada directa de bytes UTF-8, lo que elimina problemas de vocabulario fuera de dominio y de segmentacion.
- Tres modos de inferencia: `sym` (comparacion semantica simetrica), `query` (consultas de busqueda) y `doc` (documentos indexables).
- Manejo de entradas de longitud arbitraria sin truncamiento en el perfil `unbounded`, con perfiles predefinidos para despliegues acotados (`deploy_8k`, `extrap_16k`, `stress_32k`).
- Similitud semantica de frases (STS), clustering, clasificacion, recuperacion de informacion y reranking, segun las categorias evaluadas en JMTEB.
- Verificacion de integridad de pesos mediante manifiesto SHA-256 al cargar el modelo.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento extendido; es exclusivamente un modelo de embeddings.

## Casos de uso

- Busqueda semantica en corpus japoneses de longitud variable: el modo `query`/`doc` con perfil `unbounded` permite indexar articulos completos y consultas cortas en el mismo espacio vectorial, sin decidir de antemano un limite de tokens.
- Reranking de resultados en motores de busqueda japoneses: con 0,7565 en la categoria Reranking de JMTEB, es adecuado como segunda etapa sobre candidatos recuperados por un sistema lexico o por un retriever mas ligero.
- Deduplicacion y clustering de documentos: la representacion unica a nivel de byte evita discrepancias por tokenizacion en textos con mezcla de kanji, kana, emojis o ruido, util en tareas de agrupamiento de articulos y tickets.
- Clasificacion de textos cortos en produccion: con solo 26,4 M de parametros y pesos de 0,1 GB, se puede desplegar en CPU o GPU de gama baja para etiquetar tickets, resenas o correos en japones con latencia baja.
- Deteccion de similitud y plagio en textos largos: Tabanu permite comparar documentos de decenas de KiB sin truncar, lo que resulta util en auditoria de contenido o control de duplicados editoriales.
- Sistemas RAG sobre documentacion tecnica en japones: el modo `doc` indexa fragmentos largos y el modo `query` genera la representacion de la pregunta del usuario; la ausencia de tokenizador simplifica el preprocesado de texto mixto (codigo, tablas, caracteres raros).
- Prototipado e investigacion en arquitecturas tokenizer-free: sirve como referencia reproducible para estudiar el equilibrio entre tamano, ausencia de vocabulario y calidad de embeddings.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre JMTEB v1 (escala 0-100), perfil `unbounded`, bf16, NVIDIA L4.

| Modelo | Evaluacion | Media total | STS | Clustering | Classification | Retrieval | Reranking |
|---|---|---:|---:|---:|---:|---:|---:|
| Miidu-Embedding-v0.1 | 28 tareas | 64,45 (5 cat.: 65,97) | 80,70 | 46,68 | 67,54 | 59,28 | 75,65 |
| Miidu-Embedding-v0.1 | 26 tareas estandar | 67,52 | 80,70 | 46,68 | 67,54 | 67,01 | 75,65 |
| cl-nagoya/ruri-v3-30m | Valor oficial JMTEB v1 | 74,51 | 82,48 | 52,12 | 74,80 | 78,08 | 93,00 |
| google/embeddinggemma-2 | 26 tareas estandar (2.048 tokens) | 71,73 (5 cat.: 71,20) | no disponible | no disponible | no disponible | no disponible | no disponible |

Desglose por procedencia de los datos de evaluacion:

| Subconjunto | Media | Tareas | Nota |
|---|---:|---:|---|
| No wiki (`non_wiki_17`) | 74,53 | 17 | Datos de entrenamiento auditados contra duplicados |
| Relacionado con wiki (`wiki_related_9`) | 54,28 | 9 | Solapamiento con corpus wiki heredado no verificado |
| Recuperacion wiki a gran escala (`large_scale_wiki_2`) | 24,50 | 2 | mrtydi 17,89; miracl_retrieval 31,11 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los pesos suman aproximadamente 105,6 MB en safetensors, por lo que en bf16 el modelo completo ocupa del orden de 53 MB mas activaciones y buffers.
- GPU recomendadas: cualquier GPU moderna sirve; la evaluacion oficial se ejecuto en una NVIDIA L4. Tambien es viable en A100, H100, RTX 4090 o RTX 3060 sin problema de capacidad.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con al menos 1-2 GB de VRAM libre, e incluso en CPU para cargas moderadas.
- Opciones de despliegue: la model card solo documenta la libreria propia `miidu_embedding` (carga via `load_model` con verificacion SHA-256 y fusion estatica de Saguru). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI; esa compatibilidad no esta disponible.
- Latencia y throughput: no disponibles. La model card advierte que Tabanu incrementa el uso pico de VRAM en la banda de 4-8 KiB en comparacion con la codificacion directa de textos largos.

## Comparativa con modelos similares

| Criterio | Miidu-Embedding-v0.1 | cl-nagoya/ruri-v3-30m | google/embeddinggemma-2 |
|---|---|---|---|
| Parametros | 26,4 M | ~37 M (~10 M sin capa de embeddings) | 271,0 M (texto) |
| Tokenizador | No (bytes UTF-8) | SentencePiece, 100K vocabulario | SentencePiece, 262.144 vocabulario |
| Tabla de embeddings | 0 parametros | Si | 134,2 M parametros (49,5 % del total) |
| Dimension de salida | 768 | 256 | 768 |
| Longitud maxima de entrada | Ilimitada (`unbounded`) | 8.192 tokens | 2.048 tokens (en la medicion) |
| JMTEB v1 (26 tareas) | 67,52 | 74,51 (valor oficial) | 71,73 (medido) |
| Licencia | Apache 2.0 (+ terminos Gemma) | No disponible en la informacion | Terminos Gemma |

La comparacion no es homogenea: los conjuntos de tareas, los limites de entrada y la tokenizacion difieren, y la propia model card la califica de referencia orientativa. Miidu queda por debajo de ruri-v3-30m sobre todo en Retrieval y Reranking, y se acerca al 94,1 % de su profesor con una decima parte de parametros.

## Limitaciones y advertencias

- Es una vista previa de investigacion (v0.1), no un modelo validado para produccion critica.
- Rendimiento muy bajo en recuperacion a gran escala sobre Wikipedia: 17,89 en mrtydi y 31,11 en miracl_retrieval, con una media de 24,50 en ese subconjunto.
- El solapamiento de los datos de entrenamiento con los corpus wiki heredados no esta verificado, por lo que los resultados en tareas relacionadas con Wikipedia pueden estar inflados.
- Solo soporta japones; no hay evidencia de comportamiento multilingue.
- Mayor consumo pico de VRAM en entradas de 4-8 KiB que la codificacion directa de textos largos.
- Riesgo de alucinacion no aplica en sentido generativo (no genera texto), pero la calidad de la representacion puede degradarse en dominios alejados del corpus de entrenamiento.
- Licencia Apache 2.0 para los pesos, pero al derivar de `embeddinggemma-2` se deben respetar los Gemma Terms of Use y la Gemma Prohibited Use Policy, lo que puede condicionar el uso comercial.
- No hay soporte documentado para runners estandar de inferencia (vLLM, TGI, llama.cpp, Ollama), lo que limita su integracion en infraestructuras existentes.
- No se detallan sesgos especificos ni el volumen de tokens de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/natutubaki/Miidu-Embedding-v0.1
- Codigo y evaluacion (GitHub): https://github.com/Natutubaki/Miidu-Embedding-v0.1
- Modelo profesor: https://huggingface.co/google/embeddinggemma-2
- Modelo comparado: https://huggingface.co/cl-nagoya/ruri-v3-30m
- Benchmark JMTEB: https://github.com/sbintuitions/JMTEB
- Diagrama de arquitectura: https://huggingface.co/natutubaki/Miidu-Embedding-v0.1/resolve/main/architecture.png
