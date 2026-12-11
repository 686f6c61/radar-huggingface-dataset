# AI-KSK/ksk-video-241-comfyui-workflows

## Resumen

Este repositorio, publicado por AI-KSK bajo el identificador `AI-KSK/ksk-video-241-comfyui-workflows`, no contiene un modelo de lenguaje ni un modelo generativo entrenado por el autor, sino un paquete de cuatro grafos de ComfyUI para ejecutar el modelo de difusion Anima Base 1.0 orientado a generacion de imagenes de estilo anime. Los flujos cubren text-to-image con control LLLite y reparacion de caras y manos, image-to-image con el mismo postprocesado, upscale por teselas (tiled upscale) y repintado con mascara (masked repaint). El repositorio incluye referencias a los pesos necesarios, pero el tamano del repo es de 0.0 GB, lo que indica que los ficheros de modelo no estan alojados aqui.

La relevancia de este paquete es practica: actua como recetario reproducible para desplegar un pipeline de generacion de anime en ComfyUI, con nodos concretos y nombres de fichero exactos (`anima_baseV10.safetensors`, `qwen_3_06b_base.safetensors`, `qwen_image_vae.safetensors`). Incluye ademas una ruta opcional con el LoRA `anima-turbo-lora-v0.1` que reduce el coste de muestreo a 8-12 pasos con CFG 1.

No se dispone de informacion sobre la arquitectura interna de Anima Base 1.0, su numero de parametros, su contexto ni sus datos de entrenamiento; la model card solo describe los flujos de trabajo y los ficheros auxiliares. Cualquier dato de ese tipo se marca como no disponible en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion para text-to-image; detalles internos no publicados en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los grafos referencian safetensors sin cuantizar) |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | safetensors (referencias: `anima_baseV10.safetensors`, `qwen_3_06b_base.safetensors`, `qwen_image_vae.safetensors`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de Anima Base 1.0 ni su proceso de entrenamiento. Los unicos indicios tecnicos son los ficheros que los grafos esperan cargar: un UNet principal (`anima_baseV10.safetensors`), un text encoder basado en Qwen 3 de 0.6B (`qwen_3_06b_base.safetensors`) y un VAE asociado a Qwen Image (`qwen_image_vae.safetensors`). Esto sugiere un pipeline de difusion latent con encoder de texto tipo Qwen y VAE heredado del ecosistema Qwen Image, pero no se confirma en la informacion disponible.

El repositorio en si no entrena nada: empaqueta cuatro grafos de ComfyUI. El control LLLite se usa como mecanismo de condicionamiento estructural en text-to-image e image-to-image, y el postprocesado de caras y manos depende de un detector Ultralytics y de modelos SAM instalados aparte. La ruta turbo emplea el LoRA `anima-turbo-lora-v0.1` para muestrear en 8-12 pasos con CFG 1, a costa de fidelidad de estilo.

## Capacidades

- Generacion text-to-image de imagenes de estilo anime con condicionamiento LLLite.
- Image-to-image con el mismo postprocesado de reparacion de caras y manos.
- Upscale por teselas (cuatro teselas) con refinado de detalle.
- Repintado con mascara (masked repaint) sobre regiones seleccionadas.
- Reparacion automatica de caras y manos mediante detector Ultralytics + SAM.
- Muestreo acelerado opcional con LoRA turbo (8-12 pasos, CFG 1).
- Nodo de prompt basado en API (`RH_LLMAPI_Pro_Node`), sustituible o eliminable para uso offline.
- Soporte de ejecucion local en ComfyUI o en la plataforma RunningHub.

## Casos de uso

- Produccion de ilustracion anime en local: cargar el grafo text-to-image con LLLite en `ComfyUI/user/default/workflows` y generar imagenes con control estructural, usando la reparacion de caras y manos para reducir artefactos en primer plano.
- Iteracion sobre una imagen existente: emplear el grafo image-to-image para reestilizar o corregir una ilustracion manteniendo la composicion, con el mismo tail de reparacion de caras y manos.
- Reescalado de ilustraciones para impresion o publicacion: usar el grafo de tiled upscale de cuatro teselas para aumentar resolucion sin reentrenar ni cambiar de modelo.
- Edicion localizada: aplicar el grafo de masked repaint para retocar zonas concretas (ropa, fondos, detalles) sin regenerar la imagen completa, asumiendo que es el grafo mas debil segun el autor.
- Prototipado rapido en la nube: ejecutar los cuatro grafos en RunningHub sin montar infraestructura local, util para validar flujos antes de desplegarlos en una maquina propia.
- Evaluacion de pipelines de anime para un equipo: usar los JSON como plantilla reproducible y sustituir el nodo de prompt API por un nodo local para estandarizar el flujo en un entorno controlado.
- Reproduccion de tutoriales: seguir los videos de YouTube y Bilibili con los grafos exactos del autor para aprender el cableado de LLLite, tiled upscale y masked repaint en ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo Anima Base 1.0, cuyos parametros no se publican en la model card.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; el autor no indica requisitos minimos.
- Opciones de despliegue: ComfyUI local (copiando los JSON a `ComfyUI/user/default/workflows`) o la plataforma RunningHub en la nube.
- Dependencias adicionales: detector Ultralytics y modelos SAM para la reparacion de caras y manos; ficheros de modelo en `models/unet`, `models/clip` y `models/vae`.
- Latencia y throughput: no disponibles; la ruta turbo con 8-12 pasos y CFG 1 reduce el coste frente al muestreo estandar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AI-KSK/ksk-video-241-comfyui-workflows (Anima Base 1.0) | Paquete de grafos ComfyUI para difusion text-to-image anime | no disponible | no disponible | other | Hugging Face, ModelScope, Civitai, RunningHub |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con modelos alternativos concretos sin inventar cifras.

## Limitaciones y advertencias

- El repositorio no contiene los pesos del modelo (tamano 0.0 GB); hay que obtenerlos por separado y colocarlos con los nombres exactos que referencian los JSON.
- El grafo de masked repaint es, segun el propio autor, el mas debil del paquete.
- El LoRA turbo sacrifica fidelidad de estilo a cambio de velocidad.
- La reparacion de caras y manos requiere instalar el detector Ultralytics y los modelos SAM; sin ellos el flujo falla o se degrada.
- El nodo de prompt es una llamada a API (`RH_LLMAPI_Pro_Node`); para uso offline hay que reemplazarlo o eliminarlo.
- La licencia es "other": no se especifican terminos de uso comercial, por lo que hay que consultar al autor antes de usarlo en produccion.
- Idioma soportado declarado: solo ingles.
- La model card incluye enlaces de afiliado (RunningHub, 88API) que pueden beneficiar al autor; no afectan al contenido tecnico pero conviene tenerlos en cuenta.
- No hay informacion sobre sesgos, tasas de alucinacion visual ni calidad medida con metricas objetivas.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-241-comfyui-workflows
- ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-241-comfyui-workflows
- Civitai (image-to-image + ControlNet face & hand repair): https://civitai.com/models/2629463
- Civitai (masked inpainting): https://civitai.com/models/3067880
- Civitai (tiled upscaling): https://civitai.com/models/3067926
- RunningHub text-to-image: https://www.runninghub.ai/post/2055109924421685249/?inviteCode=rh-v1111
- RunningHub image-to-image: https://www.runninghub.ai/post/2055116648939565057/?inviteCode=rh-v1111
- RunningHub tiled upscale: https://www.runninghub.ai/post/2055118475793838082/?inviteCode=rh-v1111
- RunningHub masked repaint: https://www.runninghub.ai/post/2055109942587215873/?inviteCode=rh-v1111
- RunningHub (version China continental): https://www.runninghub.cn/post/2055109924421685249/?inviteCode=rh-v1111
- YouTube: https://www.youtube.com/watch?v=FM5dGuTnz8o
- Bilibili: https://www.bilibili.com/video/BV1ci5q65EGQ
- Coleccion Quark del autor: https://pan.quark.cn/s/f2b25509534c
- 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
