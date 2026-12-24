# AI-KSK/ksk-video-241-comfyui-workflows

## Resumen

AI-KSK/ksk-video-241-comfyui-workflows es un repositorio de grafos de ComfyUI publicado por el usuario AI-KSK (episodio 241 de su serie) que empaqueta cuatro flujos de trabajo de generacion y edicion de imagen en anime sobre el modelo base Anima Base 1.0, con control LLLite. No es un modelo de pesos: el repositorio contiene exclusivamente ficheros JSON de grafos y cuatro imagenes de portada, con un tamano de repositorio de 0,0 GB.

Los cuatro grafos cubren texto a imagen con control LLLite y reparacion de cara y manos (37 nodos), imagen a imagen con ControlNet y reparacion de cara y manos (33 nodos), ampliacion por mosaicos en cuatro tiles (27 nodos) e inpaint con mascara (15 nodos), sumando 112 nodos en total. Los grafos se apoyan en modelos de terceros que no se redistribuyen aqui, entre ellos Anima Base 1.0, Qwen-Image/Qwen-Image-Edit, LoRAs especificos de Anima, detectores YOLOv8 para cara y mano, SAM ViT-B y RealESRGAN x4plus anime.

Su relevancia es practica: documenta el cableado exacto, los nombres de fichero esperados y los fallos conocidos de una cadena completa de generacion de imagen anime en local, lo que ahorra depuracion a quien monte el pipeline en ComfyUI. La licencia del repositorio es Apache-2.0 para los grafos y notas, mientras que los pesos referenciados quedan sujetos a sus propias condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo de ComfyUI sobre modelos de difusion de terceros (Anima Base 1.0, Qwen-Image / Qwen-Image-Edit) |
| Parametros totales | no disponible (el repositorio no incluye pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | `other` en la ficha de Hugging Face; el contenido del repositorio (grafos y notas) se declara Apache-2.0 por el autor |
| Formato de pesos | JSON de grafos ComfyUI; los pesos referenciados son `.safetensors` y `.pth`/`.pt` de terceros |

Tabla de ficheros de grafo incluidos:

| Fichero | Nodos |
|---|---|
| `Anima Base分块放大.json` | 27 |
| `Anima Base图生图+CN+修脸+修手.json` | 33 |
| `Anima Base局部重绘.json` | 15 |
| `Anima Base文生图+CN+修脸+修手.json` | 37 |

Pesos referenciados por nombre exacto dentro de los grafos (no redistribuidos):

| Fichero de modelo |
|---|
| `Anima-LLLite/anima-lllite-any-test-like-1-step2000.safetensors` |
| `RealESRGAN_x4plus_anime_6B.pth` |
| `anima-highres-aesthetic-boost.safetensors` |
| `anima-turbo-lora-v0.1.safetensors` |
| `anima_baseV10.safetensors` |
| `bbox/face_yolov8n.pt` |
| `bbox/hand_yolov8s.pt` |
| `qwen_3_06b_base.safetensors` |
| `qwen_image_vae.safetensors` |
| `sam_vit_b_01ec64.pth` |
| `segm/PitHandDetailer-v2-Test-v9c.pt` |
| `waiANIMA_v10（anima3）.safetensors` |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Los grafos se construyen sobre Anima Base 1.0 y sobre modelos de imagen Qwen-Image / Qwen-Image-Edit, todos ellos de terceros, y el autor declara explicitamente que no reclama autoria ni redistribuye pesos. La composicion de nodos de los grafos analizados es: `PreviewImage` x15, `CLIPTextEncode` x8, `UltralyticsDetectorProvider` x6, `ClownsharKSampler_Beta` x5, `UNETLoader` x5 y `LoadImage` x5, entre otros.

La cadena tecnica combina carga de UNET, codificacion de texto con CLIP, muestreo con `ClownsharKSampler_Beta`, control por LLLite, detectores Ultralytics YOLOv8 para localizar cara y mano, segmentacion SAM ViT-B para la mascara del inpaint, y una etapa de reescalado con RealESRGAN. Se incluyen dos nodos de carga de LoRA para intercambiar adaptadores sin recablear el grafo.

## Capacidades

- Generacion de imagen de texto a imagen en dominio anime con prompt de texto y control LLLite.
- Edicion imagen a imagen con ControlNet y reparacion dedicada de cara y manos.
- Ampliacion y restauracion por mosaicos en cuatro tiles.
- Inpaint con mascara (repintado localizado).
- Deteccion y segmentacion de cara y mano mediante YOLOv8 y SAM para dirigir el refinamiento.
- Intercambio de adaptadores LoRA mediante dos nodos de carga sin rehacer el grafo.
- Salida en PNG y nodos de previsualizacion intermedios para inspeccionar cada etapa.
- Soporte multilingue: los grafos estan etiquetados en ingles (`en`); los prompts admiten el idioma que acepten los modelos subyacentes, dato no documentado en la model card.

## Casos de uso

- Generacion de ilustraciones anime desde texto con control estructural: el grafo de texto a imagen integra LLLite y una fase de reparacion de cara y manos, de modo que se obtiene una imagen final sin postproceso manual para piezas de portada o avatares.
- Reescalado de arte anime de baja resolucion: el grafo de cuatro tiles divide la imagen, amplia cada tile con RealESRGAN x4plus anime y recompone, evitando las costuras tipicas de un upscale unico en resoluciones grandes.
- Repintado selectivo de zonas defectuosas: el grafo de inpaint con mascara permite corregir manos, ojos o fondos concretos sin regenerar toda la imagen, lo que reduce coste de computo frente a una nueva generacion.
- Edicion dirigida de bocetos con ControlNet: el grafo de imagen a imagen con ControlNet mantiene la composicion del boceto mientras sustituye estilo y detalles, util en flujos de produccion de ilustracion iterativa.
- Automatizacion de tuberias de personajes consistentes: con dos nodos de carga de LoRA y los adaptadores de Anima referenciados (`anima-highres-aesthetic-boost`, `anima-turbo-lora-v0.1`) se puede cambiar de estilo o de personaje sin recablear el grafo.
- Reproduccion de resultados de referencia: cada JSON se conserva tal cual se ejecuto, con las semillas y ajustes originales, por lo que sirve para replicar exactamente la ejecucion documentada en el episodio.
- Referencia de depuracion en local: la model card documenta que los grafos resuelven pesos por nombre exacto y que fallan si se renombran, algo util como guia de diagnostico cuando un flujo equivalente no arranca.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se publica ningun benchmark de tiempo de reloj y que el rendimiento depende de GPU, resolucion, numero de pasos y configuracion de offload.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio no incluye pesos y no publica cifras de memoria.
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: no disponible, no documentado.
- Opciones de despliegue: ComfyUI (build reciente) con los nodos ComfyUI-TTP tile tools, ComfyUI-Easy-Use y rgthree-comfy; copias ejecutables en RunningHub enlazadas por el autor.
- Latencia y throughput estimados: no disponibles; la model card descarta publicar tiempos sin parametros de ejecucion.
- Dependencias de ejecucion: los 12 ficheros de pesos de terceros listados, colocados en las rutas y con los nombres exactos que esperan los loaders.

## Comparativa con modelos similares

| Alternativa | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AI-KSK/ksk-video-241-comfyui-workflows | no disponible (sin pesos) | no disponible | no disponible | `other` en HF; Apache-2.0 para grafos y notas | Hugging Face, ModelScope, Civitai (3 flujos), RunningHub |
| Anima Base 1.0 (`anima_baseV10.safetensors`) | no disponible | no disponible | no disponible | no disponible | referenciado como peso de terceros, no redistribuido aqui |
| Qwen-Image / Qwen-Image-Edit | no disponible | no disponible | no disponible | no disponible | referenciado como base de los grafos, no redistribuido aqui |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa numerica con otros repositorios de flujos de ComfyUI.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre de fichero exacto: si los ficheros se renombran o se colocan en otra subcarpeta, los loaders fallan de forma silenciosa o ruidosa segun el nodo. Es la causa mas frecuente de fallo.
- Los resultados dependen del hardware y de la version de ComfyUI: un grafo que funciona en una build puede fallar en otra sin cambios en el JSON.
- El repositorio no incluye ni redistribuye pesos; todas las referencias a Anima Base, Qwen-Image, LoRAs, YOLOv8, SAM y RealESRGAN son modelos de terceros sujetos a sus propios terminos.
- La licencia declarada en la ficha de Hugging Face es `other`, mientras que el autor declara Apache-2.0 para los grafos y notas: hay que revisar ambas condiciones antes de un uso comercial.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, sin validacion externa de la comunidad.
- Los grafos cuentan con solo 4 imagenes de portada como evidencia visual; no hay evaluacion cuantitativa de calidad.
- Los nombres de fichero de los grafos estan en chino, lo que puede requerir gestion de codificacion en sistemas que no usen UTF-8.
- Sesgos conocidos y riesgo de alucinacion visual: no documentados en la informacion disponible; al estar orientados a anime, el comportamiento fuera de ese dominio no esta evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-241-comfyui-workflows
- Mirror en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-241-comfyui-workflows
- Civitai (Image-to-Image + ControlNet Face & Hand Repair): https://civitai.com/models/2629463
- Civitai (Local Masked Inpainting): https://civitai.com/models/3067880
- Civitai (Tiled Upscaling and Detail Refinement): https://civitai.com/models/3067926
- Tutorial en Bilibili: https://www.bilibili.com/video/BV1ci5q65EGQ/
- Tutorial en YouTube: https://www.youtube.com/watch?v=FM5dGuTnz8o
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2055109924421685249?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2055109942587215873?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2055116648939565057?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2055118475793838082?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2072998970718461952?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/f2b25509534c
- Plataforma opcional 88API (enlace de afiliado declarado por el autor): https://88api.ai/sign-up?aff=usx3
