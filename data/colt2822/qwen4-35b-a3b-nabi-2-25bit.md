# colt2822/Qwen4-35B-A3B-NABI-2.25bit

## Resumen

Qwen4-35B-A3B-NABI-2.25bit es una cuantizacion post-entrenamiento del modelo MoE Qwen4-35B-A3B (Qwen/Qwen4-35B-A3B), publicada por el usuario colt2822 el 31 de diciembre de 2026. Se trata de una conversion de solo texto a precision mixta de 2,25 bits, disenada específicamente para el runner CUDA propietario NaBi v0.4.0 y su formato de pesos v5 (.nabi). El objetivo es ejecutar un modelo de 35.000 millones de parametros totales en una unica GPU NVIDIA de consumo (RTX 3090, 4090 o 5090) con ventanas de contexto de hasta 524.288 tokens, algo inviable con los pesos originales en BF16.

La relevancia de esta ficha radica en que combina tres piezas poco habituales: cuantizacion por capas y por expertos (2,25 bits para 192 de los 256 expertos enrutados y 3,25 bits para los 64 restantes), una tabla de n-gramas externa en INT4 de 10,56 GB mapeada en memoria desde el host y decodificacion especulativa híbrida con una capa borrador (draft) incluida en el propio fichero de pesos. El modelo base es un transformer con arquitectura de mezcla de expertos (MoE); el repositorio ocupa 24,0 GB en disco y la licencia heredada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); 40 capas de backbone, 256 expertos enrutados por capa mas experto compartido; capa borrador para decodificacion especulativa |
| Parametros totales | 35.000 millones (segun la denominacion del modelo base, Qwen/Qwen4-35B-A3B) |
| Parametros activos | ~3.000 millones (denominacion A3B del modelo base); no se detalla la distribucion exacta en la model card |
| Longitud de contexto | Hasta 524.288 tokens (incluida la salida) por GPU, segun el runner NaBi v0.4.0 |
| Tipos de cuantizacion | Precision mixta: 2,25 bits por peso en 192 de los 256 expertos enrutados y 3,25 bits en los 64 restantes (escalas incluidas); 3,25 bits para el experto compartido y las proyecciones de atencion empaquetadas; router y embeddings de tokens en BF16; cabeza de salida en Q8; tabla n-grama en INT4 con escala FP16 por fila; KV cache en formato PRO-Q4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Propietario NaBi v5 (.nabi, 13,39 GB) mas sidecar n-grama .ngram_q4 (10,56 GB), tokenizer.json y SHA256SUMS; no compatible con Transformers estandar, llama.cpp ni el paquete CPU de NaBi |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas de backbone, 256 expertos enrutados por capa y un experto compartido, segun la descripcion del procedimiento de cuantizacion. No se han publicado en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del corpus, uso de RLHF o DPO) ni innovaciones de atencion como atencion lineal: todo ello queda fuera del alcance de esta ficha.

La conversion introducida por colt2822 cambia la precision y el layout de los pesos sin reentrenar: los expertos enrutados se almacenan a 2,25 o 3,25 bits, el experto compartido y las proyecciones de atencion empaquetadas a 3,25 bits, el router y los embeddings de tokens se mantienen en BF16 y la cabeza de salida en Q8. El runtime NaBi v5 anade una capa borrador para decodificacion especulativa que se verifica contra el decodificador voraz, y una tabla de n-gramas en INT4 mapeada en memoria desde el host que actua como apoyo de memoria (prewarm-ngram). La model card advierte explicitamente de que la cuantizacion puede alterar las salidas respecto al modelo base.

## Capacidades

- Generacion de texto en modo solo textos: se omite el codificador de vision del modelo base.
- Razonamiento y generacion de codigo, verificados en 512K segun la model card (las tres contraseñas de un prompt de 512K se recuperaron en la RTX 4090).
- Razonamiento de un solo paso de generacion larga: 20 de 21 sondas cortas superadas en cada GPU, con y sin borrador.
- Soporte de ventanas de contexto extremadamente largas: 523.776 tokens de prompt y 512 tokens generados en las mediciones.
- Decodificacion especulativa híbrida: verificacion de borradores frente al decodificador voraz, que produjo los mismos tokens que el modo sin borrador en cada tarjeta.
- KV cache cuantizado en PRO-Q4 para reducir la huella de memoria de la cache.
- Multi-turno y agentes: no disponible (no se documenta soporte explicito de tool calling, function calling ni planificacion multi-paso).
- Capacidades multilingues: no disponible (la model card no declara cobertura de idiomas).

## Casos de uso

- Analisis de repositorios y documentos extensos (hasta 524K tokens): permite cargar un monorepo completo o un corpus de contratos en una sola prompt sin troceado ni RAG, con una huella de ~16,4 GB en GPU.
- Generacion de codigo en pipelines locales de desarrollo: el modelo puede ejecutarse en una RTX 4090 con 175-255 tokens/s de decodificacion, integrandose en un servidor de desarrollo local sin GPUs profesionales.
- Razonamiento sobre tablas y auditorias de registros: la ventana de 512K permite analizar exportaciones completas de bases de datos o logs de aplicacion y generar informes en una sola pasada.
- Investigacion y docencia en cuantizacion de MoE: el fichero .nabi y el sidecar .ngram_q4 son un caso de estudio reproducible de precision mixta por expertos y decodificacion especulativa.
- Despliegue en estaciones de trabajo de un usuario: la combinacion de 24 GB en disco y 16,1-16,4 GB de VRAM medida permite uso personal en una única GPU de consumo, frente a los requisitos de un A100 o H100 para el modelo en BF16.
- Prototipado de tareas de recuperacion de informacion estructurada a partir de prompts largos: la recuperacion de tres contraseñas en un prompt de 512K indica capacidad de localizar informacion dispersa, util para revisiones de documentacion normativa.
- Evaluacion comparativa de decodificacion especulativa: el modo híbrido con borrador reduce el tiempo de decodificacion de 175 a 255 tokens/s en RTX 4090, un escenario real para medir la ganancia de la capa borrador en textos de distintos dominios.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Los unicos datos numericos disponibles son las mediciones de ejecucion del autor a 512K tokens de contexto (523.776 tokens de prompt, 512 generados, un secuencia por tarjeta, CUDA Graphs, PRO-Q4 KV y sidecar INT4 precalentado):

| GPU | Sin borrador (tokens/s) | MTP (tokens/s) | Híbrido (tokens/s) | Prefill | VRAM maxima |
|---|---:|---:|---:|---:|---:|
| RTX 3090 | 142 | 181† | 177† | 16-17 min | 16.120 MiB |
| RTX 4090 | 175 | 236 | 255 | 9,0-9,4 min | 16.249 MiB |
| RTX 5090 | 189 | 254 | 284 | 8,9-9,3 min | 16.408 MiB |

† Medidas en la RTX 3090 con relojes reducidos. La velocidad de los borradores depende del texto; todos los modos generaron identicos tokens en cada tarjeta. En la RTX 4090, el modo híbrido recupero las tres contraseñas en un prompt de 512K, y cada GPU supero 20 de 21 sondas cortas con y sin borradores. El autor advierte de que estas pruebas son estrechas.

## Requisitos de hardware

- VRAM para inferencia: ~16,1-16,4 GB medidos con 512K de contexto, PRO-Q4 KV y sidecar n-grama precalentado (16.120 MiB en RTX 3090, 16.249 MiB en RTX 4090, 16.408 MiB en RTX 5090). Reducir `--max-seq` disminuye la asignacion de cache.
- GPU recomendadas: RTX 3090 (arquitectura 86), RTX 4090 (89), RTX 5090 (120, CUDA 12.8 o superior). No hay soporte documentado para A100, H100 u otras GPU de centro de datos.
- Cabe en GPU de consumo: si, en RTX 3090, 4090 y 5090 con los pesos de la cuantizacion; se debe dejar margen para el contexto CUDA y otros usuarios.
- Disco: unos 24 GB (13,39 GB el modelo .nabi, 10,56 GB la tabla n-grama INT4, 13,31 MB el tokenizer.json, mas SHA256SUMS).
- RAM del host: debe alojar la tabla n-grama (10,56 GB) y los embeddings de tokens, y dejar margen para su cacheo en decodificacion rapida.
- Despliegue: solo el runner NaBi (git clone de la etiqueta v0.4.0 del repositorio colt2822/nabi, compilado con `make -B qwen4-cuda QWEN4_ARCH=89`). Requiere Linux x86-64, conductor NVIDIA compatible, CUDA toolkit, compilador C++17, Make, cabeceras de desarrollo de zlib, Git y Python 3.10+. No funciona con Transformers estandar, llama.cpp, Ollama, vLLM, TGI ni lectores anteriores de NaBi.
- Latencia y throughput: 175-284 tokens/s de decodificacion (excluyendo procesamiento de prompt) y 8,9-17 minutos de prefill para 523.776 tokens segun tarjeta y modo, en las condiciones medidas por el autor.

## Comparativa con modelos similares

No se dispone de datos verificables de rendimiento del modelo base Qwen/Qwen4-35B-A3B ni de otras cuantizaciones del mismo; la comparativa se limita a atributos estructurales.

| Modelo | Parametros | Contexto | Formato / despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NABI-2.25bit | 35B totales, ~3B activos | 524.288 tokens por GPU | NaBi v5 propietario, RTX 3090/4090/5090 | Apache 2.0 | Repositorio HF (0 descargas, 0 likes); requiere runtime NaBi |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales, ~3B activos | no disponible | no disponible en la informacion | Apache 2.0 | Repositorio HF de Qwen |
| Otras cuantizaciones del modelo base | no disponible | no disponible | no disponible en la informacion | no disponible | no disponible en la informacion |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta evaluaciones de sesgo.
- Alucinacion: el autor subraya que las comprobaciones realizadas son estrechas (20 de 21 sondas cortas y tres contraseñas recuperadas); no hay evaluacion sistematica de fidelidad, y la cuantizacion puede cambiar las salidas respecto al modelo base.
- Solo texto: se omite el codificador de vision; no hay soporte de imagenes, audio ni contenido multimodal.
- Idiomas: no disponible; no se declara cobertura multilingue.
- Compatibilidad de formato: el formato NaBi v5 no lo abren Transformers estandar, llama.cpp ni el paquete CPU de NaBi, y no hay API de servidor documentada (el lanzador es de conversacion de un solo proceso).
- Requisitos de sistema: solo Linux x86-64 con CUDA y compilador C++17; no hay soporte para Windows, macOS ni GPU AMD o de centro de datos.
- Rendimiento especulativo: los modos MTP y Híbrido dependen del texto; las cifras de la RTX 3090 se tomaron con relojes reducidos.
- Uso comercial: la licencia del conversion es Apache 2.0 heredada del modelo base; conviene revisar las condiciones del checkpoint original de Qwen antes de distribuir en produccion.
- Fiabilidad del repositorio: 0 descargas y 0 likes en el momento de la consulta, autor individual y runtime de un solo mantenedor; se recomienda verificar SHA256SUMS y fijar la etiqueta v0.4.0 del runner.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/colt2822/Qwen4-35B-A3B-NABI-2.25bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint base (revision concreta): https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Runner NaBi v0.4.0: https://github.com/colt2822/nabi/tree/v0.4.0
- Guia del runner y benchmarks: https://github.com/colt2822/nabi/blob/v0.4.0/docs/QWEN4_NABI_V5.md
- Ambito de las mediciones a 512K: https://github.com/colt2822/nabi/blob/v0.4.0/docs/QWEN4_NABI_V5.md#scope-of-the-512k-measurements
