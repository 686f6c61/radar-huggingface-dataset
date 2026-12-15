# donedynamics/Qwen3.8-27B-heretic-MLX-6bit

## Resumen

Qwen3.8-27B-heretic-MLX-6bit es una conversion cuantizada en 6 bits al formato MLX del modelo `trohrbaugh/Qwen3.8-27B-heretic-ara`, a su vez una derivacion "abliterated" (sin comportamiento de rechazo) de `Qwen/Qwen3.8-27B`. El modelo original es multimodal (image-text-to-text), pero esta conversion es exclusivamente de texto: `mlx-lm` solo convierte la torre de lenguaje, de modo que la configuracion no incluye `vision_config` ni tensores de vision.

El repo lo publica el usuario `donedynamics` y esta pensado para Apple Silicon. Emplea cuantizacion afina con tamano de grupo 64 (6,501 bits efectivos por peso), ocupa 21,9 GB repartidos en 5 shards y conserva la cabeza de prediccion multi-token (MTP) de Qwen para decodificacion especulativa. La licencia es Apache 2.0.

Su relevancia radica en que permite ejecutar un modelo de 27.000 millones de parametros en memoria unificada de Apple Silicon con un equilibrio razonable entre precision y velocidad (27,9 tok/s sin MTP, hasta 81,7 tok/s con MTP activado en una prueba de 4K), aunque con las advertencias propias de un modelo abliterated y de una conversion que elimina la vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, con capas recurrentes y cabeza MTP); torre de lenguaje unicamente |
| Parametros totales | 27B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits, cuantizacion afina, grupo 64 (6,501 bits efectivos por peso) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 5 shards; shard adicional `model-mtp.safetensors` |

## Arquitectura y entrenamiento

La arquitectura es un transformer de la familia Qwen3.5 con capas recurrentes (la model card menciona 48 capas recurrentes) y una cabeza de prediccion multi-token (MTP) de una capa densa y 15 tensores, tomada del repo fuente heretic. Esta cabeza permite decodificacion especulativa: propone varios tokens por adelantado y el modelo completo los verifica en una sola pasada, de modo que los borradores aceptados cuestan un paso en lugar de varios. Cada token sigue siendo eleccion del modelo completo; la cabeza solo decide cuantos se verifican a la vez.

El entrenamiento del modelo base no se detalla en la informacion disponible: no se indica numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Lo que si se documenta es la linea de derivacion: `Qwen/Qwen3.8-27B` → `trohrbaugh/Qwen3.8-27B-heretic-ara` (version abliterated, con el comportamiento de rechazo eliminado quirurgicamente) → esta conversion MLX. El proceso de abliteration no anade alineacion ni la elimina: simplemente retira la negativa a responder. La conversion a MLX solo cambia formato y precision.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`).
- Modo de razonamiento configurable mediante `enable_thinking` y `reasoning_effort` en la plantilla de chat; el razonamiento esta activado por defecto y consume tokens antes de la respuesta.
- Decodificacion especulativa mediante la cabeza MTP incluida (hasta 5,91x de aceleracion en la prueba de copy edit, con 100% de aceptacion de borradores).
- Sin capacidad de vision: la conversion es solo texto; la entrada de imagen y video no funciona.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- El comportamiento de rechazo ha sido eliminado (modelo abliterated/uncensored).

## Casos de uso

- Generacion de texto en local sobre Apple Silicon: el modelo cabe en memoria unificada de equipos con 32 GB o mas (22,2 GB de pico medido) y se ejecuta con `mlx-lm`, lo que permite prototipar y desplegar sin GPU dedicada.
- Razonamiento con presupuesto de tokens controlado: usando `enable_thinking` y `reasoning_effort` se puede activar o desactivar el modo de razonamiento segun la tarea, ajustando el coste de tokens en tareas de analisis o matematicas.
- Servicio compatible con OpenAI mediante oMLX: la model card documenta `omlx serve`, que expone una API compatible con OpenAI para integrar el modelo en aplicaciones existentes.
- Generacion de respuestas largas en lote: con `mlx_lm.generate` (no afectado por el bug de `mlx_lm.server`), se pueden producir textos de mas de 10K tokens sin el limite de buffers de Metal.
- Aceleracion de inferencia interactiva con MTP: en escenarios de edicion de texto o copy edit, la cabeza MTP alcanza 159,6 tok/s con 100% de aceptacion, adecuado para herramientas de edicion asistida.
- Evaluacion de modelos sin filtros de seguridad: al ser un modelo abliterated, sirve para investigacion sobre comportamiento de rechazo, red-teaming y estudios de alineacion, siempre con filtrado propio antes de exponerlo a usuarios.
- Prototipado de pipelines de texto en macOS: la conversion MLX y el soporte de `mlx-lm` lo hacen adecuado para desarrollo local en Mac Studio o MacBook con memoria suficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son mediciones de velocidad y memoria del autor:

| Build | Tamano | Bits/peso | Generacion | Memoria pico |
|---|---|---|---|---|
| 4-bit | 15,1 GB | 4,501 | 37,9 tok/s | 15,5 GB |
| 6-bit (este repo) | 21,9 GB | 6,501 | 27,9 tok/s | 22,2 GB |
| 8-bit | 28,6 GB | 8,501 | 22,2 tok/s | 28,9 GB |
| bf16 | 50,0 GB | 16 | 12,7 tok/s | 54,1 GB |

Medido en un Mac Studio M3 Ultra (512 GB de memoria unificada), macOS 26.5.2, `mlx-lm` 0.31.3, prompt de 68 tokens y 120 tokens generados. Una sola ejecucion, una sola maquina y un solo prompt: es una guia de orden de magnitud, no un benchmark.

Rendimiento con y sin cabeza MTP (build de 6 bits):

| Prompt | Thinking | MTP off | MTP on | Aceleracion | Aceptacion de borradores |
|---|---|---|---|---|---|
| 4K | off | 26,8 tok/s | 81,7 tok/s | 3,04x | 85% |
| copy edit | off | 27,0 tok/s | 159,6 tok/s | 5,91x | 100% |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 22,2 GB de pico medido para el build de 6 bits (21,9 GB de pesos); el build de 4 bits baja a 15,5 GB y el bf16 sube a 54,1 GB.
- GPU recomendadas: Apple Silicon con memoria unificada; la medicion se hizo en un Mac Studio M3 Ultra con 512 GB. Para 6 bits se necesitan al menos 24 GB de memoria unificada; para 4 bits, al menos 16 GB.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente (Mac Studio, MacBook Pro de gama alta). No aplica a GPU NVIDIA porque el formato es MLX.
- Opciones de despliegue: `mlx-lm` (linea de comandos y API Python), `mlx_lm.server`, `mlx-vlm` y oMLX (`omlx serve`, API compatible con OpenAI). Se requiere `mlx-lm>=0.32.0` para evitar que la cabeza MTP se interprete como checkpoint sin convertir y se generen resultados corruptos.
- Latencia y throughput: 27,9 tok/s sin MTP y hasta 81,7 tok/s (prompt 4K) o 159,6 tok/s (copy edit) con MTP, segun las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-heretic-MLX-6bit | 27B | No disponible | MLX safetensors 6 bits | Apache 2.0 | Solo texto, abliterated, MTP incluida |
| Qwen3.8-27B-heretic-MLX-4bit | 27B | No disponible | MLX safetensors 4 bits | Apache 2.0 | 15,1 GB, 37,9 tok/s |
| Qwen3.8-27B-heretic-MLX-8bit | 27B | No disponible | MLX safetensors 8 bits | Apache 2.0 | 28,6 GB, 22,2 tok/s |
| Qwen3.8-27B-heretic-MLX-bf16 | 27B | No disponible | MLX safetensors bf16 | Apache 2.0 | 50,0 GB, 12,7 tok/s |
| trohrbaugh/Qwen3.8-27B-heretic-ara | 27B | No disponible | No disponible | No disponible | Modelo base de esta conversion |
| Qwen/Qwen3.8-27B | 27B | No disponible | No disponible | No disponible | Modelo original multimodal con alineacion |

## Limitaciones y advertencias

- Modelo abliterated: el comportamiento de rechazo ha sido eliminado quirurgicamente, por lo que respondera a prompts que un modelo con ajuste de seguridad declinaria. Es necesario evaluarlo y aplicar filtrado propio antes de exponerlo a usuarios.
- Sin vision: la conversion es solo texto; la entrada de imagen y video no funciona porque no se incluyen `vision_config` ni tensores de la torre de vision.
- Riesgo de alucinacion: no hay datos publicados de evaluacion de calidad; al ser un modelo sin alineacion, el riesgo de respuestas incorrectas o inapropiadas es mayor.
- Diferencia entre respuestas con y sin MTP: la decodificacion especulativa verifica varios tokens en una pasada, lo que puede cambiar el orden de las sumas y hacer que un empate entre dos tokens se resuelva al contrario; en la prueba del autor las dos respuestas coinciden solo en los primeros 364 de 1.517 caracteres.
- Bug conocido de `mlx_lm.server` (mlx-lm 0.32.2 y `main`): falla con `[metal::malloc] Resource limit (499000) exceeded` tras unos 10K tokens generados en una peticion, por una cadena de operaciones perezosas en las capas recurrentes. `mlx_lm.generate`, oMLX y mlx-vlm no se ven afectados. La model card incluye un lanzador alternativo que evalua los contadores cada 256 pasos.
- Requisito de version: `mlx-lm` 0.31.x y anteriores interpretan la cabeza MTP como checkpoint sin convertir, desplazan los pesos de normalizacion y generan basura; hay que usar `mlx-lm>=0.32.0`.
- Idiomas soportados: no disponibles; no se puede garantizar el rendimiento multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base abliterated puede no ser adecuado para productos orientados a usuarios finales sin filtrado adicional.
- El recuento de parametros de 27B no esta verificado segun la propia informacion del repo.

## Enlaces

- Hugging Face: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-6bit
- Modelo base heretic: https://huggingface.co/trohrbaugh/Qwen3.8-27B-heretic-ara
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Build 4-bit: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-4bit
- Build 8-bit: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-8bit
- Build bf16: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-bf16
- oMLX (servidor compatible con OpenAI): https://github.com/jundot/omlx
