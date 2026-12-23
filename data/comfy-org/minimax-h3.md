# Comfy-Org/MiniMax-H3

## Resumen

MiniMax-H3 es un modelo de difusion multimodal para generacion de video y audio, desarrollado por MiniMaxAI. Este repositorio de Comfy-Org es un reempaquetado de los pesos originales en archivos unicos de difusion (diffusion-single-file) listos para usarse en ComfyUI, con cuantizaciones optimizadas y componentes auxiliares (VAEs, LoRAs, ControlNet, embeddings y workflows). El modelo base es MiniMaxAI/MiniMax-H3.

El repositorio incluye variantes funcionales como `fl2va` (frame/latent to video+audio) y `ref2va` (reference to video+audio), junto con un text encoder basado en Qwen3-VL-32B cuantizado en `nvfp4_awq`, `int8_convrot` y `bf16`. Con mas de 36 millones de descargas y 2865 likes, es una de las distribuciones mas populares para generacion de video en el ecosistema ComfyUI. El tamano total del repositorio es de 545,8 GB.

Es relevante ahora porque ofrece un pipeline completo de generacion de video con audio sincronizado, con soporte para turbo LoRAs de 4 y 8 pasos que reducen drasticamente el coste de inferencia, y con cuantizaciones que permiten ejecutarlo en GPUs de consumo sin requerir hardware Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (diffusion-single-file) con text encoder Qwen3-VL-32B |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, int8_convrot, fp8_scaled, w6a8 (pruned), nvfp4_awq (text encoder) |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

MiniMax-H3 es un modelo de difusion disenado para generacion conjunta de video y audio. El repositorio de Comfy-Org distribuye los pesos en formato single-file con variantes `fl2va` y `ref2va`, que corresponden a distintos modos de condicionamiento (frame/latent a video+audio y referencia a video+audio). El text encoder es Qwen3-VL-32B, un modelo de vision-lenguaje de 32B parametros, cuantizado en `nvfp4_awq` (sin requerir GPU Blackwell), `int8_convrot` (recomendado con PyTorch cu130) y `bf16`.

El pipeline incluye VAEs separados para audio (`minimax_h3_audio_vae_fp32`) y video (`minimax_h3_video_vae_int8_convrot`), un ControlNet union (`MiniMax-H3-Fun-Controlnet-Union`), un upscaler latente 3D y LoRAs turbo de 4 y 8 pasos que permiten reducir el numero de pasos de denoising. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de video a partir de texto (text-to-video), imagen (image-to-video) y referencia (reference-to-video).
- Generacion de audio sincronizado con el video (variantes `fl2va` y `ref2va`).
- Control de movimiento y composicion mediante ControlNet union.
- Upscaling latente 3D para resoluciones superiores.
- Aceleracion mediante LoRAs turbo de 4 y 8 pasos.
- Estilizacion mediante embeddings preentrenados (10 embeddings incluidos: `art_is_explosion`, `blooming_flowers`, `bullet_time`, `dark_magic`, `fire_breath`, `four_seasons`, `kiss_camera`, `spiral_ascent`, `storm_magic`, `truman_show`).
- Integracion nativa con ComfyUI mediante workflows predefinidos.
- No se dispone de informacion sobre tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Generacion de video publicitario: usar los workflows text-to-video o image-to-video con embeddings de estilo para producir clips cortos con audio sincronizado, aprovechando los LoRAs turbo de 4 pasos para reducir el coste de inferencia en produccion.
- Creacion de contenido para redes sociales: generar videos verticales a partir de una imagen de referencia (`ref2va`) manteniendo coherencia visual del sujeto entre planos.
- Prototipado rapido de storyboards: convertir guiones en clips de video con audio para validar narrativas antes de la produccion final.
- Efectos visuales y transiciones: aplicar embeddings como `bullet_time`, `dark_magic` o `storm_magic` para generar efectos cinematograficos sin postproduccion manual.
- Control de movimiento en animacion: usar el ControlNet union para dirigir la trayectoria y composicion de la camara en escenas generadas.
- Upscaling de video generado: emplear el upscaler latente 3D para aumentar la resolucion de clips producidos con los modelos base, manteniendo coherencia temporal.
- Integracion en pipelines de ComfyUI: automatizar la generacion de video dentro de flujos de trabajo existentes mediante los nodos nativos y los archivos de workflow proporcionados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. El repositorio completo ocupa 545,8 GB, pero la inferencia requiere solo un subconjunto de archivos (modelo de difusion + text encoder + VAEs). Las variantes `pruned` y cuantizadas (`int8_convrot`, `fp8_scaled`, `w6a8`) reducen significativamente el consumo.
- El text encoder Qwen3-VL-32B en `nvfp4_awq` no requiere GPU Blackwell, lo que amplia la compatibilidad.
- Se recomienda `int8_convrot` con PyTorch cu130 para modelos de difusion; `fp8_scaled` solo si no es posible usar `int8_convrot`.
- GPU recomendadas: no disponible. Por el tamano del text encoder (32B) y el modelo de difusion, se requiere al menos una GPU de gama alta; no se especifican modelos concretos.
- Opciones de despliegue: ComfyUI (nativo, con workflows incluidos). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. Los LoRAs turbo de 4 y 8 pasos estan disenados para reducir el numero de pasos de denoising, lo que implica menor latencia frente a la configuracion completa.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. No disponible.

## Limitaciones y advertencias

- Licencia: minimax-h3-community-license-agreement. Es una licencia comunitaria con posibles restricciones para uso comercial; es necesario revisar el texto completo en el enlace de licencia antes de desplegar en produccion.
- El repositorio es un reempaquetado para ComfyUI; los pesos originales y la documentacion completa estan en MiniMaxAI/MiniMax-H3.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o idioma.
- El tamano del repositorio (545,8 GB) implica requisitos significativos de almacenamiento; es necesario descargar solo los archivos necesarios para el caso de uso concreto.
- La cuantizacion `nvfp4_awq` del text encoder esta convertida de un repositorio de terceros (cybermotaz/Qwen3-VL-32B-Instruct-NVFP4); conviene verificar su fidelidad frente al original.
- El uso de embeddings y LoRAs de terceros (Pika, Kijai, LBH-123-AI) puede tener condiciones de licencia independientes.
- No se dispone de informacion sobre el rendimiento real ni sobre la calidad de generacion frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Comfy-Org/MiniMax-H3
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- MiniMax-H3 Turbo: https://huggingface.co/lightx2v/Minimax-h3-Turbo
- ControlNet Union: https://huggingface.co/alibaba-pai/MiniMax-H3-Fun-Controlnet-Union
- Experimental: https://huggingface.co/Kijai/MiniMax-H3-experimental
- Latent Upscaler: https://huggingface.co/LBH-123-AI/Minimax_h3_latent_Upscaler
- Text encoder Qwen3-VL-32B NVFP4: https://huggingface.co/cybermotaz/Qwen3-VL-32B-Instruct-NVFP4
- ComfyUI: https://github.com/Comfy-Org/ComfyUI
- Workflow Image to Video: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_minimax_h3_i2v.json
- Workflow Reference to Video: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_minimax_h3_r2v.json
- Workflow Text to Video: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_minimax_h3_t2v.json
- Workflow Pika H3 Flex Reference to Video: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_pika_h3_flex_ref2va.json
