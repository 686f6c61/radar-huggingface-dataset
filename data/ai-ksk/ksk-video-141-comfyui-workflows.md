# AI-KSK/ksk-video-141-comfyui-workflows

## Resumen

AI-KSK/ksk-video-141-comfyui-workflows no es un modelo de IA, sino un repositorio de flujos de trabajo (workflows) para ComfyUI publicados por el usuario AI-KSK como parte de su serie "Episode 141". Concretamente, contiene dos grafos en formato JSON orientados a la generación de vídeo largo con personajes digitales (digital human) controlados por audio, empleando la familia LongCat-Video-Avatar junto con nodos de terceros como WanVideoWrapper y VideoHelperSuite.

El repositorio no redistribuye pesos de modelos ni entrena nada: se limita a ensamblar grafos de nodos que referencian por nombre de archivo modelos externos (LongCat-Avatar, LoRA de destilación, VAE de Wan2.1, codificador de texto umt5-xxl, wav2vec2, MelBandRoFormer y un codificador de visión CLIP). Su relevancia radica en que documenta una configuración funcional concreta —incluyendo los ajustes "incómodos" tal como se ejecutaron— para tareas de text-to-video e image-to-video con avatar parlante a 16 fps.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, un tamaño de 0.0 GB y fue creado el 29 de noviembre de 2026 y actualizado el 14 de diciembre de 2026. La licencia declarada en los metadatos de Hugging Face es MIT, aunque la model card indica Apache-2.0 para los contenidos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de workflows ComfyUI; los modelos subyacentes son de terceros) |
| Parametros totales | No disponible (los pesos no se redistribuyen) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los grafos referencian pesos en bf16 y fp16) |
| Idiomas soportados | No disponibles (la model card menciona un tutorial en chino y un modelo wav2vec2-chinese-base) |
| Licencia | MIT en metadatos de HF; la model card declara Apache-2.0 para los grafos y notas |
| Formato de pesos | No aplica (los grafos son JSON; los pesos referenciados son .safetensors de terceros) |

## Arquitectura y entrenamiento

Este repositorio no define una arquitectura de modelo ni un proceso de entrenamiento propio. Lo que contiene son dos grafos de ComfyUI con 198 y 154 nodos respectivamente, que totalizan 352 nodos analizados nodo a nodo. La composición de nodos más frecuente incluye `GetNode` (×132), `Reroute` (×32), `SetNode` (×31), `WanVideoDecode` (×12), `WanVideoLongCatAvatarExtendEmbeds` (×12) y `WanVideoSamplerv2` (×12).

Los grafos referencian por nombre exacto de archivo los siguientes pesos de terceros: `LongCat-Avatar_comfy_bf16.safetensors`, `LongCat_distill_lora_alpha64_bf16.safetensors`, `MelBandRoFormer_comfy/MelBandRoformer_fp16.safetensors`, `Wan2_1_VAE_bf16.safetensors`, `clip_vision_h.safetensors`, `umt5-xxl-enc-bf16.safetensors` y `wav2vec2-chinese-base_fp16.safetensors`. La model card subraya que AI-KSK no entrenó los modelos subyacentes ni redistribuye sus pesos.

Un detalle técnico relevante es la estrategia de extensión de vídeo largo: a 16 fps, una continuación de 93 fotogramas con 13 fotogramas de solapamiento añade cinco segundos de metraje. La model card advierte además de que, en la demo, la ruta solo-texto (text-to-video) degrada antes que la ruta guiada por imagen (image-to-video).

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) mediante uno de los grafos (`LongCat-Video-Avatar数字人文生视频长视频.json`, 154 nodos).
- Generación de vídeo a partir de imagen (image-to-video) mediante el otro grafo (`LongCat-Video-Avatar数字人图生视频长视频.json`, 198 nodos).
- Generación de vídeo largo mediante continuación por segmentos con solapamiento de 13 fotogramas a 16 fps.
- Animación de personajes digitales (digital human) guiada por audio (audio-driven), con soporte para sincronización labial.
- Acepta como entradas una o más imágenes fijas, una pista de audio y prompts de texto.
- Ensamblaje de salida en MP4 mediante el nodo `VHS_VideoCombine` de VideoHelperSuite.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni otras modalidades distintas del vídeo.

## Casos de uso

- Generación de vídeos de avatar parlante para presentaciones corporativas: a partir de una foto fija y una locución grabada, el grafo de image-to-video produce un clip con sincronización labial, útil para vídeos formativos o comunicados internos sin grabar a un presentador real.
- Creación de contenido para redes sociales con personajes virtuales: el flujo permite encadenar segmentos de cinco segundos (93 fotogramas con 13 de solapamiento a 16 fps) para construir piezas más largas a partir de un único retrato y un guion de audio.
- Prototipado de vídeo largo con continuidad de personaje: el nodo `WanVideoLongCatAvatarExtendEmbeds` está pensado para mantener la coherencia del avatar entre segmentos, lo que resulta adecuado para demos de narrativa continua.
- Doblaje o reanimación de material existente: usando la ruta image-to-video con una imagen de referencia y una pista de audio nueva, se puede regenerar la locución de un personaje sin volver a rodar.
- Experimentación e investigación en pipelines de audio-driven video: el repositorio deja los ajustes tal como se ejecutaron, lo que sirve como punto de partida reproducible para comparar configuraciones de muestreo (`WanVideoSamplerv2`) y decodificación (`WanVideoDecode`).
- Integración en flujos ComfyUI existentes: al ser grafos JSON exportados con su disposición original de nodos, se pueden importar en una instalación de ComfyUI con WanVideoWrapper y VideoHelperSuite para reutilizar la cadena completa o solo etapas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se publica ninguna medición de tiempo de ejecución (wall-clock) con el repositorio, y que el rendimiento depende de la GPU, la resolución, el número de pasos y la configuración de offload.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. La model card no publica cifras; depende de la GPU, resolución, pasos y offload.
- GPU recomendadas: no disponible. No se especifican modelos concretos en la información proporcionada.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (build reciente) con las extensiones ComfyUI-WanVideoWrapper, ComfyUI-VideoHelperSuite y ComfyUI-KJNodes. También existen copias ejecutables en RunningHub enlazadas desde la model card.
- Latencia y throughput estimados: no disponible. La model card descarta publicar números sin parámetros de contexto.

## Comparativa con modelos similares

No disponible. Al tratarse de un repositorio de workflows y no de un modelo con pesos propios, no hay una comparativa directa con modelos de la misma categoría en la información proporcionada. Como referencia, los modelos subyacentes que el repositorio invoca son LongCat-Video-Avatar (con su LoRA de destilación), el VAE de Wan2.1, umt5-xxl como codificador de texto, wav2vec2-chinese-base para audio y MelBandRoFormer para separación de audio, pero no se aportan datos comparativos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Los grafos resuelven los pesos por nombre exacto de archivo; si los archivos locales se renombran o se colocan en otra subcarpeta, los loaders fallan (de forma silenciosa o ruidosa según el nodo). La model card señala este como el motivo más común de fallo en un grafo por lo demás correcto.
- Los resultados dependen del hardware y de la versión de ComfyUI: un grafo que funciona en una build puede fallar en otra sin cambios en el JSON.
- La ruta solo-texto (text-to-video) degrada antes que la ruta image-to-video según la demo del autor.
- En vídeos largos hay que comprobar el cierre labial durante las pausas e inspeccionar los segmentos posteriores por si aparece deriva (drift).
- Los pesos referenciados son de terceros y están sujetos a sus propios términos; el repositorio no los redistribuye ni declara haberlos entrenado.
- Posible inconsistencia de licencia: los metadatos de Hugging Face indican MIT, mientras que la model card declara Apache-2.0 para los contenidos del repositorio. Conviene verificar antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de validación por parte de la comunidad.
- La model card incluye un enlace de afiliado a una plataforma de API (88API) con divulgación de comisión; no es un recurso técnico neutral.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/ksk-video-141-comfyui-workflows
- Tutorial en Bilibili (en chino): https://www.bilibili.com/video/BV1H5BsBeEgx/
- Tutorial en YouTube: https://www.youtube.com/watch?v=nga34VtsZuA
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2003091459949699074?inviteCode=rh-v1111
- Copia ejecutable en RunningHub: https://www.runninghub.ai/post/2003091574424764418?inviteCode=rh-v1111
- Plataforma API opcional (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
