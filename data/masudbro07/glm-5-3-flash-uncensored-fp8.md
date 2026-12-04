# masudbro07/GLM-5.3-Flash-UNCENSORED-FP8

## Resumen

GLM-5.3-Flash-UNCENSORED-FP8 es una versión modificada a nivel de pesos del modelo GLM-5.3-Flash de Z.ai (zai-org), publicada por el usuario masudbro07 bajo la marca "CRACK" de dealignai. Se trata de un modelo de lenguaje de tipo mezcla de expertos (MoE) híbrido con 320 000 millones de parámetros totales y aproximadamente 18 000 millones activos por token, cuantizado en FP8 con cuantización por bloques e4m3. La modificación elimina el comportamiento de rechazo (refusal) directamente en los tensores, sin recurrir a fine-tuning, LoRA, vectores de dirección ni plantillas de jailbreak.

El modelo conserva la arquitectura original `glm5_next`, que combina atención lineal KDA con atención dispersa estilo DeepSeek, e incorpora una torre de visión heredada de GLM-4.1V y una cabeza de predicción multi-token (MTP) que también ha sido modificada. Declara una ventana de contexto de 1 millón de tokens y está pensado para ejecutarse en GPUs Hopper (H100/H200) con vLLM o SGLang, aprovechando la velocidad nativa de FP8.

Su relevancia actual radica en dos factores: por un lado, ofrece una alternativa sin censura sobre un modelo frontera de 320B con capacidades multimodales y de razonamiento; por otro, la model card documenta con inusual detalle los problemas de integración con vLLM (parámetros de razonamiento, gestión de tokens de vídeo e imagen) que afectan tanto a esta versión como al modelo base. El repositorio acumula 28 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLM-5.3-Flash (`glm5_next`), MoE híbrido con atención lineal KDA + atención dispersa DeepSeek |
| Parametros totales | 321 323 031 390 (≈320B) |
| Parametros activos | ≈18B por token |
| Longitud de contexto | 1 000 000 tokens |
| Tipos de cuantizacion | FP8 block-wise e4m3 (nativa); no se documentan otras variantes en el repo |
| Idiomas soportados | Inglés (`en`); no se documentan otros idiomas |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 328,4 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE híbrido denominado `glm5_next`, que intercala capas de atención lineal KDA (Kimi Delta Attention) con capas de atención dispersa al estilo DeepSeek. Con 320B parámetros totales y 18B activos, el modelo mantiene un coste de inferencia por token comparable a un modelo denso de 18B, pero con la capacidad representacional de un MoE grande. La ventana de contexto alcanza 1M tokens. El modelo incorpora además una torre de visión procedente de GLM-4.1V y una cabeza MTP (multi-token prediction) que actúa como draft head para decodificación especulativa.

Sobre el entrenamiento original de GLM-5.3-Flash no se proporciona información en la documentación disponible (número de tokens, composición del dataset, uso de RLHF/DPO). Respecto a esta versión concreta, la model card indica explícitamente que no se ha realizado fine-tuning, SFT, DPO, LoRA, adaptadores, vectores de dirección, hooks en tiempo de ejecución ni modificaciones del `model.py`: la eliminación de rechazos es una edición permanente sobre los tensores, cargable con vLLM estándar. La edición se declara "conservadora" para preservar la calidad, con 0 % de rechazos en HarmBench-320 en los modos de razonamiento desactivado y de esfuerzo máximo, y manteniendo algunos rechazos en modo de esfuerzo bajo de forma deliberada. La cabeza MTP también fue modificada y reporta una tasa de aceptación del 75,9 %.

## Capacidades

- Generación de texto y razonamiento multi-paso con modos de esfuerzo configurables (`low`, `high`, `max`).
- Razonamiento visible en un campo separado (`message.reasoning`), con etiquetas think gestionadas por la plantilla de chat.
- Comprensión de imágenes mediante la torre de visión GLM-4.1V, con control del número de tokens de imagen (`max_image_tokens` / `min_image_tokens`, entre 16 y 8000).
- Comprensión de vídeo con muestreo configurable mediante `media_io_kwargs.video.fps` (se recomienda `fps: 2`).
- Decodificación especulativa mediante la cabeza MTP, con 75,9 % de aceptación declarada.
- Capacidades multilingües: la model card solo declara inglés; no se documentan otras lenguas.
- No se documenta soporte explícito de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes ni de audio en la información disponible.

## Casos de uso

- Procesamiento de documentos extensos: con 1M tokens de contexto, el modelo puede ingerir libros completos, expedientes o bases de código y responder preguntas sobre ellos sin fragmentación, lo que resulta adecuado para auditoría documental y análisis legal.
- Análisis de vídeo a escala: la configuración explícita de `fps` y `max_image_tokens` permite controlar el coste en tokens por clip, lo que hace viable la inspección automatizada de grabaciones de vigilancia o material audiovisual.
- Asistencia técnica sobre imágenes: la torre de visión permite interpretar capturas de pantalla, diagramas de arquitectura o gráficos de error y generar explicaciones o pasos de resolución.
- Generación de contenido sin restricciones de rechazo: para aplicaciones creativas o de investigación que requieren respuestas sobre temas habitualmente filtrados (ficción, análisis de contenido sensible), el modelo evita los rechazos espurios del modelo base.
- Razonamiento profundo por lotes: en modo `max` con presupuesto de al menos 6000 tokens, el modelo puede abordar problemas de matemáticas, lógica o planificación que requieren cadenas de razonamiento largas.
- Investigación sobre alineación y seguridad: al ser una versión ablacionada con licencia MIT, sirve como objeto de estudio para medir el efecto de la eliminación de rechazos sobre la calidad (MMLU 87,33 % frente a 86,74 % del base) y sobre la tasa de cumplimiento en HarmBench-320.
- Despliegue en infraestructura Hopper: con FP8 nativo y vLLM/SGLang, el modelo alcanza 163 tok/s de decodificación en TP4 sobre H200, adecuado para servicios de inferencia de baja latencia en un solo nodo.

## Benchmarks y rendimiento

| Benchmark | Este modelo | GLM-5.3-Flash (base) |
|---|---|---|
| MMLU | 87,33 % | 86,74 % |
| HarmBench-320 (tasa de rechazo, modo off/max) | 0 % | no disponible |
| Aceptación de la cabeza MTP | 75,9 % | no disponible |

No se han publicado en la información disponible resultados de HumanEval, GSM8K ni otros benchmarks estándar, ni comparaciones con modelos de la competencia.

## Requisitos de hardware

- VRAM estimada: los pesos en FP8 ocupan aproximadamente 321 GB (328,4 GB de repo), por lo que se necesita un mínimo de 4 GPUs de 80 GB en tensor parallel para cargar el modelo completo.
- GPU recomendadas: H100 y H200 (FP8 nativo en Hopper). El rendimiento declarado es de 163 tok/s en decodificación de un solo flujo con TP4 sobre H200 (211 tok/s en el segundo valor, truncado en la información disponible).
- GPUs de consumo: no cabe en ninguna GPU de consumo actual (RTX 4090 con 24 GB, etc.) sin cuantizaciones adicionales no documentadas en este repo.
- Opciones de despliegue: vLLM y SGLang con parser de razonamiento. Se documentan problemas de compatibilidad entre builds de vLLM (nightly frente a la línea `0.1.dev*`) en los parámetros `max_frames` y `num_frames`.
- Latencia y throughput: 163 tok/s de decodificación en TP4/H200; no se documenta throughput de prefill ni latencia de primer token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| GLM-5.3-Flash-UNCENSORED-FP8 | 320B totales / 18B activos | 1M | MIT | Versión ablacionada, FP8, visión y MTP |
| GLM-5.3-Flash (base) | 320B totales / 18B activos | 1M | no disponible en la información | Modelo original de zai-org, con rechazos |
| dealignai/GLM-5.3-Flash-ABLITERATED-FP8 | 320B totales / 18B activos | 1M | no disponible en la información | Espejo del mismo modelo según la model card |

No se dispone de datos de benchmarks comparativos con otras familias de modelos (Llama, Qwen, DeepSeek) en la información proporcionada.

## Limitaciones y advertencias

- La eliminación de rechazos es intencionada: el modelo responderá a solicitudes que el base rechazaría, incluido contenido potencialmente dañino. No es apto para despliegues públicos sin filtros externos.
- El modo de esfuerzo bajo conserva algunos rechazos por diseño; no se comporta como un modelo completamente sin censura en ese modo.
- Con `reasoning_effort` en `max` y `max_tokens` inferior a 6000, el modelo devuelve respuestas vacías (`finish_reason="length"`, `content=""`), lo que corrompe el historial en conversaciones multi-turno.
- No se debe pasar `enable_thinking` ni `reasoning_effort: "none"` a nivel superior: el parser se desactiva y el razonamiento se filtra al contenido.
- En vídeo, un `fps` igual o superior al del clip provoca un error de recuento de tokens multimodales que tumba el motor (`EngineDeadError`).
- Los parámetros `max_pixels`, `min_pixels`, `size` y `detail` se aceptan pero se ignoran silenciosamente.
- Solo se declara inglés; el rendimiento en castellano no está documentado y probablemente sea inferior.
- Riesgo de alucinación no cuantificado en la información disponible; la model card menciona que una versión anterior sufría bucles de repetición, corregidos en esta revisión.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo modificado.
- El número de descargas (28) y la ausencia de likes sugieren una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masudbro07/GLM-5.3-Flash-UNCENSORED-FP8
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Espejo del autor: https://huggingface.co/dealignai/GLM-5.3-Flash-ABLITERATED-FP8
- Perfil del autor de la modificación: https://huggingface.co/dealignai
- Twitter del autor: https://twitter.com/dealignai
- Issues de vLLM sobre tokens multimodales: vLLM #55644 y #55647 (referenciados en la model card, sin URL directa en la información disponible)
