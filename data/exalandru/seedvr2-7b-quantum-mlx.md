# exalandru/SeedVR2-7B-Quantum-MLX

## Resumen

SeedVR2-7B-Quantum-MLX es una conversión no oficial del modelo de restauración de vídeo SeedVR2-7B de ByteDance Seed, empaquetada en formato MLX para Apple Silicon. El modelo original es un modelo de difusión de un solo paso ("one-step") para restauración y superresolución de vídeo, publicado en el artículo arXiv 2506.05301. Esta versión, mantenida por el usuario exalandru, ofrece los pesos del DiT (Diffusion Transformer) cuantizados en 8, 6 y 4 bits mediante cuantización afín de MLX, junto con un VAE compartido en fp16.

El problema que resuelve es la restauración de vídeo de baja calidad (ruido, compresión, baja resolución) en un único paso de difusión, lo que reduce drásticamente el coste computacional frente a modelos de difusión multi-paso. La relevancia de esta conversión concreta es que permite ejecutar el modelo de 7B parámetros en equipos Apple Silicon con memoria unificada de 32 GB, algo inviable con los pesos originales en fp32/bf16.

No se trata de un modelo de lenguaje: no genera texto, no soporta tool calling ni tiene capacidades de razonamiento conversacional. Es un modelo de vídeo-a-vídeo con pipeline `video-to-video`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) de un paso con VAE, según SeedVR2 (arXiv 2506.05301) |
| Parametros totales | 7B (modelo base SeedVR2-7B); tamaño de ficheros DiT: 8,84 GB (q8), 6,80 GB (q6), 4,76 GB (q4) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vídeo, no de texto) |
| Tipos de cuantizacion | MLX affine quantization a 8, 6 y 4 bits, group size 64 (pesos empaquetados uint32 + escalas y sesgos bfloat16) |
| Idiomas soportados | no disponible (modelo de vídeo, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (DiT en bfloat16 cuantizado; VAE en float16), manifiestos quantum-model.json |
| Libreria | mlx |
| Tamano del repo | 20,9 GB |
| Modelo base | ByteDance-Seed/SeedVR2-7B (revisión eb0c4281d41ba3767d4f14370f0e37e9e9180c16) |
| Pipeline | video-to-video |

## Arquitectura y entrenamiento

El modelo se basa en SeedVR2, un modelo de restauración de vídeo mediante difusión adversaria de post-entrenamiento en un solo paso. La arquitectura combina un Diffusion Transformer (DiT) de 7B parámetros con un VAE (0,50 GB en fp16 en esta conversión). El artículo original describe un esquema de difusión de un paso que evita las decenas de pasos de muestreo típicas de los modelos de difusión estándar, lo que hace viable la restauración de vídeo a resolución y duración prácticas.

Esta conversión concreta no ha realizado entrenamiento, fine-tuning ni merging. Los cambios respecto al checkpoint oficial son: conversión del `.pth` fp32 a safetensors bf16 (cada tensor casteado una vez), cuantización afín de MLX a 8/6/4 bits con group size 64 en las capas lineales de los bloques transformer del DiT (`attn.proj_qkv`, `attn.proj_out`, `mlp.*`), y re-guardado del VAE en float16. El resto de tensores del DiT permanecen en bfloat16. El conversor utilizado es Quantum Video Upscaler (exalandru/Quantum-Video-Upscaler) en el commit 6484e6713ed18f096959dccd56fd6be22f8a4a64, con un cambio de una línea para permitir 4 bits (`allowedBits = [8, 6, 4]`).

## Capacidades

- Restauración y superresolución de vídeo en un solo paso de difusión (pipeline video-to-video).
- Eliminación de ruido, artefactos de compresión y degradaciones de baja resolución en vídeo.
- Tres variantes de precisión (q8, q6, q4) para ajustar el uso de memoria en Apple Silicon.
- Ejecución nativa en Apple Silicon mediante MLX (memoria unificada).
- No soporta generación de texto, razonamiento, código, matemáticas, visión general ni audio.
- No soporta tool calling, function calling ni agentes.
- No tiene capacidades multilingües (no es un modelo lingüístico).
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Restauración de archivo audiovisual: el modelo puede procesar vídeo antiguo o degradado (grabaciones VHS, cine digitalizado) para eliminar ruido y artefactos de compresión en un único paso de difusión, reduciendo el tiempo de proceso frente a pipelines multi-paso.
- Mejora de vídeo de baja resolución para redes sociales: escalado y limpieza de clips grabados con móviles o cámaras de baja calidad antes de su publicación, ejecutándose localmente en un Mac con 32 GB de memoria unificada.
- Postproducción en flujos de trabajo con Apple Silicon: integración en aplicaciones de escritorio (Quantum Video Upscaler, Quantum Image Upscaler) que cargan los pesos desde su almacén de modelos compartido, sin necesidad de GPU NVIDIA ni de PyTorch.
- Restauración de material de vigilancia o cámaras de baja calidad: mejora de legibilidad y reducción de artefactos en grabaciones comprimidas, aprovechando que el modelo es de un solo paso y por tanto apto para lotes grandes.
- Prototipado e investigación en restauración de vídeo: evaluación de la calidad de cuantizaciones 8/6/4 bits de un DiT de 7B en hardware de consumo Apple, comparando fidelidad frente al checkpoint oficial.
- Restauración de vídeo para preservación digital en entornos sin GPU dedicada: despliegue en estaciones de trabajo Mac con memoria unificada de 32 GB, usando la variante q4 (5,26 GB de descarga total) para minimizar el espacio en disco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica únicamente que cada variante se cargó y ejecutó de extremo a extremo en un clip de prueba corto (smoke test), sin evaluación de calidad publicada.

## Requisitos de hardware

- Memoria unificada recomendada: 32 GB para las tres variantes (q8, q6 y q4), según la model card.
- Descarga total por variante (DiT + VAE): 9,34 GB (q8), 7,30 GB (q6), 5,26 GB (q4); el VAE (0,50 GB, fp16) es compartido.
- Hardware objetivo: Apple Silicon con MLX (memoria unificada). No es un drop-in para PyTorch ni diffusers.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por esta conversión, que depende de MLX.
- Despliegue: aplicaciones Quantum Suite (Quantum Video Upscaler, Quantum Image Upscaler) mediante su almacén de modelos compartido; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vídeo MLX).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SeedVR2-7B-Quantum-MLX (este) | 7B (DiT) + VAE | no aplica (vídeo) | MLX safetensors cuantizado 8/6/4 bits | Apache 2.0 | Hugging Face (exalandru), no oficial |
| ByteDance-Seed/SeedVR2-7B | 7B (DiT) + VAE | no aplica (vídeo) | PyTorch `.pth` fp32 | Apache 2.0 | Hugging Face (oficial ByteDance) |
| ByteDance-Seed/SeedVR2-3B | 3B (DiT) + VAE | no aplica (vídeo) | PyTorch `.pth` fp32 | Apache 2.0 | Hugging Face (oficial ByteDance) |

No se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: no es una release de ByteDance; los pesos se derivan del checkpoint oficial mediante un conversor de terceros.
- Sin evaluación de calidad publicada: solo se ha realizado un smoke test de ejecución; no hay métricas de fidelidad (PSNR, SSIM, LPIPS) para las variantes cuantizadas.
- La cuantización a 4 y 6 bits puede degradar la calidad de restauración frente al checkpoint fp32/bf16 original; no se cuantifica esa pérdida.
- Dependencia exclusiva de MLX y Apple Silicon: no es un drop-in para PyTorch ni diffusers, lo que limita su uso en entornos con GPU NVIDIA.
- Requiere 32 GB de memoria unificada recomendada incluso en la variante q4, lo que excluye Macs con menos memoria.
- No es un modelo de lenguaje: no debe evaluarse ni usarse para tareas de texto, código, razonamiento o agentes.
- Licencia Apache 2.0 heredada del modelo original; se debe consultar el fichero NOTICE para la atribución upstream y la declaración de cambios.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/exalandru/SeedVR2-7B-Quantum-MLX
- Modelo base oficial: https://huggingface.co/ByteDance-Seed/SeedVR2-7B
- Modelo base 3B (origen del VAE): https://huggingface.co/ByteDance-Seed/SeedVR2-3B
- Repositorio SeedVR2: https://github.com/ByteDance-Seed/SeedVR
- Artículo arXiv: https://arxiv.org/abs/2506.05301
- Conversor Quantum Video Upscaler: https://github.com/exalandru/Quantum-Video-Upscaler
