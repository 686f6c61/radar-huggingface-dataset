# amgadtewfik/atf

## Resumen

ATF (Adaptive Tensor Format) es un formato de modelo y runtime de inferencia para Apple Silicon desarrollado por el usuario amgadtewfik. No se trata de un modelo de lenguaje con pesos propios, sino de un contenedor de un solo fichero (`.atf`) que empaqueta checkpoints ya cuantizados en GGUF y MLX, junto con metadatos, dimensiones, dtypes, tablas del tokenizador y pesos alineados a 16 bytes. El repositorio de Hugging Face actúa como distribución de checkpoints convertidos a este formato, no como publicacion de un modelo entrenado desde cero.

El problema que aborda es el cuello de botella de desquantizacion en la inferencia local sobre Apple Silicon: implementa kernels Metal escritos a mano para formatos de cuantizacion poco comunes o muy densos (`IQ1_M`, `IQ4_NL`, `Q6_K`, `UD-Q2_K_XL`), de modo que la decodificacion quede limitada por el ancho de banda de la memoria unificada en lugar de por el coste de desquantizar. El autor reporta 74 GB/s para `IQ4_NL` y 62 GB/s para `Q6_K` en sus propios kernels, con errores relativos maximos del orden de 2,1e-6 y 2,3e-6 respectivamente.

La relevancia actual es practica: permite ejecutar checkpoints de la familia Qwen (incluidos modelos MoE como un 35B-A3B) en equipos con 16 GB de memoria unificada, con carga por mmap de arranque instantaneo, ventana de contexto de 64k y una API compatible con OpenAI. El repositorio ocupa 139,2 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: formato de contenedor y runtime de inferencia Metal para checkpoints GGUF/MLX (los modelos empaquetados son transformers de la familia Qwen) |
| Parametros totales | No disponible (depende del checkpoint; el repo incluye referencias a 9B, 27B y 35B-A3B) |
| Parametros activos | No disponible (el checkpoint `Qwen-AgentWorld-35B-A3B` es MoE con 3B activos, segun su denominacion) |
| Longitud de contexto | 64k tokens (motor de prefill troceado con KV cache de crecimiento automatico) |
| Tipos de cuantizacion | `IQ1_M`, `IQ4_NL`, `Q6_K`, `UD-Q2_K_XL`, `UD-IQ2_M` (kernels Metal dedicados para `IQ1_M`, `IQ4_NL` y `Q6_K`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.atf` (contenedor unico mmap-able con pesos alineados a 16 bytes); entrada desde GGUF y MLX |

## Arquitectura y entrenamiento

ATF no entrena ningun modelo. Su aportacion tecnica es un runtime de inferencia con kernels Metal vectorizados escritos a mano para la desquantizacion de formatos GGUF concretos, un contenedor de un solo fichero con carga por memory-mapping sin copia (zero-copy) y pesos residentes en GPU sobre memoria unificada, y un tokenizador en Rust basado en `gigatoken`. Incorpora ademas un motor de prefill troceado con KV cache de crecimiento automatico para sostener la ventana de 64k, y un router de razonamiento adaptativo que puntua la complejidad del prompt y ajusta el presupuesto de pensamiento, la temperatura de muestreo y la asignacion de tokens entre cuatro niveles: instant, chat, reasoning y deep.

La innovacion mas ambiciosa, y la que da nombre al formato, es el modelo de ejecucion en dos niveles: un nivel base cuantizado para turnos simples y un nivel delta residual de mayor precision que se suma sobre el base mediante un kernel Metal fusionado de doble buffer, sin mantener una segunda copia completa de los pesos en disco. La seleccion de nivel consulta el espacio libre de memoria unificada (`host_statistics64` de Darwin) y degrada automaticamente al nivel base para evitar terminaciones por jetsam. El propio autor advierte que esta parte esta implementada en el runtime (`atf convert --tiers residual`) pero no validada de extremo a extremo en hardware real ni medida en calidad o rendimiento, y que no hay ningun modelo `--tiers residual` publicado. No se dispone de informacion sobre datos de entrenamiento, tokens, RLHF o DPO, porque el objeto publicado no es un modelo entrenado.

## Capacidades

- Ejecucion de inferencia de modelos Qwen cuantizados en Apple Silicon con aceleracion Metal.
- Carga instantanea en frio mediante mmap y liberacion completa de memoria al cambiar de modelo.
- Ventana de contexto de 64k tokens con prefill troceado y KV cache autoexpandible.
- Router de razonamiento adaptativo con cuatro niveles y ajuste dinamico de presupuesto de pensamiento y temperatura.
- Servidor integrado compatible con la API de chat completions de OpenAI, con streaming por Server-Sent Events (SSE).
- Integracion directa con clientes OpenAI: OpenWebUI, LibreChat, ChatBox y Cursor.
- HUD de rendimiento en vivo con TTFT, throughput de prefill, velocidad de decodificacion, huella de memoria activa y conteo de tokens.
- Historial de conversaciones persistente en SQLite, con formato Markdown, resaltado de sintaxis y exportacion a JSON.
- Conversion de checkpoints GGUF y MLX propios al formato `.atf` mediante el comando `atf convert`.
- Soporte de formatos de cuantizacion de muy baja precision (`IQ1_M`, `UD-IQ2_M`) para ajustar modelos grandes en memoria limitada.

## Casos de uso

- Inferencia local en Mac con 16 GB: ejecutar un modelo de 27B en `UD-Q2_K_XL` (9,52 GB) o un MoE de 35B en `UD-IQ2_M` (11,64 GB) sin presion de memoria ni paginacion, segun las mediciones del autor. Es el escenario para el que se diseno el formato.
- Sustitucion de backend en herramientas existentes: apuntar OpenWebUI, LibreChat, ChatBox o Cursor a `http://localhost:8000/v1/chat/completions` sin modificar el codigo cliente, gracias a la compatibilidad con la API de OpenAI y el streaming SSE.
- Prototipado de agentes con contexto largo: la ventana de 64k y el prefill troceado permiten mantener historiales de herramientas y resultados intermedios en un solo prompt sin truncar.
- Evaluacion de calidad por cuantizacion: el comando `atf convert` permite generar variantes `IQ4_NL`, `Q6_K` o `IQ1_M` del mismo checkpoint y comparar salidas con temperatura 0 para decidir el compromiso precision/memoria antes de desplegar.
- Asistencia de codigo en local: el nivel de razonamiento profundo del router y la precision de `Q6_K` estan orientados a turnos de codigo y matematicas, donde el autor indica que el delta residual aportaria correccion de precision.
- Despliegue en estaciones de trabajo Apple para equipos pequenos: al ser un binario empaquetado (DMG con Python, MLX y Metal incluidos) y sin configuracion, reduce el coste de puesta en marcha frente a montar un stack MLX a mano.
- Distribucion de checkpoints en un unico fichero: util en entornos con almacenamiento lento o politicas que penalizan multiples shards, ya que el contenedor elimina los ficheros auxiliares.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. Prompt fijo de relleno mas pregunta (217 palabras), `max_tokens=128`, `temperature=0` (greedy), pensamiento desactivado, sobre Apple Silicon con 16 GB de memoria unificada.

| Modelo | Tamano del checkpoint | Prefill | Decodificacion |
|---|---:|---:|---:|
| Qwen3.5-9B-IQ4_NL.atf | 5,52 GB | 65,00 tok/s (274 tok, 4,20 s) | 14,04 tok/s (104 tok, 7,40 s) |
| Qwen3.8-27B-UD-Q2_K_XL.atf | 9,52 GB | 18,90 tok/s (274 tok, 14,50 s) | 4,97 tok/s (96 tok, 19,30 s) |
| Qwen-AgentWorld-35B-A3B-UD-IQ2_M.atf | 11,64 GB | 24,30 tok/s (274 tok, 11,30 s) | 6,93 tok/s (105 tok, 15,20 s) |

Rendimiento de kernels Metal medido por el autor:

| Kernel | Implementacion | Throughput de memoria | Error relativo maximo |
|---|---|---:|---:|
| IQ4_NL | Shader Metal nativo | 74 GB/s | <= 2,1e-6 |
| Q6_K | Shader Metal nativo | 62 GB/s | <= 2,3e-6 |
| IQ1_M | Shader Metal vectorizado (fast-path) | Limitado por ancho de banda | Sin perdida verificada |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Plataforma: exclusivamente Apple Silicon con Metal; el runtime no soporta CUDA ni ROCm.
- Memoria: los tres checkpoints medidos caben en 16 GB de memoria unificada sin paginacion (5,52 GB, 9,52 GB y 11,64 GB de pesos). El consumo real debe sumar KV cache para 64k de contexto, cuyo tamano no se especifica.
- GPU recomendadas: no hay lista oficial; los datos publicados corresponden a un equipo Apple Silicon de 16 GB de memoria unificada sin identificar el chip. Los formatos de baja precision (`IQ1_M`, `UD-IQ2_M`) estan pensados para configuraciones de 16 GB; `Q6_K` requiere mas holgura.
- GPU de consumo x86 (RTX 4090, etc.): no soportadas por este runtime.
- Despliegue: aplicacion ATF Chat empaquetada en DMG, con servidor integrado compatible con OpenAI en el puerto 8000. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT no publicado de forma explicita; el HUD lo mide en vivo. Throughput de decodificacion entre 4,97 y 14,04 tok/s segun modelo y cuantizacion, con prefill entre 18,90 y 65,00 tok/s en las condiciones del test.

## Comparativa con modelos similares

La comparacion natural es con otros runtimes de inferencia local para Apple Silicon, no con modelos, ya que ATF es un formato y un runtime.

| Criterio | ATF | llama.cpp (Metal) | MLX / mlx-lm | Ollama |
|---|---|---|---|---|
| Formatos de pesos | `.atf` (desde GGUF/MLX) | GGUF | safetensors, MLX | GGUF |
| Cuantizaciones soportadas | `IQ1_M`, `IQ4_NL`, `Q6_K`, `UD-Q2_K_XL`, `UD-IQ2_M` | Amplio catalogo GGUF (K-quants, I-quants) | Cuantizacion MLX | Subconjunto GGUF |
| Contexto | 64k con KV cache autoexpandible | Configurable | Configurable | Configurable |
| API compatible OpenAI | Si, integrada con SSE | Si, via llama-server | Si, via servidor aparte | Si |
| Carga por mmap de un solo fichero | Si | Si (GGUF) | No por defecto | Si (GGUF) |
| Precision por niveles en tiempo de ejecucion | Disenado, no validado ni publicado | No | No | No |
| Licencia | Apache 2.0 | MIT | MIT | MIT |
| Madurez y comunidad | 0 descargas, 0 likes; proyecto individual | Muy alta | Alta | Muy alta |

No se dispone de datos de rendimiento comparativos entre ATF y estos runtimes en la informacion proporcionada; las cifras de la model card son mediciones propias y el autor lo indica expresamente.

## Limitaciones y advertencias

- El repositorio no contiene un modelo entrenado: es un formato y un runtime. Cualquier evaluacion de calidad depende del checkpoint Qwen subyacente, no de ATF.
- Las cifras de throughput y error de kernel son autodeclaradas por el autor, sin comparacion contra otros runtimes y con una unica configuracion de hardware no identificada.
- El modelo de dos niveles (base mas delta residual) no esta validado de extremo a extremo en hardware real ni medido en calidad o rendimiento, y no hay ningun checkpoint `--tiers residual` publicado. No debe tratarse como una prestacion disponible.
- Dependencia exclusiva de Apple Silicon y Metal: sin soporte CUDA, ROCm ni CPU generica, lo que limita el despliegue en servidores convencionales.
- Cero traccion verificable: 0 descargas y 0 likes en el momento de la consulta, proyecto de un unico autor, sin senales de mantenimiento comunitario. Riesgo alto de abandono para uso en produccion.
- Las cuantizaciones de 1-2 bits (`IQ1_M`, `UD-IQ2_M`, `UD-Q2_K_XL`) implican degradacion de calidad no cuantificada en la informacion disponible; el autor solo verifica ausencia de perdida en el kernel, no en la calidad de las salidas.
- El consumo de memoria con 64k de contexto no esta documentado; los tamanos de checkpoint citados no incluyen KV cache ni buffers de ejecucion.
- Idiomas soportados no declarados; la cobertura linguistica dependera del checkpoint Qwen empaquetado.
- Licencia Apache 2.0 permite uso comercial del formato y del runtime, pero cada checkpoint subyacente puede tener condiciones propias que deben verificarse por separado.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados para este proyecto; heredados del modelo base.
- El repositorio ocupa 139,2 GB, lo que implica una descarga considerable incluso si solo se necesita uno de los checkpoints.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/amgadtewfik/atf
- Repositorio y descarga de ATF Chat (DMG): https://github.com/amgadtewfik/atf
- Endpoint local de la API compatible OpenAI: http://localhost:8000/v1/chat/completions
- Modelos empaquetados citados en la model card: Qwen3.5-9B-IQ4_NL, Qwen3.8-27B-UD-Q2_K_XL, Qwen-AgentWorld-35B-A3B-UD-IQ2_M (sin enlaces individuales en la informacion disponible)
- Papers, blogs y demos adicionales: no disponibles
