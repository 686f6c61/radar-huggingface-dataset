# Hosse/GLM-5.3-Flash-UNCENSORED-FP8

## Resumen

GLM-5.3-Flash-UNCENSORED-FP8 es una versión modificada a nivel de pesos del modelo GLM-5.3-Flash de Zhipu AI (zai-org), publicada por el usuario Hosse bajo la marca "CRACK" de dealignai. Se trata de un modelo MoE híbrido de 320.000 millones de parámetros totales con 18.000 millones activos por token, cuantizado en FP8 (e4m3 por bloques) y con el comportamiento de rechazo (refusal) eliminado directamente en los tensores, sin recurrir a fine-tuning, LoRA ni plantillas de jailbreak.

La relevancia de esta ficha radica en que documenta una variante "abliterated" de un modelo fronterizo con ventana de contexto de 1M tokens, torre de visión funcional (GLM-4.1V) y cabeza de predicción multi-token (MTP) también modificada. El autor reporta MMLU del 87,33 % (por encima del 86,74 % del modelo base) y 0 % de rechazos en HarmBench-320 en los modos de razonamiento desactivado y máximo.

El modelo está pensado para despliegue en infraestructura Hopper (H100/H200) con vLLM o SGLang, donde FP8 se ejecuta a velocidad nativa de tensor cores. La model card incluye advertencias operativas detalladas sobre parámetros de plantilla de chat y procesamiento multimodal que afectan directamente a la estabilidad del servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLM-5.3-Flash (`glm5_next`), MoE híbrido: atención lineal KDA + atención dispersa DeepSeek |
| Parametros totales | 320B (321.323.031.390 según metadatos del Hub) |
| Parametros activos | 18B por token |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | FP8 (e4m3 block-wise) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | zai-org/GLM-5.3-Flash |
| Torre de visión | GLM-4.1V (operativa, incluye plantilla multimodal correcta) |
| MTP (multi-token prediction) | Cabeza draft incluida y también modificada, 75,9 % de aceptación |
| Tamaño del repositorio | 328,4 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es `glm5_next`, un transformer MoE híbrido que combina atención lineal KDA (kernelized/linear attention) con atención dispersa al estilo DeepSeek. Con 320B parámetros totales y 18B activos por token, el modelo mantiene un coste de inferencia por token propio de un modelo denso de ~18B mientras conserva la capacidad de representación de un MoE grande. La ventana de contexto alcanza 1M tokens, lo que habilita tareas de contexto largo sin técnicas de recuperación externa.

La modificación de este checkpoint no emplea SFT, DPO, LoRA, adaptadores, vectores de direccionamiento ni hooks en tiempo de ejecución: es una edición permanente de los tensores que elimina el comportamiento de rechazo. Según el autor, el ajuste se mantuvo conservador para preservar la calidad, y se calibró para ser totalmente sin censura en los modos de razonamiento desactivado y de esfuerzo máximo, con 0 % de rechazos en HarmBench-320. El modo de esfuerzo bajo conserva algunos rechazos de forma deliberada. La cabeza MTP (predicción multi-token) también fue modificada y mantiene un 75,9 % de tasa de aceptación. La release actualizada el 28 de agosto de 2026 corrige un problema raro de bucles de repetición y reporta MMLU del 87,33 % frente al 86,74 % del base.

## Capacidades

- Generación de texto, razonamiento y matemáticas con modos de esfuerzo de razonamiento configurables (`low`, `high`; cualquier otro valor resuelve a `max`).
- Generación de código y soporte de tool calling / function calling mediante plantilla de chat.
- Razonamiento multi-paso y uso en agentes, con etiquetas think devueltas en `message.reasoning`.
- Capacidades multimodales de visión: comprensión de imagen y vídeo mediante torre GLM-4.1V.
- Control de tokens de imagen mediante `mm_processor_kwargs.max_image_tokens` / `min_image_tokens` (fórmula `text + 2 + ceil(H/28)*ceil(W/28)`, mínimo 16, máximo 8000).
- Muestreo de vídeo configurable mediante `media_io_kwargs.video.fps` (valor seguro recomendado: 2).
- Decodificación especulativa mediante cabeza MTP con 75,9 % de aceptación.
- Modo sin censura a nivel de pesos en esfuerzo desactivado y máximo.
- Soporte multilingüe limitado al inglés según los metadatos del modelo.

## Casos de uso

- Atención al cliente automatizada: con 1M tokens de contexto, el modelo puede mantener conversaciones multi-turno con historial extenso y documentación de producto adjunta sin truncar. El modo `low` de razonamiento reduce latencia en consultas simples.
- Generación de código en producción: soporta tool calling y plantilla de chat compatible con vLLM/SGLang, lo que permite integrarlo en pipelines de CI/CD para revisión de código, generación de tests o corrección automática de errores.
- Análisis de documentos largos: la ventana de 1M tokens permite procesar contratos, informes o bases de código completas en una sola pasada, con razonamiento de esfuerzo `high` para tareas complejas.
- Procesamiento de vídeo e imagen: la torre GLM-4.1V operativa permite extracción de información de capturas, documentos escaneados o clips de vídeo muestreados a 2 fps, con control explícito del coste en tokens.
- Investigación sobre seguridad y alineación: al ser una variante sin rechazos a nivel de pesos, sirve como referencia para estudiar comportamiento de refusal, sesgos y robustez en modelos fronterizos.
- Agentes autónomos multi-paso: la combinación de tool calling, razonamiento en etiquetas think y contexto de 1M tokens lo hace adecuado para tareas de planificación y ejecución con múltiples llamadas a herramientas.
- Despliegue de alto rendimiento en Hopper: FP8 nativo con MTP permite alcanzar 163 tok/s en decodificación single-stream con TP4 en H200, útil para servicios con SLA de latencia estricto.

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia |
|---|---|---|
| MMLU | 87,33 % | Base GLM-5.3-Flash: 86,74 % |
| HarmBench-320 (refusals) | 0 % en esfuerzo off y max | Modo low conserva rechazos por diseño |
| Aceptación MTP | 75,9 % | — |
| Decode (TP4, FP8 nativo, H200) | 163 tok/s single-stream | 211 tok/s (dato parcial en la model card) |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 328,4 GB en FP8; el despliegue requiere al menos ~330 GB de VRAM agregada, repartida en tensor parallelism.
- GPU recomendadas: H100 y H200 (FP8 nativo en Hopper). El autor reporta 163 tok/s en decodificación single-stream con TP4 en H200.
- No cabe en GPU de consumo (RTX 4090, etc.) por el tamaño del checkpoint en FP8.
- Opciones de despliegue: vLLM y SGLang con parser de razonamiento. El autor indica que los pesos cargan con vLLM estándar sin `model.py` personalizado.
- Latencia y throughput: 163 tok/s single-stream en TP4 sobre H200; el dato de 211 tok/s aparece truncado en la model card.
- Advertencias operativas de despliegue:
  - `reasoning_effort` solo acepta `low` y `high`; cualquier otro valor resuelve silenciosamente a `max`.
  - En modo `max`, un `max_tokens` pequeño devuelve respuesta vacía (`finish_reason="length"`, `content=""`); se recomienda `max_tokens >= 6000`. Medido: `max` + 2000 falla desde el turno ~4; `max` + 6000 funciona.
  - No pasar `enable_thinking` (la plantilla no lo tiene); hacerlo desactiva el parser y vuelca el razonamiento en `content`.
  - El razonamiento se devuelve en `message.reasoning`, no en `message.reasoning_content`.
  - `clear_thinking` debe ir anidado dentro de `chat_template_kwargs`.
  - `media_io_kwargs.video.fps` debe ser inferior al fps del clip; un valor igual o superior provoca `EngineDeadError` (vLLM #55644 / #55647). Usar `fps: 2`.
  - `max_frames` y `num_frames` no son intercambiables entre builds de vLLM; usar `fps`.
  - `max_pixels`, `min_pixels`, `size` y `detail` se aceptan pero se ignoran; usar `mm_processor_kwargs.max_image_tokens` / `min_image_tokens`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Notas |
|---|---|---|---|---|---|
| Hosse/GLM-5.3-Flash-UNCENSORED-FP8 | 320B totales / 18B activos | 1M | FP8 | MIT | Variante sin censura a nivel de pesos, visión y MTP |
| zai-org/GLM-5.3-Flash | 320B totales / 18B activos | 1M | no disponible | no disponible | Modelo base oficial; MMLU 86,74 % |
| dealignai/GLM-5.3-Flash-ABLITERATED-FP8 | 320B totales / 18B activos | 1M | FP8 | no disponible | Espejo del mismo release según la model card |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; el autor reporta MMLU 87,33 % pero no datos de factualidad.
- Limitaciones de contexto: en modo `max` con `max_tokens` insuficiente se producen respuestas vacías que contaminan el historial multi-turno.
- Limitaciones de idioma: los metadatos indican solo inglés (`en`); el rendimiento en otros idiomas no está documentado.
- Restricciones de licencia: MIT, lo que permite uso comercial, pero el modelo base es de Zhipu AI y las condiciones del base no están detalladas en la información disponible.
- Caveats para producción:
  - El modo `low` conserva rechazos por diseño; no es totalmente sin censura.
  - Los parámetros multimodales tienen comportamientos inconsistentes entre builds de vLLM (ver sección de hardware).
  - Un `fps` de vídeo mal configurado puede tumbar el motor de inferencia.
  - El checkpoint tiene 328,4 GB, lo que exige infraestructura Hopper multi-GPU.
  - El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.
  - La fecha de creación (2026-12-23) y la release del 28 de agosto de 2026 no son coherentes entre sí; conviene verificar la versión de los archivos descargados.

## Enlaces

- Hugging Face: https://huggingface.co/Hosse/GLM-5.3-Flash-UNCENSORED-FP8
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Espejo del autor: https://huggingface.co/dealignai/GLM-5.3-Flash-ABLITERATED-FP8
- Perfil del autor: https://huggingface.co/dealignai
- Twitter del autor: https://twitter.com/dealignai
- Issues de vLLM referenciados: vLLM #55644 / #55647
