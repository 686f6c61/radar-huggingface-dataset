# donedynamics/Qwen3.8-27B-heretic-VL-MLX-bf16

## Resumen

Qwen3.8-27B-heretic-VL-MLX-bf16 es una conversión a formato MLX en precisión bfloat16 del modelo trohrbaugh/Qwen3.8-27B-heretic-ara, un derivado "abliterated" (sin comportamiento de rechazo) de Qwen/Qwen3.8-27B que conserva el tower de visión intacto para su ejecución en Apple Silicon. Lo publica el usuario donedynamics y está pensado para inferencia multimodal (image-text-to-text) en chips de Apple mediante la librería mlx-vlm, no mlx-lm.

El modelo resuelve el problema de disponer de un modelo de 27.000 millones de parámetros con capacidades de visión y razonamiento ejecutable localmente en memoria unificada de Apple Silicon, con soporte de decodificación especulativa mediante la cabeza de multi-token prediction (MTP) de Qwen. La relevancia actual radica en que permite flujos multimodales sin censura de rechazo y con aceleración de generación de hasta 3,5x en prompts largos, aunque exige hardware de gama alta (Mac Studio M3 Ultra con 512 GB en las mediciones del autor).

El repositorio ocupa 55,6 GB, contiene 11 shards y 2180 tensores, de los cuales 333 pertenecen al vision_tower. La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5/Qwen3.8) con vision tower y cabeza MTP; formato MLX |
| Parametros totales | 27B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible explícitamente; el autor prueba prompts de hasta 128K tokens |
| Tipos de cuantizacion | bf16 (este repo); existen builds 4-bit, 6-bit y 8-bit en la misma familia |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, bfloat16, 11 shards; incluye model-mtp.safetensors) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal derivado de Qwen/Qwen3.8-27B, con un vision encoder separado (vision_tower) que ocupa 333 de los 2180 tensores del checkpoint. La conversión a MLX mantiene el vision tower intacto y añade la cabeza de multi-token prediction (MTP) de Qwen3.8-27B: una capa densa de 15 tensores almacenada en un shard propio (model-mtp.safetensors). La cabeza MTP permite decodificación especulativa: propone varios tokens por adelantado y el modelo completo los verifica en un único forward pass, de modo que los borradores aceptados cuestan un paso en lugar de varios.

El modelo base es un derivado "abliterated" de Qwen3.8-27B, es decir, con el comportamiento de rechazo eliminado quirúrgicamente. Esta conversión solo cambia formato y precisión: no añade ni elimina alineación. El autor no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La cabeza MTP se mantiene tal como se publicó, entrenada sobre el modelo original, y su tasa de aceptación se midió sobre este build.

## Capacidades

- Generación de texto y razonamiento con modo thinking activado por defecto (el chat template admite enable_thinking y reasoning_effort).
- Comprensión de imágenes (image-text-to-text): el vision tower está presente y verificado por el autor con una imagen de prueba con formas geométricas y texto.
- Decodificación especulativa mediante cabeza MTP, con aceleraciones medidas de hasta 3,53x en prompts de 128K y 6,67x en tareas de copy edit.
- Conversación multiturno (pipeline conversational).
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente.
- Capacidades de audio: no disponible.

## Casos de uso

- Análisis de documentos e imágenes en local en Apple Silicon: el modelo puede recibir una imagen junto con una pregunta de texto y responder; el vision tower verificado permite extraer texto y describir contenido visual sin enviar datos a la nube.
- Asistente de razonamiento con modo thinking: para tareas que requieren cadena de razonamiento (análisis, planificación, depuración conceptual), el modo thinking activado por defecto permite obtener respuestas razonadas, con la precaución de ajustar max_tokens para no truncar la respuesta.
- Generación acelerada de texto largo en Mac Studio: con la cabeza MTP activada en oMLX, el modelo alcanza 30-42 tok/s en prompts de 4K a 128K, lo que lo hace viable para resúmenes, redacción y edición de documentos extensos.
- Edición y reescritura de texto (copy edit): el autor mide 83,9 tok/s con MTP activado y 100% de aceptación de borradores en esta tarea, lo que lo hace adecuado para pipelines de corrección y reescritura masiva.
- Investigación sobre modelos sin rechazo: al ser un derivado abliterated, es útil para estudiar comportamiento de modelos sin alineación de seguridad, siempre con filtrado propio en producción.
- Evaluación de decodificación especulativa: la cabeza MTP y las métricas de aceptación publicadas lo convierten en un banco de pruebas para investigar técnicas de speculative decoding en MLX.
- Prototipado multimodal en entornos de desarrollo con mlx-vlm: su API Python y CLI permiten integrarlo rápidamente en notebooks y scripts de experimentación con imágenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K y similares) en la información disponible. El autor sí publica mediciones de rendimiento de inferencia en un Mac Studio M3 Ultra (512 GB de memoria unificada), macOS 26.5.2, mlx-vlm 0.6.13, con un prompt multimodal de 470 tokens:

| Build | Tamano | Bits/peso | Generacion | Memoria pico |
|---|---|---|---|---|
| 4-bit | 15,0 GB | 4,695 | 38,9 tok/s | 19,2 GB |
| 6-bit | 21,3 GB | 6,661 | 29,2 tok/s | 27,0 GB |
| 8-bit | 27,5 GB | 8,627 | 23,1 tok/s | 34,7 GB |
| bf16 (este repo) | 51,0 GB | 16 | 13,2 tok/s | 55,8 GB |

El procesamiento de prompt se mantuvo en 303-331 tok/s en los cuatro builds. Con MTP activado en oMLX, el rendimiento del build bf16 escala según la longitud del prompt:

| Prompt | Thinking | MTP off | MTP on | Aceleracion | Aceptacion de borradores |
|---|---|---|---|---|---|
| 4K | off | 12,6 tok/s | 41,6 tok/s | 3,31x | 87% |
| 4K | default | 12,6 tok/s | 38,8 tok/s | 3,08x | 81% |
| 32K | off | 12,1 tok/s | 39,9 tok/s | 3,30x | 86% |
| 32K | default | 12,1 tok/s | 32,5 tok/s | 2,69x | 78% |
| 128K | off | 10,8 tok/s | 38,1 tok/s | 3,53x | 91% |
| 128K | default | 10,8 tok/s | 30,1 tok/s | 2,78x | 80% |
| copy edit | off | 12,6 tok/s | 83,9 tok/s | 6,67x | 100% |

El autor advierte que estas cifras son de una sola ejecución, una sola máquina y un solo prompt: son una guía de orden de magnitud, no un benchmark.

## Requisitos de hardware

- VRAM/memoria estimada: 55,8 GB de memoria pico para el build bf16 (medido en M3 Ultra); el repo ocupa 55,6 GB en disco.
- GPU recomendadas: Apple Silicon con memoria unificada amplia; las mediciones se hicieron en Mac Studio M3 Ultra de 512 GB. No hay datos para GPUs NVIDIA (el formato MLX es específico de Apple).
- Cabe en consumer GPU: no en GPUs NVIDIA convencionales por el formato MLX; en Apple Silicon requiere al menos ~56 GB de memoria unificada para bf16. Los builds cuantizados reducen el requisito: 19,2 GB (4-bit), 27,0 GB (6-bit) y 34,7 GB (8-bit).
- Opciones de despliegue: mlx-vlm (obligatorio para visión; mlx-lm descarta el vision tower), oMLX con servidor compatible con API OpenAI, mlx_lm.server (con advertencia de fallo de memoria en respuestas largas con mlx-lm 0.32.2).
- Latencia y throughput: 13,2 tok/s sin MTP en bf16 con prompt de 470 tokens; 30-42 tok/s con MTP activado según longitud de prompt; prefill de 303-331 tok/s.
- Requisito de versión: mlx-lm 0.32.0 o superior y mlx-vlm para cargar correctamente; mlx-lm 0.31.x o anteriores interpreta la cabeza MTP como checkpoint sin convertir y genera texto corrupto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-heretic-VL-MLX-bf16 (este) | 27B | hasta 128K probado | Si | Apache 2.0 | Hugging Face, formato MLX |
| trohrbaugh/Qwen3.8-27B-heretic-ara | 27B | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Qwen/Qwen3.8-27B | 27B | no disponible | no disponible | no disponible | Hugging Face (modelo original) |
| Builds 4/6/8-bit de la misma familia | 27B | hasta 128K probado | Si | Apache 2.0 | Hugging Face, formato MLX |

No se dispone de datos de benchmarks comparativos con modelos de otras familias (Llama, Mistral, Gemma) en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: el comportamiento de rechazo ha sido eliminado, por lo que responderá a prompts que un modelo con alineación de seguridad rechazaría. Requiere filtrado y evaluación propios antes de exponerlo a usuarios.
- Riesgo de alucinación: no hay datos específicos publicados; como todo LLM de 27B, puede generar contenido incorrecto, especialmente en modo thinking con presupuestos de tokens bajos.
- Divergencia con MTP: el autor documenta que las respuestas con la cabeza MTP activada no son idénticas a las generadas sin ella (dos respuestas codiciosas coincidieron en los primeros 370 de 1654 caracteres), porque la verificación en paralelo altera el orden de suma y puede desempatar tokens.
- Modo thinking activado por defecto: consume tokens antes de la respuesta; con max_tokens pequeño puede devolver solo razonamiento sin respuesta final.
- Limitación de idiomas: no disponible en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base es un derivado abliterated cuyas implicaciones de uso responsable deben evaluarse por separado.
- Compatibilidad de versiones: mlx-lm 0.31.x o anteriores genera basura al cargar la cabeza MTP; es imprescindible actualizar.
- Fallo conocido de mlx_lm.server 0.32.2: error `[metal::malloc] Resource limit (499000) exceeded` en respuestas largas (el texto de la model card se corta en este punto).
- Formato exclusivo de Apple Silicon: no es ejecutable en GPUs NVIDIA ni en CUDA; requiere mlx-vlm, no mlx-lm, para conservar la visión.
- Memoria: el build bf16 necesita ~56 GB de memoria unificada; en máquinas con menos memoria hay que recurrir a los builds cuantizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-bf16
- Modelo base: https://huggingface.co/trohrbaugh/Qwen3.8-27B-heretic-ara
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Build 4-bit: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-4bit
- Build 6-bit: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-6bit
- Build 8-bit: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-8bit
- Hermano solo texto: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-4bit
