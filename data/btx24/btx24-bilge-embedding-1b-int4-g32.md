# BTX24/BTX24-Bilge-Embedding-1B-INT4-G32

## Resumen

BTX24-Bilge-Embedding-1B-INT4-G32 es una cuantizacion de 4 bits del modelo de embeddings turco Bilge-embedding-1B, desarrollado originalmente por TUBITAK BILGEM y adaptado por el usuario BTX24. Convierte texto en turco en vectores densos de 2048 dimensiones, normalizados en L2, y esta pensado para tareas de recuperacion de informacion y busqueda semantica en ese idioma. La cuantizacion reduce el peso de los ficheros de 2418,64 MiB en BF16 a 680,35 MiB, un 71,87 % menos, manteniendo la calidad de recuperacion en las pruebas realizadas por el autor.

El modelo emplea una arquitectura tipo Llama adaptada a extraccion de caracteristicas (feature-extraction), con un codificador de texto que distingue entre tareas de consulta (query) y de documento (document) mediante el parametro `task`. La cuantizacion INT4 con grupos de 32 (G32) aplica cuantizacion por grupos a las capas lineales y a la tabla de embeddings de tokens, mientras que el resto de tensores se mantienen en la precision original.

Es relevante porque permite desplegar un modelo de embeddings de 1B parametros en entornos con recursos limitados, algo especialmente util para busqueda semantica en turco en produccion, donde el ahorro de memoria y disco es critico. La licencia bilge-community-1.0 impone condiciones especificas que conviene revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama adaptado a embeddings (feature-extraction) |
| Parametros totales | 1B (modelo base Bilge-embedding-1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 con grupos de 32 (G32); pesos lineales y tabla de embeddings cuantizados, resto en precision original |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 |
| Formato de pesos | safetensors (repo de 0,7 GB; ficheros de pesos de 680,35 MiB) |
| Dimension del embedding | 2048 (normalizado L2) |
| Modelo base | BILGEM-AI/Bilge-embedding-1B (revision fe3d333) |

## Arquitectura y entrenamiento

El modelo base Bilge-embedding-1B es un transformer tipo Llama de 1B parametros orientado a la generacion de embeddings para turco. La version INT4-G32 no reentrena el modelo: aplica una cuantizacion post-entrenamiento de 4 bits con cuantizacion por grupos de 32 valores. Cada grupo de 32 pesos consecutivos en una fila de matriz comparte una unica escala FP16, calculada a partir del valor absoluto maximo del grupo. Los pesos se almacenan como enteros con signo entre -7 y +7 (15 niveles incluyendo el cero). En una fila de 2048 columnas hay 64 escalas; un grupo completo ocupa 16 bytes de codigos mas 2 bytes de escala.

La cuantizacion se aplica a las capas lineales y a la tabla de embeddings de tokens; el resto de tensores se conserva en la precision del modelo fuente. En tiempo de inferencia, el runtime de PyTorch descomprime cada matriz lineal a coma flotante cuando es necesario y, en la tabla de embeddings, solo expande las filas utilizadas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de embeddings de texto en turco con 2048 dimensiones y normalizacion L2.
- Codificacion diferenciada por tarea: el parametro `task` permite generar vectores de consulta (`query`) y de documento (`document`) de forma separada, lo que mejora la recuperacion.
- Busqueda semantica y recuperacion de informacion (retrieval) en turco.
- Calculo de similitud mediante producto escalar o coseno entre vectores de consulta y documento.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio: es exclusivamente un modelo de embeddings.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico.
- Capacidad multilingue limitada al turco segun la model card.

## Casos de uso

- Busqueda semantica en turco para bases de conocimiento internas: indexar documentos como vectores de 2048 dimensiones y recuperar los mas relevantes ante una consulta del usuario, aprovechando la distincion query/document.
- Atencion al cliente automatizada: el modelo permite emparejar preguntas de usuarios (por ejemplo, sobre envios o contrasenas) con respuestas de una FAQ, como demuestra la prueba de recuperacion incluida en la model card.
- Deduplicacion y agrupacion de textos turcos: generar embeddings de articulos o tickets y agrupar por similitud coseno para detectar duplicados o temas recurrentes.
- Sistemas RAG (retrieval-augmented generation) en turco: usar el modelo como recuperador para alimentar a un LLM generador con los fragmentos mas relevantes de una base documental.
- Clasificacion y clustering de documentos: emplear los vectores como caracteristicas de entrada para clasificadores o algoritmos de clustering no supervisado.
- Despliegue en entornos con recursos limitados: al ocupar 680,35 MiB en disco frente a 2418,64 MiB en BF16, es adecuado para servicios en contenedores o maquinas con poca memoria.
- Filtrado de contenido y moderacion: comparar la similitud de mensajes con un conjunto de referencia de textos prohibidos o permitidos.

## Benchmarks y rendimiento

La model card incluye una prueba de recuperacion con cuatro consultas sobre cinco documentos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, TQuAD, SciFact-TR) en la informacion disponible.

| Version | Pesos (MiB) | Primer documento correcto | Mismo primer documento que BF16 | Coseno consulta | Coseno documento | MRR@5 |
|---|---:|---:|---:|---:|---:|---:|
| BF16 | 2418,64 | 4/4 | 4/4 | 1,000000 | 1,000000 | no disponible |
| INT4-G32 | 680,35 | 4/4 | 4/4 | 0,980242 | 0,983517 | 1,000000 |
| INT4-G64 | 642,57 | 4/4 | 4/4 | 0,976686 | 0,979425 | no disponible |
| INT4-G128 | 623,67 | 4/4 | 4/4 | 0,973203 | 0,976153 | 1,000000 |
| INT4-G256 | 614,22 | 4/4 | 4/4 | 0,969630 | 0,971107 | 1,000000 |

El autor senala que G32 obtuvo el mayor coseno de consulta y documento entre las versiones de 4 bits probadas, a costa de 37,78 MiB mas que G64. La prueba es un control pequeno de cuatro consultas y no sustituye una evaluacion completa.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 680,35 MiB en disco; en ejecucion, el runtime expande las matrices lineales a coma flotante cuando es necesario, por lo que el pico de memoria puede superar el tamano en disco. No se especifica una cifra exacta de VRAM.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, el modelo es manejable en GPUs de consumo, pero no se documentan modelos concretos.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano reducido de los pesos, aunque no se confirma en la model card.
- Opciones de despliegue: el codigo de ejemplo usa `transformers==4.57.1`, `accelerate` y `safetensors` con un modulo propio `bilge_lowbit` incluido en el repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la informacion proporcionada. La unica comparacion interna es entre las distintas granularidades de cuantizacion del mismo modelo (G32, G64, G128, G256) frente a BF16, recogida en la tabla de benchmarks.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en turco; no se garantiza un rendimiento adecuado en otros idiomas.
- La evaluacion de recuperacion se limita a cuatro consultas y cinco documentos, por lo que no hay evidencia de rendimiento a escala.
- Riesgo de alucinacion no aplicable en sentido estricto (no genera texto), pero la similitud semantica puede producir recuperaciones erroneas en dominios especializados.
- La licencia bilge-community-1.0 es distinta de las licencias open source habituales; es imprescindible revisar LICENSE, NOTICE y TRADEMARK.md antes de un uso comercial o de redistribucion.
- El uso esta vinculado al modelo base de TUBITAK BILGEM; las condiciones de atribucion y las marcas registradas pueden imponer restricciones adicionales.
- La cuantizacion INT4 introduce una perdida de calidad medible (coseno de 0,98 frente a BF16 en la prueba incluida); en tareas sensibles puede ser preferible la version BF16.
- No se documentan sesgos conocidos ni la longitud maxima de contexto soportada.
- El despliegue requiere codigo personalizado (`bilge_lowbit`) y una version concreta de transformers; no es compatible de forma directa con runtimes estandar sin adaptacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT4-G32
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Revision del modelo base utilizada: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B/tree/fe3d333f21dca7dc28d62bffc9d9a8660f2efd16
- Licencia Bilge: https://bilge.gov.tr/license/
- Resultados de recuperacion: ./retrieval_results.json (incluido en el repositorio)
- Licencia del repositorio: ./LICENSE
- Aviso legal: ./NOTICE
- Marcas registradas: ./TRADEMARK.md
