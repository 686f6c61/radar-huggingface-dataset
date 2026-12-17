# exalandru/SeedVR2-3B-Quantum-MLX

## Resumen

SeedVR2-3B-Quantum-MLX es una conversión no oficial a formato MLX del modelo de restauración de vídeo SeedVR2-3B de ByteDance Seed, publicada por el usuario exalandru. SeedVR2 es un modelo de difusión de un solo paso (one-step diffusion) diseñado para restauración y superresolución de vídeo, presentado en el artículo arXiv 2506.05301 ("SeedVR2: One-Step Video Restoration via Diffusion Adversarial Post-Training"). El repositorio contiene los pesos del DiT (3B parámetros) cuantizados en tres precisiones (8, 6 y 4 bits) para su ejecución en Apple Silicon mediante MLX.

El modelo resuelve el problema de restaurar vídeo de baja calidad (ruido, compresión, baja resolución) en un único paso de difusión, lo que reduce drásticamente el coste computacional frente a modelos de difusión multi-paso. La relevancia de esta conversión concreta es que permite ejecutar un modelo de restauración de vídeo de 3B parámetros en memoria unificada de 16 GB en equipos Apple Silicon, algo inviable con los pesos originales en fp32.

Esta ficha describe la conversión MLX publicada en Hugging Face, no la versión oficial de ByteDance. La información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks del modelo original es limitada en la model card proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de un solo paso con VAE compartido; arquitectura exacta no disponible en la informacion proporcionada |
| Parametros totales | 3B (DiT); VAE adicional de 0,50 GB en fp16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vídeo, no de texto) |
| Tipos de cuantizacion | MLX-affine en 8, 6 y 4 bits, group size 64 (pesos empaquetados en uint32, escalas y sesgos en bfloat16); resto de tensores en bfloat16; VAE en float16 |
| Idiomas soportados | No disponible (modelo de vídeo, sin componente lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); manifiesto quantum-model.json por variante |

Tamaños por variante:

| Variante | Carpeta | Tamano DiT | Descarga total (DiT + VAE) | Memoria unificada recomendada |
|---|---|---|---|---|
| q8 (8 bits) | `q8/` | 3,66 GB | 4,16 GB | 16 GB |
| q6 (6 bits) | `q6/` | 2,83 GB | 3,33 GB | 16 GB |
| q4 (4 bits) | `q4/` | 2,00 GB | 2,50 GB | 16 GB |

## Arquitectura y entrenamiento

SeedVR2 es un modelo de restauración de vídeo basado en difusión de un solo paso con post-entrenamiento adversarial (diffusion adversarial post-training), según el título del artículo arXiv 2506.05301. La arquitectura del DiT y los detalles del entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada; la model card solo cita el artículo y el checkpoint oficial.

En cuanto a esta conversión concreta, el checkpoint oficial fp32 (`.pth`) se convirtió a bf16 safetensors (cada tensor casteado una vez desde el original fp32). Las capas lineales de los bloques transformer del DiT (`attn.proj_qkv`, `attn.proj_out`, `mlp.*`) se cuantizaron con MLX-affine a 8, 6 o 4 bits con group size 64, generando una carpeta por variante. El resto de tensores del DiT permanecen en bfloat16 y el VAE se guardó en float16. No hubo entrenamiento, fine-tuning ni merging; los nombres de tensores son los oficiales. El conversor utilizado es Quantum Video Upscaler (exalandru/Quantum-Video-Upscaler) en el commit `6484e6713ed18f096959dccd56fd6be22f8a4a64`, con un cambio de una línea para permitir 4 bits (`allowedBits = [8, 6, 4]`).

## Capacidades

- Restauración de vídeo y superresolución de vídeo en un solo paso de difusión.
- Pipeline `video-to-video`: toma un vídeo de entrada y produce un vídeo restaurado/mejorado.
- Procesamiento de imagen fija a través de las aplicaciones Quantum Image Upscaler, según la model card.
- Ejecución en Apple Silicon mediante MLX (memoria unificada).
- Tres niveles de cuantización seleccionables (8, 6 y 4 bits) para ajustar tamaño y calidad.
- No dispone de capacidades de generación de texto, tool calling, agentes ni multilingüismo; es un modelo exclusivamente de vídeo/imagen.
- No se documentan capacidades de audio ni de razonamiento multi-paso.

## Casos de uso

- Restauración de vídeo doméstico antiguo: el modelo puede tomar grabaciones con ruido, artefactos de compresión o baja resolución y devolver una versión restaurada en un único paso de difusión, lo que hace viable procesar clips en un Mac con 16 GB de memoria unificada.
- Superresolución de vídeo para redes sociales: para reescalar material de archivo a resoluciones mayores antes de publicarlo, usando la variante q8 para máxima fidelidad o q4 para minimizar el uso de memoria.
- Mejora de material de archivo para documentales: restauración de metraje histórico degradado en flujos de postproducción ejecutados localmente en Apple Silicon, sin depender de GPU NVIDIA ni de servicios en la nube.
- Limpieza de vídeo de vigilancia o cámaras de baja calidad: reducción de ruido y artefactos de compresión para facilitar la revisión visual del material.
- Preprocesado para pipelines de visión por computador: mejorar la calidad de entrada de vídeo antes de pasarlo a modelos de detección o seguimiento, reduciendo falsos negativos por baja resolución.
- Restauración de clips para edición en movilidad: al caber en 16 GB de memoria unificada, se puede ejecutar en un MacBook para preparar material antes de una edición, usando q6 como compromiso entre tamaño y calidad.
- Procesamiento por lotes de imágenes fijas: mediante Quantum Image Upscaler, aplicar el mismo modelo a fotografías para reescalado y limpieza.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que cada variante se cargó y ejecutó de extremo a extremo en un clip corto de prueba (smoke test) y que no se publica ninguna evaluación de calidad. No se dispone de datos de PSNR, SSIM, LPIPS ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- Memoria unificada recomendada: 16 GB para las tres variantes (q8, q6 y q4), según la model card.
- Descarga total por variante: 4,16 GB (q8), 3,33 GB (q6) y 2,50 GB (q4), incluyendo el VAE compartido de 0,50 GB.
- Hardware objetivo: Apple Silicon (MLX). No es un drop-in para PyTorch ni diffusers.
- GPU NVIDIA (A100, H100, RTX 4090): no aplica; estos pesos están en formato MLX y no se cargan en esos entornos.
- Cabe en equipos consumer Apple con 16 GB de memoria unificada (MacBook Air/Pro, Mac mini con configuración de 16 GB o superior).
- Despliegue: aplicaciones Quantum Suite (Quantum Video Upscaler, Quantum Image Upscaler) a través de su almacén de modelos compartido; cada variante incluye un manifiesto `quantum-model.json` con tamaños y SHA-256.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia estructural, se puede comparar con el checkpoint oficial del que deriva:

| Modelo | Parametros | Formato | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SeedVR2-3B-Quantum-MLX (esta ficha) | 3B (DiT) | safetensors MLX | 8/6/4 bits | Apache 2.0 | Hugging Face (exalandru) |
| ByteDance-Seed/SeedVR2-3B (oficial) | 3B (DiT) | .pth fp32 | Sin cuantizar | Apache 2.0 | Hugging Face (ByteDance-Seed) |

No se conocen en la información proporcionada otros modelos comparables de restauración de vídeo en formato MLX cuantizado.

## Limitaciones y advertencias

- Esta conversión no es una release oficial de ByteDance; los pesos se derivan del checkpoint oficial fijado en la revisión `37255ff8cccfb01071b87f635a5948ca8d53117c`.
- No se ha publicado evaluación de calidad de las variantes cuantizadas; solo un smoke test de ejecución. La degradación introducida por la cuantización a 8, 6 o 4 bits no está medida.
- Los archivos están pensados para las aplicaciones Quantum Suite y no funcionan como drop-in en PyTorch o diffusers.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni validación comunitaria.
- Licencia Apache 2.0 heredada de los pesos originales; se debe consultar el archivo `NOTICE` para la atribución al upstream y la declaración de cambios.
- Al ser un modelo de vídeo, no ofrece capacidades de texto, tool calling ni agentes; no debe evaluarse con benchmarks de lenguaje.
- Riesgo de artefactos o alucinaciones visuales propios de los modelos de difusión: la restauración puede inventar detalle inexistente en zonas muy degradadas. No hay datos publicados que cuantifiquen este riesgo.
- La cuantización de 4 bits puede introducir pérdida de fidelidad frente a 8 bits; no hay métricas que permitan decidir entre variantes más allá del tamaño.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exalandru/SeedVR2-3B-Quantum-MLX
- Modelo base oficial: https://huggingface.co/ByteDance-Seed/SeedVR2-3B
- Revisión fijada del modelo base: https://huggingface.co/ByteDance-Seed/SeedVR2-3B/tree/37255ff8cccfb01071b87f635a5948ca8d53117c
- Artículo arXiv: https://arxiv.org/abs/2506.05301
- Repositorio SeedVR2 de ByteDance: https://github.com/ByteDance-Seed/SeedVR
- Conversor Quantum Video Upscaler: https://github.com/exalandru/Quantum-Video-Upscaler
