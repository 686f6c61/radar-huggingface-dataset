# Jonny5ive/MiniMax-H3

## Resumen

MiniMax-H3 es un modelo de generación de vídeo con audio (video-audio generation) desarrollado por MiniMax y distribuido a través de Hugging Face. El repositorio analizado, Jonny5ive/MiniMax-H3, no es el modelo original, sino un reempaquetado de los pesos en formato single-file para su uso directo en ComfyUI, con múltiples variantes de cuantización (bf16, int8_convrot, fp8_scaled, w6a8, nvfp4_awq) y versiones podadas (pruned). El modelo base es MiniMaxAI/MiniMax-H3, un sistema de difusión multimodal que genera vídeo y audio de forma conjunta.

El modelo resuelve la tarea de síntesis de vídeo condicionada por texto, imagen o referencias (text-to-video, image-to-video, reference-to-video), incorporando además una pista de audio generada de forma nativa mediante un VAE de audio dedicado. La relevancia actual radica en la combinación de generación de vídeo y audio en un único pipeline de difusión, junto con la disponibilidad de LoRAs de destilación (turbo 4-step y 8-step) que reducen drásticamente el número de pasos de muestreo necesarios.

El ecosistema incluye un text encoder basado en Qwen3-VL-32B-Instruct, un ControlNet Union de Alibaba PAI para control estructural, y un conjunto de embeddings de prompt (efectos visuales como "fire breath", "bullet time" o "dark magic") que se invocan directamente desde el nodo CLIPTextEncode. El tamaño del repositorio es de 534,7 GB, lo que refleja la inclusión de todas las variantes de pesos, VAEs, LoRAs y parches en un único paquete.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión (diffusion transformer) para vídeo y audio; text encoder Qwen3-VL-32B |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bf16, int8_convrot, fp8_scaled, w6a8, nvfp4_awq (text encoder); bf16, int8_convrot, pruned en difusión |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (other) |
| Formato de pesos | safetensors (single-file para ComfyUI) |

## Arquitectura y entrenamiento

MiniMax-H3 es un modelo de difusión para generación conjunta de vídeo y audio. El pipeline se compone de un text encoder Qwen3-VL-32B-Instruct (en este repositorio, en variantes bf16, int8_convrot y nvfp4_awq), un modelo de difusión principal con dos variantes funcionales (fl2va, orientada a frame-to-video-audio, y ref2va, orientada a reference-to-video-audio), y dos VAEs separados: un VAE de vídeo (int8_convrot) y un VAE de audio (fp32). La presencia de un VAE de audio dedicado confirma que el modelo genera pista sonora de forma nativa junto al vídeo.

El repositorio incluye variantes podadas (pruned) de los modelos de difusión, que reducen el tamaño de los pesos manteniendo la funcionalidad, y LoRAs de destilación turbo (4-step y 8-step) que permiten reducir el número de pasos de muestreo. También se incluye un ControlNet Union (alibaba-pai/MiniMax-H3-Fun-Controlnet-Union) en versiones pruned bf16 e int8_convrot para control estructural de la generación. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video).
- Generación de vídeo a partir de imagen (image-to-video, variante fl2va).
- Generación de vídeo a partir de referencias (reference-to-video, variante ref2va).
- Generación de audio nativa junto al vídeo mediante VAE de audio dedicado.
- Control estructural mediante ControlNet Union (pose, profundidad, bordes, etc., según el modelo Fun-Controlnet-Union).
- Muestreo acelerado mediante LoRAs turbo de 4 y 8 pasos.
- Invocación de efectos visuales predefinidos mediante embeddings de prompt (art is explosion, blooming flowers, bullet time, dark magic, fire breath, four seasons, kiss camera, spiral ascent, storm magic, truman show).
- Integración con ComfyUI mediante workflows oficiales para t2v, i2v, r2v y Pika H3 Flex.

## Casos de uso

- Producción de vídeo publicitario: el modelo permite generar clips de producto a partir de una imagen de referencia (ref2va) con audio sincronizado, usando la variante turbo de 4 pasos para iterar rápidamente sobre variaciones creativas.
- Previsualización de storyboards: un equipo de cine puede convertir guiones en texto a clips animados con audio (t2v) para validar ritmo y puesta en escena antes del rodaje.
- Animación de ilustraciones: artistas digitales pueden animar personajes a partir de una sola imagen (i2v) usando el workflow oficial de ComfyUI, manteniendo la identidad visual de la referencia.
- Efectos visuales en postproducción: los embeddings preentrenados (bullet time, fire breath, storm magic) permiten aplicar efectos complejos mediante prompt sin modelado 3D manual.
- Generación de contenido para redes sociales: creación de clips cortos con audio nativo para plataformas verticales, usando LoRAs turbo para reducir el coste computacional por iteración.
- Control de movimiento en animación: el ControlNet Union permite condicionar la generación a mapas de pose o profundidad, útil para animación de personajes con movimiento predefinido.
- Doblaje y audio sintético: el VAE de audio permite generar pistas sonoras coherentes con la escena visual, útil para prototipos de vídeo multilingüe o contenido sin grabación de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio incluye variantes bf16 (mayor precisión y VRAM), int8_convrot (recomendada por el autor si se dispone de PyTorch con CUDA 13.0), fp8_scaled (fallback si no se puede usar int8_convrot) y nvfp4_awq para el text encoder (no requiere GPU Blackwell según el autor).
- GPU recomendadas: no disponible. El uso de int8_convrot requiere PyTorch compilado con cu130.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del repositorio (534,7 GB) y la presencia de un text encoder de 32B sugieren requisitos elevados, aunque las variantes pruned y cuantizadas reducen la huella.
- Opciones de despliegue: ComfyUI (formato single-file safetensors, workflows oficiales disponibles).
- Latencia y throughput: no disponibles. Las LoRAs turbo de 4 y 8 pasos reducen el número de pasos de muestreo respecto a la configuración base.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3 (este repo) | Difusión vídeo+audio | no disponible | no disponible | minimax-h3-community-license-agreement | Hugging Face (reempaquetado ComfyUI) |
| Alternativas de vídeo+audio | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- La licencia minimax-h3-community-license-agreement es de tipo "other" y puede imponer restricciones al uso comercial; es necesario revisar el texto completo en el enlace de licencia antes de desplegar en producción.
- El repositorio es un reempaquetado de terceros (Jonny5ive), no el repositorio oficial de MiniMax; la integridad y el soporte dependen del autor del reempaquetado.
- El tamaño del repositorio (534,7 GB) implica requisitos de almacenamiento y ancho de banda considerables para la descarga.
- Las variantes int8_convrot requieren PyTorch con cu130; sin ello, debe recurrirse a fp8_scaled, con posible pérdida de calidad.
- No se dispone de información sobre sesgos, tasas de alucinación visual, idiomas soportados ni limitaciones de contexto.
- El uso de embeddings de efectos predefinidos puede producir resultados inconsistentes fuera de los dominios para los que fueron entrenados.
- La generación de vídeo con audio plantea riesgos de deepfakes y contenido sintético engañoso; debe acompañarse de medidas de trazabilidad y consentimiento.

## Enlaces

- Repositorio analizado: https://huggingface.co/Jonny5ive/MiniMax-H3
- Modelo original: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- LoRA turbo: https://huggingface.co/lightx2v/Minimax-h3-Turbo
- ControlNet Union: https://huggingface.co/alibaba-pai/MiniMax-H3-Fun-Controlnet-Union
- Repositorio experimental: https://huggingface.co/Kijai/MiniMax-H3-experimental
- Text encoder NVFP4: https://huggingface.co/cybermotaz/Qwen3-VL-32B-Instruct-NVFP4
- Workflow image-to-video: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_minimax_h3_i2v.json
- Workflow reference-to-video: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_minimax_h3_r2v.json
- Workflow text-to-video: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_minimax_h3_t2v.json
- Workflow Pika H3 Flex: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_pika_h3_flex_ref2va.json
