# AI-KSK/ksk-video-219-comfyui-workflows

## Resumen

AI-KSK/ksk-video-219-comfyui-workflows no es un modelo de IA en sentido estricto, sino un repositorio de notas tutoriales y flujos de trabajo (workflows) en formato JSON para ComfyUI, asociados a un episodio de video sobre el modelo de difusion Anima Preview 3. El autor, AI-KSK, publica aqui la documentacion escrita que acompana a cuatro grafos de ComfyUI: text-to-image, image-to-image, repintado parcial (inpainting con mascara) y upscale por teselas (tiled upscale). El repositorio no redistribuye pesos del modelo, sino las notas y los parametros concretos de cada grafo.

El modelo subyacente que se documenta es Anima Preview 3, un modelo de difusion texto-a-imagen orientado a ilustracion anime. Segun la model card, el stack se compone de un UNET (`anima-preview3-base.safetensors`), un text encoder basado en Qwen 3 0.6B (`qwen_3_06b_base.safetensors`, cargado con tipo `stable_diffusion`) y un VAE de Qwen Image (`qwen_image_vae.safetensors`). Preview 3 se presenta como una actualizacion del modelo base respecto a Preview 2, manteniendo VAE y text encoder sin cambios.

La relevancia de este repositorio es practica: ofrece valores de referencia verificados (pasos, CFG, denoise, sampler, scheduler, resolucion) para reproducir los cuatro flujos en ComfyUI, lo que resulta util para quien quiera montar un pipeline de generacion e inpainting de ilustracion anime sin partir de cero. El tamano del repositorio es de 0.0 GB, lo que confirma que solo contiene texto y JSON, no pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (UNET) con text encoder Qwen 3 0.6B y VAE Qwen Image; orquestado en ComfyUI |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; el text encoder Qwen 3 0.6B tiene su propia ventana, no especificada en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`); los prompts del tutorial estan en ese idioma |
| Licencia | other (licencia no estandar; consultar terminos del autor) |
| Formato de pesos | no se redistribuyen pesos; la model card referencia `.safetensors` para UNET, text encoder y VAE |

## Arquitectura y entrenamiento

El repositorio documenta un pipeline de difusion latente clasico para generacion de imagenes, ejecutado en ComfyUI. La cadena es: text encoder Qwen 3 0.6B (cargado con tipo `stable_diffusion`) que produce las embeddings del prompt, UNET `anima-preview3-base` que realiza el proceso de denoising en el espacio latente, y VAE `qwen_image_vae` que decodifica el latente a imagen. Segun la model card, Preview 3 actualiza solo el UNET respecto a Preview 2; VAE y text encoder se mantienen identicos.

Los cuatro grafos documentados usan el sampler `linear/euler` con scheduler `beta57` y valores de eta entre 0.35 y 0.5. El text-to-image emplea 30 pasos, CFG 3 y denoise 1 sobre un preset latente de 896x1088 (0.82 MP). El image-to-image usa 30 pasos, CFG 3, denoise 0.73 y un factor de escala de 1.0293. El repintado parcial usa 30 pasos, CFG 3, denoise 1, mascara y el nodo DifferentialDiffusion. El upscale por teselas usa 25 pasos, CFG 2, denoise 0.3, el upscaler `4x_NMKD-Siax_200k` y procesamiento por teselas hasta 4 MP. No se proporcionan datos sobre volumen de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de imagenes texto-a-imagen orientada a ilustracion estilo anime, con preset latente de 896x1088 (0.82 MP).
- Image-to-image con control de denoise (0.73 en el grafo documentado) y factor de escala de 1.0293.
- Repintado parcial (inpainting) mediante mascara y el nodo DifferentialDiffusion.
- Upscale por teselas hasta 4 MP usando el upscaler `4x_NMKD-Siax_200k`, con denoise bajo (0.3) para preservar detalle.
- Parametrizacion fina via ComfyUI: pasos, CFG, denoise, sampler, scheduler y eta ajustables por grafo.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada ni audio; es un modelo generativo de imagen.
- Capacidad multilingue limitada: la model card declara solo ingles para los prompts.

## Casos de uso

- Prototipado de ilustracion anime: usar el grafo text-to-image con 30 pasos, CFG 3 y preset 896x1088 para generar bocetos de personajes de forma reproducible, gracias a los valores fijados en el JSON.
- Refinado de bocetos existentes: el grafo image-to-image con denoise 0.73 permite reestilizar o corregir una imagen de partida manteniendo la composicion, util para iterar sobre arte preliminar.
- Correccion localizada de errores: el grafo de repintado parcial con mascara y DifferentialDiffusion sirve para arreglar manos, ojos o fondos defectuosos sin regenerar la imagen completa.
- Preparacion de assets para impresion o web: el grafo de tiled upscale lleva una imagen de baja resolucion a 4 MP con denoise 0.3, adecuado para ilustraciones que deben verse nitidas a mayor tamano.
- Integracion en un pipeline de produccion de contenido: los cuatro grafos JSON pueden importarse directamente en ComfyUI y encadenarse (text-to-image, luego upscale) para automatizar la generacion de ilustraciones de un catalogo.
- Docencia y reproduccion de resultados: al estar publicados los parametros exactos (sampler, scheduler, CFG, pasos), el repositorio sirve como referencia para talleres o tutoriales sobre ComfyUI y modelos de difusion anime.
- Evaluacion rapida del modelo Anima Preview 3: un equipo puede montar los cuatro grafos y medir calidad y tiempos antes de comprometerse con un despliegue mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta observaciones cualitativas: la calidad se degrada alrededor de 2 MP y el autor recomienda mantenerse por debajo de aproximadamente 1.5 MP; ademas, los artefactos en las manos se atribuyen en parte a un problema de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del UNET, el text encoder Qwen 3 0.6B y el VAE, cuyos tamanos no se detallan.
- GPU recomendadas: no disponible. El text encoder de 0.6B y un VAE de Qwen Image sugieren que el pipeline completo puede caber en GPUs de consumo con VRAM suficiente, pero no hay cifras confirmadas.
- Compatibilidad con GPU de consumo: no confirmada; no se indican modelos concretos (RTX 4090, 3090, etc.).
- Opciones de despliegue: ComfyUI es el entorno documentado; tambien se ofrecen los flujos alojados en RunningHub (text-to-image, image-to-image, partial repaint y tiled upscale) para ejecucion en la nube.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de la misma categoria (por ejemplo, otros modelos de difusion para anime), por lo que no es posible establecer una comparacion rigurosa con parametros, contexto, benchmarks y licencia.

## Limitaciones y advertencias

- Es un modelo en estado preview: la model card advierte que el grafo de repintado parcial es explicitamente experimental y orientado a futuras versiones.
- La calidad se degrada a partir de aproximadamente 2 MP; se recomienda trabajar por debajo de ~1.5 MP.
- Los artefactos en las manos son en parte un problema de entrenamiento del modelo base, no solo del flujo.
- El repositorio no contiene pesos: es documentacion y JSON. Quien quiera ejecutarlo debe obtener el UNET, el text encoder y el VAE por su cuenta.
- Licencia `other`: no es una licencia estandar; es necesario revisar los terminos del autor antes de un uso comercial.
- Idioma declarado solo ingles; no hay evidencia de soporte multilingue en los prompts.
- La model card incluye enlaces de afiliado y de referido (88API, RunningHub) que pueden generar comisiones al autor; no afectan al contenido tecnico pero conviene tenerlos en cuenta.
- No se han publicado benchmarks ni metricas objetivas de calidad, por lo que las afirmaciones de rendimiento son cualitativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-219-comfyui-workflows
- Video en YouTube: https://www.youtube.com/watch?v=L1Y2EPuuhoU
- Video en Bilibili: https://www.bilibili.com/video/BV1EpDxBcEz4/
- Workflow text-to-image en RunningHub: https://www.runninghub.ai/post/2072999136590602240?inviteCode=rh-v1111
- Workflow image-to-image en RunningHub: https://www.runninghub.ai/post/2072999126557827072?inviteCode=rh-v1111
- Workflow partial repaint en RunningHub: https://www.runninghub.ai/post/2072999136141811712?inviteCode=rh-v1111
- Workflow tiled upscale en RunningHub: https://www.runninghub.ai/post/2072999135651078144?inviteCode=rh-v1111
- Mirror en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-219-comfyui-workflows
- Workflow en Civitai (local redraw e inpainting): https://civitai.com/models/2619616
- Workflow en Civitai (text-to-image): https://civitai.com/models/3067893
- Recursos del creador en Quark: https://pan.quark.cn/s/f2b25509534c
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
