# AI-KSK/ksk-video-145-comfyui-workflows

## Resumen

AI-KSK/ksk-video-145-comfyui-workflows no es un modelo de IA, sino un repositorio de flujos de trabajo (workflows) para ComfyUI publicados por el usuario AI-KSK como parte de su episodio 145. Los grafos están construidos sobre los modelos de edición de imagen Qwen-Image-Edit (concretamente la versión 2511) y cubren escenarios de edición de una y varias imágenes, consistencia multi-imagen, guiado por esqueleto SDPose y pruebas de compatibilidad con LoRA de la versión 2509.

El repositorio incluye 5 archivos JSON de workflow (243 nodos en total) y 1 imagen de portada, con licencia Apache-2.0 para los grafos y notas. Los pesos de los modelos referenciados son de terceros y no se redistribuyen: los grafos los resuelven por nombre exacto de archivo, por lo que el usuario debe disponer localmente de los checkpoints, VAEs, LoRAs y encoders indicados.

Su relevancia es práctica: documenta configuraciones reales ejecutadas (incluidos ajustes poco ortodoxos) para edición de imagen con Qwen-Image-Edit-2511, con utilidades como ReferenceLatent anti-deriva, escalado a píxeles totales y carga de LoRA intercambiable sin recablear el grafo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de workflows ComfyUI sobre Qwen-Image-Edit) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los grafos referencian pesos bf16 y fp8) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (grafos y notas); pesos de terceros bajo sus propios términos |
| Formato de pesos | JSON (grafos ComfyUI); pesos referenciados en .safetensors y .pth |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado, sino grafos de ComfyUI que orquestan modelos de terceros de la familia Qwen-Image-Edit. La composición de nodos de los grafos analizados incluye `ImageScaleToTotalPixels` (×21), `LoadImage` (×19), `TextEncodeQwenImageEditPlus` (×16), `LoraLoaderModelOnly` (×15), `SaveImage` (×13) y `ModelSamplingAuraFlow` (×12), entre otros.

Los workflows referencian por nombre exacto los siguientes archivos de pesos: `qwen_image_edit_2511_bf16.safetensors`, `Qwen-Image-Edit-2511-Lightning-4steps-V1.0-bf16.safetensors`, `qwen_image_vae.safetensors`, `qwen_2.5_vl_7b_fp8_scaled.safetensors`, `A2R_2509_Base (1).safetensors`, `Anything2Real_Alpha.safetensors`, `aldniki_qwen_reality_transform_v01.safetensors` y `2xNomosUni_span_multijpg_ldl.pth`. AI-KSK no entrena ni redistribuye estos pesos; su aportación es el cableado, los ajustes y el registro de lo que falló.

## Capacidades

- Edición de imagen a partir de una o varias imágenes de entrada y prompts de texto, con salida en PNG.
- Consistencia multi-imagen mediante ReferenceLatent anti-deriva (variante de edición de una imagen con prevención de desplazamiento).
- Guiado por esqueleto con SDPose para control de pose en la edición.
- Compatibilidad y pruebas con LoRA de la versión 2509 sobre el modelo 2511.
- Etapa dedicada de escalado/restauración de imagen.
- Carga de LoRA intercambiable sin recablear el grafo (15 nodos `LoraLoaderModelOnly`).
- Flujos encadenados con nodos de previsualización intermedios para inspeccionar resultados parciales.
- No se documentan capacidades de texto, código, tool calling ni agentes: el alcance es exclusivamente edición de imagen.

## Casos de uso

- Edición de producto con múltiples referencias: el flujo de edición multi-imagen permite combinar varias referencias y un prompt; según la documentación, conviene colocar primero la referencia cuyo detalle importa más, ya que en la escena del perfume la botella se conserva pero la rotulación pequeña pierde fidelidad.
- Control de pose en edición de imagen: el grafo de guiado por esqueleto SDPose permite modificar una imagen manteniendo la postura de la figura, útil para cambios de vestuario o fondo con pose fija.
- Edición de una imagen con anti-deriva: los dos grafos de edición de una sola imagen (divergente y anti-desplazamiento) sirven para retoques controlados donde se quiere evitar que el sujeto o el encuadre se desplacen.
- Pruebas de adaptadores LoRA: el grafo de 83 nodos dedicado a LoRA 2509 permite evaluar la compatibilidad de adaptadores con el modelo 2511 antes de integrarlos en producción.
- Restauración y escalado: la etapa de upscale/restore integrada en los grafos permite recuperar detalle tras la edición, con modelos como `2xNomosUni_span_multijpg_ldl.pth` y `Anything2Real_Alpha.safetensors`.
- Reproducción de resultados: cada grafo conserva la disposición original de nodos y la semilla puede fijarse para reproducir la ejecución registrada, útil para depurar qué etapa falla re-ejecutando solo esa etapa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El propio repositorio indica que no publica benchmark de tiempo de reloj y que el rendimiento depende de GPU, resolución, número de pasos y ajustes de offload.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del modelo Qwen-Image-Edit-2511 y de los pesos bf16/fp8 referenciados; el repositorio no publica cifras).
- GPU recomendadas: no disponible en la documentación; el uso de pesos bf16 y fp8 sugiere GPUs con soporte para precisión reducida, pero no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (build reciente), con las extensiones ComfyUI-Easy-Use, rgthree-comfy y ComfyUI-LayerStyle. También hay copias ejecutables en RunningHub enlazadas por el autor.
- Latencia y throughput: no disponibles; el autor declara que cualquier cifra sin parámetros de GPU, resolución, pasos y offload carecería de sentido.

## Comparativa con modelos similares

No disponible. El repositorio es un conjunto de workflows para ComfyUI sobre Qwen-Image-Edit-2511, no un modelo comparable con otros pesos; no se han encontrado en la información proporcionada alternativas equivalentes de workflows con datos para comparar.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre exacto de archivo; si los archivos locales se renombran o se ubican en otra subcarpeta, los loaders fallan (de forma silenciosa o ruidosa según el nodo).
- Apilar varios LoRA multiplica su efecto en lugar de mezclarlo; se recomienda cargar un solo movimiento o estilo cada vez.
- Los resultados dependen del hardware y de la versión de ComfyUI: un grafo que funciona en una build puede fallar en otra sin cambios en el JSON.
- En la escena multi-imagen del perfume, la botella sobrevive a la edición pero la rotulación más pequeña pierde fidelidad; hay que inspeccionar la etiqueta antes de usar la imagen como foto de producto.
- Los pesos referenciados son de terceros y están sujetos a sus propios términos; el repositorio no los redistribuye ni reclama autoría sobre ellos.
- El repositorio incluye un enlace de afiliado a la plataforma 88API; el autor declara que puede recibir comisión por registros a través de él.
- No hay información sobre sesgos, riesgo de alucinación ni cobertura de idiomas porque no se trata de un modelo de lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-145-comfyui-workflows
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1RHBRBgEo7/
- Tutorial en YouTube: https://www.youtube.com/watch?v=8gpnO-0tJj8
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2004187504674828289?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2004187516678926338?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2004187543652499458?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2004190125385019394?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2004203833310019585?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999336277221376?inviteCode=rh-v1111
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
