# AI-KSK/ksk-video-175-comfyui-workflows

## Resumen

`AI-KSK/ksk-video-175-comfyui-workflows` no es un modelo de pesos, sino un repositorio de documentacion asociado al episodio 175 del canal AI-KSK. Contiene el tutorial en ingles y la tabla de parametros de un flujo de trabajo de ComfyUI que combina el modelo de edicion de imagen Qwen-Image-Edit 2511 con el nodo VNCCS Pose Studio, orientado a mantener la consistencia de un personaje mientras se cambia su pose e iluminacion. El repositorio no incluye pesos, ni JSON del grafo, ni portadas: el tamano del repo es de 0,0 GB.

El problema que aborda es concreto: conservar la identidad facial y el vestuario de un personaje al modificar su postura, algo que tradicionalmente exige pasar por herramientas como Blender o Poser. VNCCS Pose Studio integra el maniqui, la pose y la iluminacion dentro de ComfyUI, y el modelo de edicion 2511 recibe tres imagenes generadas por el nodo (el render de la pose, la imagen fuente y el esqueleto detectado) para producir la edicion final.

Es relevante para quien trabaja con pipelines de generacion y edicion de imagen en ComfyUI y busca control preciso de pose sin salir del entorno. No obstante, conviene subrayar que la ficha describe un workflow y su configuracion, no un modelo entrenado por el autor: los pesos referenciados pertenecen a terceros (Qwen-Image-Edit 2511, el codificador de texto Qwen 2.5 VL 7B y los LoRA de VNCCS y Lightning).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio es un workflow de ComfyUI; el modelo subyacente es Qwen-Image-Edit 2511) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos referenciados en bf16 y fp8 (CLIP en fp8 scaled) |
| Idiomas soportados | Ingles (documentacion del repositorio) |
| Licencia | other |
| Formato de pesos | No se distribuyen pesos; el grafo referencia safetensors (`qwen_image_edit_2511_bf16.safetensors`, `qwen_2.5_vl_7b_fp8_scaled.safetensors`, `qwen_image_vae.safetensors`) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Describe un grafo de ComfyUI de 25 nodos que orquesta modelos de terceros. El cargador UNET apunta a `qwen_image_edit_2511_bf16.safetensors`, el cargador CLIP a `qwen_2.5_vl_7b_fp8_scaled.safetensors` con tipo `qwen_image`, y el VAE a `qwen_image_vae.safetensors`. Se aplican dos LoRA con peso 1: `VNCCS_PoseStudioQIE2511_V2.safetensors` y `Qwen-Image-Edit-2511-Lightning-4steps-V1.0-bf16.safetensors`, este ultimo orientado a reducir el numero de pasos de muestreo.

El muestreo usa KSampler con 4 pasos, cfg 1, sampler euler, scheduler simple y denoise 1. El flujo de trabajo consiste en cargar una imagen fuente (con o sin fondo), posar el maniqui, alimentar el nodo de codificacion de texto con el render de la pose, la imagen fuente y el esqueleto detectado, ajustar el tamano de camara al ratio de aspecto de la fuente y decidir si se conserva la iluminacion original. No se dispone de informacion sobre datos de entrenamiento, tokens o tecnicas de alineacion de los modelos subyacentes en la informacion proporcionada.

## Capacidades

- Edicion de imagen con control de pose: genera una nueva postura para un personaje a partir de una imagen fuente y un render de maniqui.
- Consistencia de personaje: mantiene rostro y vestuario entre la imagen original y la editada, segun el autor.
- Control de iluminacion: el nodo inyecta un prompt de iluminacion por defecto, que puede desactivarse para ediciones solo de pose.
- Entrada multimodal de tres imagenes: render de pose, imagen fuente y esqueleto detectado.
- Muestreo acelerado: el LoRA Lightning de 4 pasos permite inferencia con 4 pasos y cfg 1.
- Ajuste de encuadre: el tamano de camara se alinea con el ratio de aspecto de la imagen fuente.
- Procesamiento por lotes de poses: permite generar varias poses desde una misma imagen fuente.
- No se documentan capacidades de tool calling, agentes, audio ni modo de razonamiento.

## Casos de uso

- Ilustracion de personajes: mantener un personaje de comic o juego con identidad fija mientras se generan distintas posturas para una hoja de referencia, usando la imagen fuente como ancla y el maniqui para definir la pose.
- Previsualizacion de vestuario: probar como cae un diseno de ropa sobre un personaje en multiples poses sin rehacer el modelado en 3D, aprovechando la consistencia de vestuario que reporta el autor.
- Storyboard y animatica: producir fotogramas clave de una secuencia con el mismo personaje en poses distintas, encadenando ejecuciones del grafo con el mismo source image.
- Control de iluminacion en escenas: generar variantes del mismo personaje bajo distintas condiciones de luz activando el prompt de iluminacion del nodo, util para explorar direccion de luz antes de un render final.
- Prototipado en estudio de diseno: sustituir el ciclo Blender/Poser por un flujo dentro de ComfyUI para iterar rapido sobre poses, con el coste de mantener un pipeline de difusion local.
- Docencia y divulgacion: el repositorio sirve como material de tutorial con la tabla de parametros del grafo, util para quienes quieren reproducir la configuracion exacta (UNET, CLIP, VAE, LoRA y KSampler).
- Integracion en produccion de contenido: automatizar la generacion de variantes de pose para catalogos o redes sociales, siempre que se respete la limitacion de un unico personaje por ejecucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Los pesos se referencian en bf16 (UNET y LoRA Lightning) y fp8 scaled (CLIP de 7B), lo que sugiere requisitos propios de un pipeline de edicion de imagen de gran tamano, pero no se aportan cifras.
- GPU recomendadas: no disponible. No se indica hardware de referencia en el repositorio.
- Compatibilidad con GPU de consumo: no confirmada. El uso de fp8 en el codificador de texto y bf16 en el UNET sugiere que se necesita una GPU con soporte para esos formatos, pero no se especifica si cabe en tarjetas de consumo.
- Opciones de despliegue: ComfyUI es el entorno objetivo; el grafo se distribuye a traves de la pagina de RunningHub y del lanzamiento del episodio, no como JSON en el repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de pipeline.
- Latencia y throughput: no disponible. El KSampler usa 4 pasos con cfg 1, lo que reduce el coste frente a muestreos largos, pero no se publican tiempos.

## Comparativa con modelos similares

| Aspecto | Este repositorio (workflow Qwen-Image-Edit 2511 + VNCCS) | Alternativa: flujo manual en Blender/Poser | Alternativa: edicion de imagen generica en ComfyUI |
|---|---|---|---|
| Tipo | Workflow documentado, sin pesos | Pipeline 3D manual | Grafo de difusion sin control de pose dedicado |
| Control de pose | Maniqui + esqueleto detectado dentro de ComfyUI | Total, pero fuera del entorno de difusion | Limitado o inexistente |
| Consistencia de personaje | Declarada por el autor para un unico personaje | Alta, basada en malla 3D | Variable segun prompt y modelo |
| Licencia | other (repositorio); pesos de terceros con sus propias licencias | No aplica | Depende del modelo usado |
| Disponibilidad | Tutorial y tabla de parametros; el JSON no esta en el repo | Software de escritorio | Amplia |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Un solo personaje: el grafo esta disenado para consistencia de un personaje, no para multitudes ni escenas con varios sujetos.
- Iluminacion activada por defecto: las ediciones solo de pose requieren desactivar el interruptor de conservar luz.
- Ratio de aspecto restringido: la salida debe seguir el ratio de la imagen fuente, por lo que no se contemplan formatos exoticos.
- Grafo no incluido: el repositorio no contiene el JSON del workflow, los pesos ni las portadas; el grafo se obtiene via el lanzamiento del episodio o la pagina de RunningHub.
- Versionado incierto: el grafo se construyo manualmente contra una version del proyecto que RunningHub aun no habia replicado, por lo que los ejemplos upstream pueden diferir.
- Licencia `other`: no se detallan los terminos exactos; es necesario revisar las licencias de los pesos de terceros (Qwen-Image-Edit 2511, Qwen 2.5 VL, LoRA de VNCCS y Lightning) antes de un uso comercial.
- Enlaces de afiliado y codigos de invitacion: el README incluye un codigo de invitacion de RunningHub y un enlace de afiliado a 88API, con divulgacion de comision; conviene tenerlo en cuenta al evaluar las recomendaciones.
- Riesgo de alucinacion visual: no se documenta; al tratarse de edicion de imagen, pueden aparecer artefactos o perdida de identidad fuera de las condiciones descritas por el autor.
- Idiomas: la documentacion esta solo en ingles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-175-comfyui-workflows
- Tutorial en YouTube: https://www.youtube.com/watch?v=iTMudoGSbBA
- Video original en Bilibili: https://www.bilibili.com/video/BV1iTcwzJEtD
- Pagina del workflow en RunningHub: https://www.runninghub.ai/post/2072999254823837696?inviteCode=rh-v1111
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-175-comfyui-workflows
- Workflow JSON en Civitai: https://civitai.com/models/3064858
- Coleccion de modelos del autor en Quark: https://pan.quark.cn/s/20c6f6f8d87b
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
