# ibyteohdear/Sulphur-3

## Resumen
Sulphur-3 es un modelo de generación de vídeo a partir de texto e imagen (text-to-video e image-to-video) con salida de audio sincronizado, publicado por el usuario ibyteohdear en Hugging Face y distribuido en formato diffusers. Se trata de un fine-tune del modelo base multimodalart/MiniMax-H3-Pruned, orientado a la familia MiniMax-H3, con aproximadamente 20.100 millones de parámetros según los metadatos del Hub y un repositorio de 40,2 GB en safetensors.

El modelo está etiquetado como no apto para todos los públicos (not-for-all-audiences) y su model card consiste esencialmente en código de inferencia que orquesta un pipeline modular de diffusers: un codificador de texto basado en Qwen3-VL (32B en versión cuantizada NF4, con variantes de 4B y 8B), autoencoders de vídeo y audio (AutoencoderKLMiniMaxH3 y AutoencoderKLMiniMaxH3Audio) y pasos de denoising, preparación de layout y decodificación.

Resulta relevante para desarrolladores e investigadores interesados en pipelines de vídeo-audio abiertos que puedan desplegarse con cuantización (Int8WeightOnly, Float8WeightOnly) sobre GPUs de consumo o entornos con VRAM limitada, además de servir como referencia de cómo se estructura un pipeline modular de diffusers para modelos MiniMax-H3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión multimodal (text-to-video, image-to-video, audio-video) sobre la familia MiniMax-H3; pipeline modular de diffusers con codificador de texto Qwen3-VL y autoencoders de vídeo y audio |
| Parametros totales | 20.111.462.920 (≈20,1 B, metadatos del Hub) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Int8WeightOnly y Float8WeightOnly (torchao) en el código de inferencia; codificador de texto en bnb NF4 (ibyteohdear/qwen3_vl_32b_bnb_nf4) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (formato diffusers) |

## Arquitectura y entrenamiento
Sulphur-3 es un fine-tune de multimodalart/MiniMax-H3-Pruned, un modelo de la familia MiniMax-H3 orientado a generación de vídeo y audio. El pipeline se implementa con los bloques modulares de diffusers para MiniMax-H3: MiniMaxH3SetupStep, MiniMaxH3TextEncoderStep, MiniMaxH3PrepareLatentsStep, MiniMaxH3PrepareLayoutStep, MiniMaxH3SetTimestepsStep, MiniMaxH3DenoiseStep, MiniMaxH3AutoKeyframeVaeEncoderStep y MiniMaxH3DecodeStep. El codificador de texto es un Qwen3-VL (por defecto la variante de 32B cuantizada en NF4, con alternativas de 4B y 8B), y la salida de vídeo y audio se decodifica mediante AutoencoderKLMiniMaxH3 y AutoencoderKLMiniMaxH3Audio.

El código de la model card incorpora cuantización con torchao (Int8WeightOnlyConfig y Float8WeightOnlyConfig), gestión de memoria CUDA con expandable_segments, codificación de vídeo con encode_video y soporte para ejecución en Hugging Face Spaces con salida en /dev/shm. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO.

## Capacidades
- Generación de vídeo a partir de texto (text-to-video).
- Generación de vídeo a partir de imagen (image-to-video, pipeline declarado en el Hub).
- Generación conjunta de audio y vídeo (audio-video).
- Codificación de texto mediante Qwen3-VL, que aporta comprensión de imagen y texto en el condicionamiento.
- Soporte de cuantización de pesos (Int8 y Float8) para reducir huella de VRAM.
- Ejecución en entornos de Hugging Face Spaces (detección de SPACES_ZERO_GPU).
- No se documenta soporte de tool calling, agentes, thinking mode ni capacidades multilingües específicas.

## Casos de uso
- Prototipado de vídeo generativo a partir de imagen: usar el pipeline image-to-video para animar fotografías o ilustraciones con un prompt textual, aprovechando el codificador Qwen3-VL para interpretar la imagen de entrada.
- Creación de clips con audio sincronizado: el bloque de audio-video permite generar piezas breves con banda sonora o efectos, útil en redes sociales y previsualizaciones de marketing.
- Investigación sobre pipelines modulares de diffusers: el repositorio sirve como ejemplo funcional de cómo encadenar bloques MiniMaxH3 (setup, text encoder, latents, layout, timesteps, denoise, decode) en un flujo reproducible.
- Experimentación con cuantización en producción: el código integra torchao Int8/Float8 y NF4 para el codificador, lo que permite medir el impacto de distintas cuantizaciones en calidad y VRAM antes de desplegar.
- Generación de material de previsualización en estudios creativos: obtener borradores animados de escenas antes de pasar a producción con herramientas de vídeo tradicionales.
- Demos en Spaces con GPU Zero: el script detecta SPACES_ZERO_GPU y redirige la salida a /dev/shm, facilitando el despliegue de demos públicas sin almacenamiento persistente.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: el repositorio pesa 40,2 GB en safetensors, con ~20,1 B de parámetros; en bf16/fp16 se requerirían del orden de 40 GB solo para los pesos, más las activaciones del pipeline de vídeo. Con cuantización Int8 o Float8 la huella de pesos baja aproximadamente a 20 GB, y con NF4 en el codificador de texto se reduce aún más.
- GPU recomendadas: A100 80 GB o H100 80 GB para ejecución sin cuantización; A100 40 GB o L40S 48 GB con cuantización Int8/Float8.
- GPU de consumo: es posible con cuantización agresiva en RTX 4090 (24 GB) o RTX 3090 (24 GB), presumiblemente con resolución y duración reducidas y descarga del codificador de texto a otra GPU o a CPU; no hay cifras confirmadas en la información disponible.
- Opciones de despliegue: diffusers (pipeline modular MiniMaxH3), torchao para cuantización, Hugging Face Spaces; no se documenta compatibilidad con llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sulphur-3 (ibyteohdear) | ≈20,1 B | No disponible | Sin benchmarks | No disponible | Hugging Face, diffusers |
| multimodalart/MiniMax-H3-Pruned | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| MiniMax-H3 (familia base) | No disponible | No disponible | No disponible | No disponible | Referenciado en el pipeline |
| Qwen3-VL 32B (codificador de texto) | 32 B | No disponible | No disponible en esta fuente | No disponible | Hugging Face (variante bnb NF4 de ibyteohdear) |

## Limitaciones y advertencias
- La model card no incluye datos de entrenamiento, composición del dataset ni evaluaciones de sesgo; los sesgos son desconocidos.
- Riesgo de alucinación visual y artefactos propios de la generación de vídeo por difusión, no evaluado en la documentación.
- Licencia no disponible: no se puede confirmar si se permite uso comercial; conviene contactar con el autor antes de integrarlo en productos.
- Etiquetado como not-for-all-audiences: el contenido generado puede no ser apropiado para todos los públicos.
- El repositorio depende de un fork propio de diffusers (ibyteohdear/diffusers) descargado dinámicamente, lo que introduce riesgo de reproducibilidad y de seguridad en la cadena de suministro.
- El código de la model card es un script de inferencia de Gradio sin documentación de hiperparámetros; la calidad de salida depende en gran medida de la configuración manual.
- Idiomas soportados no disponibles; el comportamiento multilingüe no está verificado.
- El codificador de texto por defecto es un Qwen3-VL de 32B cuantizado en NF4, lo que añade dependencia de bibliotecas (bitsandbytes) y de repositorios de terceros.

## Enlaces
- Hugging Face: https://huggingface.co/ibyteohdear/Sulphur-3
- Modelo base: https://huggingface.co/multimodalart/MiniMax-H3-Pruned
- Codificador de texto por defecto: https://huggingface.co/ibyteohdear/qwen3_vl_32b_bnb_nf4
- Repositorio diffusers del autor: https://huggingface.co/ibyteohdear/diffusers
