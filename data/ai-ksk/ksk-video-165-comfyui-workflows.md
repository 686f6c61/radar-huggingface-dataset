# AI-KSK/ksk-video-165-comfyui-workflows

## Resumen

AI-KSK Episode 165 es un repositorio de flujos de trabajo de ComfyUI publicados por AI-KSK dentro de su serie de episodios sobre generacion de video e imagen con IA. No contiene un modelo entrenado propio: lo que distribuye son grafos JSON listos para ejecutar en ComfyUI, junto con notas y capturas del proceso, que implementan un caso concreto de control de iluminacion en edicion de imagen con IA.

El objeto tecnico del episodio es un flujo de transferencia de luz denominado AnyLight: se renderiza una guia de iluminacion fisica en Blender, se pasa por AnyLight para transferir la luz de una imagen de referencia a una imagen objetivo, se desplaza la fuente de luz hacia la derecha y se vuelve a renderizar para comparar la direccion de las sombras sobre el sujeto. Los grafos se construyen sobre modelos de imagen de terceros de la familia Qwen-Image y Qwen-Image-Edit (version 2511), que el autor no entrena ni redistribuye.

El repositorio tiene interes inmediato para quien necesite reproducir flujos de edicion de imagen controlada por iluminacion en ComfyUI sin tener que rehacer el cableado de nodos: incluye los grafos tal como se ejecutaron, con sus ajustes reales, y documenta explicitamente que configuraciones fallaron. El tamano del repositorio es de 0,0 GB, es decir, solo grafos y notas, sin pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: son grafos de ComfyUI sobre modelos de imagen Qwen-Image y Qwen-Image-Edit (2511) de terceros. Arquitectura de los modelos referenciados: no disponible |
| Parametros totales | No disponible (pesos no redistribuidos en el repositorio) |
| Parametros activos | No aplica / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica al repositorio; los grafos referencian pesos en bf16, fp32, fp8 escalado y Lightning de 8 pasos |
| Idiomas soportados | Ingles y chino (segun las etiquetas del repositorio) |
| Licencia | Apache-2.0 para el contenido del repositorio (grafos y notas); los modelos referenciados tienen sus propias condiciones |
| Formato de pesos | No aplica al repositorio; los grafos cargan archivos `.safetensors` de terceros por nombre exacto |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Su contenido son 16 archivos de flujo de trabajo en JSON, de los cuales 2 fueron analizados nodo a nodo para la documentacion (199 nodos en total), mas 6 imagenes de portada obtenidas de la ejecucion registrada. La composicion de nodos de los grafos analizados incluye 137 nodos de tipo no identificado en la documentacion, 4 notas Markdown, 4 nodos `FluxKontextMultiReferenceLatentMethod`, 4 `TextEncodeQwenImageEditPlus`, 4 `LoraLoaderModelOnly` y 4 `LoadImage`.

Los grafos se apoyan en modelos de imagen de Qwen-Image y Qwen-Image-Edit en su version 2511, que son pesos de terceros que el autor no entrena, no redistribuye y no reclama como propios; lo que anade el repositorio es el cableado, los ajustes y el registro de lo que no funciono. Los archivos de modelo se resuelven por nombre exacto dentro de los grafos: `QIE-2511-AnyLight_.safetensors`, `Qwen-Image-Edit-2511-Lightning-8steps-V1.0-fp32.safetensors`, `qwen-edit-2511-to-material-preview.safetensors`, `qwen_2.5_vl_7b_fp8_scaled.safetensors`, `qwen_image_edit_2511_bf16.safetensors` y `qwen_image_vae.safetensors`.

## Capacidades

- Edicion de imagen condicionada por iluminacion: transferencia de luz desde una imagen de referencia a una imagen objetivo mediante el flujo AnyLight.
- Guia de iluminacion fisica renderizada en Blender como entrada de control, con comparacion de direccion de sombras entre dos renderizados.
- Carga de adaptadores LoRA intercambiables sin recablear el grafo: hay 4 nodos `LoraLoaderModelOnly`.
- Codificacion de texto para edicion de imagen con `TextEncodeQwenImageEditPlus`, con prompts textuales e imagenes como entrada.
- Referencia latente multiple con `FluxKontextMultiReferenceLatentMethod`.
- Generacion de imagenes PNG como salida.
- 2 grafos conservados tal como se exportaron, con el diseno de nodos original y no una reconstruccion limpiada.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni audio.

## Casos de uso

- Control de iluminacion en edicion de imagen: renderizar la guia de luz en Blender y usar AnyLight para transferir la iluminacion de una imagen de referencia a una fotografia o render objetivo; es adecuado porque el flujo esta disenado precisamente para sustituir el muestreo aleatorio de luz por una referencia fisica.
- Consistencia de sombras entre tomas: desplazar la fuente de luz a la derecha en el render de Blender y volver a ejecutar el grafo para comparar la direccion de la sombra sobre el sujeto; util en previsualizacion de escenas o en continuidad visual.
- Revision de pipelines de ComfyUI: los grafos se conservan tal como se ejecutaron, con los ajustes incomodos intactos, lo que sirve como referencia real de configuracion frente a grafos reconstruidos a mano.
- Pruebas de adaptadores de estilo o material: los 4 nodos de carga LoRA permiten cambiar adaptadores sin recablear, util para experimentar con un cambio de estilo o de material cada vez.
- Generacion de material a partir de imagen: el grafo referencia `qwen-edit-2511-to-material-preview.safetensors`, orientado a previsualizacion de materiales.
- Reejecucion selectiva de etapas: al estar los grafos encadenados, se puede volver a lanzar solo la etapa que falla en lugar de repetir todo el render, lo que ahorra tiempo de GPU en iteraciones.
- Reproduccion asistida fuera de local: existe copia ejecutable en RunningHub de los mismos grafos, lo que permite probar el flujo sin montar las dependencias locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no publica ninguna medicion de tiempo de reloj en este repositorio, y que el tiempo de ejecucion depende de la GPU, la resolucion, el numero de pasos y los ajustes de offload, por lo que cualquier cifra sin esos parametros seria inutil.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en el repositorio; depende de los modelos Qwen-Image y Qwen-Image-Edit cargados, la resolucion y los ajustes de offload.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; los grafos referencian pesos en bf16, fp32 y fp8 escalado, ademas de un modelo de 8 pasos (Lightning) que reduce el coste de muestreo.
- Opciones de despliegue: ComfyUI en una build reciente, con las extensiones ComfyUI-KJNodes y ComfyUI-Easy-Use; tambien existe una copia ejecutable en RunningHub.
- Latencia y throughput: no disponible; el autor no publica mediciones de tiempo de reloj.

## Comparativa con modelos similares

| Aspecto | AI-KSK Episode 165 (este repo) | Repositorios de workflows ComfyUI de terceros | Modelos base Qwen-Image-Edit 2511 |
|---|---|---|---|
| Tipo de artefacto | Grafos JSON + notas | Grafos JSON | Pesos del modelo |
| Parametros | No aplica | No aplica | No disponible |
| Contexto | No disponible | No disponible | No disponible |
| Rendimiento medido | No publicado | Habitualmente no publicado | No disponible en esta fuente |
| Licencia | Apache-2.0 (contenido del repo) | Variable | Condiciones del proveedor |
| Disponibilidad | Hugging Face y ModelScope, RunningHub | Variable | Viene referenciado, no redistribuido |

No disponible informacion sobre otros repositorios concretos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre exacto de archivo; si los archivos locales se renombran o se colocan en otra subcarpeta, los cargadores fallan, silenciosa o ruidosamente segun el nodo. Es la causa mas comun de fallo documentada.
- Apilar varios LoRA multiplica su efecto en lugar de mezclarlo; se recomienda cargar un solo movimiento o estilo cada vez.
- `merge_segments*.json` son utilidades de segmentos de subtitulos, no grafos de ComfyUI; cargarlos produce un lienzo vacio.
- Los resultados dependen del hardware y de la version: un grafo que funciona en una build de ComfyUI puede fallar en otra sin cambios en el JSON.
- Los modelos referenciados son de terceros, con sus propias condiciones; el repositorio no redistribuye pesos y no reclama haberlos entrenado.
- No se proporcionan resultados de benchmarks ni mediciones de latencia o throughput, por lo que no se puede estimar el rendimiento en produccion con los datos disponibles.
- El repositorio figura con 0 descargas y 0 likes, y un tamano de 0,0 GB, lo que confirma que no contiene artefactos de modelo.
- La documentacion da por no disponibles la pipeline y los idiomas en los metadatos de Hugging Face, aunque las etiquetas de la model card declaran ingles y chino.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-165-comfyui-workflows
- Copia en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-165-comfyui-workflows
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1drzNBTE8M/
- Tutorial en YouTube: https://www.youtube.com/watch?v=zeD5FLeon9U
- Copia ejecutable en RunningHub (1): https://www.runninghub.ai/post/2014246399210164226?inviteCode=rh-v1111
- Copia ejecutable en RunningHub (2): https://www.runninghub.ai/post/2072999284536287232?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/20c6f6f8d87b
- Plataforma opcional de API (enlace de afiliado, monetizado): https://88api.ai/sign-up?aff=usx3
