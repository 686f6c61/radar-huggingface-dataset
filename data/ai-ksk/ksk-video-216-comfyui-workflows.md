# AI-KSK/ksk-video-216-comfyui-workflows

## Resumen

AI-KSK/ksk-video-216-comfyui-workflows no es un modelo de pesos en el sentido estricto, sino un repositorio de flujos de trabajo (workflows) para ComfyUI publicados por el usuario AI-KSK como material complementario de un tutorial en video sobre LTX 2.3. El repositorio contiene grafos JSON, notas de operacion y enlaces a los videos de YouTube y Bilibili donde se explica el procedimiento, pero el tamano del repo es de 0.0 GB, lo que indica que no aloja checkpoints ni pesos propios.

El contenido gira en torno a LTX 2.3, un modelo de generacion de video, y a la tecnica de control por IC-LoRA (preprocesadores de profundidad, Canny y pose) combinada con una segunda pasada de upscale video-a-video mediante muestreo en bucle (loop-sampling). El autor documenta dos grafos: uno de control de video con enhancement HD (80 nodos) y otro de upscale por muestreo en bucle (45 nodos).

La relevancia de esta ficha es acotada: no describe un modelo evaluable con parametros, contexto o benchmarks, sino una receta de post-proceso reproducible en ComfyUI. Para desarrolladores que trabajen con LTX 2.3, el valor esta en las notas operativas (recorte del numero de frames, limite de pasadas de enhancement, solapamiento de chunks en el upscale) y en los enlaces a los flujos publicados en RunningHub, ModelScope y Civitai.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene workflows de ComfyUI, no pesos de un modelo) |
| Parametros totales | no disponible (los grafos referencian checkpoints externos de LTX 2.3 de 22B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible para el repositorio; los grafos referencian `fp8_scaled` y `bf16` en componentes externos |
| Idiomas soportados | en (segun la model card) |
| Licencia | other |
| Formato de pesos | no aplica: el repo contiene JSON de workflows y un README; tamano del repo 0.0 GB |

## Arquitectura y entrenamiento

El repositorio no entrena ni distribuye un modelo. Los grafos hacen referencia a componentes externos de LTX 2.3: un UNET `ltx-2.3-22b-dev_transformer_only_fp8_scaled` en el grafo de control, y un checkpoint `ltx-2.3-22b-distilled` en el de upscale. Se combinan LoRAs como `ltx-2-19b-distilled-lora-384` (distil-384) a peso 0.7, `Reasoning_V1` a 1.0 y `ltx-2-19b-ic-lora-detailer` a 1.0. El text encoding usa un doble CLIP compartido: `gemma_3_12B_it_fp8_e4m3fn` junto con `ltx-2.3_text_projection_bf16` (ltxv), y el VAE es `LTX23_video_vae_bf16`.

La innovacion tecnica documentada es el upscale por muestreo en bucle: una segunda pasada video-a-video que procesa el video en chunks de 56 frames con 24 frames de solapamiento, usando cadenas de sigma 0.909375/0.725/0.421875/0 y sampler `euler` con CFG 1. El grafo de control usa `euler_cfg_pp` con CFG 1.3, resolucion 960x544x121 y audio 97 a 25fps. El autor senala que una unica pasada de enhancement es suficiente y que una tercera pasada degrada el resultado. No se proporcionan datos sobre el dataset de entrenamiento de LTX 2.3 ni sobre el proceso de RLHF/DPO.

## Capacidades

- Generacion y control de video mediante LTX 2.3 con preprocesadores de profundidad, Canny y pose (el autor prefiere SD Pose por mayor precision, a costa de mas VRAM).
- Control por IC-LoRA: condicionamiento del video generado a partir de mapas de profundidad, bordes o pose.
- Enhancement HD en una sola pasada sobre el video generado.
- Upscale video-a-video por muestreo en bucle con chunks solapados para mantener el coste asequible en resoluciones mayores.
- Integracion en ComfyUI mediante grafos JSON importables.
- No se documentan capacidades de texto, codigo, matematicas, tool calling ni agentes: el alcance es exclusivamente video.

## Casos de uso

- Reproduccion del tutorial de control de video LTX 2.3: importar el grafo de 80 nodos en ComfyUI para generar video condicionado por profundidad, Canny o pose, siguiendo las notas del autor sobre CFG 1.3 y sampler `euler_cfg_pp`.
- Post-proceso de videos generados con LTX 2.3: aplicar la segunda pasada de upscale por muestreo en bucle para aumentar la resolucion sin reentrenar el modelo base.
- Prototipado de pipelines de video-control: usar los grafos como plantilla para experimentar con distintos preprocesadores (depth, Canny, pose) y medir el coste en VRAM de cada uno.
- Investigacion sobre loop-sampling: las cadenas de sigma y el esquema de chunks con solapamiento sirven como referencia para estudiar tecnicas de upscale iterativo en difusion de video.
- Formacion y docencia: el repositorio acompana a un video explicativo en YouTube y Bilibili, util para quien aprende ComfyUI aplicado a video.
- Despliegue en plataformas gestionadas: los enlaces a RunningHub permiten ejecutar los flujos sin montar el entorno local, util para pruebas rapidas.
- Comparacion de checkpoints: el autor recomienda el modelo distilled 22B sobre el Dev, lo que permite usar el repo para evaluar esa eleccion en un pipeline concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los grafos referencian un UNET de 22B en `fp8_scaled` y un text encoder Gemma 3 12B en `fp8_e4m3fn`, lo que en conjunto exige GPU de gama alta.
- El autor indica que SD Pose consume mas VRAM que las alternativas de preprocesado.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano de los componentes citados, no es viable en GPUs de consumo de gama baja.
- Despliegue: ComfyUI como entorno principal; los flujos tambien estan publicados en RunningHub, ModelScope y Civitai.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Aspecto | Este repositorio (AI-KSK) | Modelo base LTX 2.3 (referenciado) | Alternativas de video-control |
|---|---|---|---|
| Tipo | Workflows de ComfyUI | Modelo de generacion de video | no disponible |
| Parametros | no aplica | 22B (dev y distilled, segun los grafos) | no disponible |
| Contexto | no aplica | no disponible | no disponible |
| Licencia | other | no disponible | no disponible |
| Disponibilidad | Hugging Face, ModelScope, Civitai, RunningHub | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con modelos alternativos.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es material de tutorial con grafos JSON y notas; no debe tratarse como un modelo desplegable por si mismo.
- La licencia es "other" sin texto de licencia incluido en la informacion disponible; verificar condiciones antes de cualquier uso comercial.
- El autor advierte de que los artefactos de rejilla (grid artefacts) sobreviven en zoom alto.
- Solo se recomienda una pasada de enhancement; una tercera pasada degrada el resultado.
- Es necesario recortar el numero de frames antes de decodificar, ya que el latente contiene mas de 200 frames frente a los 121 solicitados.
- El idioma declarado es unicamente ingles.
- El repositorio incluye enlaces de afiliado y de invitacion (88API, RunningHub) que pueden generar beneficio al autor; no afectan al contenido tecnico pero conviene tenerlos en cuenta.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.
- Es un pipeline de post-proceso, no un sustituto del modelo de control.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-216-comfyui-workflows
- YouTube: https://www.youtube.com/watch?v=wh-UA7B0q3c
- Bilibili: https://www.bilibili.com/video/BV1gaSfBgEqz
- RunningHub (enhancement HD): https://www.runninghub.ai/post/2072999150641520640?inviteCode=rh-v1111
- RunningHub (upscale por muestreo en bucle): https://www.runninghub.ai/post/2072999150142398464?inviteCode=rh-v1111
- ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-216-comfyui-workflows
- Civitai: https://civitai.com/models/3066145
- Recursos del creador: https://pan.quark.cn/s/211fdd2355a7
