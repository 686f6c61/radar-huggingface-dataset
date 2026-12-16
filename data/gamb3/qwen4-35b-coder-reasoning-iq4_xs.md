# Gamb3/Qwen4-35B-Coder-Reasoning-IQ4_XS

## Resumen

Qwen4-35B-Coder-Reasoning-IQ4_XS es una cuantizacion GGUF en formato IQ4_XS del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario Gamb3. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 56.376.690.560 parametros totales y aproximadamente 3B parametros activos por token, orientado a generacion de codigo y razonamiento, con soporte multimodal de entrada imagen-texto. El autor lo presenta como un archivo unico de unos 30 GB que reduce el modelo original en bf16 (113 GB) a un tamano que cabe en una GPU de 16 GB de VRAM mediante el reparto de pesos expertos en RAM del sistema.

La relevancia de esta ficha radica en que demuestra que un modelo MoE de 56B parametros totales puede ejecutarse en hardware de consumo con cuantizacion agresiva y offloading selectivo de expertos, manteniendo un rendimiento cercano al bf16 en tareas de codigo y matematicas. El autor publica mediciones propias sobre el archivo exacto (LiveCodeBench v6 68.0, AIME 2025+2026 95.8, GPQA Diamond 81.8) junto con los scripts y salidas crudas, lo que facilita la reproducibilidad. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer, con cabeza MTP (multi-token prediction) y proyector de vision opcional |
| Parametros totales | 56.376.690.560 |
| Parametros activos | ~3B por token (segun la model card) |
| Longitud de contexto | 32.768 tokens recomendados en la configuracion de ejemplo; el autor evalua con presupuestos de razonamiento de 38k y 95k tokens |
| Tipos de cuantizacion | IQ4_XS (importancia matrix calibrada con 1,15M tokens de conversaciones de codigo y razonamiento del propio modelo) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico, sin shards) + mmproj F16 opcional para vision |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B emplea una arquitectura MoE con 56,4B parametros totales y aproximadamente 3B activos por token, lo que permite un coste de inferencia bajo por token pese al tamano total. Incluye una cabeza MTP (multi-token prediction) que el autor indica que esta presente en los pesos cuantizados, y un proyector de vision separado (mmproj) que habilita la entrada de imagenes. La cuantizacion IQ4_XS se ha generado con una importance matrix (imatrix) calibrada sobre 1,15M tokens de conversaciones de codigo y razonamiento del propio modelo, incluyendo trazas de pensamiento, lo que sesga la precision de la cuantizacion hacia las capas y pesos mas relevantes para esas tareas.

Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. El autor reporta que la cuantizacion mantiene una divergencia KL de 0,048 sobre codigo de validacion, coincide con el token top del bf16 el 93,5% de las veces y obtiene HumanEval 83,5 frente a 86,3 del bf16, con MBPP y GSM8K dentro del ruido. La innovacion tecnica destacable de esta publicacion es el reparto de expertos en RAM del sistema mediante `--n-cpu-moe 16`, que permite cargar el modelo en 13,7 GiB de VRAM con contexto de 32k y el proyector de vision activo.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think) y esfuerzo de razonamiento configurable (high por defecto, xhigh disponible).
- Generacion y comprension de codigo en lenguajes de programacion competitiva y tareas de ingenieria, con evaluacion en LiveCodeBench v6.
- Razonamiento matematico de competicion (AIME 2025 y 2026) y razonamiento cientifico de nivel graduado (GPQA Diamond).
- Capacidades multimodales de entrada imagen-texto a traves del proyector mmproj opcional en formato F16.
- Soporte de conversaciones multi-turno y modo conversacional (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con llama.cpp mediante `--jinja` para plantillas de chat.
- Soporte de tool calling y function calling: no disponible de forma explicita en la model card, aunque el modelo base Qwen4-35B-A3B y el formato de chat con `--jinja` lo permiten en la practica.
- Capacidades de agente y razonamiento multi-paso: no documentadas explicitamente en la model card.

## Casos de uso

- Asistente de programacion competitiva: el modelo resuelve problemas de LiveCodeBench v6 con un 68,0% de acierto global (93,0% en faciles, 71,2% en medios, 52,5% en dificiles) usando un presupuesto de 95k tokens, lo que lo hace adecuado para generar soluciones y explicaciones en plataformas de entrenamiento.
- Generacion de codigo en produccion con restricciones de VRAM: al caber en 13,7 GiB de VRAM con offloading de expertos a RAM, puede desplegarse en estaciones de trabajo con GPU de 16 GB para autocompletado, refactorizacion y generacion de tests en pipelines de CI/CD.
- Razonamiento matematico asistido: con AIME 2025+2026 en 95,8 y GPQA Diamond en 81,8, es util para tutoria de problemas de competicion y verificacion de derivaciones cientificas en entornos educativos.
- Analisis de imagenes tecnicas con texto: mediante el proyector mmproj F16 puede procesar capturas de pantalla de errores, diagramas de arquitectura o graficos para explicar codigo o diagnosticar fallos, integrado en herramientas de desarrollo.
- Evaluacion comparativa de cuantizaciones: el autor publica scripts y salidas crudas en `benchmarks/`, por lo que el modelo sirve como referencia reproducible para medir el impacto de IQ4_XS frente a bf16 en tareas de codigo y matematicas.
- Despliegue local en portatiles o equipos con 32 GB de RAM: la combinacion de un archivo GGUF unico de 30 GB, llama.cpp y `--n-cpu-moe 16` permite ejecutar el modelo sin GPU dedicada de gran memoria, util para prototipado y desarrollo sin conexion.
- Chat conversacional con contexto largo: la ventana de 32k tokens recomendada y el modo de pensamiento permiten mantener conversaciones tecnicas extensas con historial de codigo y documentacion.

## Benchmarks y rendimiento

| Benchmark | Este GGUF, presupuesto 95k tokens | Este GGUF, presupuesto 38k tokens |
|---|---|---|
| LiveCodeBench v6 (175 problemas, ene-abr 2025) | 68,0 (facil 93,0 / medio 71,2 / dificil 52,5) | 60,0 |
| AIME 2025 + 2026 (60 problemas) | 95,8 | 88,3 |
| GPQA Diamond (198 preguntas) | 81,8 | 79,8 |

Datos adicionales reportados por el autor: divergencia KL de 0,048 sobre codigo de validacion, coincidencia de token top con bf16 del 93,5%, HumanEval 83,5 frente a 86,3 del bf16, y MBPP y GSM8K dentro del ruido. De las 117 respuestas de AIME finalizadas, 115 fueron correctas; las 3 restantes agotaron el presupuesto incluso a 95k tokens.

El autor advierte que los modelos comparados en la tabla de LiveCodeBench se publicaron cerca de las fechas de los concursos, mientras que este modelo es de diciembre de 2026 y podria haber visto los problemas en entrenamiento, por lo que la comparacion debe leerse como "competitivo con modelos de razonamiento de mediados de 2025 en estos problemas", no como una prueba de superioridad. Las cifras de Vals AI para modelos mas recientes (Claude Opus 4.8 87,8; Inkling Small 85,9; Qwen3.8-27B 84,0; gpt-oss-120B 83,2; gpt-oss-20B 80,4) no son comparables directamente porque usan otra seleccion de problemas y los modelos presentes en ambas listas puntuan 12-19 puntos mas alto en Vals AI.

## Requisitos de hardware

- VRAM estimada: 13,7 GiB con contexto de 32k y proyector de vision cargado, usando `--n-cpu-moe 16` para mantener los pesos expertos de algunas capas en RAM del sistema.
- GPU recomendadas: cualquier GPU con 16 GB de VRAM o mas (RTX 4090, RTX 4080, A100, H100); el modelo esta disenado para caber en 16 GB.
- Cabe en GPU de consumo: si, en GPU de 16 GB como RTX 4090 o RTX 4080 con offloading de expertos a RAM.
- RAM del sistema: 32 GB es una cantidad comoda segun el autor, ya que lo que no cabe en VRAM se aloja en RAM.
- Opciones de despliegue: llama.cpp (medido en el commit `b3dceab`), llama-server con `--jinja`, `-ngl 99`, `--n-cpu-moe 16`, `-c 32768`, `-fa on`; descarga mediante `huggingface_hub` (`hf download`).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Presupuesto de razonamiento: el autor recomienda dar margen (por ejemplo, 95k tokens) porque en problemas dificiles el modelo piensa mas alla de 38k tokens; el presupuesto mayor anade 15 puntos en problemas dificiles de codigo y 7,5 en AIME.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | LiveCodeBench v6 (mismos 175 problemas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-Coder-Reasoning-IQ4_XS (este) | 56,4B | ~3B | 32k recomendado | 68,0 | Apache 2.0 | GGUF en Hugging Face |
| DeepSeek-R1-0528 | no disponible | 37B | no disponible | entre este GGUF y los densos de 32B segun el autor | no disponible | no disponible |
| Qwen3-235B-A22B | no disponible | 22B | no disponible | por debajo de este GGUF segun el autor | no disponible | no disponible |
| Claude Opus 4 (thinking) | no disponible | no disponible | no disponible | por debajo de este GGUF segun el autor (70,2 en Vals AI) | propietaria | API |
| o3 / o4-mini (high) | no disponible | no disponible | no disponible | 55,0 en los 80 problemas dificiles frente a 52,5 de este GGUF | propietaria | API |

El autor situa a este GGUF, con 3B parametros activos por token, entre DeepSeek-R1-0528 (37B activos) y los modelos densos de razonamiento de 32B, y por delante de Qwen3-235B-A22B y Claude Opus 4 (thinking) en los mismos 175 problemas. En GPQA Diamond, el autor indica que este archivo de 30 GB con 3B activos puntua a menos de 12 puntos de Claude Opus 4.8, con la advertencia de que las cifras de Opus 4.8 y del Qwen4-35B-A3B oficial estan reportadas por los fabricantes y la de este GGUF medida por el autor con una sola muestra a temperatura 0,6.

## Limitaciones y advertencias

- Riesgo de contaminacion de benchmarks: los problemas de LiveCodeBench, AIME y GPQA son de 2025-2026, anteriores a la publicacion del modelo en diciembre de 2026, por lo que podrian estar en los datos de entrenamiento; las comparaciones con modelos de mediados de 2025 no son concluyentes.
- Diferencias de harness: la cifra de GPQA Diamond de este GGUF se midio con una sola muestra a temperatura 0,6 y presupuesto de 95k tokens, mientras que Qwen recomienda temperatura 1,0 para el modo de pensamiento y xhigh puede elevar las puntuaciones; parte de la brecha de 5 puntos frente al bf16 podria deberse al harness y no a la cuantizacion.
- Presupuesto de razonamiento: en problemas dificiles el modelo piensa mas alla de 38k tokens; con presupuestos cortos se pierden hasta 15 puntos en codigo dificil y 7,5 en AIME, y 3 respuestas de AIME agotaron incluso 95k tokens.
- Cuantizacion IQ4_XS: implica perdida de precision frente al bf16 (HumanEval 83,5 frente a 86,3; KL 0,048), aceptable para codigo y matematicas pero no identica al modelo original.
- Dependencia de hardware y software: requiere una build de llama.cpp con soporte para Qwen4 (medido en `b3dceab`) y offloading de expertos a RAM; sin suficiente RAM del sistema el rendimiento se degrada.
- Idiomas soportados: no disponibles en la informacion proporcionada; no se puede garantizar cobertura multilingue mas alla de lo que indique el modelo base.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen/Qwen4-35B-A3B; conviene revisar la licencia y los terminos del modelo base antes de desplegar en produccion.
- Tool calling y comportamiento de agente: no documentados explicitamente en la model card; su funcionamiento depende de la plantilla de chat (`--jinja`) y del modelo base.
- El proyector de vision es opcional y en F16; sin el, el modelo solo procesa texto.

## Enlaces

- Hugging Face: https://huggingface.co/Gamb3/Qwen4-35B-Coder-Reasoning-IQ4_XS
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Benchmarks y salidas crudas del autor: `benchmarks/README.md` dentro del repositorio de Hugging Face
- LiveCodeBench leaderboard: https://livecodebench.github.io/leaderboard.html
