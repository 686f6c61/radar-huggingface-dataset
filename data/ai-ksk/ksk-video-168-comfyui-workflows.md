# AI-KSK/ksk-video-168-comfyui-workflows

## Resumen

AI-KSK/ksk-video-168-comfyui-workflows no es un modelo de IA, sino un repositorio de flujos de trabajo (workflows) para ComfyUI publicados como parte del episodio 168 de la serie AI-KSK. El repositorio contiene 18 archivos JSON con grafos de nodos de ComfyUI, 3 de los cuales estan documentados nodo a nodo (89 nodos en total), ademas de 6 imagenes de portada extraidas de una ejecucion real.

Los grafos implementan un pipeline de generacion y edicion de imagen basado en Z-Image (Z-Image Turbo, un modelo de imagen de 8 pasos) y Qwen3-VL: primero se describe la imagen fuente con Qwen3-VL, se genera una variacion, se compara con la entrada y finalmente se aplica un reescalado por mosaicos (tiled upscale) hasta cerca de 4K con el modelo `4x_NMKD-Siax_200k.pth`. Tambien incluye un flujo de repintado con mascara (inpainting).

Es relevante porque documenta el cableado exacto, los ajustes y los fallos de un pipeline reproducible, aunque el autor no entrena ni redistribuye los pesos: los modelos referenciados son de terceros y se resuelven por nombre de archivo exacto dentro de los grafos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de workflows ComfyUI basados en Z-Image y Qwen3-VL) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (segun metadatos de la model card) |
| Licencia | Apache-2.0 (contenidos del repositorio: grafos y notas) |
| Formato de pesos | No redistribuye pesos; los grafos referencian archivos `.safetensors` y `.pth` de terceros (`z_image_bf16.safetensors`, `qwen_3_4b.safetensors`, `ae.safetensors`, `4x_NMKD-Siax_200k.pth`) |

## Arquitectura y entrenamiento

Este repositorio no contiene un modelo entrenado. Es un conjunto de grafos de ComfyUI que orquestan modelos de terceros: Z-Image Turbo (modelo de imagen de 8 pasos) para la generacion y variacion, Qwen3-VL para la descripcion de la imagen fuente (reversion de prompt), y el modelo de reescalado `4x_NMKD-Siax_200k.pth` para el upscale por mosaicos. La composicion de nodos de los grafos analizados es: `CLIPTextEncode` x8, `SaveImage` x6, `VAELoader` x5, `Reroute` x5, `KSampler` x4 y `UNETLoader` x4.

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO), ya que el autor no entrena los modelos referenciados. La innovacion practica del repositorio es la estructura del pipeline: separar la reinterpretacion (variacion generada) del simple agrandamiento (upscale), comparando ambas antes de inspeccionar el resultado cercano a 4K, e incluir una etapa dedicada de restauracion/upscale y repintado con mascara.

## Capacidades

- Generacion de imagenes a partir de texto mediante Z-Image Turbo (8 pasos).
- Reversion de prompt: descripcion automatica de una imagen fuente con Qwen3-VL.
- Generacion de variaciones de una imagen de entrada a partir de la descripcion generada.
- Reescalado por mosaicos (tiled upscale) hasta cerca de 4K con `4x_NMKD-Siax_200k.pth`.
- Repintado con mascara (inpainting) mediante el grafo `Z Image base局部重绘.json`.
- Comparacion entre la variacion generada y la imagen de entrada para distinguir reinterpretacion de ampliacion.
- Entradas: una o varias imagenes fijas y prompts de texto. Salidas: imagenes PNG.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un pipeline de imagen, no un modelo conversacional.

## Casos de uso

- Variacion de imagenes de producto: cargar una foto de catalogo, describirla con Qwen3-VL, generar variaciones con Z-Image Turbo y comparar con el original para mantener coherencia visual antes de publicar.
- Restauracion y ampliacion a cerca de 4K: usar el grafo `Z Image base放大.json` (26 nodos) para reescalar por mosaicos una imagen de baja resolucion con `4x_NMKD-Siax_200k.pth`.
- Repintado localizado: emplear `Z Image base局部重绘.json` (14 nodos) para corregir zonas concretas de una imagen con mascara sin regenerar toda la escena.
- Prototipado de pipelines de imagen en ComfyUI: los grafos se entregan tal como se ejecutaron, con los ajustes sin limpiar, lo que sirve como referencia reproducible para depurar configuraciones.
- Educacion y tutoriales: el repositorio acompana a walkthroughs en Bilibili y YouTube, con 6 imagenes de portada extraidas de una ejecucion real, utiles para demostrar el flujo completo.
- Ejecucion en la nube sin instalacion local: hay 6 copias ejecutables en RunningHub de los mismos grafos, utiles para probar el pipeline sin GPU propia.
- Comparacion de reinterpretacion frente a ampliacion: el flujo `Z Image base洗图放大.json` (49 nodos) encadena descripcion, variacion y upscale para evaluar que parte del resultado proviene de la generacion y que parte del reescalado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se publica ningun benchmark de tiempo real (wall-clock) y que el tiempo de ejecucion depende de la GPU, la resolucion, el numero de pasos y los ajustes de offload.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende de los modelos de terceros referenciados (Z-Image Turbo, Qwen3-VL 4B, modelo de upscale) y de la resolucion y el numero de pasos.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (build reciente) con los nodos ComfyUI-KJNodes, ComfyUI-TTP tile tools, ComfyUI-Easy-Use, rgthree-comfy y ComfyUI-LayerStyle. Tambien hay copias ejecutables en RunningHub.
- Latencia y throughput: no disponibles; la model card senala que cualquier cifra sin GPU, resolucion, pasos y offload no tendria sentido.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo con parametros comparables, sino un conjunto de workflows para ComfyUI; no se han proporcionado alternativas comparables en la informacion disponible.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre de archivo exacto; si los archivos locales se renombran o se colocan en otra subcarpeta, los loaders fallan (de forma silenciosa o ruidosa segun el nodo). Es la causa mas comun de fallo de un grafo por lo demas correcto.
- Los archivos `merge_segments*.json` son utilidades de segmentos de subtitulos, no grafos de ComfyUI; cargarlos produce un lienzo vacio.
- Los resultados dependen del hardware y de la version de ComfyUI: un grafo que funciona en una build puede fallar en otra sin cambios en el JSON.
- Los modelos referenciados son de terceros y se rigen por sus propios terminos; el repositorio no redistribuye pesos ni reclama autoria sobre ellos.
- La licencia Apache-2.0 cubre solo los contenidos del repositorio (grafos y notas), no los modelos de terceros.
- No hay informacion sobre sesgos, riesgo de alucinacion en la descripcion con Qwen3-VL ni limitaciones de contexto o idioma mas alla de los idiomas declarados (en, zh).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-168-comfyui-workflows
- Walkthrough en Bilibili (chino): https://www.bilibili.com/video/BV1D96wBxECM/
- Walkthrough en YouTube: https://www.youtube.com/watch?v=JPA_qq5YusE
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2016768153547710466?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2016771278450991105?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2016774612377407489?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999275992489984?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999276500000768?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999276986540032?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/7f51e959b863
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-168-comfyui-workflows
- Civitai · Z-Image Base Local Inpainting JSON Workflow: https://civitai.com/models/3064842
- Civitai · Z-Image Base: Image Reconstruction and Tiled Upscale (ComfyUI): https://civitai.com/models/3068312
- Plataforma opcional 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
