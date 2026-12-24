# AI-KSK/ksk-video-219-comfyui-workflows

## Resumen

AI-KSK/ksk-video-219-comfyui-workflows es un repositorio de notas y grafos de trabajo para ComfyUI, publicado por el canal AI-KSK dentro del episodio 219 de su serie de tutoriales. No contiene un modelo entrenado ni pesos redistribuidos: aloja cuatro archivos JSON de flujos de trabajo (texto a imagen, imagen a imagen, repintado parcial y ampliado por mosaicos) y cuatro imagenes de portada, con un total de 91 nodos analizados y un tamano de repositorio de 0,0 GB.

Los grafos estan construidos sobre modelos de terceros, en concreto de las familias Qwen-Image, Qwen-Image-Edit y FLUX, tal como declara el autor. El valor del repositorio es la configuracion concreta: el cableado de nodos, los parametros usados y el registro de los ajustes que fallaron durante la grabacion.

Es relevante ahora porque el ecosistema ComfyUI depende de recetas reproducibles para encadenar modelos base, VAE y LoRA sin reescribir el grafo, y este tipo de publicaciones documenta exactamente las dependencias, nombres de archivo y plugins que hacen que un flujo funcione o falle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no distribuye un modelo; los grafos referencian pesos de terceros de las familias Qwen-Image, Qwen-Image-Edit y FLUX) |
| Parametros totales | no disponible (los pesos no se redistribuyen en este repositorio) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (segun metadatos del repositorio) |
| Licencia | other (contenido del repositorio, grafos y notas: Apache-2.0 de AI-KSK; los modelos referenciados se rigen por sus propias condiciones) |
| Formato de pesos | no aplica: el repositorio contiene JSON de flujos de trabajo y PNG; los pesos referenciados son `.safetensors` y `.pth` de terceros que el usuario debe obtener por su cuenta |

Detalle adicional:

| Elemento | Valor |
|---|---|
| ID de repositorio | AI-KSK/ksk-video-219-comfyui-workflows |
| Autor | AI-KSK |
| Pipeline declarado | text-to-image |
| Etiquetas | comfyui, anima, anima-preview-3, text-to-image, inpainting, upscale, anime, en |
| Descargas | 0 |
| Likes | 0 |
| Tamano del repositorio | 0,0 GB |
| Creado | 2026-11-09T12:29:21.000Z |
| Actualizado | 2026-12-18T20:18:41.000Z |
| Archivos de grafo | 4 JSON (91 nodos en total, analizados nodo a nodo) |
| Imagenes de portada | 4 |

## Arquitectura y entrenamiento

El repositorio no entrena ni redistribuye ningun modelo. El autor declara explicitamente que los grafos se apoyan en Qwen-Image (incluidos los modelos Qwen-Image-Edit) y en la familia FLUX como modelos de terceros, y que no reclama autoria sobre sus pesos. Por tanto, no hay arquitectura propia ni datos de entrenamiento, RLHF o DPO que documentar; lo que se distribuye es el cableado y la configuracion.

La composicion de nodos de los cuatro grafos analizados es: `CLIPTextEncode` x10, `SaveImage` x5, `UNETLoader` x5, `CLIPLoader` x5, `VAELoader` x5 y `ClownsharKSampler_Beta` x5, ademas de 2 nodos cargadores de LoRA que permiten cambiar adaptadores sin recablear el grafo. Los pesos se resuelven por nombre de archivo exacto dentro de los grafos.

Detalle de los cuatro grafos:

| Archivo | Nodos |
|---|---|
| `Anima Preview3分块放大.json` (ampliado por mosaicos) | 52 |
| `Anima Preview3图生图.json` (imagen a imagen) | 13 |
| `Anima Preview3局部重绘.json` (repintado parcial) | 16 |
| `Anima Preview3文生图.json` (texto a imagen) | 10 |

Los pesos de terceros que los grafos referencian por nombre son: `4x_NMKD-Siax_200k.pth`, `Gundam_RX78_Flux.safetensors`, `anima-preview3-base.safetensors`, `qwen_3_06b_base.safetensors` y `qwen_image_vae.safetensors`.

## Capacidades

- Generacion de imagen a partir de texto (grafo de texto a imagen, 10 nodos).
- Transformacion de imagen a imagen (grafo de 13 nodos).
- Repintado parcial de imagenes con mascara, es decir, inpainting por region.
- Ampliado y restauracion de detalle mediante un grafo de mosaicos (tiled upscale) de 52 nodos.
- Carga intercambiable de adaptadores LoRA sin recablear el grafo (2 nodos cargadores de LoRA).
- Salida en formato PNG mediante 5 nodos `SaveImage`.
- Flujos publicados como exportaciones originales, con el diseno de nodos tal cual se ejecuto, en lugar de una reconstruccion limpia.
- No hay capacidad de vision, audio, codigo, matematicas, tool calling ni razonamiento multi-paso: el repositorio es exclusivamente de generacion de imagen.
- No hay modo *thinking* ni etiquetas think en la model card.

## Casos de uso

- Texto a imagen en local: cargar el grafo de 10 nodos, apuntar los cargadores a los pesos locales y generar ilustraciones con una semilla fija para reproducir la ejecucion grabada en el episodio.
- Imagen a imagen para variaciones de estilo: usar el grafo de 13 nodos sobre una imagen existente y ajustar el `ClownsharKSampler_Beta` para controlar el grado de intervention respecto al original.
- Retoque de regiones concretas: aplicar el grafo de repintado parcial con mascara para corregir manos, fondos o elementos aislados sin regenerar la imagen completa, lo que reduce el coste de inferencia respecto a una generacion nueva.
- Escalado de ilustraciones anime: el grafo de ampliado por mosaicos de 52 nodos, combinado con `4x_NMKD-Siax_200k.pth`, permite procesar imagenes de alta resolucion por bloques en lugar de necesitar VRAM para el lienzo completo.
- Cambio de adaptadores sin reconstruir el pipeline: los dos cargadores de LoRA permiten alternar estilos o personajes (por ejemplo, el checkpoint `Gundam_RX78_Flux.safetensors`) manteniendo intacto el resto del grafo.
- Replicacion reproducible de tutoriales: al incluir los JSON exactos que se ejecutaron y las imagenes de portada extraidas de esa ejecucion, sirve como referencia para depurar por etapas, reejecutando solo el estadio que falla en lugar de todo el flujo.
- Punto de partida para depurar dependencias: los nombres exactos de los pesos y la lista de plugins permiten verificar un entorno ComfyUI local antes de invertir tiempo en ajustes de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica ademas que no publica mediciones de tiempo de ejecucion, porque la latencia depende de la GPU, la resolucion, el numero de pasos y la configuracion de offload, y cualquier cifra sin esos parametros carece de sentido.

## Requisitos de hardware

- VRAM estimada: no disponible. Depende de los modelos de terceros que se carguen (familias Qwen-Image y FLUX), de la resolucion de trabajo y de las opciones de offload, ninguno de los cuales se documenta con cifras en el repositorio.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible; el grafo de mosaicos sugiere una estrategia de procesamiento por bloques para reducir picos de memoria, pero no se acompana de cifras.
- Opciones de despliegue: ComfyUI (build reciente) como unico entorno soportado. Dependencias declaradas: ComfyUI-TTP tile tools, ComfyUI-Easy-Use y rgthree-comfy. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Alternativa de ejecucion: el autor enlaza cuatro copias ejecutables en RunningHub de los mismos grafos.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo sino una coleccion de grafos para ComfyUI sobre modelos de terceros (Qwen-Image, Qwen-Image-Edit y FLUX), por lo que una comparativa en parametros, contexto o benchmarks no aplica.

| Aspecto | AI-KSK/ksk-video-219-comfyui-workflows | Alternativas |
|---|---|---|
| Naturaleza | Grafos JSON + notas de tutorial para ComfyUI | No disponible |
| Pesos incluidos | No | No disponible |
| Parametros, contexto y licencia del modelo base | No aplica (no distribuido) | No disponible |
| Benchmarks | Ninguno | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay documentacion al respecto en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido de texto generado, pero el riesgo de resultados visuales incorrectos recae en los modelos base de terceros, que no se examinan aqui.
- Limitaciones de idioma: los metadatos declaran unicamente ingles (`en`) como idioma del repositorio.
- La interfaz exacta entre grafos y pesos: los nodos resuelven los archivos por nombre exacto; renombrarlos o ubicarlos en otra subcarpeta rompe los cargadores, de forma silenciosa o con error segun el nodo. Es la causa mas frequente de fallo segun el autor.
- Dependencia de version: un grafo que funciona en un build de ComfyUI puede fallar en otro sin que el JSON cambie, porque los resultados dependen del hardware y de las versiones de los nodos personalizados.
- Restricciones de licencia: el contenido del repositorio (grafos y notas) es Apache-2.0 de AI-KSK, pero los modelos referenciados se rigen por sus propias condiciones y no se redistribuyen. Antes de un uso comercial hay que revisar la licencia de cada peso de terceros por separado.
- La licencia del repositorio en Hugging Face figura como `other`, coherente con la mezcla anterior.
- El repositorio registra 0 descargas y 0 likes, lo que conviene tener en cuenta al evaluar su soporte y mantenimiento.
- Enlaces con fines de afiliacion: el autor incluye un enlace de referido a la plataforma 88API y declara que puede recibir comision por registros o compras.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-219-comfyui-workflows
- Mirro en ModelScope: https://modelscope.cn/models/Sunjian520/ksk-video-219-comfyui-workflows
- Tutorial en Bilibili (chino): https://www.bilibili.com/video/BV1EpDxBcEz4/
- Tutorial en YouTube: https://www.youtube.com/watch?v=L1Y2EPuuhoU
- Copia ejecutable en RunningHub 1: https://www.runninghub.ai/post/2072999126557827072?inviteCode=rh-v1111
- Copia ejecutable en RunningHub 2: https://www.runninghub.ai/post/2072999135651078144?inviteCode=rh-v1111
- Copia ejecutable en RunningHub 3: https://www.runninghub.ai/post/2072999136141811712?inviteCode=rh-v1111
- Copia ejecutable en RunningHub 4: https://www.runninghub.ai/post/2072999136590602240?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/f2b25509534c
- Civitai, Anima Preview3 | Local Redraw & Inpainting Workflow: https://civitai.com/models/2619616
- Civitai, Anima Preview 3: Text-to-Image Illustration (ComfyUI): https://civitai.com/models/3067893
- Plataforma 88API (enlace de afiliacion): https://88api.ai/sign-up?aff=usx3
