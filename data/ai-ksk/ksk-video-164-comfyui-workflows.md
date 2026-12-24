# AI-KSK/ksk-video-164-comfyui-workflows

## Resumen

AI-KSK/ksk-video-164-comfyui-workflows no es un modelo de inteligencia artificial, sino un repositorio de flujos de trabajo (workflows) para ComfyUI que reproduce el episodio 164 de la serie AI-KSK. El caso de uso concreto es la transferencia de iluminación: se renderiza una guía de luz física en Blender y después se emplea la técnica AnyLight para transferir la iluminación de una segunda imagen sobre una primera, permitiendo reposicionar la fuente de luz y comparar la dirección de las sombras sobre el sujeto.

Los grafos se construyen sobre los modelos Qwen-Image-Edit (familia 2511) de terceros, a los que se añaden nodos de carga de LoRA, codificación de texto con `TextEncodeQwenImageEditPlus`, escalado a píxeles totales y referencias latentes múltiples. El repositorio aporta el cableado de nodos, los ajustes y el registro de lo que falló, pero no los pesos ni el entrenamiento de los modelos base.

Es relevante para desarrolladores y artistas técnicos que quieran controlar la iluminación de forma determinista (occlusiones complejas incluidas) en lugar de depender de prompts de iluminación aleatorios, y para quienes necesiten reproducir o adaptar un grafo de 62 nodos ya validado en ComfyUI con extensiones KJNodes y Easy-Use.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: repositorio de workflow ComfyUI (grafo de 62 nodos) sobre Qwen-Image-Edit 2511 |
| Parametros totales | No disponible (no redistribuye pesos; los modelos referenciados son de terceros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica. Referencia variantes fp32, bf16 y fp8 en los nombres de los ficheros de peso |
| Idiomas soportados | Ingles (en) y chino (zh) segun la model card |
| Licencia | Apache-2.0 para el contenido del repositorio (grafos y notas); los modelos referenciados tienen sus propias licencias |
| Formato de pesos | No redistribuye pesos; los grafos referencian ficheros `.safetensors` de terceros |

## Arquitectura y entrenamiento

El repositorio no contiene arquitectura de red neuronal ni entrenamiento propio: AI-KSK declara explícitamente que no entrenó los modelos base, que no redistribuye sus pesos y que no reclama autoría sobre ellos. Lo que aporta es la disposición del grafo `（AnyLight).json` con 62 nodos, compuesta por 4 nodos `MarkdownNote`, 4 `FluxKontextMultiReferenceLatentMethod`, 4 `TextEncodeQwenImageEditPlus`, 4 `LoraLoaderModelOnly`, 4 `LoadImage` y 3 `ImageScaleToTotalPixels`, entre otros.

Los grafos apuntan a los siguientes ficheros de peso de terceros, resueltos por nombre exacto: `QIE-2511-AnyLight_.safetensors`, `Qwen-Image-Edit-2511-Lightning-8steps-V1.0-fp32.safetensors`, `qwen-edit-2511-to-material-preview.safetensors`, `qwen_2.5_vl_7b_fp8_scaled.safetensors`, `qwen_image_edit_2511_bf16.safetensors` y `qwen_image_vae.safetensors`. No se proporcionan datos de número de tokens, composición del dataset ni procesos de RLHF o DPO.

La innovación práctica del flujo es la incorporación de una etapa de renderizado físico en Blender para definir la dirección de la luz antes de aplicar la transferencia con AnyLight, lo que permite controlar sombras y occlusiones de forma reproducible. Los 4 nodos de carga de LoRA permiten intercambiar adaptadores sin recablear el grafo.

## Capacidades

- Transferencia de iluminación entre imágenes: traslada la luz de una imagen de referencia (imagen dos) sobre una imagen base (imagen uno) mediante AnyLight.
- Edición de imagen basada en prompts de texto e imagen de referencia con Qwen-Image-Edit 2511.
- Control de dirección de sombras: al mover la luz en Blender y volver a renderizar se compara la dirección de la sombra sobre el sujeto.
- Carga de adaptadores LoRA (4 nodos `LoraLoaderModelOnly`) para cambiar estilo o material sin modificar el cableado.
- Uso de referencias latentes múltiples mediante `FluxKontextMultiReferenceLatentMethod`.
- Ajuste de resolución mediante escalado a píxeles totales (`ImageScaleToTotalPixels`).
- Generación de imágenes PNG como salida a partir de una o varias imágenes de entrada y prompts de texto.
- Idiomas de prompt: ingles y chino, segun los metadatos del repositorio.

## Casos de uso

- Transferencia de iluminación en produccion fotográfica: renderizar una guía de luz en Blender, cargar una foto base como imagen uno y una referencia de iluminación como imagen dos, y ejecutar AnyLight para aplicar la luz física de forma controlada en lugar de describirla con prompts.
- Pruebas de dirección de sombras: mover la fuente de luz en Blender a la derecha, re-renderizar la guía y volver a pasar el grafo para comparar la sombra resultante sobre el sujeto, útil para validar composiciones antes de una sesión real.
- Edición de materiales en assets 3D: usar el grafo con `qwen-edit-2511-to-material-preview.safetensors` para previsualizar cambios de material sobre renders, aprovechando la transferencia de luz para mantener coherencia visual.
- Iteración rápida con LoRA: intercambiar adaptadores en los 4 nodos de carga sin recablear el grafo para probar un estilo o una variante de material por pasada.
- Reproducción de experimentos: mantener el grafo tal como se exportó y fijar la semilla para reproducir exactamente la ejecución registrada en las 3 imágenes de portada del repositorio.
- Formación y divulgación técnica: usar el flujo como material didáctico (hay tutoriales en Bilibili y YouTube) para explicar la diferencia entre iluminación física determinista y generación por prompt en modelos de edición de imagen.
- Comparación de configuraciones: clonar el grafo y variar pasos de renderizado (la variante Lightning usa 8 pasos) o el escalado de píxeles para medir el efecto en la calidad a igualdad de entrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El propio repositorio indica que no incluye mediciones de tiempo de ejecución (wall-clock) y que el tiempo depende de la GPU, la resolución, el número de pasos y la configuración de offload.

## Requisitos de hardware

- No hay cifras de VRAM publicadas; al referenciar modelos Qwen-Image-Edit 2511 en bf16/fp32 y un Qwen 2.5 VL 7B en fp8, el consumo depende de la carga simultánea de los ficheros y del offload.
- Se recomienda una GPU con VRAM suficiente para cargar los safetensors referenciados; no se especifican modelos concretos de GPU.
- No se confirma que quepa en GPU de consumo; los ficheros fp32/bf16 de modelos de edición de imagen de gran tamaño suelen requerir offload en tarjetas de consumo.
- Despliegue: ComfyUI (build reciente) con las extensiones ComfyUI-KJNodes y ComfyUI-Easy-Use; existe copia ejecutable en RunningHub.
- Latencia y throughput: no disponibles. El repositorio advierte de que cualquier cifra sin GPU, resolución, pasos y ajustes de offload no tiene sentido.

## Comparativa con modelos similares

| Aspecto | ksk-video-164-comfyui-workflows | Flujos ComfyUI estándar de Qwen-Image-Edit | Flujos de transferencia de luz con IC-Light |
|---|---|---|---|
| Tipo | Grafo de workflow (62 nodos) | Grafo de workflow | Modelo y flujo de iluminación |
| Control de luz | Render físico en Blender + AnyLight | Basado en prompt | Basado en imagen de condición |
| LoRA | 4 nodos de carga | Variable | No aplica en el flujo base |
| Licencia | Apache-2.0 (contenido del repo) | Apache-2.0 en ComfyUI | No disponible |
| Reproducibilidad | Grafo exportado y semilla fijable | Variable | Variable |
| Benchmarks | No publicados | No aplica | No disponible |

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre exacto de fichero; si los ficheros se renombran o se colocan en otra subcarpeta, los loaders fallan silenciosa o ruidosamente según el nodo. Es la causa más común de fallo.
- Apilar varios LoRA multiplica su efecto en lugar de mezclarlo; la model card recomienda cargar un movimiento o un estilo cada vez.
- Los resultados dependen del hardware y de la versión de ComfyUI: un grafo que funciona en una build puede fallar en otra sin cambiar el JSON.
- La licencia Apache-2.0 cubre solo el contenido del repositorio; los modelos Qwen-Image-Edit y demás pesos referenciados tienen licencias propias que hay que revisar antes de uso comercial.
- El repositorio incluye un enlace de afiliado y advertencia de comisión por registro en la plataforma 88API; conviene tenerlo en cuenta al evaluar la independencia de las recomendaciones.
- No hay información sobre sesgos del sistema, ya que no se entrena modelo propio; los sesgos dependen de los modelos base de terceros.
- Riesgo de alucinación de los modelos de edición subyacentes no evaluado en este repositorio; no se documenta.
- Solo se documentan prompts en inglés y chino; otros idiomas no están garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-164-comfyui-workflows
- Tutorial en Bilibili: https://www.bilibili.com/video/BV1drzNBTE8M/
- Tutorial en YouTube: https://www.youtube.com/watch?v=zeD5FLeon9U
- Copia ejecutable en RunningHub (1): https://www.runninghub.ai/post/2014246399210164226?inviteCode=rh-v1111
- Copia ejecutable en RunningHub (2): https://www.runninghub.ai/post/2072999284536287232?inviteCode=rh-v1111
- Paquete en Quark: https://pan.quark.cn/s/20c6f6f8d87b
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-164-comfyui-workflows
- Espejo del workflow en Civitai: https://civitai.com/models/3066025
- Plataforma 88API (enlace de afiliado del autor): https://88api.ai/sign-up?aff=usx3
