# exalandru/SeedVR2-7B-Quantum-MLX

## Resumen

SeedVR2-7B-Quantum-MLX es una conversión no oficial a MLX del modelo SeedVR2-7B de ByteDance Seed, un restaurador de vídeo basado en difusión de un solo paso (one-step diffusion) presentado en el artículo arXiv 2506.05301. El repositorio, publicado por el usuario exalandru, contiene los pesos del transformador DiT cuantizados en tres precisiones (8, 6 y 4 bits) para su ejecución en Apple Silicon mediante el framework MLX, junto con un VAE compartido en fp16.

El modelo original resuelve el problema de la restauración y superresolución de vídeo de calidad variable: eliminación de ruido, corrección de artefactos de compresión y aumento de resolución en una sola pasada de difusión, evitando los pipelines iterativos habituales. La conversión a MLX y la cuantización permiten ejecutar un modelo de 7B parámetros en memoria unificada de Apple Silicon, un entorno donde las alternativas basadas en PyTorch/CUDA no están disponibles de forma nativa.

Este repositorio no es un lanzamiento oficial de ByteDance y no constituye un sustituto directo de PyTorch o diffusers: los archivos están pensados para ser instalados y cargados por las aplicaciones Quantum Suite (Quantum Video Upscaler, Quantum Image Upscaler) a través de su almacén de modelos compartido. No se ha publicado ninguna evaluación de calidad; solo se ha realizado una prueba de humo (smoke test) end-to-end sobre un clip corto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Difusión one-step con backbone DiT (Diffusion Transformer); VAE separado |
| Parámetros totales | 7B (DiT, según nombre del modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | MLX-affine a 8, 6 y 4 bits, group size 64 (pesos uint32 empaquetados + escalas y sesgos bfloat16); VAE en fp16; resto de tensores del DiT en bfloat16 |
| Idiomas soportados | No disponible (modelo de vídeo, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (DiT cuantizado + VAE fp16), manifiesto quantum-model.json por variante |

Tamaños por variante:

| Variante | Carpeta | Tamaño DiT | Descarga total (DiT + VAE) | Memoria unificada recomendada |
|---|---|---|---|---|
| q8 (8 bits) | `q8/` | 8,84 GB | 9,34 GB | 32 GB |
| q6 (6 bits) | `q6/` | 6,80 GB | 7,30 GB | 32 GB |
| q4 (4 bits) | `q4/` | 4,76 GB | 5,26 GB | 32 GB |

El VAE (0,50 GB, fp16) es compartido por las tres variantes y se descarga una sola vez.

## Arquitectura y entrenamiento

El modelo base SeedVR2 es un restaurador de vídeo por difusión de un solo paso entrenado con post-entrenamiento adversario (diffusion adversarial post-training), según el título del artículo. La arquitectura combina un transformador DiT para el proceso de difusión y un VAE para la codificación y decodificación del espacio latente. El checkpoint original se distribuye como `seedvr2_ema_7b.pth` (fp32) y el VAE proviene del repositorio SeedVR2-3B (`ema_vae.pth`).

La conversión realizada en este repositorio no incluye entrenamiento, fine-tuning ni merging. El proceso consiste en: (1) cast del checkpoint fp32 a bf16 safetensors, tensor a tensor; (2) cuantización MLX-affine de las capas lineales de los bloques transformer del DiT (`attn.proj_qkv`, `attn.proj_out`, `mlp.*`) a 8, 6 o 4 bits con group size 64, generando una carpeta por variante; (3) re-guardado del VAE en float16. Los nombres de tensor son los oficiales. El conversor utilizado es Quantum Video Upscaler (exalandru/Quantum-Video-Upscaler) en el commit `6484e6713ed18f096959dccd56fd6be22f8a4a64`, con un cambio de una línea para permitir 4 bits (`allowedBits = [8, 6, 4]`). No se documentan innovaciones técnicas adicionales más allá de las del modelo original (difusión one-step).

## Capacidades

- Restauración de vídeo: eliminación de ruido, corrección de artefactos de compresión y recuperación de detalle en un solo paso de difusión.
- Superresolución de vídeo (video-to-video): aumento de resolución manteniendo coherencia temporal, según la tarea del pipeline `video-to-video`.
- Procesamiento de imagen: las aplicaciones Quantum Suite incluyen también un upscaler de imagen, aunque la model card no detalla el rendimiento específico en imagen.
- Ejecución en Apple Silicon: soporte nativo vía MLX, con variantes cuantizadas para ajustar el uso de memoria unificada.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-step ni procesamiento de texto o audio: es un modelo exclusivamente de visión/vídeo.
- Capacidades multilingües: no aplica (modelo de vídeo).

## Casos de uso

- Restauración de archivos audiovisuales históricos: el modelo puede procesar material antiguo con ruido y artefactos de compresión en una sola pasada de difusión, lo que reduce el coste computacional frente a pipelines iterativos.
- Superresolución de vídeo en flujos de postproducción: útil para generar versiones de mayor resolución de clips rodados a baja resolución, con coherencia temporal gracias al diseño de difusión sobre vídeo.
- Limpieza de vídeo comprimido para plataformas de streaming: corrección de artefactos de bloque y banding antes de la re-codificación, mejorando la calidad percibida sin re-grabar el contenido.
- Procesamiento local en Mac con Apple Silicon: la variante q4 (5,26 GB de descarga total) permite ejecutar el modelo en equipos con 32 GB de memoria unificada, habilitando flujos de restauración sin GPU dedicada ni conexión a la nube.
- Restauración de vídeo de vigilancia o cámaras de baja calidad: mejora de la legibilidad de escenas con ruido y baja resolución, siempre que se respeten las consideraciones legales y de privacidad.
- Preprocesado para pipelines de visión por computador: mejora de la calidad de entrada para modelos de detección o segmentación que se benefician de vídeo restaurado.
- Integración en las apps Quantum Suite: uso directo a través de Quantum Video Upscaler y Quantum Image Upscaler mediante su almacén de modelos compartido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica únicamente que cada variante se cargó y ejecutó end-to-end sobre un clip corto de prueba (smoke test), sin evaluación de calidad publicada. No se dispone de métricas como PSNR, SSIM, LPIPS ni comparativas con otros modelos.

## Requisitos de hardware

- Memoria unificada recomendada: 32 GB para las tres variantes (q8, q6 y q4), según la model card.
- VRAM estimada (si se portara a GPU dedicada): no disponible; el repositorio está orientado exclusivamente a Apple Silicon vía MLX.
- GPU recomendadas: no aplica en el sentido habitual; el modelo requiere Apple Silicon con memoria unificada. No se especifican chips concretos (M1/M2/M3/M4) en la información disponible.
- ¿Cabe en GPU de consumo? No disponible para el ecosistema CUDA; el formato MLX no es compatible con PyTorch/diffusers.
- Opciones de despliegue: exclusivamente las apps Quantum Suite (Quantum Video Upscaler, Quantum Image Upscaler) a través de su almacén de modelos compartido. No es un drop-in para vLLM, llama.cpp, Ollama, TGI ni diffusers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SeedVR2-7B-Quantum-MLX (este) | 7B (DiT) | No disponible | Restauración/superresolución de vídeo | Apache 2.0 | MLX, Apple Silicon, vía Quantum Suite |
| SeedVR2-7B (ByteDance-Seed) | 7B (DiT) | No disponible | Restauración/superresolución de vídeo | Apache 2.0 | PyTorch, checkpoint fp32 `.pth` |
| SeedVR2-3B (ByteDance-Seed) | 3B (DiT) | No disponible | Restauración/superresolución de vídeo | No disponible en la información | PyTorch; su VAE se reutiliza en este repo |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada. Otras alternativas de restauración de vídeo no se detallan en la model card.

## Limitaciones y advertencias

- No es un lanzamiento oficial de ByteDance; los pesos han sido convertidos y cuantizados por un tercero (exalandru).
- No se ha publicado ninguna evaluación de calidad: solo un smoke test end-to-end. La degradación introducida por la cuantización a 6 y 4 bits no está medida.
- No es compatible con PyTorch ni diffusers: requiere las aplicaciones Quantum Suite y el runtime MLX.
- Restringido a Apple Silicon; no se puede desplegar en GPU NVIDIA/AMD ni en servidores x86 convencionales.
- Licencia Apache 2.0, que permite uso comercial, pero se debe consultar el archivo NOTICE para la atribución upstream y la declaración de cambios.
- Riesgo de artefactos o alucinaciones visuales inherentes a los modelos de difusión en restauración: posible generación de detalle inexistente en zonas de baja información.
- Sin información sobre sesgos, composición del dataset de entrenamiento ni limitaciones idiomáticas o culturales.
- Idiomas soportados: no disponible (modelo de vídeo).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exalandru/SeedVR2-7B-Quantum-MLX
- Modelo base: https://huggingface.co/ByteDance-Seed/SeedVR2-7B
- Repositorio del VAE (SeedVR2-3B): https://huggingface.co/ByteDance-Seed/SeedVR2-3B
- Artículo arXiv: https://arxiv.org/abs/2506.05301
- Repositorio oficial SeedVR2: https://github.com/ByteDance-Seed/SeedVR
- Conversor Quantum Video Upscaler: https://github.com/exalandru/Quantum-Video-Upscaler
