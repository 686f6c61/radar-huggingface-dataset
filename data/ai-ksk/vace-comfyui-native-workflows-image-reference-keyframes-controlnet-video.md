# AI-KSK/vace-comfyui-native-workflows-image-reference-keyframes-controlnet-video

## Resumen

Este repositorio no contiene un modelo de IA entrenado, sino un conjunto de siete flujos de trabajo (workflows) nativos de ComfyUI para el modelo de generación de vídeo Wan2.1 VACE 14B, publicados por el creador AI-KSK (AIKSK) como parte de su "Episode 1". Los archivos son JSON que definen grafos de nodos de ComfyUI, no pesos de modelo; el repo ocupa 0.0 GB y no incluye ningún tensor. Su relevancia radica en que documenta configuraciones reproducibles para tareas de vídeo controlado (referencia de imagen, primer y último fotograma, ControlNet, edición y extensión de vídeo) sobre los pesos oficiales de Wan2.1 VACE.

El modelo subyacente es Wan2.1 VACE 14B, un modelo de difusión de vídeo de 14 000 millones de parámetros desarrollado por Alibaba Wan (publicado bajo licencia Apache-2.0). VACE es una variante de control todo-en-uno que unifica generación y edición de vídeo mediante referencias de imagen, máscaras y señales de control. Los workflows de este repo utilizan los pesos reempaquetados por Comfy-Org y un LoRA de aceleración CausVid para reducir el número de pasos de muestreo.

El valor práctico del repositorio es la reproducibilidad: cada JSON incluye hash SHA-256, número de nodos y tamaño exacto, además de enlaces a versiones en Civitai y a demos alojadas en RunningHub. Está dirigido a usuarios de ComfyUI que quieran ejecutar VACE de forma nativa sin depender de nodos personalizados propietarios, aunque requiere instalar varios paquetes de nodos de la comunidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (el repo contiene workflows JSON, no pesos; el modelo subyacente Wan2.1 VACE 14B es un modelo de difusión de vídeo, arquitectura exacta no detallada en la información) |
| Parámetros totales | 14B (modelo subyacente Wan2.1 VACE) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FP16 (pesos oficiales `wan2.1_vace_14B_fp16.safetensors`); el text encoder se distribuye en FP8 (`umt5_xxl_fp8_e4m3fn_scaled.safetensors`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (los pesos se descargan por separado); los archivos de este repo son JSON de workflows de ComfyUI |

## Arquitectura y entrenamiento

El repositorio en sí no entrena ni distribuye un modelo: contiene siete archivos JSON que describen grafos de nodos de ComfyUI. Cada workflow encadena nodos nativos (`WanVaceToVideo`, `TrimVideoLatent`, `UNETLoader`, `CLIPLoader`, `VAELoader`, `ModelSamplingSD3`, `KSampler`) con nodos de la comunidad de KJNodes, VideoHelperSuite y WanVideoWrapper. Las tareas cubiertas son: referencia de imagen única, referencia de imagen doble, ControlNet más referencia, primer y último fotograma, edición por referencia, extensión y outpainting de vídeo, y texto-a-vídeo.

El modelo subyacente, Wan2.1 VACE 14B, es un modelo de difusión para vídeo que emplea un VAE de vídeo (`wan_2.1_vae`) y un text encoder UMT5-XXL. Los workflows incorporan un LoRA de aceleración CausVid (`Wan21_CausVid_14B_T2V_lora_rank32`) que reduce los pasos de muestreo necesarios, y utilizan Florence-2 (variantes PromptGen v2.0 y Flux-Large) para captioning y detección, y SAM2.1 Hiera Large para matting en los flujos de referencia doble y edición. No se detallan en la información proporcionada los datos de entrenamiento, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) mediante el workflow de 19 nodos.
- Generación de vídeo condicionada por una imagen de referencia (single image reference).
- Generación condicionada por dos imágenes de referencia (dual image reference), con matting vía SAM2.1.
- Control estructural mediante ControlNet combinado con referencia de imagen.
- Interpolación y control entre primer y último fotograma (first-and-last-frame).
- Edición de vídeo por referencia (reference video editing).
- Extensión de vídeo y outpainting (video outpainting & extension).
- Captioning automático de imágenes y detección de objetos mediante Florence-2.
- Segmentación y matting mediante SAM2.1 Hiera Large.
- Aceleración del muestreo mediante LoRA CausVid.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, al no ser un modelo de lenguaje.

## Casos de uso

- Prototipado de vídeo generativo en ComfyUI: cargar el JSON de texto-a-vídeo y ejecutar el grafo con los pesos oficiales para obtener clips sin escribir código de nodos, gracias a que el workflow ya incluye la cadena completa de cargadores y sampler.
- Consistencia de personaje entre planos: el workflow de referencia de imagen única permite fijar la identidad visual de un sujeto a partir de una foto y generar variaciones de movimiento, útil para storyboards y previsualización.
- Composición de dos referencias: el flujo de referencia doble, apoyado en SAM2.1 para matting, sirve para combinar un sujeto y un entorno o producto en un mismo clip, por ejemplo en publicidad.
- Control de movimiento con ControlNet: el workflow de control más referencia permite imponer una estructura de pose o profundidad sobre un vídeo base, adecuado para animática o sustitución de personajes.
- Transiciones controladas: el flujo de primer y último fotograma genera la interpolación entre dos imágenes dadas, útil para transiciones de montaje o loops de producto.
- Edición y retoque de metraje existente: el workflow de edición por referencia y el de extensión permiten modificar o alargar clips grabados, por ejemplo para ampliar el encuadre (outpainting) en formatos verticales.
- Automatización de pipelines de contenido: al ser JSON versionados con hash SHA-256, se pueden integrar en scripts de CI que validen la integridad de los workflows y los ejecuten de forma desatendida en servidores con GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el modelo de difusión es de 14B en FP16, lo que sitúa los pesos en torno a 28 GB, a lo que se suman el VAE, el text encoder UMT5-XXL en FP8 y los modelos auxiliares (Florence-2, SAM2.1).
- GPU recomendadas: no se especifican en la información; por el tamaño del modelo se requiere una GPU de clase profesional con suficiente memoria (A100, H100 u equivalentes). No se confirma que quepa en GPUs de consumo.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI nativo con los nodos `WanVaceToVideo`, `TrimVideoLatent`, `UNETLoader`, `CLIPLoader`, `VAELoader`, `ModelSamplingSD3` y `KSampler`; requiere además ComfyUI-KJNodes, ComfyUI-VideoHelperSuite y ComfyUI-WanVideoWrapper.
- Alternativa sin instalación local: los siete flujos están disponibles como demos alojadas en RunningHub.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Wan2.1 VACE 14B (este repo, workflows) | 14B | No disponible | Apache-2.0 | Pesos en Comfy-Org; workflows JSON en este repo | Control todo-en-uno: referencia, ControlNet, edición, extensión |
| Wan2.1 T2V 14B | 14B | No disponible | Apache-2.0 | Pesos públicos | Solo texto-a-vídeo; el LoRA CausVid usado aquí deriva de esta variante |
| Modelos de vídeo comparables de otros fabricantes | No disponible | No disponible | No disponible | No disponible | No se proporcionan datos en la información disponible |

## Limitaciones y advertencias

- Este repositorio no contiene pesos de modelo: son únicamente archivos JSON de workflows. Sin descargar los pesos oficiales de Wan2.1 VACE 14B, el VAE, el text encoder, el LoRA CausVid, Florence-2 y SAM2.1, los workflows no funcionan.
- Dependencia de nodos de la comunidad: KJNodes, VideoHelperSuite y WanVideoWrapper deben instalarse en versiones compatibles; cambios en esos paquetes pueden romper los grafos.
- El modelo subyacente es de 14B en FP16, con requisitos de memoria elevados; no se confirma su viabilidad en GPUs de consumo.
- No se documentan sesgos, tasas de alucinación visual ni limitaciones de idioma del modelo subyacente en la información disponible.
- La licencia Apache-2.0 se aplica a los workflows y a los pesos oficiales según la model card, pero cada componente auxiliar (Florence-2 con MIT, SAM2.1 con Apache-2.0) mantiene su propia licencia; conviene verificarlas por separado para uso comercial.
- Los enlaces a RunningHub son de referido y el creador puede recibir una recompensa; no son un servicio oficial del modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria documentada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/vace-comfyui-native-workflows-image-reference-keyframes-controlnet-video
- Vídeo en Bilibili: https://www.bilibili.com/video/BV1RMJBzFEuN/
- Vídeo en YouTube: https://www.youtube.com/watch?v=IYG_TkUxgPY
- Artículo en DEV.to: https://dev.to/ai-ksk/vace-in-native-comfyui-seven-flows-three-inputs-and-the-causvid-trade-off-3la6
- Pesos reempaquetados de Wan2.1 para ComfyUI: https://huggingface.co/Comfy-Org/Wan_2.1_ComfyUI_repackaged
- LoRA CausVid 14B: https://huggingface.co/Kijai/WanVideo_comfy/blob/main/Wan21_CausVid_14B_T2V_lora_rank32.safetensors
- Florence-2 PromptGen v2.0: https://huggingface.co/MiaoshouAI/Florence-2-large-PromptGen-v2.0
- SAM2.1 Hiera Large: https://huggingface.co/facebook/sam2.1-hiera-large
- ComfyUI-KJNodes: https://github.com/kijai/ComfyUI-KJNodes
- ComfyUI-VideoHelperSuite: https://github.com/Kosinkadink/ComfyUI-VideoHelperSuite
- ComfyUI-WanVideoWrapper: https://github.com/kijai/ComfyUI-WanVideoWrapper
