# AI-KSK/ksk-video-152-comfyui-workflows

## Resumen

AI-KSK/ksk-video-152-comfyui-workflows no es un modelo de IA en sentido estricto, sino un repositorio de flujos de trabajo (workflows) para ComfyUI publicado por el usuario AI-KSK como parte de su serie divulgativa "Episode 152". El paquete contiene 18 archivos JSON de grafos de nodos, de los cuales 3 han sido parseados nodo a nodo (265 nodos en total), junto con 2 imagenes de portada extraidas de una ejecucion real. El objetivo declarado es montar un pipeline de generacion de video a partir de imagenes de storyboard (fotogramas clave) usando modelos de terceros como Wan 2.x, Qwen-Image-Edit y LoRAs de continuacion SVI.

El repositorio no entrena ni redistribuye pesos: los grafos referencian por nombre de archivo modelos externos (Wan2.2 I2V 14B en variantes HIGH/LOW noise, Qwen-Image-Edit-2511, Qwen2.5-VL-7B, VAE y codificador de texto UMT5-XXL) que el usuario debe descargar por su cuenta. Lo que aporta el proyecto es el cableado entre nodos, los ajustes concretos y las notas sobre fallos observados, con licencia Apache-2.0 sobre los grafos y las notas.

Es relevante ahora porque documenta un patron de "loop sin costuras" con un numero impar de imagenes de storyboard en el que cada segmento Wan comparte un fotograma extremo con el siguiente y se recorta el fotograma solapado al combinar, una tecnica practica para generar videos largos a partir de imagenes fijas con modelos I2V de 14B. El titulo original en chino menciona tambien LTXVideo 2.0 como proximo lanzamiento open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de workflows ComfyUI, no un modelo) |
| Parametros totales | No disponible (los modelos referenciados son de terceros: Wan2.2 I2V 14B, Qwen-Image-Edit, Qwen2.5-VL-7B) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica al repo; los grafos referencian pesos en bf16, fp16, fp8 (e4m3fn) y fp8 scaled |
| Idiomas soportados | Ingles y chino (segun metadatos del repo); los prompts de los grafos no estan documentados |
| Licencia | Apache-2.0 (contenido del repo: grafos y notas); los pesos referenciados tienen sus propias licencias |
| Formato de pesos | No aplica (el repo contiene JSON de ComfyUI e imagenes PNG; los pesos referenciados son safetensors) |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura de red neuronal propia. Los grafos de ComfyUI orquestan modelos de terceros: Wan 2.x para generacion de video imagen-a-video (variantes I2V 14B high noise y low noise), Qwen-Image-Edit-2511 para edicion de imagen, Qwen2.5-VL-7B como modelo de vision-lenguaje para interpretar storyboards, UMT5-XXL como codificador de texto y VAE de Wan 2.1 y Qwen-Image. Sobre esos modelos se cargan 11 nodos `LoraLoaderModelOnly` que permiten intercambiar adaptadores (SVI continuation LoRAs, LoRAs de estilo, Pusa, lightx2v, next-scene) sin recablear el grafo.

La composicion de nodos de los grafos parseados es: 162 nodos de tipo no identificado (`?`), 11 `LoraLoaderModelOnly`, 5 `UNETLoader`, 4 `LoadImage`, 4 `PreviewImage` y 4 `VHS_VideoCombine`. El montaje final de video en MP4 se hace mediante VideoHelperSuite. No hay datos de entrenamiento, dataset, RLHF ni DPO porque el autor no entrena modelos; el valor tecnico esta en la topologia del grafo y en la logica de solapamiento de segmentos: se prepara un numero impar de imagenes de storyboard, cada segmento Wan comparte un fotograma extremo con el vecino, se omite la union en el primer segmento y se recorta el fotograma solapado al concatenar los siguientes.

## Capacidades

- Generacion de video a partir de imagenes fijas (image-to-video) mediante modelos Wan 2.2 I2V de 14B en pareja high noise / low noise.
- Edicion de imagen guiada por texto con Qwen-Image-Edit-2511 (variante Lightning de 4 pasos en bf16).
- Interpretacion de storyboards e imagenes con Qwen2.5-VL-7B (fp8 scaled) para extraer descripciones o prompts.
- Generacion de segmentos de video encadenados con solapamiento de un fotograma para producir clips largos sin cortes visibles.
- Carga y conmutacion de LoRAs sin recablear el grafo (11 nodos `LoraLoaderModelOnly`).
- Montaje de video MP4 con VideoHelperSuite (`VHS_VideoCombine`) y previsualizacion de imagenes intermedias.
- Utilidades de segmentacion de subtitulos a partir de SRT (`source_segments_from_srt.json`, 162 nodos) y utilidades `merge_segments*.json`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, audio ni thinking mode.

## Casos de uso

- Generacion de videos largos a partir de storyboards: se prepara un numero impar de imagenes clave en el flujo `2511分镜.json` (29 nodos) y se encadenan segmentos Wan 2.2 I2V compartiendo fotograma extremo; al combinar se recorta el fotograma solapado para evitar duplicados. Es adecuado porque el repo documenta explicitamente esta logica de solapamiento.
- Prototipado de anuncios o piezas cortas: se editan primero las imagenes con Qwen-Image-Edit-2511 (4 pasos, bf16) y despues se animan con Wan 2.2 I2V; el flujo `Wan2.2 3图首尾帧循环.json` (74 nodos) implementa el bucle de tres imagenes con primer y ultimo fotograma.
- Segmentacion automatica de guiones a partir de subtitulos: `source_segments_from_srt.json` (162 nodos) procesa un SRT y genera segmentos; util para preparar prompts por escena antes de renderizar.
- Iteracion rapida en local con ComfyUI: los grafos incluyen nodos `PreviewImage` para inspeccionar resultados intermedios antes de lanzar un render largo, lo que reduce el coste de reintentos.
- Reproduccion de una ejecucion concreta: el repo conserva los grafos tal como se ejecutaron (3 grafos exportados sin limpiar) y 2 imagenes de portada que son fotogramas reales de la ejecucion, lo que permite reproducir ajustes fijando la semilla.
- Integracion en pipelines de produccion de video con LoRAs intercambiables: al tener 11 nodos `LoraLoaderModelOnly`, se pueden sustituir adaptadores de estilo o continuacion (SVI, Pusa, lightx2v, next-scene) sin tocar el cableado, util para variantes por cliente o por plano.
- Ejecucion en la nube sin instalacion local: el autor enlaza 4 copias ejecutables en RunningHub del mismo build, utiles para probar el flujo antes de montar el entorno local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El propio repositorio indica que no publica benchmark de tiempo de reloj ("No wall-clock benchmark is published with this repository") y que el rendimiento depende de GPU, resolucion, numero de pasos y ajustes de offload.

## Requisitos de hardware

- VRAM estimada: no disponible en el repositorio. Los grafos referencian pesos Wan2.2 I2V 14B en fp16 (high noise y low noise), Qwen-Image-Edit-2511 en bf16, Qwen2.5-VL-7B en fp8 scaled y UMT5-XXL en fp8 e4m3fn; el autor no publica cifras de VRAM.
- GPU recomendadas: no disponible. El repositorio no especifica modelos de GPU; menciona que el rendimiento depende de la GPU, resolucion, pasos y offload.
- Cabe en GPU consumer: no disponible; no se documenta si los grafos caben en RTX 4090 u otras consumer.
- Opciones de despliegue: ComfyUI (build reciente) con los nodos ComfyUI-VideoHelperSuite, ComfyUI-KJNodes, ComfyUI-Easy-Use, rgthree-comfy y ComfyUI-LayerStyle. Tambien hay 4 copias ejecutables en RunningHub.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo sino un conjunto de workflows de ComfyUI; no se han publicado comparativas con otros repositorios de workflows en la informacion disponible.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre de archivo exacto; si se renombran o se colocan en otra subcarpeta, los loaders fallan (de forma silenciosa o ruidosa segun el nodo). Es la causa mas comun de fallo segun el autor.
- Apilar varios LoRAs multiplica su efecto en lugar de mezclarlo; el autor recomienda cargar un solo movimiento o estilo a la vez.
- Los archivos `merge_segments*.json` son utilidades de segmentacion de subtitulos, no grafos de ComfyUI; cargarlos produce un lienzo vacio.
- Los resultados dependen del hardware y de la version de ComfyUI; un grafo que funciona en un build puede fallar en otro sin cambios en el JSON.
- Los modelos referenciados son de terceros y no se redistribuyen; sus licencias y condiciones de uso son independientes de la Apache-2.0 del repositorio.
- No hay datos de sesgos, alucinacion, limites de contexto ni idiomas mas alla de los metadatos (en, zh).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0.0 GB; no hay evidencia de uso en produccion.
- El titulo original menciona LTXVideo 2.0 como proximo lanzamiento open source, pero no se aporta informacion tecnica sobre ese modelo.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-152-comfyui-workflows
- Bilibili walkthrough (chino): https://www.bilibili.com/video/BV1Hci4BPERj/
- YouTube walkthrough: https://www.youtube.com/watch?v=EE5IelYpw_Q
- RunningHub copia ejecutable 1: https://www.runninghub.ai/post/2007695996830097409?inviteCode=rh-v1111
- RunningHub copia ejecutable 2: https://www.runninghub.ai/post/2007869415899013122?inviteCode=rh-v1111
- RunningHub copia ejecutable 3: enlace truncado en la model card (no disponible completo)
- RunningHub copia ejecutable 4: no disponible en la informacion proporcionada
