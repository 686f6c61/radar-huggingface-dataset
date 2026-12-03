# litert-community/Qwen3.5-35B-A3B

## Resumen

Qwen3.5-35B-A3B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Alibaba Qwen, con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Este repositorio concreto, publicado por la comunidad litert-community, no es el modelo original sino una conversion del decodificador de texto a LiteRT-LM, el runtime de Google AI Edge pensado para ejecutar modelos en dispositivos (edge computing), incluyendo moviles, portatiles y aceleracion via WebGPU.

La relevancia de esta ficha radica en que muestra el estado del arte de la portabilidad de un MoE de gran tamano a un runtime ligero: los ficheros resultantes pesan 27,61 GB con cuantizacion mixta (expertos en int4 con bloque 32, atencion y lm_head en int8, resto en fp32) y una ventana de contexto de 4096 tokens. Se eliminan el codificador de vision y las capas de prediccion multi-token del modelo original, por lo que la salida es exclusivamente texto.

La conversion esta fechada en noviembre de 2026 y presenta limitaciones operativas documentadas por el autor: el runtime estable LiteRT-LM 0.19.1 no ejecuta estos ficheros porque sus kernels MoE solo aceptan GELU y el modelo usa SiLU, por lo que es necesario compilar el runtime desde el codigo fuente con dos pull requests abiertos. Es, por tanto, un artefacto experimental orientado a evaluacion tecnica mas que a produccion inmediata.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con atencion y capas Gated DeltaNet, convertido a LiteRT-LM |
| Parametros totales | 35.000 millones (aproximado, segun nomenclatura del modelo base) |
| Parametros activos | 3.000 millones (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | 4096 tokens (ficheros convertidos); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Mixta: expertos int4 (bloque 32), atencion y lm_head int8, resto fp32; activaciones fp16 en el fichero GPU; gate del experto compartido en float |
| Idiomas soportados | Ingles (segun metadatos del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); dos variantes: CPU y GPU |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-35B-A3B emplea una arquitectura MoE con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. La conversion a LiteRT-LM conserva unicamente el decodificador de texto: el codificador de vision y las capas de prediccion multi-token (multi-token prediction, MTP) no estan incluidos en los ficheros. La model card menciona capas Gated DeltaNet, cuyo estado se mantiene entre conversaciones, lo que provoca que una nueva conversacion sobre el mismo motor no reinicie dicho estado (issue #3165 de LiteRT-LM). Tambien se documenta la presencia de un experto compartido (shared expert) cuyo gate permanece en punto flotante en ambas variantes.

La conversion se realizo con `litert-torch export_hf` (commit principal `67f11e8`) para un LiteRT-LM compilado desde fuente (main `02d7e8d8`). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) del modelo original en la informacion proporcionada. La innovacion tecnica destacable es la propia conversion: cuantizacion mixta por componente (expertos int4, atencion int8, resto fp32) y dos backends diferenciados (XNNPACK para CPU, WebGPU para GPU) con permutacion parcial-rotatoria aplicada a las composiciones GPU. El autor verifico los pesos de normalizacion q/k en las 10 capas de atencion del fichero GPU (20 de 20 en cada una de sus 3 firmas).

## Capacidades

- Generacion de texto en ingles: entrada y salida exclusivamente textuales.
- Razonamiento con modo "thinking" (pensamiento explicito) configurable; en el CLI de referencia no hay flag directo y se controla via `ConversationConfig`.
- Razonamiento matematico basico y aritmetica (validado con la pregunta "17 + 25" en los ejemplos de ejecucion).
- Respuesta a preguntas de conocimiento general: 12 de 12 respuestas con el mismo veredicto que Transformers en bf16.
- Conversacion multi-turno, con limitaciones documentadas (fallo en el tercer turno con thinking activado y filtrado por defecto del KV cache).
- Sin soporte de vision: el codificador de vision fue eliminado en la conversion.
- Sin soporte de tool calling ni function calling documentado en esta conversion.
- Sin capacidades de audio.
- Sin soporte multilingue declarado: solo ingles en los metadatos.

## Casos de uso

- Evaluacion de MoE de gran tamano en entornos edge: el fichero GPU de 27,61 GB permite probar un modelo de 35B en un portatil con GPU integrada via WebGPU (69,28 tok/s en decode sobre Apple M4 Max), util para validar viabilidad antes de desplegar en servidor.
- Prototipado de asistentes conversacionales en local: con 4096 tokens de contexto y respuestas correctas en 12 de 12 preguntas de control, sirve para demos de chat en escritorio sin depender de la nube.
- Investigacion sobre cuantizacion mixta: la combinacion int4/int8/fp32 por componente permite estudiar el impacto de cada tipo de cuantizacion en calidad y latencia sobre hardware consumer.
- Benchmarking de runtimes: comparar el rendimiento de LiteRT-LM (XNNPACK CPU, WebGPU) frente a otros runtimes (llama.cpp, vLLM) con el mismo modelo base es un caso directo dada la documentacion de throughput incluida.
- Educacion y experimentacion con arquitecturas MoE: el modelo permite observar el comportamiento de un MoE con 3B activos y capas Gated DeltaNet en un equipo de sobremesa.
- Validacion de pipelines de conversion `litert-torch export_hf`: el repositorio documenta el proceso completo (commits, PRs necesarios, verificacion de pesos q/k) y sirve como referencia para convertir otros modelos.
- Generacion de texto offline en portatiles: con 17,18 GB de huella pico en CPU y 8,48 tok/s, es viable para tareas de generacion por lotes no interactivas en maquinas sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de rendimiento son mediciones de velocidad y una prueba de accuracy interna del autor:

| Metrica | CPU (XNNPACK, 12 hilos) | GPU (WebGPU) |
|---|---:|---:|
| Prefill (tok/s) | 104,45 | 1.325,4 |
| Decode (tok/s) | 8,48 | 69,28 |
| Huella pico | 17,18 GB | 35,43 GB |
| Mismo veredicto que Transformers (bf16) | 12 / 12 | 12 / 12 |
| Termina con token de parada | 12 / 12 | 12 / 12 |
| Conversacion de 3 turnos | fallo en turno 3 | fallo en turno 3 |

Medido sobre Apple M4 Max (128 GB) el 2026-11-12, con 1.024 tokens de prefill y 256 de decode, sampler greedy (`top_k=1`), `filter_channel_content_from_kv_cache` por defecto (true) y `--sampler_handles_input=false` en todas las ejecuciones GPU del CLI.

## Requisitos de hardware

- VRAM/RAM estimada: 17,18 GB de huella pico para el fichero CPU; 35,43 GB para el fichero GPU (incluye activaciones fp16 y cache WebGPU).
- GPU recomendadas: el autor solo midio en Apple M4 Max (128 GB) con WebGPU. No hay datos para A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en GPU consumer: si, en teoria, en tarjetas con al menos 36 GB efectivos para el fichero GPU; en la practica solo esta verificado en Apple Silicon de gama alta. El fichero CPU requiere 18 GB de RAM y funciona en cualquier equipo con esa memoria.
- No cabe en movil: el propio autor advierte que los ficheros de 27,61 GB no caben en la memoria de un telefono. No se midieron Android GPU, Android CPU ni iOS/iPhone.
- Opciones de despliegue: exclusivamente LiteRT-LM compilado desde fuente (main `02d7e8d8`), con `litert_lm_advanced_main`. La version estable 0.19.1 no ejecuta los ficheros porque sus kernels MoE solo aceptan GELU y SiLU esta pendiente en los PRs #11192 y #11188 de LiteRT. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 69,28 tok/s de decode y 1.325,4 tok/s de prefill en GPU; 8,48 tok/s de decode y 104,45 tok/s de prefill en CPU con 12 hilos (Apple M4 Max).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtime | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-35B-A3B (LiteRT-LM) | 35B totales / 3B activos | 4096 (convertido) | Apache 2.0 | LiteRT-LM (compilado desde fuente) | Hugging Face, 3.328 descargas |
| Qwen3.5-35B-A3B (original) | 35B totales / 3B activos | no disponible | Apache 2.0 | Transformers, vLLM (segun ecosistema Qwen) | Hugging Face |
| Modelos MoE de ~30-40B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoria no puede completarse con la informacion proporcionada: no se dispone de datos de benchmarks ni de especificaciones de modelos terceros comparables. La unica comparacion solida es contra el modelo base original, del que esta conversion se diferencia por eliminar vision y MTP, limitar el contexto a 4096 tokens y requerir un runtime especifico compilado desde fuente.

## Limitaciones y advertencias

- Una sola conversacion por motor: una nueva conversacion sobre el mismo motor no reinicia el estado de Gated DeltaNet (issue #3165). Es necesario crear un motor nuevo para cada conversacion.
- Fallo en cascada tras desbordamiento de contexto: si un mensaje no cabe en la ventana de 4096 tokens, todos los mensajes posteriores de esa conversacion fallan con `Task failed with state: 7` en LiteRT-LM 0.18.1 y 0.19.1. Hay que iniciar una conversacion nueva en un motor nuevo.
- Multi-turno con thinking activado: con el filtrado por defecto del KV cache, el turno 3 genera un pensamiento que no lista el mensaje de usuario y agota el limite de 2.048 tokens sin respuesta (2 de 2 ejecuciones en GPU, 1 ejecucion en CPU con 12 hilos). El fichero CPU tambien omitio una lista de 80 cajas del turno 1 (2 de 2 ejecuciones). El fichero GPU respondio correctamente cuando el historial se envio como un unico prompt (3 de 3).
- Solo texto: sin vision ni prediccion multi-token. No sirve para tareas multimodales.
- Solo ingles declarado: sin soporte multilingue verificado; el rendimiento en castellano no esta documentado.
- Contexto reducido: 4096 tokens, muy por debajo de lo habitual en modelos de esta categoria.
- Runtime inestable: requiere compilar LiteRT-LM desde fuente con PRs abiertos; la version estable 0.19.1 no funciona. El rendimiento "sigue ajustandose".
- Verificacion incompleta: la cache de programas GPU no se comprobo (`--cache_dir=:nocache` en todas las ejecuciones); el valor por defecto de `--sampler_handles_input` (true) no se valido; ninguna configuracion se probo con `litert_lm_advanced_main`.
- Medido solo en escritorio (Apple M4 Max): sin datos de Android, iOS ni GPUs de escritorio x86.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplicable el riesgo habitual de los modelos de lenguaje sin evaluacion especifica publicada.
- Sesgos: no documentados en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el artefacto depende de un runtime en evolucion y de una conversion experimental; no se recomienda para produccion sin validacion propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/Qwen3.5-35B-A3B
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-35B-A3B
- Licencia: https://huggingface.co/Qwen/Qwen3.5-35B-A3B/blob/main/LICENSE
- Notas de conversion y detalles tecnicos: https://huggingface.co/litert-community/Qwen3.5-35B-A3B/blob/main/DETAILS.md
- Instrucciones para compilar el runtime: https://huggingface.co/litert-community/Qwen3.5-35B-A3B/blob/main/DETAILS.md#build-the-runtime
- Notas de conversion (seccion): https://huggingface.co/litert-community/Qwen3.5-35B-A3B/blob/main/DETAILS.md#conversion-notes
- Metodologia de rendimiento: https://huggingface.co/litert-community/Qwen3.5-35B-A3B/blob/main/DETAILS.md#performance
- Metodologia de accuracy: https://huggingface.co/litert-community/Qwen3.5-35B-A3B/blob/main/DETAILS.md#accuracy
- Verificacion del fichero GPU: https://huggingface.co/litert-community/Qwen3.5-35B-A3B/blob/main/DETAILS.md#gpu-file
- Conversaciones multi-turno: https://huggingface.co/litert-community/Qwen3.5-35B-A3B/blob/main/DETAILS.md#conversations
- Ejecucion: https://huggingface.co/litert-community/Qwen3.5-35B-A3B/blob/main/DETAILS.md#run
- PR LiteRT #11192 (SiLU en kernels MoE): https://github.com/google-ai-edge/LiteRT/pull/11192
- PR LiteRT #11188 (SiLU en kernels MoE): https://github.com/google-ai-edge/LiteRT/pull/11188
- Issue LiteRT-LM #3165 (estado Gated DeltaNet): https://github.com/google-ai-edge/LiteRT-LM/issues/3165
