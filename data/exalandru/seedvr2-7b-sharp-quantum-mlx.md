# exalandru/SeedVR2-7B-Sharp-Quantum-MLX

## Resumen
SeedVR2-7B-Sharp-Quantum-MLX es una conversión cuantizada en formato MLX del modelo SeedVR2 7B Sharp, un modelo de restauración de vídeo basado en difusión de un solo paso desarrollado por ByteDance Seed. El repositorio, mantenido por el usuario exalandru y no oficial de ByteDance, adapta los pesos originales en PyTorch (fp32) a safetensors en bf16 y cuantiza las capas lineales de los bloques transformer del DiT a 8, 6 y 4 bits mediante cuantización afín de MLX con tamaño de grupo 64.

El modelo resuelve el problema de la superresolución y restauración de vídeo en hardware Apple Silicon, ofreciendo tres variantes (q8, q6 y q4) que reducen el espacio en disco y la memoria unificada necesaria hasta 5,26 GB en el caso de 4 bits. Es relevante porque permite ejecutar un modelo de restauración de vídeo de 7B parámetros en equipos Mac con memoria unificada de 32 GB, algo inviable con los pesos originales en fp32.

La arquitectura subyacente es un DiT (Diffusion Transformer) de 7B parámetros con un VAE compartido en fp16 (0,50 GB). El contexto y los idiomas no aplican a este tipo de modelo, orientado exclusivamente a vídeo-to-vídeo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con VAE, difusión de un solo paso |
| Parametros totales | 7B (según nombre del checkpoint base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vídeo, no de texto) |
| Tipos de cuantizacion | 8 bits, 6 bits y 4 bits (afín MLX, grupo 64); VAE en fp16 |
| Idiomas soportados | No disponible (modelo de vídeo, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (DiT en bf16 con capas lineales cuantizadas; VAE en fp16) |

## Arquitectura y entrenamiento
SeedVR2 es un modelo de restauración de vídeo basado en difusión de un solo paso, entrenado mediante post-entrenamiento adversarial con difusión según el paper arXiv:2506.05301 de ByteDance Seed. El componente principal es un Diffusion Transformer (DiT) de 7B parámetros en su variante "sharp", acompañado de un VAE que codifica y decodifica los fotogramas de vídeo.

Esta conversión concreta no implica entrenamiento, fine-tuning ni merging: los pesos originales en fp32 se convierten a bf16 safetensors y las capas lineales de los bloques transformer del DiT (`attn.proj_qkv`, `attn.proj_out`, `mlp.*`) se cuantizan con cuantización afín de MLX a 8, 6 o 4 bits con grupo de 64, empaquetando los pesos en `uint32` con escalas y sesgos en `bfloat16`. El resto de tensores del DiT permanecen en bf16. El VAE se guarda en fp16. Los nombres de tensores son los oficiales. El conversor utilizado es Quantum Video Upscaler (`exalandru/Quantum-Video-Upscaler`) con un cambio de una línea para permitir 4 bits.

## Capacidades
- Restauración y superresolución de vídeo (video-to-video) en un solo paso de difusión.
- Mejora de nitidez y calidad en vídeos de baja resolución o degradados.
- Procesamiento de fotogramas de vídeo mediante el DiT y el VAE acoplados.
- Ejecución en Apple Silicon mediante la librería MLX.
- Soporte de tres niveles de cuantización (8, 6 y 4 bits) para ajustar memoria y calidad.
- No dispone de capacidades de generación de texto, tool calling, agentes, razonamiento multi-paso, visión general ni audio.

## Casos de uso
- Restauración de vídeo doméstico antiguo en Mac: el modelo puede procesar clips de baja resolución y aplicar superresolución en un solo paso, aprovechando la variante q4 (5,26 GB) en equipos con 32 GB de memoria unificada.
- Mejora de material de archivo para edición: restauración de metraje degradado antes de montaje final, usando la variante q8 (9,34 GB) cuando se prioriza calidad sobre huella de memoria.
- Flujos de postproducción en Apple Silicon: integración en pipelines que ya operan en Mac Studio o MacBook Pro con MLX, evitando depender de GPUs NVIDIA.
- Superresolución de vídeo para redes sociales: escalado de clips cortos a mayor resolución en local sin subir contenido a servicios en la nube.
- Prototipado e investigación en restauración de vídeo: evaluación de las variantes cuantizadas frente a los pesos originales en entornos de desarrollo con Apple Silicon.
- Aplicaciones de escritorio mediante Quantum Suite: el modelo se carga desde las apps Quantum Video Upscaler y Quantum Image Upscaler a través de su almacén de modelos compartido, no como drop-in de PyTorch o diffusers.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica únicamente que cada variante se cargó y ejecutó de extremo a extremo en un clip corto de prueba (smoke test), sin evaluación de calidad publicada.

## Requisitos de hardware
- VRAM / memoria unificada recomendada: 32 GB para las tres variantes (q8, q6 y q4).
- Tamaño de descarga total (DiT + VAE): 9,34 GB (q8), 7,30 GB (q6), 5,26 GB (q4); el VAE compartido ocupa 0,50 GB en fp16.
- Tamaño del DiT: 8,84 GB (q8), 6,80 GB (q6), 4,76 GB (q4).
- GPU recomendadas: equipos Apple Silicon con al menos 32 GB de memoria unificada (Mac Studio, MacBook Pro de gama alta). No está diseñado para GPUs NVIDIA.
- Cabe en consumer GPU: no aplica en el sentido habitual; requiere Apple Silicon con MLX.
- Opciones de despliegue: únicamente mediante las apps Quantum Suite (Quantum Video Upscaler, Quantum Image Upscaler) y su almacén de modelos compartido; no es compatible como drop-in con PyTorch, diffusers, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SeedVR2-7B-Sharp-Quantum-MLX (este) | 7B | No aplica | Apache 2.0 | Hugging Face, MLX | Cuantizado 8/6/4 bits, solo Apple Silicon |
| ByteDance-Seed/SeedVR2-7B (original) | 7B | No aplica | Apache 2.0 | Hugging Face, PyTorch | Pesos originales fp32, no cuantizados |
| ByteDance-Seed/SeedVR2-3B | 3B | No aplica | Apache 2.0 | Hugging Face | Variante menor del mismo modelo base |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias
- No es una release oficial de ByteDance; es una conversión de terceros (exalandru).
- No se ha publicado evaluación de calidad de las variantes cuantizadas; solo se realizó un smoke test.
- La cuantización a 4, 6 y 8 bits puede degradar la calidad de restauración respecto a los pesos originales en fp32.
- No es compatible con PyTorch ni diffusers; solo funciona con las apps Quantum Suite en Apple Silicon.
- Requiere al menos 32 GB de memoria unificada incluso en la variante de 4 bits.
- No tiene capacidades de texto, idioma, tool calling ni agentes; es exclusivamente un modelo de vídeo-to-vídeo.
- La licencia Apache 2.0 permite uso comercial, pero se debe respetar el NOTICE de atribución upstream y la declaración de cambios.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación comunitaria.

## Enlaces
- Hugging Face: https://huggingface.co/exalandru/SeedVR2-7B-Sharp-Quantum-MLX
- Modelo base: https://huggingface.co/ByteDance-Seed/SeedVR2-7B
- Modelo base 3B (origen del VAE): https://huggingface.co/ByteDance-Seed/SeedVR2-3B
- Repositorio SeedVR2: https://github.com/ByteDance-Seed/SeedVR
- Paper arXiv: https://arxiv.org/abs/2506.05301
- Conversor Quantum Video Upscaler: https://github.com/exalandru/Quantum-Video-Upscaler
