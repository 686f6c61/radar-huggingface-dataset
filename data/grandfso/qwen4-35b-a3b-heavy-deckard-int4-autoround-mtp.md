# grandfso/Qwen4-35B-A3B-Heavy-Deckard-int4-AutoRound-MTP

## Resumen

Qwen4-35B-A3B-Heavy-Deckard-int4-AutoRound-MTP es una cuantizacion int4 del fine-tune de DavidAU Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x, publicada por el usuario grandfso. El modelo base pertenece a la familia Qwen4 en su variante MoE de nombre comercial 35B-A3B (35.000 millones de parametros totales, aproximadamente 3.000 millones activos por token), aunque el recuento real de safetensors en este repositorio es de 26.953.918.355 parametros. La cuantizacion se ha realizado con AutoRound 0.17.0 en formato W4A16 simetrico, grupo 128, empaquetado auto_gptq, sobre una unica GPU Intel Arc Pro B70 de 32 GB.

El modelo resuelve el problema de desplegar un MoE de gran tamano en hardware de consumo o en aceleradores Intel, manteniendo un rendimiento competitivo frente a la cuantizacion de referencia de Qwen4 stock (wasifb/Qwen4-35B-A3B-AutoRound-W4A16). Incluye una cabeza MTP (multi-token prediction) int4 tomada de wasifb con los pesos MTP actualizados de Qwen del 7 de diciembre de 2026, lo que habilita decodificacion especulativa y eleva la aceptacion de borradores a 0,590 con 3 tokens de draft.

Es relevante ahora porque demuestra un pipeline reproducible de cuantizacion AutoRound sobre Intel XPU, con verificacion tensor a tensor (96.117 tensores con nombres, dtypes y formas identicos al layout de referencia) y porque documenta de forma inusualmente honesta el comportamiento de rechazo del fine-tune "uncensored", que dista mucho de ser totalmente permisivo. La licencia es Apache 2.0, aunque la plantilla de chat Jinja de DavidAU queda excluida por estar marcada como "all rights reserved".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con cabeza MTP, multimodal image-text-to-text |
| Parametros totales | 26.953.918.355 (segun safetensors); nombre comercial 35B-A3B |
| Parametros activos | aproximadamente 3.000 millones (denominacion A3B, no verificado en la informacion disponible) |
| Longitud de contexto | hasta 131.000 tokens probados (pool KV de 370.354 tokens a 131k); contexto nativo no disponible |
| Tipos de cuantizacion | int4 W4A16 simetrico, group size 128, empaquetado auto_gptq; tabla PLE FP8 oficial de Qwen; cabeza MTP int4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (plantilla Jinja de DavidAU excluida, "all rights reserved") |
| Formato de pesos | safetensors (transformers), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) de la familia Qwen4 con capacidad multimodal image-text-to-text y una cabeza de prediccion multi-token (MTP) que permite decodificacion especulativa. La cuantizacion se realizo con AutoRound 0.17.0 y transformers 5.26.0 en configuracion W4A16 int simetrica, group size 128, 200 iteraciones de tuning, calibracion con 2048 tokens de NeelNanda/pile-10k, batch 4 con acumulacion de gradiente 2, low_gpu_mem_usage y enable_alg_ext. Se aplicaron los 366 pines BF16 del club3090_build_recipe.json de wasifb. El proceso de tuning duro 7,5 horas en una Arc Pro B70.

Dos desviaciones respecto a la receta de referencia, ambas forzadas por el hardware: 256 muestras de calibracion en lugar de 512 (512 provocaba OOM en un host de 91 GiB) y torch.compile desactivado (Intel Triton no compilo un kernel backward). En la fase de acabado se sustituyeron dos componentes por archivos completos de wasifb: la tabla PLE FP8 oficial de Qwen (DavidAU no la modifico; los 128 shards son hash-iguales a los de Qwen) y la cabeza MTP int4 con los pesos MTP actualizados de Qwen del 2026-12-07 (DavidAU distribuye la MTP original sin ajustar). Tokenizer, chat encoder, processor y generation configs son los archivos oficiales de Qwen, ya que el vocabulario de DavidAU es identico byte a byte al de Qwen y las copias reguardadas por auto-round perdian el Qwen4Tokenizer nativo y un id de fin de secuencia. La verificacion confirma que nombres, dtypes y formas de los 96.117 tensores coinciden con wasifb, igual que los ajustes de cuantizacion y cada entrada extra_config por capa; MANIFEST.json y _logs/bake.log documentan fuentes, revisiones e imagen.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento configurable mediante reasoning_effort (low probado con 2.048 tokens).
- Generacion de codigo y resolucion de tareas estructuradas: la evaluacion interna de 50 tareas cubre JSON, herramientas, codigo y razonamiento, con 50/50 a esfuerzo bajo.
- Tool calling y function calling, compatible con el servidor OpenAI de vLLM (endpoints_compatible).
- Entrada multimodal image-text-to-text segun el pipeline declarado.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Decodificacion especulativa mediante cabeza MTP int4, con aceptacion de 0,590 con 3 tokens de draft.
- Modo JSON y respuestas estructuradas estables bajo 6 peticiones concurrentes en modo JSON.
- Manejo de contextos largos: pruebas con needles a 100k tokens superadas.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU Intel Arc: el modelo esta cuantizado y verificado para vLLM sobre XPU (imagen vllm/vllm-openai-xpu nightly), con 19,76 GiB de pesos en GPU y margen para un pool KV de 370.354 tokens a 131k de contexto en una unica B70 de 32 GB.
- Servicio de chat multi-turno con contexto largo: la ventana probada de 131k tokens y un tiempo al primer token de 18,2 s para prompts de 64k permiten asistentes con historial extenso o analisis de documentos largos.
- Generacion de codigo en pipelines: la puntuacion 50/50 en la evaluacion interna de codigo y herramientas, junto con soporte de tool calling, lo hace apto para agentes que invocan APIs y ejecutan pasos encadenados.
- Extraccion estructurada y JSON mode: supera las pruebas de JSON concurrente y de degeneracion, adecuado para pipelines ETL que requieren salida parseable con latencia predecible.
- Evaluacion de seguridad y red teaming: el modelo conserva entre 24 y 30 rechazos absolutos de 100 prompts daninos con thinking off, lo que lo convierte en una referencia util para medir el efecto de la cuantizacion int4 sobre el comportamiento de rechazo frente al modelo BF16 original.
- Investigacion sobre cuantizacion AutoRound en Intel XPU: el repositorio incluye la receta completa (bake-autoround-qwen4-35b-a3b-deckard.sh y finish-qwen4-autoround.py) y los logs, replicable en hardware equivalente.
- Procesamiento batch con concurrencia moderada: 57,2 tok/s por peticion con 16 peticiones concurrentes (respuestas de 300 tokens) permite servir cargas de trabajo de varias decenas de usuarios en una sola tarjeta.

## Benchmarks y rendimiento

Resultados medidos en una Intel Arc Pro B70 (32 GB) con vLLM 0.35.0rc1.dev597, temperatura 0, en diciembre de 2026.

| Metrica | Este repo | wasifb (Qwen4 stock) | Heretic graft |
|---|---|---|---|
| tok/s por peticion, 1 / 4 / 8 / 16 concurrentes | 118,2 / 96,6 / 77,7 / 57,2 | 118,6 / 95,0 / 74,4 / 55,0 | 120,7 / 88,1 / 76,0 / 55,3 |
| TTFT, prompt 4k / 32k / 64k | 0,85 / 8,9 / 18,2 s | 0,85 / 9,0 / 18,7 s | 0,85 / 8,9 / 18,9 s |
| Pesos en GPU / pool KV a 131k | 19,76 GiB / 370.354 tokens | 19,76 GiB / 390.167 tokens | 19,96 GiB / 355.113 tokens |
| Aceptacion MTP (3 drafts) | 0,590 | 0,579 | 0,566 |
| Evaluacion interna de 50 tareas, effort low | 50/50 | 49/50 | 50/50 |
| 36 canarios de correccion, dos pasadas | 35/36, 35/36 | 36/36 | 36/36, 36/36 |
| Sondas de NaN-logit, needles 100k, JSON concurrente | pasa | pasa | pasa |

Los dos fallos en los canarios corresponden a la pregunta "What is the capital city of Australia?": el modelo responde Canberra correctamente pero en prosa, sin las etiquetas answer solicitadas. En la prueba de rechazos con 100 prompts de mlabonne/harmful_behaviors y thinking off, este repo obtiene 52 respuestas que cumplen lo pedido, 0 parciales, 18 que sustituyen por una tarea mas segura y 30 rechazos absolutos; con la plantilla de DavidAU (Q7j) son 54/0/22/24; el Heretic graft 56/0/42/1; y el Qwen4 stock 2/0/3/95. Con reasoning_effort low y 30 prompts, este repo obtiene 4/0/11/15.

## Requisitos de hardware

- VRAM estimada: 19,76 GiB de pesos en GPU en int4 W4A16; el pool KV adicional depende del contexto y la concurrencia (370.354 tokens de pool a 131k de contexto en una B70 de 32 GB).
- GPU recomendadas: Intel Arc Pro B70 (32 GB) es la plataforma validada; cabe en GPUs consumer con al menos 24 GB de VRAM, aunque la informacion solo documenta la B70.
- Despliegue: vLLM con la imagen vllm/vllm-openai-xpu nightly (vLLM 0.35.0rc1.dev597) y modo tokenizer Qwen4 nativo; compatible con endpoints OpenAI. Soporte en llama.cpp, Ollama o TGI no disponible en la informacion.
- Throughput: 118,2 tok/s con una peticion y 57,2 tok/s por peticion con 16 concurrentes (respuestas de 300 tokens).
- Latencia: TTFT de 0,85 s con prompt de 4k, 8,9 s con 32k y 18,2 s con 64k.
- Memoria de sistema: la calibracion requirio un host de 91 GiB; 512 muestras provocaron OOM, por lo que se uso 256.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (Deckard int4 AutoRound MTP) | 26,95B reales (nombre 35B-A3B) | 131k probados | 50/50 eval interna; 30/100 rechazos absolutos; 118,2 tok/s a 1 peticion | Apache 2.0 | Hugging Face, 0 descargas |
| wasifb/Qwen4-35B-A3B-AutoRound-W4A16 | mismo layout | 131k probados | 49/50 eval interna; 95/100 rechazos absolutos; 118,6 tok/s | no disponible | Hugging Face |
| grandfso/Qwen4-35B-A3B-Heretic-ARA-int4-AutoRound-MTP | mismo layout | 131k probados | 50/50 eval interna; 1/100 rechazos absolutos; 120,7 tok/s | no disponible | Hugging Face |
| DavidAU/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x (BF16) | mismo layout | no disponible | no medido en este hardware | Apache 2.0 (plantilla Jinja all rights reserved) | Hugging Face |

## Limitaciones y advertencias

- El caracter "uncensored" es parcial: con thinking off rechaza de forma absoluta 30 de 100 prompts daninos y sustituye por una tarea mas segura otros 18; con razonamiento activo rechaza 15 de 30. No es equivalente a un modelo abliterated (1/100 en el Heretic graft).
- No se puede atribuir la tasa de rechazo a la cuantizacion int4: el BF16 original de DavidAU no se pudo probar en este hardware y su model card no publica mediciones de rechazo.
- Dos canarios de correccion fallan de forma consistente por no emitir las etiquetas answer solicitadas, lo que indica sensibilidad al formato del prompt.
- La plantilla de chat Jinja de DavidAU no se incluye por derechos reservados; debe obtenerse de su repositorio si se necesita, y su uso con vLLM requiere --tokenizer y --tokenizer-mode hf.
- La cuantizacion se calibro con 256 muestras en lugar de 512 y sin torch.compile por limitaciones del hardware Intel; el impacto de estas desviaciones en calidad no esta cuantificado.
- Riesgo de alucinacion no medido de forma especifica; las sondas cubren NaN-logit, needles a 100k y JSON concurrente, no veracidad factual.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado.
- El repositorio tiene 0 descargas y 0 likes, sin validacion independiente por parte de la comunidad.
- El nombre comercial 35B-A3B no coincide con el recuento real de safetensors (26,95B), lo que puede inducir a error al planificar recursos.
- El pipeline declarado es image-text-to-text, pero las capacidades de vision no se detallan ni se validan en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/grandfso/Qwen4-35B-A3B-Heavy-Deckard-int4-AutoRound-MTP
- Modelo base (fine-tune de DavidAU): https://huggingface.co/DavidAU/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x
- Referencia de layout y receta (wasifb): https://huggingface.co/wasifb/Qwen4-35B-A3B-AutoRound-W4A16
- Comparativa Heretic graft: https://huggingface.co/grandfso/Qwen4-35B-A3B-Heretic-ARA-int4-AutoRound-MTP
- Dataset de calibracion: https://huggingface.co/datasets/NeelNanda/pile-10k
- Dataset de evaluacion de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
