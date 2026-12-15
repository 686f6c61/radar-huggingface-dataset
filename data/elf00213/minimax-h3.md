# elf00213/MiniMax-H3

## Resumen

MiniMax-H3 es un modelo de generación de vídeo y audio de MiniMaxAI, distribuido originalmente en el repositorio `MiniMaxAI/MiniMax-H3` y empaquetado aquí por el usuario `elf00213` como repositorio de archivos individuales para ComfyUI (`diffusion-single-file`). El paquete reúne pesos de difusión en varias cuantizaciones, el codificador de texto Qwen3-VL-32B (que actúa como text encoder multimodal), VAEs separados para vídeo y audio, LoRAs de destilación turbo, un ControlNet Union y una colección de embeddings de estilo.

El modelo resuelve la generación condicionada de vídeo con audio a partir de texto, imagen o referencias visuales: los archivos `fl2va` (frame/image-to-video con audio) y `ref2va` (reference-to-video con audio) cubren los flujos principales, y los LoRAs turbo permiten reducir el número de pasos de muestreo a 4 u 8. Es relevante porque integra generación conjunta de vídeo y audio en un único pipeline de difusión con text encoder de 32B parámetros y ofrece variantes cuantizadas (`int8_convrot`, `fp8_scaled`, `w6a8`, `nvfp4_awq`) para hacer viable la inferencia en GPUs de consumo.

El repositorio ocupa 534,7 GB e incluye pesos en `bf16`, versiones podadas (`pruned`) y cuantizaciones de 8 y 6 bits. No se dispone de información sobre el número de parámetros del modelo de difusión ni de la longitud de contexto del text encoder.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para vídeo y audio con text encoder Qwen3-VL-32B (detalles internos no disponibles) |
| Parametros totales | No disponible (el text encoder Qwen3-VL-32B tiene 32B parámetros; el modelo de difusión no especifica) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16, int8_convrot, fp8_scaled, w6a8, nvfp4_awq (solo text encoder), pruned (versiones podadas) |
| Idiomas soportados | No disponible |
| Licencia | minimax-h3-community-license-agreement (licencia "other") |
| Formato de pesos | safetensors (single-file para ComfyUI) |

## Arquitectura y entrenamiento

La información disponible indica que MiniMax-H3 es un modelo de difusión que genera vídeo y audio de forma conjunta, con dos variantes funcionales: `fl2va` (first/last frame o imagen a vídeo con audio) y `ref2va` (referencia a vídeo con audio). El pipeline emplea un text encoder multimodal Qwen3-VL-32B, dos VAEs independientes (uno de vídeo y otro de audio, `minimax_h3_video_vae_int8_convrot` y `minimax_h3_audio_vae_fp32`) y un ControlNet Union (`MiniMax-H3-Fun-Controlnet-Union`) para control estructural condicionado.

Los LoRAs incluidos (`minimax_h3_fl2v_turbo_4step`, `minimax_h3_fl2v_turbo_8step`, `minimax_h3_ref2v_turbo_4step`, `pika_h3_flex_fl2va` y `pika_h3_flex_ref2va`) corresponden a destilaciones turbo que reducen el número de pasos de denoising a 4 u 8, lo que acelera la inferencia de forma sustancial. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. Tampoco se documenta en la información proporcionada ninguna innovación de atención o decodificación especulativa.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video), imagen (image-to-video) y referencias visuales (reference-to-video).
- Generación conjunta de audio sincronizado con el vídeo, mediante VAE de audio dedicado.
- Condicionamiento estructural mediante ControlNet Union (pose, profundidad, bordes u otras modalidades de control, según el modelo Fun-Controlnet-Union).
- Estilización mediante embeddings textuales predefinidos (por ejemplo `embedding:minimaxh3_art_is_explosion`, `minimaxh3_bullet_time`, `minimaxh3_fire_breath`), invocables desde el nodo CLIPTextEncode.
- Aceleración mediante LoRAs turbo de 4 y 8 pasos.
- Soporte de flujos de trabajo en ComfyUI con plantillas oficiales para image-to-video, reference-to-video, text-to-video y Pika H3 Flex.
- Comprensión multimodal de la condición textual gracias al text encoder Qwen3-VL-32B (capacidad de visión y lenguaje).
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso, ya que no es un modelo de lenguaje conversacional.

## Casos de uso

- Producción de clips publicitarios cortos: a partir de una imagen de producto (`fl2va`) se genera un vídeo con audio ambiental y movimientos de cámara, usando los LoRAs turbo de 4 pasos para iterar rápido en un pipeline de ComfyUI.
- Creación de vídeo con personajes consistentes: la variante `ref2va` permite fijar una referencia visual (rostro, vestuario) y generar escenas manteniendo la identidad del personaje entre planos.
- Generación de vídeo con control de pose o profundidad: integrando el ControlNet Union se puede dirigir el movimiento de un actor o la composición de la escena a partir de mapas de profundidad o esqueletos, útil en previsualización de animación.
- Efectos visuales estilizados: los embeddings incluidos (`minimaxh3_art_is_explosion`, `minimaxh3_bullet_time`, `minimaxh3_dark_magic`, `minimaxh3_storm_magic`) permiten aplicar efectos de cámara y VFX predefinidos sin ingeniería de prompts compleja.
- Prototipado de storyboards animados: con text-to-video y los workflows oficiales de ComfyUI se generan borradores de escenas para validar guion antes de producir con motores 3D.
- Generación de vídeo con audio para redes sociales: el pipeline conjunto vídeo+audio evita tener que sincronizar pistas por separado, reduciendo el número de herramientas en la cadena de postproducción.
- Investigación en difusión vídeo-audio: el repositorio expone pesos en bf16 y cuantizaciones int8/fp8, lo que facilita experimentar con ablaciones de cuantización y comparar calidad frente a las versiones podadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio completo ocupa 534,7 GB, pero la inferencia se hace cargando solo un subconjunto (modelo de difusión + text encoder + VAEs + LoRA). El text encoder Qwen3-VL-32B en bf16 requiere del orden de 64 GB de VRAM; en `int8_convrot` aproximadamente la mitad, y en `nvfp4_awq` menos aún.
- GPU recomendadas: no disponible. La model card indica que la cuantización `nvfp4_awq` del text encoder no requiere GPU Blackwell, y que `int8_convrot` es preferible si se dispone de PyTorch con CUDA 13.0; `fp8_scaled` solo como alternativa si no se puede usar `int8_convrot`.
- GPU de consumo: no confirmado. Las variantes `pruned` y las cuantizaciones de 8 y 6 bits están pensadas para reducir requisitos, pero no se especifica qué tarjetas consumer son suficientes.
- Opciones de despliegue: ComfyUI (formato nativo del repositorio, con workflows oficiales), y potencialmente cualquier runtime que cargue safetensors de difusión. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión de vídeo.
- Latencia y throughput: no disponibles. Los LoRAs turbo de 4 y 8 pasos reducen el número de pasos de muestreo, pero no se publican tiempos medidos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables en la información proporcionada para establecer una comparativa cuantitativa con otros modelos de generación de vídeo y audio (por ejemplo, Veo, Sora, Wan o HunyuanVideo). Los únicos modelos relacionados que aparecen en el repositorio son variantes del propio MiniMax-H3:

| Modelo | Relación | Licencia | Disponibilidad |
|---|---|---|---|
| MiniMaxAI/MiniMax-H3 | Modelo base original | minimax-h3-community-license-agreement | Hugging Face |
| lightx2v/Minimax-h3-Turbo | Variante turbo (destilada) | No disponible | Hugging Face |
| alibaba-pai/MiniMax-H3-Fun-Controlnet-Union | ControlNet Union | No disponible | Hugging Face |
| Kijai/MiniMax-H3-experimental | Variante experimental | No disponible | Hugging Face |
| elf00213/MiniMax-H3 (este repo) | Repackaging para ComfyUI | minimax-h3-community-license-agreement | Hugging Face |

## Limitaciones y advertencias

- Licencia comunitaria `minimax-h3-community-license-agreement`: es necesario revisar el texto completo en el enlace de licencia antes de cualquier uso comercial; no es una licencia permisiva estándar.
- Repositorio de terceros (`elf00213`) que reempaqueta el modelo original: no es el repositorio oficial de MiniMaxAI, por lo que conviene verificar la integridad de los pesos frente al original.
- Tamaño del repositorio muy elevado (534,7 GB): requiere almacenamiento significativo y descarga selectiva de los archivos necesarios.
- No se documentan idiomas soportados ni sesgos conocidos; el comportamiento multilingüe del text encoder Qwen3-VL-32B no está verificado en esta ficha.
- Riesgo de alucinación y artefactos visuales inherente a los modelos de difusión de vídeo; no se aportan métricas de fidelidad ni evaluaciones cualitativas.
- Las cuantizaciones `fp8_scaled` y `w6a8` pueden degradar la calidad respecto a `bf16`; la model card recomienda `int8_convrot` como opción preferente.
- La cuantización `nvfp4_awq` del text encoder está convertida de un repositorio de terceros (`cybermotaz/Qwen3-VL-32B-Instruct-NVFP4`), lo que introduce una dependencia externa no oficial.
- No se especifican requisitos mínimos de hardware ni tiempos de inferencia, lo que dificulta planificar despliegues en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria conocida.

## Enlaces

- Repositorio de este paquete: https://huggingface.co/elf00213/MiniMax-H3
- Modelo base original: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Variante turbo: https://huggingface.co/lightx2v/Minimax-h3-Turbo
- ControlNet Union: https://huggingface.co/alibaba-pai/MiniMax-H3-Fun-Controlnet-Union
- Variante experimental: https://huggingface.co/Kijai/MiniMax-H3-experimental
- Text encoder cuantizado de origen: https://huggingface.co/cybermotaz/Qwen3-VL-32B-Instruct-NVFP4
- Workflow image-to-video: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_minimax_h3_i2v.json
- Workflow reference-to-video: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_minimax_h3_r2v.json
- Workflow text-to-video: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_minimax_h3_t2v.json
- Workflow Pika H3 Flex reference-to-video: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_pika_h3_flex_ref2va.json
