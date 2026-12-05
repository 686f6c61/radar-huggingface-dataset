# exalandru/SeedVR2-7B-Sharp-Quantum-MLX

## Resumen

SeedVR2 7B Sharp — Quantum MLX es una conversión no oficial del checkpoint `seedvr2_ema_7b_sharp.pth` del modelo SeedVR2-7B de ByteDance Seed, publicada por el usuario exalandru en formato MLX para Apple Silicon. SeedVR2 es un modelo de restauración de vídeo basado en difusión de un solo paso (one-step diffusion), entrenado con post-entrenamiento adversario, que aborda la superresolución y restauración de vídeo en una única pasada de inferencia, a diferencia de los pipelines de difusión multi-paso habituales. El modelo original se describe en el artículo arXiv 2506.05301.

Este repositorio no contiene pesos oficiales de ByteDance: es una conversión de los pesos fp32 originales a bf16 safetensors y una cuantización afín MLX de las capas lineales de los bloques transformer del DiT (atención y MLP) a 8, 6 y 4 bits con grupo de 64. Se ofrecen tres variantes (q8, q6, q4) que comparten un VAE en fp16 de 0,50 GB. El objetivo es permitir la ejecución del modelo en hardware Apple Silicon mediante la librería MLX y las aplicaciones Quantum Suite (Quantum Video Upscaler, Quantum Image Upscaler).

La relevancia de esta ficha es doble: por un lado, documenta una alternativa de despliegue en hardware de consumo Apple para un modelo de restauración de vídeo de 7B parámetros; por otro, advierte de que se trata de una conversión de terceros sin evaluación de calidad publicada, validada únicamente con una prueba de humo (smoke test) sobre un clip corto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de difusión de un solo paso con VAE; post-entrenamiento adversario |
| Parámetros totales | 7B (según nombre del checkpoint base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vídeo, no de texto) |
| Tipos de cuantización | 8 bits, 6 bits y 4 bits (MLX affine, group size 64) sobre capas lineales del DiT; VAE en fp16 |
| Idiomas soportados | no disponible (modelo de vídeo, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16 para tensores no cuantizados; uint32 empaquetado + bfloat16 para escalas y sesgos en capas cuantizadas) |

## Arquitectura y entrenamiento

El modelo base SeedVR2-7B es un Diffusion Transformer (DiT) de 7B parámetros para restauración de vídeo, entrenado con post-entrenamiento adversario para lograr restauración en un solo paso de difusión. El checkpoint utilizado es la variante "sharp" (`seedvr2_ema_7b_sharp.pth`), que corresponde a los pesos EMA del modelo de 7B. El pipeline incluye un VAE separado (0,50 GB en fp16) que se comparte entre las tres variantes cuantizadas y que proviene del repositorio SeedVR2-3B (`ema_vae.pth`).

La conversión realizada por exalandru consiste en: (1) cast del checkpoint fp32 original a bf16 safetensors, tensor a tensor; (2) cuantización afín MLX de las capas lineales de los bloques transformer del DiT (`attn.proj_qkv`, `attn.proj_out`, `mlp.*`) a 8, 6 o 4 bits con group size 64, empaquetando los pesos en uint32 con escalas y sesgos en bfloat16; (3) re-guardado del VAE en float16. No hubo entrenamiento, fine-tuning ni merging; los nombres de tensor son los oficiales. El conversor es Quantum Video Upscaler (commit `6484e6713ed18f096959dccd56fd6be22f8a4a64`) con un cambio de una línea para permitir 4 bits (`allowedBits = [8, 6, 4]`).

No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni detalles del RLHF/DPO del modelo original en la información proporcionada.

## Capacidades

- Restauración y superresolución de vídeo en un solo paso de difusión (one-step diffusion).
- Procesamiento de vídeo a vídeo (pipeline `video-to-video`).
- Restauración de imagen (según la aplicación Quantum Image Upscaler que lo consume).
- Ejecución en Apple Silicon mediante MLX, con cuantización a 8, 6 y 4 bits.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.
- No se documentan capacidades de audio, visión general ni modo thinking.

## Casos de uso

- Restauración de vídeo doméstico en Mac: el modelo puede procesar clips cortos en un equipo Apple Silicon con 32 GB de memoria unificada, usando la variante q4 (5,26 GB de descarga total) para minimizar el uso de memoria.
- Superresolución de material de archivo: restauración de vídeo antiguo o de baja resolución en un solo paso, adecuado para flujos de trabajo de preservación en estaciones de trabajo Mac.
- Mejora de vídeo para redes sociales: upscaling de clips de baja calidad antes de su publicación, aprovechando la inferencia de un solo paso para reducir el tiempo de proceso frente a pipelines multi-paso.
- Restauración de fotogramas de vídeo en pipelines de edición: integración en la aplicación Quantum Video Upscaler para procesar secuencias de fotogramas extraídos de una edición.
- Prototipado e investigación en restauración de vídeo: las tres precisiones permiten comparar el compromiso calidad/memoria en hardware Apple sin necesidad de GPU NVIDIA.
- Despliegue en entornos sin GPU dedicada: uso en MacBook o Mac Studio con memoria unificada, donde no hay acceso a CUDA ni a vLLM/TGI.
- Evaluación comparativa de cuantización MLX: las variantes q8/q6/q4 permiten medir el impacto de la cuantización afín en la calidad de restauración, aunque el autor no publica dicha evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que cada variante se cargó y ejecutó de extremo a extremo sobre un clip corto de prueba (smoke test), pero no se publica ninguna evaluación de calidad.

## Requisitos de hardware

- Memoria unificada recomendada: 32 GB para las tres variantes (q8, q6, q4).
- Tamaño de descarga total (DiT + VAE): q8 9,34 GB; q6 7,30 GB; q4 5,26 GB. El VAE (0,50 GB, fp16) se descarga una sola vez y se comparte.
- Tamaño del DiT por variante: q8 8,84 GB; q6 6,80 GB; q4 4,76 GB.
- GPU: orientado a Apple Silicon (MLX); no se documenta compatibilidad con CUDA, A100, H100 ni RTX 4090.
- Cabe en equipos Apple con 32 GB de memoria unificada; no se especifican modelos concretos de chip (M1/M2/M3/M4) ni requisitos mínimos adicionales.
- Despliegue: exclusivamente mediante las aplicaciones Quantum Suite (Quantum Video Upscaler, Quantum Image Upscaler) a través de su almacén de modelos compartido. No es compatible como drop-in con PyTorch ni con diffusers; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SeedVR2-7B Sharp — Quantum MLX (este) | 7B | no aplica (vídeo) | safetensors MLX (q8/q6/q4) | Apache 2.0 | Hugging Face, solo Quantum Suite |
| ByteDance-Seed/SeedVR2-7B (original) | 7B | no aplica (vídeo) | checkpoint PyTorch (.pth) | Apache 2.0 | Hugging Face oficial |
| ByteDance-Seed/SeedVR2-3B | 3B | no aplica (vídeo) | checkpoint PyTorch (.pth) | Apache 2.0 | Hugging Face oficial |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada. La comparación se limita a parámetros, formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Conversión no oficial: no es una release de ByteDance Seed; los pesos han sido convertidos y cuantizados por un tercero.
- Sin evaluación de calidad publicada: solo se realizó un smoke test sobre un clip corto; no hay métricas de PSNR, SSIM ni comparaciones visuales.
- La cuantización a 8, 6 y 4 bits puede degradar la calidad de restauración respecto al checkpoint fp32 original; el grado de degradación no está documentado.
- Dependencia de las aplicaciones Quantum Suite: los archivos no son un drop-in para PyTorch ni diffusers, lo que limita su uso fuera de ese ecosistema.
- Solo Apple Silicon: requiere MLX y hardware Apple; no hay soporte CUDA.
- Riesgo de alucinación: como modelo generativo de difusión, puede introducir detalles inexistentes en la restauración de vídeo.
- Sesgos: no documentados en la información disponible; al ser un modelo de vídeo, pueden aparecer sesgos en la reconstrucción de rostros y escenas.
- Licencia Apache 2.0 permite uso comercial, pero se debe respetar el NOTICE de atribución upstream y la declaración de cambios.
- Idiomas: no aplica; el modelo no procesa lenguaje.
- Fecha de creación del repositorio: 2026-12-05, con 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exalandru/SeedVR2-7B-Sharp-Quantum-MLX
- Modelo base oficial: https://huggingface.co/ByteDance-Seed/SeedVR2-7B
- Repositorio del modelo base (revisión fijada): https://huggingface.co/ByteDance-Seed/SeedVR2-7B/tree/eb0c4281d41ba3767d4f14370f0e37e9e9180c16
- Repositorio del VAE (SeedVR2-3B): https://huggingface.co/ByteDance-Seed/SeedVR2-3B/tree/37255ff8cccfb01071b87f635a5948ca8d53117c
- Repositorio oficial de SeedVR2: https://github.com/ByteDance-Seed/SeedVR
- Artículo arXiv: https://arxiv.org/abs/2506.05301
- Conversor Quantum Video Upscaler: https://github.com/exalandru/Quantum-Video-Upscaler
