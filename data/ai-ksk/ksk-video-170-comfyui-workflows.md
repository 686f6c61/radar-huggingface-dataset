# AI-KSK/ksk-video-170-comfyui-workflows

## Resumen

AI-KSK Episode 170 es un repositorio de flujos de trabajo (workflows) para ComfyUI que implementan una tecnica de repintado enmascarado (masked repaint) con recorte y pegado de vuelta (crop/paste-back) sobre el modelo de edicion de imagenes Qwen-Image-Edit 2511. Lo publica AI-KSK, autor de una serie de tutoriales de flujo de trabajo para ComfyUI, y no es un modelo entrenado por el: el repositorio empaqueta dos grafos JSON exportados (54 y 55 nodos), siete imagenes de portada y notas de configuracion, y referencia pesos de terceros que no redistribuye.

El problema que resuelve es practico: editar una region concreta de una imagen de alta resolucion sin degradar el resto del encuadre. El flujo recorta la zona enmascarada, la repinta con Qwen-Image-Edit 2511 condicionado por una imagen de referencia y vuelve a pegar el resultado en la imagen original. El repositorio es relevante ahora porque Qwen-Image-Edit 2511 es una de las ultimas iteraciones del modelo de edicion de imagenes de Qwen (por su nomenclatura, un modelo del ecosistema Qwen de Alibaba), y estos grafos documentan ajustes reales que funcionaron en ejecucion, incluidos los que fallaron.

No se publican datos de arquitectura, parametros, contexto ni entrenamiento del modelo base en la informacion disponible: el repositorio es un paquete de workflows, no una model card de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (los grafos usan modelos Qwen-Image-Edit de terceros, sin especificacion en el repositorio) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se referencian ficheros bf16, fp8 mixed y fp8 scaled de terceros) |
| Idiomas soportados | en |
| Licencia | other (contenido del repositorio: Apache-2.0 segun las notas del autor; los pesos referenciados tienen sus propios terminos) |
| Formato de pesos | no se incluyen pesos; solo grafos JSON de ComfyUI. Los grafos referencian ficheros `.safetensors` de terceros |
| Tipo de artefacto | workflows de ComfyUI en JSON |
| Numero de grafos | 2 (54 y 55 nodos) |
| Nodos por tipo (grafos parseados) | PreviewImage x24, CropWithPadInfo x6, LoadImage x6, Image Comparer (rgthree) x4, QwenEditConfigPreparer x4, PreviewAny x4 |
| Nodos de carga de LoRA | 3 |
| Imagenes de portada | 7 |
| Entradas | imagen(es) fija(s) y prompts de texto |
| Salidas | imagenes PNG |
| Dependencias | ComfyUI, ComfyUI-KJNodes, ComfyUI-TTP tile tools, rgthree-comfy, ComfyUI-LayerStyle |
| Tamano del repositorio | 0.0 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El repositorio no define ni entrena una arquitectura. Los grafos estan construidos sobre Qwen-Image, en concreto la familia Qwen-Image-Edit (mencionada como Qwen-Image-Edit 2511 en el titulo y la model card). El autor indica explicitamente que son modelos de terceros, que no los ha entrenado, que no redistribuye sus pesos y que no reivindica autoria sobre ellos.

La innovacion aportada aqui es de orquestacion de grafo: una cadena que recorta la region enmascarada (`CropWithPadInfo`), la repinta con el modelo de edicion condicionado por una imagen de referencia y una mascara, y vuelve a pegar el resultado en la imagen original. Se anade una etapa dedicada de upscale/restore, tres nodos de carga de LoRA para intercambiar adaptadores sin recablear el grafo, y nodos de comparacion de imagenes para inspeccionar el resultado antes de confirmar. No se documenta informacion sobre datos de entrenamiento, tokens, composicion del dataset ni post-entrenamiento (RLHF/DPO) porque el modelo subyacente queda fuera del ambito del repositorio.

## Capacidades

- Edicion de imagenes por region: repintado enmascarado (masked repaint) sobre una zona delimitada de la imagen de entrada.
- Transferencia de objetos: el ejemplo canonico es la sustitucion de un bolso por un perfume, usando la imagen principal, una imagen de referencia del perfume y una mascara.
- Crop y paste-back: recorte de la region de trabajo, repintado aislado y composicion final sin afectar al resto del encuadre.
- Edicion con referencia: condicionamiento por imagen de referencia (reference-edit) ademas del prompt de texto.
- Etapa de upscale y restauracion integrada en el grafo.
- Carga de adaptadores LoRA sin recablear el grafo (3 nodos loader).
- Edicion de alta resolucion (tag `high-resolution`).
- Inspeccion intermedia: nodos de vista previa y comparador de imagenes para detectar fallos por etapa.
- Salida en imagen PNG.
- Sin capacidades de texto, codigo, audio, video, tool calling ni agentes; el repo solo maneja imagen y prompt de texto.

## Casos de uso

- Retoque publicitario de producto: se parte de una foto con un producto y se sustituye por otro usando imagen de referencia; el crop/paste-back preserva el fondo, la iluminacion y el encuadre del original, que es lo que interesa en catalogo de ecommerce.
- Pruebas de concepto en moda y accesorios: cambiar bolsos, joyeria o relojes sobre modelos ya fotografiados, con un repintado aislado de la zona de la mano o del torso y sin rehacer la sesion completa.
- Prototipado de catalogo ecommerce a escala: un mismo grafo permite iterar variantes de producto (un perfume distinto, otro color de cierre) sobre la misma imagen base, con comparador de imagenes para elegir entre versiones.
- Limpieza de artefactos en fotografias de producto: la etapa de upscale/restore del grafo permite recuperar nitidez en la zona repintada tras el paste-back, que es donde suele notarse la costura.
- Correccion de manos y dedos en fotos de joyeria: el autor recomienda inspeccionar los dedos y la ropa fuera de la mascara; el flujo permite rehacer solo la zona de la mano sin tocar el resto del cuerpo.
- Integracion en pipelines de diseno con LoRA intercambiables: los tres nodos de carga de LoRA permiten cambiar de estilo o de "move" (varias LoRA apiladas multiplican su efecto, segun las notas) sin reescribir el grafo, util para equipos que producen variantes estilisticas de un mismo articulo.
- Ejecucion remota para pruebas rapidas: el repo enlaza cuatro copias ejecutables en RunningHub, de modo que un disenador sin GPU local puede lanzar los mismos grafos desde la web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor explica que no se publica ningun benchmark de tiempo de reloj de pared porque el rendimiento depende de la GPU, la resolucion, el numero de pasos y los ajustes de offload, y que cualquier numero sin esos parametros seria enganoso.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio no distribuye pesos ni publica cifras; los grafos referencian variantes bf16 y fp8 de Qwen-Image-Edit 2511 y un VAE.
- GPU recomendadas: no disponible en el repositorio. La model card indica que el tiempo de ejecucion depende de la GPU, la resolucion, el numero de pasos y el offload, sin concretar modelos.
- Ejecucion en GPU consumer: no especificado por el autor. El hecho de existir copias en RunningHub (plataforma en la nube) sugiere que el flujo se plantea tambien para ejecucion remota.
- Opciones de despliegue: ComfyUI con las extensiones ComfyUI-KJNodes, ComfyUI-TTP tile tools, rgthree-comfy y ComfyUI-LayerStyle. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a estos grafos.
- Latencia y throughput: no disponible; el autor descarta publicar cifras sin parametros.
- Almacenamiento: los pesos referenciados no forman parte del repo (tamano del repo 0.0 GB); deben descargarse aparte y colocarse donde los loader los esperan.

## Comparativa con modelos similares

No hay modelos comparables en la informacion disponible: este repositorio no es un modelo de pesos sino un paquete de workflows de ComfyUI para Qwen-Image-Edit 2511. No se publican datos de rendimiento del modelo subyacente ni de alternativas en la model card, por lo que una comparativa de parametros, contexto, rendimiento o licencia no se puede construir sin inventar datos.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre de fichero exacto; si se renombran o se mueven de subcarpeta, los loader fallan, a veces en silencio y a veces con error visible.
- Apilar varias LoRA multiplica su efecto en lugar de mezclarlo; se recomienda cargar un solo "move" o estilo cada vez.
- Los resultados dependen del hardware y de la version de ComfyUI: un grafo puede funcionar en una build y fallar en otra sin que cambie el JSON.
- Los pesos referenciados (`Qwen-Edit-2511-Lightning-4steps-V1.0-bf16.safetensors`, `Qwen-edit-2511-multiple-angles.safetensors`, `qwen_2.5_vl_7b_fp8_scaled.safetensors`, `qwen_image_edit_2511_bf16.safetensors`, `qwen_image_edit_2511_fp8mixed.safetensors`, `qwen_image_vae.safetensors`) son de terceros y no se redistribuyen; hay que verificar sus terminos de licencia antes de uso comercial.
- El contenido del repositorio se declara Apache-2.0 segun las notas del autor, pero la licencia de la metadata de Hugging Face figura como `other`; conviene comprobar el alcance exacto de cada capa.
- El repo no incluye benchmarks ni cifras de latencia; no hay garantia de rendimiento publicada.
- Solo se declara idioma ingles en la metadata, y hubo reportes de fallos de edicion fuera de la mascara: el autor recomienda inspeccionar los dedos y la ropa fuera de la zona enmascarada, es decir, el paste-back no queda garantizado como perfectamente invisible.
- Sin datos de sesgos del modelo base en la informacion disponible.
- Riesgo de alucinacion visual: al ser un modelo de edicion generativa, el repintado puede inventar detalles coherentes pero falsos en la zona enmascarada (texturas de producto, tipografia de etiquetas, formas de manos); el comparador de imagenes esta pensado precisamente para detectarlo.
- Descargas e interacciones del repo a 0 en el momento de la consulta: no hay evidencia externa de validacion por parte de la comunidad en la plataforma.
- El autor incluye un enlace de afiliado a una plataforma de API; conviene tenerlo presente al seguir las recomendaciones del articulo.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-170-comfyui-workflows
- Mirror en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-170-comfyui-workflows
- Civitai (workflow Qwen-Image-Edit-2511 Crop Repaint and Paste-Back): https://civitai.com/models/3064846
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1SK68BwE33/
- Tutorial en YouTube: https://www.youtube.com/watch?v=nlkrfEaScM0
- Copia ejecutable en RunningHub 1: https://www.runninghub.ai/post/2017885601479004162?inviteCode=rh-v1111
- Copia ejecutable en RunningHub 2: https://www.runninghub.ai/post/2018213964676603905?inviteCode=rh-v1111
- Copia ejecutable en RunningHub 3: https://www.runninghub.ai/post/2072999266295259136?inviteCode=rh-v1111
- Copia ejecutable en RunningHub 4: https://www.runninghub.ai/post/2072999266748243968?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/20c6f6f8d87b
- Plataforma 88API (enlace de afiliado del autor): https://88api.ai/sign-up?aff=usx3
