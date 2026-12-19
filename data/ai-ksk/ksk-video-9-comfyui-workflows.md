# AI-KSK/ksk-video-9-comfyui-workflows

## Resumen

`AI-KSK/ksk-video-9-comfyui-workflows` no es un modelo de IA generativa, sino un repositorio de flujos de trabajo (workflows) para ComfyUI publicados por el usuario AI-KSK como parte de su serie "Episode 9". Contiene dos grafos JSON exportados con 253 nodos en total que orquestan modelos de terceros de generacion de video: Wan2.1 VACE (rama de control para repintado con pose precisa) y Wan 14B T2V con LoRA FusioniX. El repositorio se distribuye bajo licencia Apache-2.0 y no incluye pesos.

Su relevancia es practica: documenta una configuracion concreta y reproducible de generacion video-a-video condicionada por pose (OpenPose/DWPose), con ensamblado MP4 via VideoHelperSuite y carga de LoRA intercambiables. El tamano del repositorio es de 0.0 GB, lo que confirma que solo contiene grafos y una imagen de portada, no checkpoints. El pipeline declarado en Hugging Face es `video-to-video`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo; es un repositorio de workflows ComfyUI que orquestan modelos Wan2.1 VACE y Wan 14B T2V con LoRA FusioniX |
| Parametros totales | No disponible (los pesos referenciados son de terceros y no se redistribuyen) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Referencias a bf16, fp16 y fp8_e4m3fn en los nombres de los ficheros de pesos que cargan los grafos |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (contenido del repositorio: grafos y notas) |
| Formato de pesos | No aplica; los grafos referencian ficheros `.safetensors`, `.pt` (torchscript) y `.onnx` de terceros por nombre exacto |

## Arquitectura y entrenamiento

El repositorio no entrena ni publica modelos. Los grafos se construyen sobre dos componentes de terceros: SVI (LoRA de continuacion) y VACE (rama de control de Wan2.1). La composicion de nodos de los grafos analizados incluye `INTConstant` (21), `VHS_VideoCombine` (14), `ImageResizeKJ` (13), `LoadImage` (9), `LoadWanVideoT5TextEncoder` (7) y `WanVideoVAELoader` (7), lo que indica un pipeline de carga de texto codificado con UMT5-XXL, VAE Wan 2.1, condicionamiento por imagen/video y ensamblado final en MP4.

Los modelos referenciados por nombre de fichero son: `Wan21_CausVid_14B_T2V_lora_rank32_v2,.safetensors`, `Wan2_1-VACE_module_14B_bf16.safetensors`, `Wan2_1-VACE_module_14B_fp8_e4m3fn.safetensors`, `Wan2_1_VAE_bf16.safetensors`, `WanT2V_MasterModel.safetensors`, `dw-ll_ucoco_384_bs5.torchscript.pt` (DWPose), `sam2.1_hiera_large.safetensors` (SAM 2.1), `umt5-xxl-enc-bf16.safetensors`, `umt5_xxl_fp8_e4m3fn_scaled.safetensors`, `wan2.1_vace_14B_fp16.safetensors`, `wan_2.1_vae_Comfy-Org.safetensors` y `yolox_l.onnx`. Los grafos resuelven estos ficheros por nombre exacto, de modo que renombrarlos o moverlos de subcarpeta rompe los loaders.

## Capacidades

- Generacion de video condicionada por pose (OpenPose/DWPose) mediante la rama de control VACE.
- Repintado enmascarado (masked repaint) sobre video existente.
- Generacion texto-a-video (T2V) con Wan 14B y LoRA FusioniX/CausVid.
- Carga de LoRA mediante nodos dedicados (2 nodos `Load LoRA`), lo que permite intercambiar adaptadores sin recablear el grafo.
- Ensamblado de video MP4 con VideoHelperSuite (`VHS_VideoCombine`) y salida de imagenes PNG.
- Entrada de una o varias imagenes fijas, un video fuente y prompts de texto.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agente: es un pipeline de difusion de video.

## Casos de uso

- Transferencia de movimiento (motion transfer) controlada: cargar un video de referencia y una imagen del sujeto, extraer la pose con DWPose y generar un video del sujeto reproduciendo el movimiento, usando la rama VACE para mantener la precision de la pose.
- Repintado de regiones concretas de un video: aplicar mascaras sobre zonas a modificar y regenerar solo esas areas con VACE, preservando el resto del fotograma.
- Prototipado de video generativo en local: ejecutar los grafos en ComfyUI para evaluar combinaciones de LoRA (FusioniX, CausVid) sin reescribir el pipeline.
- Reproduccion de experimentos: los grafos se conservan tal como se ejecutaron, con sus ajustes originales, lo que permite replicar una corrida fijando la semilla.
- Integracion en flujos de produccion audiovisual: generar clips cortos a partir de imagenes fijas y videos fuente, con salida directa a MP4 lista para revision.
- Base para desarrollo de nodos personalizados: los 253 nodos documentados sirven como referencia de cableado entre `ComfyUI-WanVideoWrapper`, `VideoHelperSuite`, `KJNodes`, `Easy-Use` y `LayerStyle`.
- Ejecucion en la nube sin GPU local: las cuatro copias en RunningHub permiten lanzar los mismos grafos sin instalar dependencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se publica ningun benchmark de tiempo de ejecucion ("No wall-clock benchmark is published with this repository") y que el rendimiento depende de GPU, resolucion, numero de pasos y ajustes de offload.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Los grafos referencian pesos Wan 14B en bf16, fp16 y fp8_e4m3fn, ademas de UMT5-XXL, SAM 2.1 Hiera Large y DWPose; el uso de variantes fp8 reduce el requisito frente a bf16, pero no se publica una cifra concreta.
- GPU recomendadas: no disponible. La model card no especifica modelos de GPU.
- Compatibilidad con GPU de consumo: no disponible; no se indica si cabe en RTX 4090 u otras tarjetas consumer.
- Opciones de despliegue: ComfyUI (build reciente) con los nodos `ComfyUI-WanVideoWrapper`, `ComfyUI-VideoHelperSuite`, `ComfyUI-KJNodes`, `ComfyUI-Easy-Use` y `ComfyUI-LayerStyle`. Tambien hay copias ejecutables en RunningHub.
- Latencia y throughput: no disponibles; dependen de GPU, resolucion, pasos y offload.

## Comparativa con modelos similares

| Aspecto | Este repositorio | Wan2.1 VACE (modelo subyacente) | Wan 14B T2V con LoRA FusioniX |
|---|---|---|---|
| Tipo | Workflows ComfyUI (JSON) | Modelo de video con rama de control | Modelo T2V + adaptador LoRA |
| Parametros | No aplica | 14B (segun nombres de fichero) | 14B (segun nombres de fichero) |
| Contexto | No aplica | No disponible | No disponible |
| Licencia | Apache-2.0 (grafos) | Terminos propios del autor original | Terminos propios del autor original |
| Disponibilidad | Repositorio publico en HF, 0 descargas | Pesos de terceros no redistribuidos aqui | Pesos de terceros no redistribuidos aqui |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre exacto de fichero; renombrarlos o moverlos de carpeta provoca fallos silenciosos o explicitos segun el nodo.
- Los resultados dependen del hardware y de la version de ComfyUI: un grafo que funciona en una build puede fallar en otra sin cambios en el JSON.
- El repositorio no redistribuye pesos; los modelos referenciados son de terceros y estan sujetos a sus propios terminos, que deben revisarse antes de uso comercial.
- No hay datos de benchmarks, latencia ni requisitos de VRAM publicados.
- El repositorio incluye un enlace de afiliado a la plataforma 88API; el autor declara que puede recibir comision por registros.
- El contenido de la model card mezcla documentacion tecnica con promocion de servicios externos (88API, RunningHub, Quark), lo que conviene tener en cuenta al evaluar su neutralidad.
- No se indica soporte multilingue ni idiomas de los prompts; los nombres de los grafos y parte de la documentacion estan en chino.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-9-comfyui-workflows
- Tutorial en Bilibili: https://www.bilibili.com/video/BV1TrMgzyEHW/
- Tutorial en YouTube: https://www.youtube.com/watch?v=6JMqn5pZWVw
- Copia ejecutable en RunningHub 1: https://www.runninghub.ai/post/1932278596193124353?inviteCode=rh-v1111
- Copia ejecutable en RunningHub 2: https://www.runninghub.ai/post/1932353856917635074?inviteCode=rh-v1111
- Copia ejecutable en RunningHub 3: https://www.runninghub.ai/post/2072999739953815552?inviteCode=rh-v1111
- Copia ejecutable en RunningHub 4: https://www.runninghub.ai/post/2072999744454303744?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/39c4fea1e9e1
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
