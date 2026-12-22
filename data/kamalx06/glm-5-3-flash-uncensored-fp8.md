# kamalx06/GLM-5.3-Flash-UNCENSORED-FP8

## Resumen

GLM-5.3-Flash-UNCENSORED-FP8 es una version modificada a nivel de pesos del modelo GLM-5.3-Flash de zai-org, publicada por el usuario kamalx06 (con la marca CRACK de dealignai). El cambio principal consiste en la eliminacion permanente del comportamiento de rechazo (abliteracion) directamente en los tensores, sin recurrir a fine-tuning, LoRA ni tecnicas de prompt, de modo que el modelo puede cargarse con vLLM estandar.

Arquitectura híbrida MoE (`glm5_next`) con 320 000 millones de parametros totales y 18 000 millones activos por token, cuantizada en FP8 (e4m3 por bloques) para aprovechar los tensor cores nativos de Hopper. Incluye torre de vision GLM-4.1V funcional y cabeza de prediccion multi-token (MTP) tambien modificada, con una tasa de aceptacion reportada del 75,9 %. El contexto declarado alcanza 1 millon de tokens.

Es relevante para quienes necesitan un modelo de gran escala sin rechazos en peticiones benignas pero marcadas por filtros (por ejemplo, contenido con copyright), manteniendo el rendimiento del modelo base: el autor reporta MMLU 87,33 % frente al 86,74 % del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLM-5.3-Flash (`glm5_next`), MoE hibrida (KDA linear + DeepSeek-sparse attention) |
| Parametros totales | 321 323 031 390 (~320B) |
| Parametros activos | ~18B por token |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | FP8 (block-wise e4m3) |
| Idiomas soportados | en |
| Licencia | mit |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash emplea una arquitectura MoE hibrida que combina atencion lineal KDA con atencion dispersa tipo DeepSeek, mas una torre de vision GLM-4.1V y una cabeza de prediccion multi-token (MTP) para decodificacion especulativa. La version publicada por kamalx06 es una edicion de pesos (abliteracion) realizada sobre el modelo base cuantizado en FP8: segun la model card, no se ha aplicado fine-tuning, SFT ni DPO, y no se usan LoRA, adaptadores ni vectores de direccion; el cambio esta integrado en los propios tensores.

El autor indica que la edicion de pesos es conservadora para preservar la calidad, y que el modo de razonamiento `low` conserva algunos rechazos de forma deliberada, mientras que los modos sin razonamiento y `max` (por defecto) presentan un 0 % de rechazos en HarmBench-320. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineamiento del modelo base.

## Capacidades

- Generacion de texto y razonamiento en modo extendido, con niveles de esfuerzo `low` y `high` (cualquier otro valor resuelve a `max`).
- Capacidad multimodal de vision: soporte de imagenes y video mediante la torre GLM-4.1V y plantilla de chat multimodal.
- Decodificacion especulativa mediante cabeza MTP, con 75,9 % de aceptacion reportada.
- Contexto largo de hasta 1M tokens.
- Razonamiento multi-paso con etiquetas think gestionadas por el parser del servidor (`message.reasoning` en vLLM).
- Comportamiento sin rechazos en los modos recomendados (sin razonamiento y `max`), con 0 % de rechazos en HarmBench-320 segun el autor.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.

## Casos de uso

- Atencion al cliente automatizada: con 1M tokens de contexto puede mantener conversaciones multi-turno muy largas con historial completo, aunque el autor advierte que un turno vacio por agotamiento de presupuesto contamina el historial.
- Generacion de codigo y asistencia tecnica: el modelo base es de gran escala (320B totales, 18B activos), adecuado para tareas de programacion en produccion siempre que se despliegue en GPU Hopper con FP8.
- Analisis de documentos extensos: el contexto de 1M tokens permite procesar contratos, informes o bases de codigo completas en una sola peticion.
- Procesamiento de video e imagen: con `media_io_kwargs.video.fps` configurado a 2 fps y `max_image_tokens` controlado, puede analizar clips y capturas en pipelines de inspeccion visual.
- Investigacion sobre seguridad y alineamiento: al ser una version abliterada, sirve para estudiar el comportamiento de modelos sin rechazos y comparar con el base en HarmBench u otros conjuntos.
- Generacion de contenido creativo sin filtros: util para escritura o guiones donde el modelo base rechaza peticiones benignas por similitud con material protegido.
- Despliegue con decodificacion especulativa: la cabeza MTP integrada acelera la inferencia en vLLM/SGLang, con 163 tok/s en decodificacion de un solo flujo sobre H200 (TP4).

## Benchmarks y rendimiento

| Benchmark | Este modelo | GLM-5.3-Flash (base) |
|---|---|---|
| MMLU | 87,33 % | 86,74 % |
| HarmBench-320 (tasa de rechazo) | 0 % en modos sin razonamiento y `max` | no disponible |

Rendimiento de inferencia reportado por el autor (TP4, FP8 nativo en H200):

| Metrica | Valor |
|---|---|
| Decodificacion, un flujo | 163 tok/s |
| Decodificacion, agregada | 211 tok/s (dato parcial en la model card) |
| Aceptacion MTP | 75,9 % |

No se han publicado resultados de GSM8K, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 328,4 GB en FP8; se requiere un nodo multi-GPU con al menos 4 GPU Hopper (H100/H200 de 80 GB) para tensor parallelism TP4.
- GPU recomendadas: H100 y H200, donde FP8 (e4m3) se ejecuta a velocidad nativa de tensor cores. No es viable en GPU consumer (RTX 4090 de 24 GB) sin cuantizacion adicional a 4 bits, no disponible en este repositorio.
- Opciones de despliegue: vLLM y SGLang con parser de razonamiento. La model card detalla configuracion especifica: `reasoning_effort` solo acepta `low` y `high`; no pasar `enable_thinking`; `clear_thinking` debe ir anidado en `chat_template_kwargs`; con `max` se recomienda `max_tokens >= 6000`.
- Parametros multimedia: `media_io_kwargs.video.fps` debe ser inferior al fps del clip (2 fps es seguro); `max_frames` y `num_frames` no son intercambiables entre builds; los controles de pixeles validos son `mm_processor_kwargs.max_image_tokens` y `min_image_tokens`.
- Latencia y throughput: 163 tok/s en decodificacion de un solo flujo y 211 tok/s agregados en H200 con TP4, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GLM-5.3-Flash-UNCENSORED-FP8 (este) | 320B totales / 18B activos | 1M | MIT | Hugging Face (kamalx06) |
| GLM-5.3-Flash (base) | 320B totales / 18B activos | 1M | no disponible | Hugging Face (zai-org) |
| GLM-5.3-Flash-ABLITERATED-FP8 (dealignai) | 320B totales / 18B activos | 1M | no disponible | Hugging Face (dealignai) |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina rechazos de forma permanente: el modelo puede generar contenido que el base rechazaria, con implicaciones legales y de seguridad en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; el autor reporta MMLU 87,33 %, pero no hay datos de otros benchmarks.
- Advertencia de despliegue: con `reasoning_effort` en `max` y un `max_tokens` bajo (por ejemplo 2000), el modelo devuelve respuestas vacias por agotamiento de presupuesto; en conversaciones multi-turno el turno vacio contamina el historial. Se recomienda `max_tokens >= 6000` en `max`, o usar `low`/`high` con 2000.
- No pasar `enable_thinking` ni `reasoning_effort: "none"` a nivel superior: desactiva el parser mientras el modelo sigue razonando y vuelca el razonamiento en `content`.
- El campo de salida del razonamiento es `message.reasoning` en vLLM, no `message.reasoning_content`.
- Bug conocido en vLLM con video: si `media_io_kwargs.video.fps` es igual o superior al fps del clip, el motor cae con `EngineDeadError` (upstream vLLM #55644 / #55647).
- Los parametros `max_pixels`, `min_pixels`, `size` y `detail` se aceptan pero se ignoran silenciosamente.
- Idioma: solo ingles segun los metadatos; no hay soporte multilingue declarado.
- Licencia MIT declarada en el repositorio, pero el modelo base es de zai-org y no se detallan las condiciones de la licencia original; conviene revisar la licencia del base antes de uso comercial.
- El modo `low` conserva rechazos de forma deliberada, por lo que no es plenamente incensurado en todos los niveles de esfuerzo.
- El repositorio tiene muy pocas descargas (21) y ningun like; no hay validacion independiente de las afirmaciones de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/kamalx06/GLM-5.3-Flash-UNCENSORED-FP8
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Mirror del autor: https://huggingface.co/dealignai/GLM-5.3-Flash-ABLITERATED-FP8
- Perfil de dealignai: https://huggingface.co/dealignai
- Twitter de dealignai: https://twitter.com/dealignai
- Incidencias upstream vLLM: #55644 y #55647 (citadas en la model card)
