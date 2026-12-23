# AI-KSK/ksk-video-191-comfyui-workflows

## Resumen

AI-KSK/ksk-video-191-comfyui-workflows no es un modelo de inteligencia artificial, sino un repositorio de flujos de trabajo (workflows) para ComfyUI publicados como parte del episodio 191 de la serie AI-KSK. Contiene 19 archivos JSON de grafos de nodos, 3 de ellos analizados nodo a nodo (125 nodos en total), y 5 imagenes de portada extraidas de la ejecucion real. Los grafos estan construidos sobre modelos de terceros de la familia Qwen-Image (incluido Qwen-Image-Edit 2511) y FLUX (incluido flux-2-klein-9b), que no se redistribuyen en el repositorio.

El proposito del repositorio es documentar una tuberia concreta de mejora de imagen (upscale/restore) y de intercambio facial con repintado enmascarado (masked repaint), incluyendo los ajustes exactos que se ejecutaron y las causas conocidas de fallo. Es relevante para desarrolladores que quieran reproducir resultados de video/imagen generativa en ComfyUI sin tener que reconstruir el cableado desde cero, ya que los grafos resuelven los pesos por nombre de archivo exacto y dejan constancia de las dependencias necesarias.

El tamano del repositorio es de 0,0 GB (solo JSON e imagenes), la licencia es Apache-2.0 para los grafos y notas, y los modelos referenciados quedan sujetos a sus propias licencias de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo; repositorio de grafos ComfyUI sobre Qwen-Image y FLUX |
| Parametros totales | No disponible (no es un modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los grafos referencian fp8, fp16, bf16 y fp32 en los pesos de terceros) |
| Idiomas soportados | en, zh (segun tags de la model card) |
| Licencia | Apache-2.0 (contenido del repositorio); pesos de terceros con sus propias condiciones |
| Formato de pesos | No aplica: el repositorio contiene JSON de ComfyUI e imagenes PNG; los pesos referenciados son .safetensors y .pth de terceros |

## Arquitectura y entrenamiento

No hay arquitectura de modelo que describir: el repositorio contiene grafos de nodos de ComfyUI (JSON) que orquestan modelos de terceros. La composicion de los grafos analizados incluye nodos `PreviewImage` x15, `LoadImage` x6, `SaveImage` x5, `CLIPTextEncode` x5, `UNETLoader` x4 y `Reroute` x4, ademas de 4 nodos cargadores de LoRA que permiten intercambiar adaptadores sin recablear el grafo.

Los modelos referenciados por nombre de archivo dentro de los grafos son: `4x_NMKD-Siax_200k.pth`, `Qwen-Edit-2511-8步加速-Lightning-LoRA_V1.safetensors`, `bfs_head_v5_2511_merged_version_rank_16_fp16.safetensors`, `custom_lightning_4or8steps_rank_4_fp32.safetensors`, `flux-2-klein-9b.safetensors`, `flux2-vae.safetensors`, `qwen_2.5_vl_7b_fp8_scaled.safetensors`, `qwen_3_8b.safetensors`, `qwen_image_edit_2509_fp8_e4m3fn.safetensors`, `qwen_image_edit_2511_bf16.safetensors`, `qwen_image_edit_2511_fp8mixed.safetensors` y `qwen_image_vae.safetensors`. No se ha entrenado ningun modelo en este repositorio ni se redistribuyen pesos.

## Capacidades

- Orquestacion de grafos ComfyUI para generacion y edicion de imagen.
- Etapa dedicada de upscale/restore (ampliacion y restauracion de detalle).
- Repintado enmascarado (masked repaint) para edicion localizada.
- Intercambio facial (face swap) con repintado y pegado de vuelta (贴回).
- Carga de LoRA intercambiable sin recablear el grafo (4 nodos cargadores de LoRA).
- Entradas: una o mas imagenes fijas y prompts de texto. Salidas: imagenes PNG.
- No incluye tool calling, agentes, razonamiento multi-paso ni capacidades de audio.

## Casos de uso

- Reproduccion de resultados del episodio 191: abrir el grafo correspondiente (`Klein9B图片放大.json`, `2511面部交换（示例）.json` o `2511面部交换（重绘贴回）.json`) y ejecutarlo con los mismos pesos y semilla para replicar la ejecucion grabada.
- Ampliacion y restauracion de imagenes de alta resolucion: usar el grafo `Klein9B图片放大.json` (31 nodos) sobre `flux-2-klein-9b.safetensors` y `4x_NMKD-Siax_200k.pth` para una etapa de upscale sin alterar la composicion.
- Intercambio facial en postproduccion: emplear el grafo de 55 nodos (`2511面部交换（重绘贴回）.json`) con `qwen_image_edit_2511_*` y el LoRA de cabeza `bfs_head_v5_2511_merged_version_rank_16_fp16.safetensors` para sustituir un rostro manteniendo el resto de la escena.
- Edicion localizada con mascaras: aprovechar el repintado enmascarado para modificar solo una region de la imagen sin regenerar el resto del encuadre.
- Prototipado de tuberias de video/imagen generativa: reutilizar los grafos como base para encadenar etapas (upscale, repintado, intercambio facial) y aislar que etapa falla reejecutando solo la que falla.
- Evaluacion de adaptadores LoRA: los 4 nodos cargadores de LoRA permiten probar distintos adaptadores (aceleracion Lightning de 4 u 8 pasos, estilizado) sin reescribir el grafo.
- Despliegue en la nube sin instalacion local: las tres copias en RunningHub permiten ejecutar los mismos grafos directamente desde el navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se publica ningun benchmark de tiempo de ejecucion y que el rendimiento depende de GPU, resolucion, numero de pasos y ajustes de offload.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende de los modelos de terceros cargados (Qwen-Image-Edit 2511 en bf16/fp8, flux-2-klein-9b, qwen_2.5_vl_7b, qwen_3_8b, LoRAs y VAE) y de los ajustes de offload del grafo.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; debe valorarse segun la suma de pesos cargados y la cuantizacion elegida (los grafos referencian variantes fp8, bf16 y fp16).
- Opciones de despliegue: ComfyUI (build reciente) con las extensiones ComfyUI-KJNodes, ComfyUI-TTP tile tools, rgthree-comfy y ComfyUI-LayerStyle; tambien ejecutable en RunningHub mediante las copias enlazadas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo y no se han proporcionado alternativas comparables en la informacion. Como referencia de categoria, los propios grafos dependen de Qwen-Image-Edit 2511 y FLUX (flux-2-klein-9b), pero no se aportan datos comparativos de rendimiento.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre de archivo exacto; si los archivos se renombran o se colocan en otra subcarpeta, los cargadores fallan (de forma silenciosa o ruidosa segun el nodo). Es la causa mas comun de que un grafo correcto no funcione.
- Apilar varios LoRA multiplica su efecto en lugar de mezclarlo; se recomienda cargar un solo movimiento o estilo a la vez.
- Los archivos `merge_segments*.json` son utilidades de segmentos de subtitulos, no grafos de ComfyUI; cargarlos produce un lienzo vacio. Los 16 JSON restantes son variantes o utilidades.
- Los resultados dependen del hardware y de la version de ComfyUI; un grafo que funciona en un build puede fallar en otro sin cambios en el JSON.
- Los modelos referenciados son de terceros y quedan sujetos a sus propias licencias; el repositorio no redistribuye pesos ni reclama autoria sobre ellos.
- No hay datos de sesgos, alucinacion ni cobertura idiomatica del propio repositorio, ya que no es un modelo.
- La model card incluye un enlace de afiliado a una plataforma de API (88API) con divulgacion de comision; no forma parte de la funcionalidad tecnica.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-191-comfyui-workflows
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1DpADznEo2/
- Tutorial en YouTube: https://www.youtube.com/watch?v=9l_xjeI881w
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2027381547103424514?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999224364802048?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072999225673424896?inviteCode=rh-v1111
- Civitai (Klein9B图片放大): https://civitai.com/models/3066029
- Civitai (2511面部交换, ejemplo): https://civitai.com/models/3066030
- Civitai (2511面部交换, repintado): https://civitai.com/models/3066031
- ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-191-comfyui-workflows
- Plataforma API 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
