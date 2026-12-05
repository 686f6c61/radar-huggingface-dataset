# exalandru/SeedVR2-6bit-mlx

## Resumen

SeedVR2-6bit-mlx es una conversión a MLX del modelo SeedVR2 de ByteDance Seed, un restaurador y escalador de vídeo de un solo paso (one-step) basado en difusión con post-entrenamiento adversario. El modelo original se publica bajo licencia Apache-2.0 y esta conversión, mantenida por el usuario exalandru, adapta los pesos para su ejecución en Apple Silicon mediante el framework MLX, cuantizando el transformador (DiT) a 6 bits para reducir el uso de memoria.

El paquete incluye tres variantes del DiT (3B, 7B y 7B sharp) más un VAE compartido en fp16. La cuantización afecta únicamente a las capas lineales de los bloques transformer (atención y MLP), mientras que embeddings, normalizaciones, modulaciones adaptativas y proyecciones de entrada/salida se mantienen en bfloat16. El VAE se conserva en float16.

Es relevante para desarrolladores que quieran ejecutar restauración de vídeo de alta calidad en hardware Apple (Mac con chip M-series) sin depender de CUDA, integrándolo en herramientas como Quantum Video Upscaler. No se trata de un modelo de lenguaje: es un modelo de vídeo-a-vídeo especializado en superresolución y restauración.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con VAE, post-entrenamiento adversario one-step |
| Parametros totales | 3B (variante 3B) y 7B (variantes 7B y 7B sharp) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vídeo, no de texto) |
| Tipos de cuantizacion | DiT: affine 6 bits, group size 64 (uint32 empaquetado + escalas/biases bfloat16); VAE: float16 |
| Idiomas soportados | no disponible (no aplica, modelo de vídeo) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

SeedVR2 emplea una arquitectura de difusión basada en transformer (DiT) combinada con un VAE, entrenada mediante post-entrenamiento adversario para lograr restauración de vídeo en un solo paso. El modelo original fue desarrollado por ByteDance Seed y se describe en el artículo arXiv:2506.05301 ("SeedVR2: One-Step Video Restoration via Diffusion Adversarial Post-Training"). Esta conversión no incluye entrenamiento, fine-tuning ni merging: parte de los checkpoints oficiales en fp32 y aplica cuantización affine de 6 bits con group size 64 a las capas lineales de los bloques transformer, manteniendo el resto en bfloat16.

La conversión es determinista: los nombres de tensores son los oficiales y los ficheros safetensors están alineados a 8 bytes con nombres ordenados. El DiT debe ejecutarse en bfloat16 porque fp16 desborda en esta red. El VAE se convierte una sola vez desde fp32 a float16. Los embeddings de texto de condicionamiento (pos_emb.pt y neg_emb.pt del repositorio original) no están incluidos en este paquete.

## Capacidades

- Restauración de vídeo: eliminación de ruido, artefactos de compresión y degradaciones en vídeo.
- Superresolución de vídeo (upscaling) en un solo paso.
- Procesamiento vídeo-a-vídeo (pipeline video-to-video).
- Tres variantes de calidad: 3B (más ligera), 7B (equilibrada) y 7B sharp (orientada a nitidez).
- Ejecución en Apple Silicon mediante MLX.
- No soporta tool calling, agentes, texto, visión estática ni audio: es exclusivamente un modelo de restauración de vídeo.

## Casos de uso

- Restauración de archivos audiovisuales antiguos: el modelo puede limpiar ruido y artefactos de compresión en material de archivo antes de su digitalización, aprovechando su capacidad de restauración en un solo paso.
- Superresolución de vídeo para streaming: permite escalar contenido de baja resolución a resoluciones mayores en pipelines de preprocesado, ejecutándose en Macs con chip M-series sin GPU NVIDIA.
- Postproducción en estudios con hardware Apple: integrable en flujos de trabajo de edición que ya operan en macOS, usando la variante 3B para previsualización y la 7B para render final.
- Mejora de vídeo generado por IA: reduce artefactos y mejora la nitidez de clips sintéticos, con la variante 7B sharp orientada a resultados más definidos.
- Restauración de vídeo de vigilancia o grabaciones de baja calidad: el modelo puede recuperar detalle en metraje degradado para análisis posterior.
- Prototipado e investigación en restauración de vídeo: al estar en MLX y con licencia Apache-2.0, sirve para experimentar en entornos Apple sin depender de CUDA, integrándose en herramientas como Quantum Video Upscaler.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el DiT 3B ocupa 2,83 GB en disco y el 7B 6,80 GB; el VAE añade 0,50 GB. El repositorio completo pesa 16,9 GB.
- Hardware objetivo: Apple Silicon (chips M-series) mediante MLX; no está pensado para GPU NVIDIA ni CUDA.
- Cabe en equipos consumer Apple con memoria unificada suficiente; el tamaño exacto de memoria en ejecución no está disponible en la información proporcionada.
- Despliegue: framework MLX y la herramienta Quantum Video Upscaler (repositorio del autor); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SeedVR2-6bit-mlx (esta ficha) | 3B / 7B | no aplica | Apache-2.0 | Hugging Face, MLX | Cuantizado 6 bits, Apple Silicon |
| SeedVR2 (original, ByteDance Seed) | 3B / 7B | no aplica | Apache-2.0 | Hugging Face, PyTorch | Pesos fp32 oficiales |
| exalandru/seedvr2-8bit-mlx | 3B / 7B | no aplica | Apache-2.0 | Hugging Face, MLX | Variante 8 bits del mismo autor |
| Otros restauradores de vídeo | no disponible | no aplica | no disponible | no disponible | Sin datos comparables en la información disponible |

## Limitaciones y advertencias

- Es un modelo de vídeo, no de texto: no admite prompts de lenguaje, tool calling ni razonamiento multi-step.
- La cuantización a 6 bits puede introducir pérdida de calidad frente a los pesos fp32 originales; no se han publicado métricas que lo cuantifiquen.
- El DiT debe ejecutarse en bfloat16; usar fp16 provoca desbordamiento.
- No se incluyen los embeddings de texto de condicionamiento (pos_emb.pt, neg_emb.pt), por lo que pueden ser necesarios desde el repositorio original.
- Dependencia del ecosistema MLX y de hardware Apple Silicon; no es portable directamente a CUDA sin reconversión.
- Licencia Apache-2.0 permite uso comercial, pero debe conservarse el aviso de copyright de ByteDance y documentarse los ficheros modificados según la sección 4(b).
- Riesgo de artefactos o alucinaciones visuales en escenas complejas; no hay datos publicados sobre sesgos.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria conocida.

## Enlaces

- Hugging Face: https://huggingface.co/exalandru/SeedVR2-6bit-mlx
- Variante 8 bits: https://huggingface.co/exalandru/seedvr2-8bit-mlx
- Modelo base 3B: https://huggingface.co/ByteDance-Seed/SeedVR2-3B
- Modelo base 7B: https://huggingface.co/ByteDance-Seed/SeedVR2-7B
- Repositorio oficial SeedVR2: https://github.com/ByteDance-Seed/SeedVR
- Herramienta Quantum Video Upscaler: https://github.com/exalandru/Quantum-Video-Upscaler
- MLX: https://github.com/ml-explore/mlx
- Artículo: https://arxiv.org/abs/2506.05301
