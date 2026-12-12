# kineticforge/Particle-Qwen4-35B-A3B-IQ1-S-Q1-PLE-GGUF

## Resumen

Particle-Qwen4-35B-A3B-IQ1-S-Q1-PLE-GGUF es una cuantizacion experimental en formato GGUF del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado originalmente por Alibaba Qwen. La publica el usuario kineticforge bajo licencia Apache 2.0 y su proposito es permitir ejecutar un modelo de aproximadamente 56.400 millones de parametros totales en equipos con tan solo 16 GB de memoria unificada, como un Mac mini con chip M4, usando llama.cpp estandar sin conversiones a MLX ni runtimes personalizados.

La innovacion principal reside en la tecnica de cuantizacion: se conserva el cuerpo del modelo de Unsloth en formato UD-IQ1_S y se sustituye unicamente la tabla de embeddings por capa (PLE) por una version binaria Q1_0. El resultado es un unico fichero de 12,63 GB que ahorra 8,64 GB en disco frente a los dos ficheros originales de Unsloth. El modelo base es un MoE con 35B de parametros activos (segun su nombre comercial) y 56.376.690.560 parametros totales reales segun los safetensors.

Es relevante porque demuestra que es viable servir un modelo de gran tamano en hardware de consumo muy limitado, a costa de una degradacion de calidad controlada y de una gestion cuidadosa de la memoria. El autor lo posiciona como una build experimental para entornos con poco espacio en disco, no como sustituta de cuantizaciones de mayor precision (IQ2 o Q4) para tareas de codigo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (segun safetensors del modelo base) |
| Parametros activos | 35B (denominacion comercial A3B) |
| Longitud de contexto | Hasta 65.536 tokens probados parcialmente; 16.384 tokens verificados en Mac M4; ventana completa de 65.536 no testeada |
| Tipos de cuantizacion | IQ1_S para el cuerpo + Q1_0 binaria para la tabla PLE |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico fichero de 12,63 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 56.400 millones de parametros totales y aproximadamente 35B activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. La model card del autor no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO; esa informacion corresponde al modelo original de Qwen y no se reproduce en esta ficha por no estar disponible en la documentacion proporcionada.

La contribucion tecnica de esta build es la cuantizacion agresiva: el cuerpo del modelo se mantiene en UD-IQ1_S (procedente de Unsloth) y solo la tabla de embeddings por capa se sustituye por una version binaria Q1_0. El runner estandar de llama.cpp ya es capaz de leer ambas tablas de forma perezosa (lazy), lo que significa que el ahorro de 8,64 GB en disco no se traduce directamente en ahorro de RAM. La model card menciona que el modelo soporta un modo de razonamiento configurable mediante parametros de plantilla de chat (reasoning_effort y preserve_thinking), lo que sugiere que el modelo base incorpora capacidades de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo (probado con documentos de hasta 52.863 tokens en Mac M4).
- Razonamiento con modo configurable: la plantilla de chat admite parametros de esfuerzo de razonamiento (reasoning_effort) y preservacion del pensamiento (preserve_thinking), lo que indica soporte de cadenas de razonamiento internas.
- Generacion de codigo en Python: en la prueba del autor obtiene 27/50 en LiveCodeBench Python con esta cuantizacion IQ1_S.
- Respuesta a preguntas sobre documentos largos con citas correctas: 39/50 en pruebas sinteticas de ledger con citas.
- Capacidad de servir como backend compatible con la API de endpoints (tag endpoints_compatible) y con llama-server.
- Soporte de plantilla Jinja para chat (flag --jinja en llama-server).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Ejecucion local de un modelo de 56.000 millones de parametros en un Mac mini M4 de 16 GB: el fichero de 12,63 GB cabe en memoria unificada y el autor reporta 11,38 GiB de RSS pico sin incremento de swap, lo que permite tener un asistente conversacional completo en hardware de consumo.
- Consulta de documentos largos con contexto cacheado: para un documento de 52.863 tokens, la primera respuesta tarda 222,20 segundos, pero las respuestas siguientes reutilizan 52.964 tokens y se completan en 2,64 segundos. Adecuado para sesiones de analisis de contratos, informes o expedientes donde se hacen varias preguntas sobre el mismo texto.
- Asistente de programacion en Python con limitaciones: la cuantizacion IQ1_S obtiene 27/50 en LiveCodeBench Python, comparable al UD-IQ1_S de Unsloth (24/50). El autor recomienda usar IQ2 o Q4 si hay espacio, por lo que este caso es viable solo en entornos con disco muy restringido.
- Despliegue en LM Studio via CLI headless: el autor prueba la importacion por hard link y la carga con contexto de 8K y un solo slot, con 11,14 GiB de RSS pico. Util para integrar el modelo en flujos de trabajo locales con API compatible.
- Servidor local con llama-server: el comando documentado arranca en 7,17 segundos y expone un endpoint en 127.0.0.1:8080, lo que permite integrarlo en aplicaciones locales que consuman una API compatible con OpenAI.
- Pruebas de extraccion de datos estructurados: en la prueba de comparacion de precios con LM Studio, el modelo devuelve valores correctos en tres turnos consecutivos, aunque anade bloques Markdown pese a instrucciones de JSON-only. Util para prototipos de extraccion, con validacion posterior obligatoria.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir el impacto de IQ1_S frente a IQ2_M y Q4_K_M en tareas de razonamiento y codigo, con datos de tokens generados y segundos por respuesta correcta.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (una sola pasada por subconjunto, sin significacion estadistica declarada):

| Modelo | GB totales | MMLU-Pro (aciertos/50) | LiveCodeBench Python (aciertos/50) | Ledger con citas (aciertos/50) | Tokens generados | Segundos por acierto | GPU pico (MiB) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Particle IQ1_S + Q1 | 12,63 | 38 | 27 | 39 | 61.208 | 8,52 | 13.591 |
| Unsloth UD-IQ1_S | 21,27 | 39 | 24 | 39 | 84.322 | 11,10 | 13.367 |
| Particle IQ2_M + Q1 | 17,97 | 36 | no disponible | no disponible | 23.035 | 3,62 | 18.344 |
| Unsloth UD-Q4_K_M | 35,18 | 40 | no disponible | no disponible | 31.800 | 4,43 | 26.251 |

Rendimiento en Mac mini M4 de 16 GB (Metal, llama.cpp b12977):

| Escenario | Tokens de entrada | Primera respuesta | Respuesta completa | Decodificacion (tok/s) | RSS pico |
|---|---:|---:|---:|---:|---:|
| Documento nuevo (52.863 tokens) | 52.863 | 222,20 s | 223,94 s | 30,68 | 11,38 GiB |
| Mismo chat, segunda pregunta | 52.995 | 0,94 s | 2,64 s | 30,76 | 11,38 GiB |
| Peticion de 10.245 tokens | 10.245 | no disponible | 40,85 s | no disponible | 10,15 GiB |
| Follow-up de 10.377 tokens | 10.377 | no disponible | 2,20 s | no disponible | 10,15 GiB |

El autor advierte que las diferencias de calidad entre cuantizaciones no establecen una ventaja y que las pruebas de recuperacion de documentos son sinteticas y pueden verse afectadas por caches del sistema operativo.

## Requisitos de hardware

- VRAM/RAM estimada: 11,38 GiB de RSS pico en Mac M4 de 16 GB con contexto de 65.536 tokens; 10,15 GiB con contexto de 16.384 tokens; 11,14 GiB en LM Studio con contexto de 8K.
- GPU probadas por el autor: RTX 5090 (13.591 MiB de GPU pico con IQ1_S) y Apple M4 de 16 GB (Metal).
- Cabe en GPU de consumo: si, en RTX 5090 y en Mac con memoria unificada de 16 GB. No se han publicado pruebas en RTX 4090, RTX 3090 u otras GPU de consumo.
- Opciones de despliegue: llama.cpp (build b12977 con Metal), llama-server, LM Studio (CLI headless y API local, engine 2.86.1), Ollama 0.40.22 (importa el fichero pero el autor reporta presion de memoria elevada y no recomienda su uso en 16 GB).
- Latencia: 7,17 s de arranque del servidor en M4; 222,20 s para procesar 52.863 tokens de entrada; 30,68 tok/s de decodificacion en M4; 2,64 s para responder reutilizando contexto cacheado.
- Throughput: no se han publicado mediciones de throughput agregado con multiples peticiones concurrentes; el autor usa un solo slot (-np 1).

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | MMLU-Pro (50) | LiveCodeBench Python (50) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Particle-Qwen4-35B-A3B-IQ1-S-Q1-PLE | 56.376.690.560 | hasta 65.536 (parcial) | 38 | 27 | Apache 2.0 | Hugging Face (kineticforge) |
| Unsloth UD-IQ1_S (Qwen4-35B-A3B) | 56.376.690.560 | no disponible | 39 | 24 | Apache 2.0 | Hugging Face (unsloth) |
| Particle IQ2_M + Q1 | 56.376.690.560 | no disponible | 36 | no disponible | Apache 2.0 | Hugging Face (kineticforge) |
| Unsloth UD-Q4_K_M | 56.376.690.560 | no disponible | 40 | no disponible | Apache 2.0 | Hugging Face (unsloth) |

La comparativa se limita a variantes del mismo modelo base con distintas cuantizaciones, ya que la informacion proporcionada no incluye datos de modelos competidores de otros desarrolladores. El ahorro de disco de Particle IQ1_S frente a Unsloth UD-IQ1_S es de 8,64 GB (12,63 GB frente a 21,27 GB).

## Limitaciones y advertencias

- Cuantizacion extrema IQ1_S: la calidad se degrada respecto a IQ2 y Q4. El autor recomienda explicitamente IQ2 o Q4 para programacion en Python si el espacio lo permite.
- Los benchmarks publicados son de una sola pasada por subconjunto (50 preguntas) y el propio autor advierte que las diferencias no establecen una ventaja de calidad.
- El ahorro de disco no se traduce en ahorro de RAM: ambas tablas se leen de forma perezosa y el consumo de memoria es similar al de otras cuantizaciones.
- La ventana completa de 65.536 tokens no ha sido testeada; solo se probaron parcialmente unos 53K tokens de entrada.
- En Ollama 0.40.22 sobre Mac de 16 GB el autor reporta presion de memoria elevada y la prueba se detuvo antes de obtener respuesta; no se recomienda Ollama en ese hardware.
- En LM Studio el modelo anade bloques Markdown pese a instrucciones de JSON-only, lo que obliga a validar y limpiar la salida en pipelines estructurados.
- Las pruebas de recuperacion de documentos son sinteticas y pueden verse afectadas por caches de ficheros del sistema operativo; no miden razonamiento de contexto largo general.
- Idiomas soportados no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de factualidad para esta cuantizacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B puede tener condiciones adicionales que deben verificarse en su repositorio original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kineticforge/Particle-Qwen4-35B-A3B-IQ1-S-Q1-PLE-GGUF
- Fichero GGUF: https://huggingface.co/kineticforge/Particle-Qwen4-35B-A3B-IQ1-S-Q1-PLE-GGUF/resolve/main/Particle-Qwen4-35B-A3B-BinaryPLE-IQ1_S.gguf
- Script de arranque run-mac.sh: https://huggingface.co/kineticforge/Particle-Qwen4-35B-A3B-IQ1-S-Q1-PLE-GGUF/raw/main/run-mac.sh
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion de referencia Unsloth UD-IQ1_S: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/85a51187d937d87d799be9a10fa30732ee31432c/UD-IQ1_S
- Release de llama.cpp b12977: https://github.com/ggml-org/llama.cpp/releases/tag/b12977
- Documentacion de importacion en LM Studio: https://lmstudio.ai/docs/cli/local-models/import
- Variante Particle IQ2: https://huggingface.co/kineticforge/Particle-Qwen4-35B-A3B-IQ2-Q1-PLE
