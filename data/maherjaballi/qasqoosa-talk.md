# maherjaballi/qasqoosa-talk

## Resumen

qasqoosa-talk no es un modelo único, sino un repositorio agregador publicado por el usuario maherjaballi que empaqueta los pesos necesarios para ejecutar modelos de video generativo de tipo talking-shot (avatar parlante) dentro de ComfyUI. Concretamente, reúne los componentes de Wan 2.2 S2V (speech-to-video) y Wan 2.1 InfiniteTalk, ambos desarrollados por Wan-AI (Alibaba), junto con sus codificadores de texto, VAE, codificadores de audio y LoRAs de aceleración. Los archivos son copias sin modificar de pesos ya publicados; el autor original de cada uno se indica en la model card.

El paquete resuelve un problema práctico de despliegue: la instalación manual de un pipeline de talking-head en ComfyUI requiere descargar entre diez y doce ficheros dispersos en varios repositorios (Comfy-Org, Kijai, lightx2v, MeiGen-AI), con nombres y rutas concretas que deben respetarse. Este repositorio entrega esa estructura de carpetas ya montada, con sumas sha256 verificables, y un total de 49,5 GB.

Es relevante para quien quiera montar un flujo de generación de video con sincronización labial y movimiento de cabeza a partir de una imagen y una pista de audio, sin tener que reconstruir manualmente el grafo de dependencias. No contiene pesos entrenados por el autor del repo ni código de inferencia propio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | difusión para video (Wan 2.2 S2V y Wan 2.1 I2V + InfiniteTalk), con codificador de texto UMT5-XXL, VAE de video y codificadores de audio wav2vec2 |
| Parámetros totales | 14B en los modelos de difusión (Wan 2.2 S2V-14B y Wan 2.1 I2V-14B); UMT5-XXL como codificador de texto; no se especifican parámetros del resto de componentes |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (aplica a modelos de difusión de video, no a contexto textual) |
| Tipos de cuantización | fp8 e4m3fn escalada (unet y text encoder), fp16 (VAE, codificadores de audio, parches y LoRAs), bf16 (VAE y LoRA de destilación) |
| Idiomas soportados | no disponible (los codificadores de audio incluidos son inglés y chino) |
| Licencia | Apache-2.0 y MIT según el fichero (el repo declara `other` con nombre `apache-2.0-and-mit`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo; agrega pesos de terceros. El componente principal es Wan 2.2 S2V-14B, un modelo de difusión para video de 14 000 millones de parámetros que genera un clip de un hablante a partir de una imagen de referencia y una señal de audio, en cuantización fp8 escalada (16,395 GB). Se complementa con Wan 2.1 I2V-14B-480p en fp8 (16,643 GB) y con el parche InfiniteTalk (`wan2.1_infiniteTalk_single_fp16.safetensors`, 5,125 GB), que habilita generación de talking-shot de duración extendida sobre la base de Wan 2.1.

El pipeline se completa con el codificador de texto UMT5-XXL en fp8 (6,736 GB), dos VAE (Wan 2.1 VAE en fp8 y en bf16, 0,254 GB cada uno), CLIP ViT-H/14 para visión (1,264 GB), dos codificadores de audio wav2vec2 (uno inglés en fp16, 0,631 GB, y uno chino base en fp16, 0,190 GB) y dos LoRAs de destilación de pasos de lightx2v: una de 4 pasos para T2V de alto ruido (1,227 GB) y una de destilación de CFG y pasos para I2V 480p (0,738 GB). Estas LoRAs permiten reducir el número de pasos de muestreo, lo que baja la latencia de inferencia de forma notable a costa de cierta calidad.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens o el proceso de alineación de los modelos originales dentro de la información proporcionada; esos detalles corresponden a las model cards de Wan-AI y MeiGen-AI, no a este repositorio.

## Capacidades

- Generación de video de un hablante a partir de una imagen y una pista de audio (Wan 2.2 S2V).
- Sincronización labial con el audio de entrada mediante el codificador wav2vec2 y el parche InfiniteTalk.
- Generación de talking-shot de duración extendida con InfiniteTalk sobre la base I2V de Wan 2.1.
- Generación de video imagen-a-video a 480p con Wan 2.1 I2V-14B.
- Aceleración por destilación: LoRAs de 4 pasos y de CFG distill para reducir el coste de muestreo.
- Soporte de audio en inglés (wav2vec2 large english) y en chino (chinese-wav2vec2-base).
- Integración nativa con ComfyUI mediante la estructura de carpetas `clip/`, `vae/`, `unet/`, `loras/`, `audio_encoders/`, `clip_vision/` y `model_patches/`.
- No incluye tool calling, razonamiento multi-paso ni generación de texto: es un pipeline de difusión de video, no un LLM.

## Casos de uso

- Creación de avatares parlantes para vídeo corporativo: se parte de un retrato fijo y una locución grabada, y Wan 2.2 S2V genera el clip con sincronización labial, útil para formación interna o comunicados sin rodaje.
- Doblaje y localización de contenido: dado un vídeo de un ponente y una pista de audio traducida, InfiniteTalk permite regenerar el movimiento facial sobre la base I2V para adaptar el material a otro idioma.
- Prototipado rápido en ComfyUI: al estar los pesos ya organizados en las carpetas que espera ComfyUI, un equipo puede cargar el grafo de talking-head sin resolver manualmente rutas y nombres de fichero.
- Generación de contenido para redes sociales: clips cortos de un personaje virtual con voz sintetizada, usando la LoRA de 4 pasos para reducir el tiempo de muestreo en GPUs de gama alta de consumo.
- Pruebas de concepto de presentadores virtuales: evaluación de la calidad de sincronización labial y del realismo del movimiento de cabeza antes de invertir en un pipeline propio.
- Investigación en generación de video condicionada por audio: el repositorio sirve como punto de partida reproducible (con sha256 verificables) para comparar Wan 2.2 S2V frente a InfiniteTalk sobre Wan 2.1.
- Automatización de contenido multilingüe: combinando el codificador de audio inglés y el chino incluidos, se pueden generar variantes del mismo hablante para audiencias en ambos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: los dos UNet de 14B en fp8 ocupan 16,4 GB y 16,6 GB respectivamente; el codificador de texto UMT5-XXL en fp8 añade 6,7 GB. Un pipeline que cargue UNet + text encoder + VAE + codificador de audio en fp16 requiere del orden de 24-30 GB de VRAM; con descarga secuencial de componentes puede ajustarse algo, pero no se dispone de cifras oficiales.
- GPU recomendadas: A100 40/80 GB, H100, RTX 6000 Ada o RTX 4090 (24 GB) para los componentes por separado. Para ejecutar el flujo completo con comodidad se recomienda 40 GB o más.
- GPU de consumo: cabe en RTX 4090 (24 GB) si se carga el UNet en fp8 y se gestionan los componentes por etapas; en GPUs de 16 GB o menos es probable que requiera offloading a RAM del sistema.
- Almacenamiento: 49,5 GB solo para los pesos, más el espacio de trabajo de ComfyUI y los clips generados.
- Opciones de despliegue: ComfyUI es el entorno previsto (etiqueta `comfyui` y estructura de carpetas específica). No se documentan otros runners en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qasqoosa-talk (este repo) | agregador de pesos Wan 2.2 S2V + Wan 2.1 InfiniteTalk para ComfyUI | 14B por UNet | video 480p, duración extendida con InfiniteTalk | Apache-2.0 y MIT por fichero | Hugging Face, 49,5 GB |
| Wan-AI/Wan2.2-S2V-14B | modelo original de difusión speech-to-video | 14B | video, resolución según configuración | Apache-2.0 | Hugging Face (repo oficial) |
| MeiGen-AI/InfiniteTalk | parche de talking-shot de duración extendida sobre Wan 2.1 | no disponible | video de duración extendida | Apache-2.0 | Hugging Face |
| Comfy-Org/Wan_2.2_ComfyUI_Repackaged | repack oficial de pesos para ComfyUI | 14B | video | Apache-2.0 | Hugging Face |

La diferencia frente a los repositorios originales es de empaquetado, no de modelo: este repo combina en una sola descarga componentes que de otro modo habría que reunir de cuatro o cinco repositorios distintos.

## Limitaciones y advertencias

- No es un modelo entrenado por el autor: cualquier problema de calidad, sesgo o comportamiento proviene de los pesos originales de Wan-AI, MeiGen-AI, lightx2v y los codificadores de audio de terceros.
- La licencia del repositorio se declara como `other` con nombre `apache-2.0-and-mit`; conviene revisar fichero a fichero (`LICENSE-APACHE-2.0.txt` y `LICENSE-MIT.txt`) antes de un uso comercial, ya que la mezcla de licencias puede afectar a la redistribución.
- Los codificadores de audio incluidos cubren inglés y chino; no hay evidencia de soporte para castellano en la información disponible, lo que limita la sincronización labial en español sin un codificador adicional.
- Riesgo de artefactos típicos de los modelos de difusión de video: parpadeo temporal, desalineación labial en fonemas rápidos y deriva de identidad en clips largos, especialmente con InfiniteTalk.
- El uso de LoRAs de destilación de pasos reduce la calidad frente al muestreo completo; conviene validar la salida antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni verificación externa más allá de los sha256 incluidos.
- Requiere ComfyUI y una GPU con VRAM considerable; no es apto para entornos sin GPU dedicada.
- No se especifican limitaciones de idioma, sesgos demográficos ni políticas de uso responsable más allá de las de los modelos originales, que no se detallan en la información proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/maherjaballi/qasqoosa-talk
- Licencia Apache-2.0: https://huggingface.co/maherjaballi/qasqoosa-talk/blob/main/LICENSE-APACHE-2.0.txt
- Comfy-Org/Wan_2.1_ComfyUI_repackaged: https://huggingface.co/Comfy-Org/Wan_2.1_ComfyUI_repackaged
- Comfy-Org/Wan_2.2_ComfyUI_Repackaged: https://huggingface.co/Comfy-Org/Wan_2.2_ComfyUI_Repackaged
- Kijai/WanVideo_comfy_fp8_scaled: https://huggingface.co/Kijai/WanVideo_comfy_fp8_scaled
- Kijai/WanVideo_comfy: https://huggingface.co/Kijai/WanVideo_comfy
- Kijai/wav2vec2_safetensors: https://huggingface.co/Kijai/wav2vec2_safetensors
- lightx2v/Wan2.2-Lightning: https://huggingface.co/lightx2v/Wan2.2-Lightning
- lightx2v/Wan2.1-I2V-14B-480P-StepDistill-CfgDistill-Lightx2v: https://huggingface.co/lightx2v/Wan2.1-I2V-14B-480P-StepDistill-CfgDistill-Lightx2v
- MeiGen-AI/InfiniteTalk: https://huggingface.co/MeiGen-AI/InfiniteTalk
- jonatasgrosman/wav2vec2-large-xlsr-53-english: https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-english
- TencentGameMate/chinese-wav2vec2-base: https://huggingface.co/TencentGameMate/chinese-wav2vec2-base
- laion/CLIP-ViT-H-14-laion2B-s32B-b79K: https://huggingface.co/laion/CLIP-ViT-H-14-laion2B-s32B-b79K
