# donedynamics/Qwen3.8-27B-heretic-VL-MLX-bf16

## Resumen

Qwen3.8-27B-heretic-VL-MLX-bf16 es una conversión a formato MLX en precisión bfloat16 del modelo trohrbaugh/Qwen3.8-27B-heretic-ara, una variante "abliterated" (sin comportamiento de rechazo) del Qwen/Qwen3.8-27B original. La publica el usuario donedynamics y está pensada específicamente para Apple Silicon, manteniendo intacta la torre de visión del modelo base. Con 27.781 millones de parámetros reales en safetensors, es un modelo multimodal de imagen y texto que combina un transformer de lenguaje con un codificador visual.

La relevancia de esta ficha radica en tres factores. Primero, es una conversión no cuantizada (bf16) que preserva la torre de visión, algo que no todas las conversiones MLX hacen: requiere `mlx-vlm` en lugar de `mlx-lm`, porque esta última descartaría silenciosamente la visión. Segundo, incorpora la cabeza de predicción multi-token (MTP) de Qwen, que actúa como decodificación especulativa y multiplica por 2,6-3,6 la velocidad de generación según la longitud del contexto. Tercero, al ser un derivado abliterated, responde a peticiones que un modelo alineado rechazaría, lo que exige evaluación propia antes de exponerlo a usuarios finales.

El modelo se distribuye bajo licencia Apache 2.0, ocupa 55,6 GB en el repositorio (51,0 GB de pesos en 11 shards) y está etiquetado con el pipeline image-text-to-text. Su ecosistema natural es MLX sobre macOS con memoria unificada, no CUDA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de lenguaje Qwen3.8 + torre de visión), con cabeza MTP para decodificación especulativa |
| Parámetros totales | 27.781.427.952 (27,78 mil millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (se han probado prompts de hasta 128K tokens en las mediciones de MTP) |
| Tipos de cuantización | bf16 en este repositorio; la familia incluye builds de 4 bits (4,695 bits/peso), 6 bits (6,661), 8 bits (8,627) y bf16 (16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 11 shards; la cabeza MTP va en `model-mtp.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal con dos componentes diferenciados: una torre de lenguaje derivada de Qwen3.8-27B y una torre de visión que se conserva íntegra en esta conversión. De los 2180 tensores del checkpoint, 333 pertenecen a `vision_tower` y el `vision_config` está presente en la configuración. Además, el build incluye la cabeza de predicción multi-token (MTP) de Qwen3.8-27B: una capa densa con 15 tensores, tomada del repositorio fuente heretic, que se almacena aparte en `model-mtp.safetensors`.

Sobre el entrenamiento no hay datos en la información disponible: no se especifican tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. Lo que sí se documenta es la cadena de linaje: `Qwen/Qwen3.8-27B` → `trohrbaugh/Qwen3.8-27B-heretic-ara` (abliterated) → esta conversión MLX. El proceso de abliteración elimina quirúrgicamente el comportamiento de rechazo; esta conversión solo cambia formato y precisión, sin añadir ni quitar alineación. La innovación técnica destacable es la MTP: la cabeza redacta varios tokens por delante y el modelo completo los verifica en una sola pasada, de modo que cada token sigue siendo elección del modelo completo y la cabeza solo decide cuántos se comprueban a la vez.

## Capacidades

- Generación de texto y razonamiento con modo thinking activado por defecto, controlable mediante `enable_thinking` y `reasoning_effort` en la plantilla de chat.
- Comprensión de imágenes: la torre de visión está verificada con una prueba real (formas geométricas, colores, posiciones y lectura de cadenas como `MAC512 VISION TEST` y `7391-ZQ`), no solo asumida.
- Respuestas sin rechazo por diseño (abliterated), incluyendo contenido que un modelo alineado declinaría.
- Decodificación especulativa mediante la cabeza MTP, con tasas de aceptación de borradores del 79-100 % según contexto y modo.
- Conversación multi-turno con plantilla de chat compatible con `mlx-vlm`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo thinking y el contexto largo probado (hasta 128K) son compatibles con flujos multi-paso.

## Casos de uso

- Análisis de documentos e imágenes en local sobre Mac: el modelo lee texto dentro de imágenes y describe su contenido; con 55,8 GB de memoria pico en bf16 encaja en equipos con memoria unificada amplia, útil para digitalizar capturas, diagramas o formularios sin enviar datos a la nube.
- Asistencia de razonamiento extenso con presupuesto controlado: el modo thinking permite activar o desactivar la cadena de razonamiento y ajustar `reasoning_effort`; conviene fijar un `max_tokens` amplio porque el razonamiento consume tokens antes de la respuesta.
- Servicio de inferencia compatible con OpenAI: mediante `omlx serve` se expone una API compatible con OpenAI que sirve el modelo con MTP activado, integrable en aplicaciones existentes sin reescribir clientes.
- Edición y reescritura de texto a alta velocidad: el caso "copy edit" alcanza 83,6 tok/s con MTP y 100 % de aceptación de borradores, lo que lo hace adecuado para tareas de reescritura masiva donde el texto de salida sigue de cerca al de entrada.
- Investigación sobre alineación y seguridad: al ser abliterated, sirve para estudiar diferencias de comportamiento respecto al Qwen3.8-27B original, siempre con filtrado propio en producción.
- Prototipado multimodal en Apple Silicon: con `mlx-vlm` y el comando `mlx_vlm.generate`, se puede montar un pipeline de imagen a texto en un Mac Studio sin GPU dedicada, eligiendo el build de 4 bits (19,2 GB de pico) si la memoria es limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). Sí hay mediciones de velocidad y aceptación de la cabeza MTP, realizadas en un Mac Studio M3 Ultra con 512 GB de memoria unificada, macOS 26.5.2 y `mlx-vlm` 0.6.13:

| Prompt | Thinking | MTP off | MTP on | Aceleración | Aceptación de borradores |
|---|---|---|---|---|---|
| 4K | off | 12,5 tok/s | 45,6 tok/s | 3,64x | 87 % |
| 4K | default | 12,6 tok/s | 44,4 tok/s | 3,52x | 85 % |
| 32K | off | 12,1 tok/s | 42,4 tok/s | 3,50x | 85 % |
| 32K | default | 12,2 tok/s | 35,4 tok/s | 2,91x | 79 % |
| 128K | off | 10,8 tok/s | 37,0 tok/s | 3,42x | 90 % |
| 128K | default | 10,9 tok/s | 28,8 tok/s | 2,65x | 79 % |
| copy edit | off | 12,6 tok/s | 83,6 tok/s | 6,62x | 100 % |

Comparativa de los cuatro builds de la familia (misma máquina, prompt multimodal de 470 tokens):

| Build | Tamaño | Bits/peso | Generación | Memoria pico |
|---|---|---|---|---|
| 4-bit | 15,0 GB | 4,695 | 38,9 tok/s | 19,2 GB |
| 6-bit | 21,3 GB | 6,661 | 29,2 tok/s | 27,0 GB |
| 8-bit | 27,5 GB | 8,627 | 23,1 tok/s | 34,7 GB |
| bf16 | 51,0 GB | 16 | 13,2 tok/s | 55,8 GB |

El procesamiento de prompt se mantuvo en 303-331 tok/s en los cuatro builds. El autor advierte que son mediciones de una sola ejecución, una sola máquina y un solo prompt: una guía de orden de magnitud, no un benchmark.

## Requisitos de hardware

- Memoria pico en bf16: 55,8 GB, unos 4-6 GB por encima del hermano solo texto por la torre de visión y las activaciones de parches de imagen.
- Hardware objetivo: Apple Silicon con memoria unificada; el build bf16 se midió en un Mac Studio M3 Ultra de 512 GB. No hay soporte CUDA documentado para este repositorio.
- ¿Cabe en GPU de consumo? No en el sentido convencional (RTX 4090 con 24 GB): el bf16 requiere unos 56 GB. Para equipos con 24-32 GB de memoria unificada hay que usar los builds de 4 bits (19,2 GB) o 6 bits (27,0 GB).
- Despliegue: `mlx-vlm` (obligatorio para visión; `mlx-lm` descarta la torre visual), `mlx_lm.server` para servicio, y `omlx serve` para API compatible con OpenAI con MTP activable mediante `model_settings.json`.
- Versiones mínimas: `mlx-lm` 0.32.0 o superior y `mlx-vlm` descartan la cabeza MTP al cargar; `mlx-lm` 0.31.x y anteriores la interpretan como checkpoint sin convertir, desplazan los pesos de normalización y generan basura. Actualizar antes de usar.
- Throughput: 13,2 tok/s sin MTP y hasta 45,6 tok/s con MTP en prompts de 4K; el prefill se mantiene en 303-331 tok/s.
- Limitación conocida de `mlx_lm.server` 0.32.2 y `main`: falla con `[metal::malloc] Resource limit (499000) exceeded` en respuestas largas dentro de una misma petición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Visión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-heretic-VL-MLX-bf16 | 27,78 mil millones | No disponible | Sí | Apache 2.0 | MLX, Apple Silicon |
| Qwen3.8-27B-heretic-MLX (solo texto, 4/6/8 bits) | 27,78 mil millones | No disponible | No | Apache 2.0 | MLX, Apple Silicon |
| Qwen/Qwen3.8-27B (original alineado) | 27,78 mil millones | No disponible | No disponible | No disponible | Repositorio Qwen |
| trohrbaugh/Qwen3.8-27B-heretic-ara (fuente) | 27,78 mil millones | No disponible | No disponible | No disponible | Pesos originales |

La comparación relevante es interna a la familia: los builds solo texto son más pequeños y ligeros (sin los 4-6 GB extra de la torre visual) pero no procesan imágenes. Frente al Qwen3.8-27B original, la diferencia principal es la eliminación del comportamiento de rechazo, no el rendimiento bruto, del que no hay datos comparativos publicados.

## Limitaciones y advertencias

- Modelo abliterated: responde a peticiones que un modelo alineado rechazaría. No incorpora alineación adicional; hay que evaluarlo y aplicar filtrado propio antes de exponerlo a usuarios.
- Riesgo de alucinación: no cuantificado en la información disponible; como cualquier LLM, puede generar contenido falso con apariencia plausible, y la eliminación de rechazos no mitiga este riesgo.
- Deriva de salida con MTP: con la cabeza activada, la respuesta no es idéntica a la de sin MTP. En la prueba documentada, ambas coinciden solo en los primeros 370 de 1654 caracteres, porque verificar varios tokens en una pasada altera el orden de las sumas y puede inclinar empates cercanos.
- Presupuesto de tokens: el modo thinking está activado por defecto y consume tokens antes de la respuesta; con `max_tokens` pequeño se puede recibir solo razonamiento.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingüe.
- Compatibilidad frágil: requiere `mlx-vlm` para visión y `mlx-lm` 0.32.0 o superior; versiones anteriores generan salida corrupta.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia del modelo base y del derivado heretic no se detalla en la información disponible; conviene verificarla antes de producción.
- Sesgos conocidos: no documentados en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-bf16
- Modelo base heretic: https://huggingface.co/trohrbaugh/Qwen3.8-27B-heretic-ara
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Build 4 bits: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-4bit
- Build 6 bits: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-6bit
- Build 8 bits: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-VL-MLX-8bit
- Hermanos solo texto: https://huggingface.co/donedynamics/Qwen3.8-27B-heretic-MLX-4bit
- Herramienta oMLX: https://github.com/jundot/omlx
