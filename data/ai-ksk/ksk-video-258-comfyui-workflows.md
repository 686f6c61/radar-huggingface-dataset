# AI-KSK/ksk-video-258-comfyui-workflows

## Resumen

AI-KSK Episode 258 no es un modelo de IA, sino un repositorio de flujos de trabajo (workflows) para ComfyUI publicados por AI-KSK. Concretamente, contiene dos grafos basados en EverAnimate que extienden el uso de WanAnimate (parte de la familia de modelos de video Wan 2.x) para generar video con consistencia de identidad mas alla de los 20 segundos, empleando memoria latente a lo largo de tres etapas. El problema que aborda es la degradacion de la identidad del sujeto en generaciones de video largas, un fallo habitual en los modelos de animacion de imagen/video existentes.

El repositorio no incluye pesos de modelos: los grafos referencian por nombre de fichero pesos de terceros (Wan 2.2, LoRAs, detectores de pose como YOLO11x-pose, ViTPose, SAM2, VAE y codificadores de texto) que el usuario debe obtener por su cuenta. Los flujos suman 145 nodos en total y producen MP4 mediante VideoHelperSuite.

Es relevante para desarrolladores y creadores que ya trabajan con ComfyUI y quieren un punto de partida reproducible para video largo con identidad estable, aunque el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que puede considerarse material reciente y poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: dos grafos de ComfyUI basados en Wan 2.x (modelos de video) |
| Parametros totales | No disponible (los pesos de terceros referenciados son de modelos de 14B, segun sus nombres de fichero) |
| Parametros activos | No disponible (los pesos referenciados son MoE A14B, segun nomenclatura de fichero) |
| Longitud de contexto | No disponible (en video, el objetivo declarado es superar los 20 segundos de consistencia de identidad) |
| Tipos de cuantizacion | No disponible como especificacion propia; los grafos referencian pesos en bf16, fp16, fp8 (e4m3fn) y scaled |
| Idiomas soportados | en |
| Licencia | other (los contenidos del repo, grafos y notas, se declaran Apache-2.0; los modelos referenciados tienen sus propias licencias) |
| Formato de pesos | Los grafos cargan safetensors, pt/onnx y pt (YOLO); no se redistribuyen pesos |

## Arquitectura y entrenamiento

El repositorio no entrena ni define arquitectura de red neuronal alguna. Los dos grafos (`EverAnimate 长视频一致性生成.json` con 66 nodos y `EverAnimate 长视频一致性编辑.json` con 79 nodos) se construyen sobre Wan 2.x, modelos de video de terceros que AI-KSK no ha entrenado ni redistribuye. La propuesta tecnica es el uso de memoria latente a lo largo de tres etapas para mantener la identidad del sujeto mas alla de los 20 segundos, con nodos `ComfyEverAnimate` (x4), `LoraLoaderModelOnly` (x18), `INTConstant` (x9), `CLIPTextEncode` (x5) y `Reroute` (x19).

En cuanto al soporte de pesos, los grafos referencian ficheros concretos de terceros: `Wan2.2-Fun-A14B-InP-low-noise-HPS2.1.safetensors`, `Wan2.2-Lightning_I2V-A14B-4steps-lora_LOW_fp16.safetensors`, `FastWan_T2V_14B_480p_lora_rank_128_bf16.safetensors`, `Wan21_PusaV1_LoRA_14B_rank512_bf16.safetensors`, `Wan2_2_Animate_14B_fp8_scaled_e4m3fn_KJ_v2_20260511.safetensors`, `WanAnimate_relight_lora_fp16.safetensors`, y checkpoints por etapa (`stage1_480p.safetensors`, `stage2_480p.safetensors`, `stage3_720p_beta.safetensors`). Tambien se usan detectores y estimadores de pose (`yolo11x-pose.pt`, `yolov10m.onnx`, `vitpose-l-wholebody.onnx`, `sdpose_wholebody_fp16.safetensors`, `sam2_hiera_base_plus.safetensors`, `real_person_detection_v0_l_yv11.pt`), el VAE `wan_2.1_vae.safetensors` y el codificador de texto `umt5_xxl_fp8_e4m3fn_scaled.safetensors`.

## Capacidades

- Generacion de video a partir de una o varias imagenes fijas, un video fuente y prompts de texto.
- Mantenimiento de la identidad del sujeto mas alla de los 20 segundos mediante memoria latente en tres etapas.
- Edicion de video con repintado enmascarado (masked repaint).
- Ensamblaje de video MP4 mediante `VHS_VideoCombine` (ComfyUI-VideoHelperSuite).
- Carga de hasta 18 LoRAs con nodos dedicados, lo que permite intercambiar adaptadores sin recablear el grafo.
- Estimacion de pose (YOLO11x-pose, ViTPose wholebody, SDPose, YOLOv10m) y segmentacion (SAM2 Hiera Base+).
- Reproducibilidad parcial mediante semilla en los nodos correspondientes.
- Inspeccion de nodos de vista previa intermedios antes de lanzar renders largos.
- Re-ejecucion selectiva de etapas: los grafos estan encadenados y permiten relanzar solo la etapa que falla.

## Casos de uso

- Creacion de video largo con personaje consistente: a partir de una foto y una secuencia de poses o video de referencia, el flujo mantiene la identidad a traves de tres etapas, util para cortos y contenido de creadores que necesitan continuidad de personaje.
- Edicion de video con repintado enmascarado: sustituir elementos concretos de un video fuente (ropa, fondo, objetos) manteniendo el resto intacto, adecuado para postproduccion ligera.
- Prototipado en ComfyUI: el repositorio sirve como plantilla reproducible para experimentar con cadenas de LoRA de Wan 2.2 sin construir el grafo desde cero.
- Animacion de retratos o fotos para redes sociales: convertir una imagen fija y un video de movimiento en una animacion con pose transferida, usando los detectores de pose incluidos en el grafo.
- Investigacion sobre consistencia temporal: el diseño por etapas con memoria latente permite aislar en que fase se degrada la identidad y comparar configuraciones de LoRA.
- Contenido multilingue con prompts: aunque el idioma declarado es ingles, el codificador de texto (`umt5_xxl`) admite prompts en otros idiomas, aunque el autor no lo garantiza fuera de en.
- Ensamblaje automatizado de clips en MP4: el nodo `VHS_VideoCombine` permite cerrar el pipeline sin salir de ComfyUI, integrable en flujos de produccion de video.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no publica mediciones de tiempo (wall-clock) porque el rendimiento depende de la GPU, la resolucion, el numero de pasos y la configuracion de offload, de modo que cualquier cifra sin esos parametros seria irrelevante. No se aportan tablas comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Los pesos referenciados incluyen variantes de 14B en bf16, fp16 y fp8, lo que sugiere requisitos elevados (mas alla de lo que cabe en GPUs de consumo sin cuantizacion), pero el autor no publica mediciones.
- GPU recomendadas: no disponible. No se indica hardware de referencia ni de las capturas del run.
- Cabe en consumer GPU: no disponible. Con variantes fp8 podria ser viable en GPUs de gama alta de consumo, pero no hay confirmacion del autor.
- Opciones de despliegue: ComfyUI (requerido, build reciente), con extensiones ComfyUI-VideoHelperSuite, ComfyUI-KJNodes, ComfyUI-Easy-Use y ComfyMath/JSON extract nodes. Tambien hay copias ejecutables en RunningHub y espejos en ModelScope y Civitai.
- Latencia y throughput estimados: no disponibles. El autor omite cualquier cifra por depender del entorno.
- Almacenamiento: el repositorio pesa 0.0 GB porque no contiene pesos; el usuario debe descargar los ficheros de terceros listados, algunos de 14B parametros, lo que implica decenas de GB adicionales.

## Comparativa con modelos similares

| Aspecto | AI-KSK Episode 258 (este repo) | Flujos EverAnimate base | Workflows WanAnimate individuales |
|---|---|---|---|
| Naturaleza | Dos grafos ComfyUI con memoria latente en 3 etapas | Grafos de referencia EverAnimate | Grafos de un solo tramo (20 s o menos) |
| Parametros | No disponible (depende de los pesos de Wan 2.x referenciados) | No disponible | No disponible |
| Contexto temporal | Disenado para superar 20 s | No disponible | Limitado a ~20 s en el uso habitual |
| Rendimiento | Sin benchmark publicado | Sin benchmark disponible | Sin benchmark disponible |
| Licencia | Repo Apache-2.0; pesos third-party con sus propios terminos | No disponible | No disponible |
| Disponibilidad | Hugging Face, ModelScope, Civitai, RunningHub | No disponible | No disponible |

No hay mas datos publicados para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo entrenado: el repositorio contiene unicamente grafos y notas; no redistribuye pesos ni reclama autoria sobre WanAnimate ni Wan 2.x.
- Resolucion de pesos por nombre exacto: si un fichero se renombra o se ubica en otra subcarpeta, los loaders fallan, a veces en silencio. Es la causa mas comun de fallo segun el autor.
- El apilamiento de varias LoRAs multiplica su efecto en lugar de mezclarlo; se recomienda cargar un solo movimiento o estilo a la vez.
- Dependencia de hardware y version: un grafo que funciona en una build de ComfyUI puede fallar en otra sin cambios en el JSON.
- Sin datos de rendimiento: no hay tiempos de ejecucion publicados, y las estimaciones dependen de GPU, resolucion, pasos y offload.
- Idioma declarado en ingles: el autor no garantiza calidad fuera de en aunque el codificador de texto admita otros idiomas.
- Licencia "other" a nivel de repo: los grafos y notas son Apache-2.0 segun el autor, pero los pesos referenciados tienen licencias propias que el usuario debe revisar antes de uso comercial.
- Riesgo de alucinacion/artefactos en generacion de video: no se documentan tasas de fallo ni evaluaciones cualitativas sistematicas, solo imagenes de portada del run.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; material poco validado por terceros.
- Enlaces con codigos de afiliado (88API, RunningHub) incluidos por el autor; conviene revisarlos antes de usarlos en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-258-comfyui-workflows
- ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-258-comfyui-workflows
- Civitai (generacion): https://civitai.com/models/3066149
- Civitai (edicion): https://civitai.com/models/3066148
- RunningHub (copia ejecutable 1): https://www.runninghub.ai/post/2063900132327907330?inviteCode=rh-v1111
- RunningHub (copia ejecutable 2): https://www.runninghub.ai/post/2063934460369915905?inviteCode=rh-v1111
- Video tutorial (Bilibili, chino): https://www.bilibili.com/video/BV1oyET6cEqb/
- Video tutorial (YouTube): https://www.youtube.com/watch?v=LYXVVBvu8P0
- Paquete en Quark drive: https://pan.quark.cn/s/f2a5b3c4de5a
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
