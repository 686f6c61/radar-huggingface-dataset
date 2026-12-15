# donedynamics/Qwen3.8-27B-heretic-VL-MLX-4bit

## Resumen

Qwen3.8-27B-heretic-VL-MLX-4bit es una cuantizacion de 4 bits en formato MLX de un modelo multimodal (imagen-texto) derivado de la familia Qwen3.8-27B, publicada por el usuario donedynamics para ejecucion en Apple Silicon. El modelo conserva el tower de vision del modelo base (333 de 2180 tensores pertenecen a `vision_tower`) y anade una cabeza de prediccion multi-token (MTP) para decodificacion especulativa, lo que permite acelerar la generacion entre 2x y 6x segun el escenario.

La relevancia de esta ficha radica en dos factores. Por un lado, es una variante "abliterated" (tambien llamada "heretic"): se ha eliminado quirurgicamente el comportamiento de rechazo del modelo original, de modo que responde a peticiones que un modelo alineado rechazaria. Por otro, es una conversion practica para hardware de Apple: 15 GB de pesos en 3 shards, con un pico de memoria medido de 19,2 GB y 38,9 tok/s de generacion en un Mac Studio M3 Ultra.

El modelo resuelve el caso de uso de inferencia multimodal local en Mac con cuantizacion agresiva y aceleracion por decodificacion especulativa, manteniendo la torre de vision intacta. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (tower de lenguaje Qwen3.8-27B + tower de vision + cabeza MTP), formato MLX |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; el nombre indica 27B pero no se confirma) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (los benchmarks de velocidad llegan a prompts de 128K tokens, pero no se declara el limite oficial) |
| Tipos de cuantizacion | 4 bits (esta build, 4,695 bits/peso); existen builds de 6 bits (6,661), 8 bits (8,627) y bf16 (16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 3 shards; shard adicional `model-mtp.safetensors` para la cabeza MTP |

## Arquitectura y entrenamiento

La arquitectura combina un tower de lenguaje de la familia Qwen3.8-27B con un tower de vision, empaquetado en el formato MLX de Apple para ejecucion en Apple Silicon mediante la libreria `mlx-vlm`. El modelo base es `trohrbaugh/Qwen3.8-27B-heretic-ara`, a su vez derivado de `Qwen/Qwen3.8-27B` mediante una tecnica de "abliteration" que elimina el comportamiento de rechazo. Esta conversion solo cambia formato y precision: no anade alineacion ni elimina nada adicional.

Una innovacion destacable es la inclusion de la cabeza de prediccion multi-token (MTP) de Qwen3.8-27B, compuesta por una capa densa (15 tensores) ubicada en su propio shard `model-mtp.safetensors`. La cabeza propone varios tokens por adelantado y el modelo completo los verifica en una sola pasada, de modo que los borradores aceptados cuestan un paso en lugar de varios. Segun el autor, la cabeza se entreno sobre el modelo original y la tasa de aceptacion se midio sobre esta build. Se advierte que `mlx-lm` 0.31.x y anteriores interpretan la cabeza como senal de checkpoint no convertido y generan texto basura; es necesario `mlx-lm` 0.32.0 o superior. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto multimodal: procesa imagenes junto con texto (pipeline `image-text-to-text`).
- La torre de vision se conserva y fue verificada: en una imagen de prueba con formas geometricas y cadenas de texto, el modelo identifico las tres formas con colores y posiciones correctas y leyo exactamente las dos cadenas.
- Modo de razonamiento configurable mediante la plantilla de chat: parametros `enable_thinking` y `reasoning_effort`; el razonamiento esta activado por defecto y consume tokens antes de la respuesta.
- Decodificacion especulativa mediante cabeza MTP, con aceleraciones medidas de 2,03x a 6,16x segun prompt y modo.
- Conversacion multi-turno (tag `conversational`).
- Comportamiento sin rechazo (abliterated/uncensored): responde a peticiones que un modelo alineado declinaria.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis local de imagenes en Mac: el modelo mantiene la torre de vision y se ejecuta con `mlx-vlm`, por lo que sirve para describir fotografias, leer texto en imagenes o extraer informacion visual sin enviar datos a la nube. El pico de memoria de 19,2 GB cabe en equipos Apple Silicon de gama alta.
- Generacion de texto con razonamiento en local: el modo `enable_thinking` permite obtener respuestas razonadas paso a paso; es util para tareas de analisis o resolucion de problemas en entornos sin conexion.
- Edicion y reescritura de texto de alto rendimiento: el benchmark de "copy edit" con MTP activado alcanza 235,5 tok/s con 100% de aceptacion de borradores, lo que lo hace adecuado para tareas de reescritura masiva o correccion de estilo.
- Procesamiento de documentos largos: los benchmarks muestran generacion estable con prompts de 32K y 128K tokens (25,1 tok/s sin MTP y 74,8 tok/s con MTP a 128K), lo que permite resumir o consultar documentos extensos.
- Servidor local compatible con OpenAI: mediante oMLX (`omlx serve`) se expone una API compatible con OpenAI con el nombre del modelo, util para integrarlo en aplicaciones existentes que ya consumen esa interfaz.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated, es una herramienta para estudiar el comportamiento de modelos sin rechazo, siempre con las precauciones oportunas.
- Prototipado de pipelines multimodales en Apple Silicon: la disponibilidad de builds de 4, 6 y 8 bits y bf16 permite ajustar precision y memoria segun el equipo disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican mediciones de velocidad y memoria del autor:

| Build | Tamano | Bits/peso | Generacion | Memoria pico |
|---|---|---|---|---|
| 4-bit (esta) | 15,0 GB | 4,695 | 38,9 tok/s | 19,2 GB |
| 6-bit | 21,3 GB | 6,661 | 29,2 tok/s | 27,0 GB |
| 8-bit | 27,5 GB | 8,627 | 23,1 tok/s | 34,7 GB |
| bf16 | 51,0 GB | 16 | 13,2 tok/s | 55,8 GB |

Medido en un Mac Studio M3 Ultra (512 GB de memoria unificada), macOS 26.5.2, `mlx-vlm` 0.6.13, con un prompt multimodal de 470 tokens. El procesamiento de prompt fue de 303-331 tok/s en las cuatro builds.

Rendimiento con la cabeza MTP activada (build de 4 bits):

| Prompt | Thinking | MTP off | MTP on | Aceleracion | Aceptacion |
|---|---|---|---|---|---|
| 4K | off | 37,8 tok/s | 104,2 tok/s | 2,75x | 87% |
| 4K | default | 37,8 tok/s | 111,0 tok/s | 2,94x | 83% |
| 32K | off | 33,5 tok/s | 109,5 tok/s | 3,27x | 90% |
| 32K | default | 33,2 tok/s | 76,2 tok/s | 2,29x | 76% |
| 128K | off | 25,1 tok/s | 74,8 tok/s | 2,98x | 90% |
| 128K | default | 25,2 tok/s | 51,2 tok/s | 2,03x | 76% |
| copy edit | off | 38,2 tok/s | 235,5 tok/s | 6,16x | 100% |

## Requisitos de hardware

- VRAM/memoria estimada: 19,2 GB de pico medidos para la build de 4 bits con prompt multimodal; la build de 6 bits requiere 27,0 GB; la de 8 bits, 34,7 GB; bf16, 55,8 GB.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente; las mediciones se hicieron en un Mac Studio M3 Ultra de 512 GB. No hay datos para GPU NVIDIA.
- Encaje en GPU de consumo: esta disenado para Apple Silicon (formato MLX); no se indica compatibilidad con GPU de consumo NVIDIA.
- Opciones de despliegue: `mlx-vlm` (obligatorio para vision; `mlx-lm` descartaria silenciosamente la torre de vision), `mlx_lm.server` (con la advertencia de limite de memoria en respuestas largas), y oMLX (`omlx serve`) con API compatible con OpenAI. Se requiere `mlx-lm` 0.32.0 o superior por la cabeza MTP.
- Latencia y throughput: 38,9 tok/s sin MTP y hasta 235,5 tok/s con MTP en el escenario de copy edit; prefill de 303-331 tok/s.
- Nota de memoria: el pico es aproximadamente 4-6 GB superior al de la variante solo texto, por la torre de vision y las activaciones de parches de imagen.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-heretic-VL-MLX-4bit | 15,0 GB (4 bits) | no disponible | 38,9 tok/s sin MTP; hasta 235,5 tok/s con MTP | Apache 2.0 | Hugging Face (MLX) |
| Qwen3.8-27B-heretic-VL-MLX-6bit | 21,3 GB (6 bits) | no disponible | 29,2 tok/s | Apache 2.0 | Hugging Face (MLX) |
| Qwen3.8-27B-heretic-VL-MLX-8bit | 27,5 GB (8 bits) | no disponible | 23,1 tok/s | Apache 2.0 | Hugging Face (MLX) |
| Qwen3.8-27B-heretic-VL-MLX-bf16 | 51,0 GB (16 bits) | no disponible | 13,2 tok/s | Apache 2.0 | Hugging Face (MLX) |
| Qwen3.8-27B-heretic-MLX-4bit (solo texto) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (MLX) |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: el comportamiento de rechazo se ha eliminado, por lo que respondera a peticiones que un modelo alineado declinaria. Es imprescindible evaluarlo y aplicar filtrado propio antes de ponerlo delante de usuarios.
- Alucinacion: no hay datos especificos; como todo modelo de lenguaje, puede generar contenido incorrecto, especialmente en tareas visuales o de lectura de texto en imagenes.
- Deriva con MTP: con la cabeza activada, las respuestas no son identicas a las de sin MTP; en una prueba, dos respuestas coincidieron en los primeros 584 de 1566 caracteres. Los resultados de calidad se midieron con la cabeza activada.
- Requisito de version: `mlx-lm` 0.31.x y anteriores generan texto basura con esta build; hay que usar 0.32.0 o superior.
- Limitacion de `mlx_lm.server`: en mlx-lm 0.32.2 y `main`, las respuestas largas fallan con `[metal::malloc] Resource limit (499000) exceeded` una vez que una peticion ha generado suficiente texto.
- Vision solo con `mlx-vlm`: usar `mlx-lm` descarta silenciosamente la torre de vision.
- Presupuesto de tokens: el modo thinking esta activado por defecto y consume tokens antes de la respuesta; con `max_tokens` pequeno puede devolver solo razonamiento.
- Idiomas: no se declaran idiomas soportados.
- Contexto: no se declara la longitud maxima oficial, aunque los benchmarks llegan a 128K.
- Licencia: Apache 2.0 declarada; no se detallan restricciones adicionales para uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-4bit
- Modelo base: https://huggingface.co/trohrbaugh/Qwen3.8-27B-heretic-ara
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Build de 6 bits: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-6bit
- Build de 8 bits: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-8bit
- Build bf16: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-bf16
- Variante solo texto 4 bits: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-4bit
- oMLX: https://github.com/jundot/omlx
