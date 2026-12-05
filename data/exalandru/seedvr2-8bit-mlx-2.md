# exalandru/SeedVR2-8bit-mlx

## Resumen

SeedVR2-8bit-mlx es una conversión a MLX y cuantización de 8 bits de los pesos oficiales de SeedVR2, un modelo de restauración y superresolución de vídeo en un solo paso desarrollado por ByteDance Seed. El modelo original resuelve el problema de restaurar vídeo degradado (ruido, desenfoque, compresión, baja resolución) mediante un transformer de difusión (DiT) entrenado con post-entrenamiento adversario, de modo que la inferencia se completa en un único paso de difusión en lugar de las decenas habituales en modelos de difusión clásicos.

Esta variante concreta, publicada por el usuario exalandru, no entrena ni afina nada: convierte los checkpoints oficiales en fp32 a safetensors cuantizados en MLX, con los bloques transformer del DiT en 8 bits (group size 64) y el resto de tensores en bfloat16, además de un VAE compartido en float16. El objetivo es ejecutar el modelo en Apple Silicon mediante el framework MLX, integrándolo en la aplicación Quantum Video Upscaler. El repositorio incluye tres variantes del DiT (3B, 7B y 7B sharp) más el VAE, con un total de 21,8 GB.

Es relevante para desarrolladores que quieran hacer upscaling y restauración de vídeo local en Macs con chip Apple, sin depender de CUDA ni de servicios en la nube, y con licencia Apache-2.0 heredada de los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) con VAE; restauración en un solo paso |
| Parametros totales | 3B (variante 3B) y 7B (variantes 7B y 7B sharp) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vídeo, no de texto) |
| Tipos de cuantizacion | 8 bits affine, group size 64 en los Linear del DiT; resto en bfloat16; VAE en float16 |
| Idiomas soportados | no disponible (no procesa texto; los embeddings de condicionamiento no se incluyen) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo subyacente es SeedVR2, un transformer de difusión (DiT) para restauración de vídeo en un solo paso, presentado en el paper «SeedVR2: One-Step Video Restoration via Diffusion Adversarial Post-Training» (arXiv:2506.05301). La innovación principal es el post-entrenamiento adversario que permite colapsar el proceso de difusión en una única evaluación de la red, reduciendo drásticamente el coste de inferencia frente a los modelos de difusión multi-paso. El pipeline incluye un VAE que codifica y decodifica el vídeo, y el DiT opera sobre la representación latente condicionada por embeddings de texto (positivos y negativos) que en esta conversión no se incluyen.

Esta conversión MLX no introduce entrenamiento ni fine-tuning. Los pesos se obtienen de los checkpoints oficiales en fp32 (`seedvr2_ema_3b.pth`, `seedvr2_ema_7b.pth`, `seedvr2_ema_7b_sharp.pth`, `ema_vae.pth`) y se convierten de forma determinista: cada peso Linear de los bloques transformer (`attn.proj_qkv`, `attn.proj_out`, `mlp.*`) se cuantiza a 8 bits affine con group size 64 (peso `uint32` empaquetado más escalas y sesgos en bfloat16), mientras que embeddings, normas, modulación adaptativa, sesgos y proyecciones de entrada/salida quedan en bfloat16. El DiT debe ejecutarse en bfloat16 porque fp16 desborda en esta red; el VAE se guarda en float16. Los nombres de tensor son los oficiales y los ficheros safetensors son deterministas (nombres ordenados, alineación de 8 bytes).

## Capacidades

- Restauración de vídeo en un solo paso: eliminación de ruido, desenfoque y artefactos de compresión.
- Superresolución de vídeo (upscaling) con reconstrucción de detalle.
- Procesamiento vídeo-a-vídeo (pipeline `video-to-video`).
- Tres variantes de calidad: 3B (más ligera), 7B (equilibrada) y 7B sharp (orientada a nitidez).
- Ejecución nativa en Apple Silicon mediante MLX.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo generativo de vídeo, no un LLM.
- No tiene capacidades multilingües ni de texto; los embeddings de condicionamiento textual no forman parte de este repositorio.

## Casos de uso

- Restauración de archivo audiovisual: digitalizar y recuperar metraje antiguo o degradado aplicando el DiT 7B sobre cada fotograma o clip, aprovechando la restauración en un solo paso para procesar secuencias largas con un coste de cómputo acotado.
- Upscaling de vídeo de baja resolución para redes sociales: subir material grabado a 480p o 720p hasta 1080p o 4K con la variante 7B sharp, que prioriza la nitidez percibida.
- Limpieza de vídeo comprimido: eliminar artefactos de bloque y banding en material codificado con bitrates bajos antes de reeditarlo o reexportarlo.
- Preprocesado para pipelines de visión por computador: mejorar la calidad de clips de entrada antes de pasarlos a modelos de detección, seguimiento o reconocimiento, reduciendo falsos negativos por ruido.
- Postproducción local en Mac: estudiar o aplicar restauración en un Mac Studio o MacBook Pro con chip M-series sin GPU NVIDIA ni servicios en la nube, usando MLX y la app Quantum Video Upscaler.
- Prototipado e investigación en restauración de vídeo: comparar las variantes 3B, 7B y 7B sharp sobre el mismo clip para evaluar el compromiso entre velocidad y fidelidad antes de escalar a producción.
- Restauración de material de vigilancia o domótica: mejorar clips de cámaras de baja calidad para revisión humana, con la variante 3B si la latencia es crítica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el DiT 3B ocupa 3,66 GB en disco y el 7B 8,84 GB; en ejecución hay que sumar activaciones y el VAE (0,50 GB). Se recomienda al menos 16 GB de memoria unificada para el 3B y 32 GB o más para el 7B.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No está pensado para CUDA.
- GPU consumer: no aplica en el sentido habitual; el equivalente es la memoria unificada del chip Apple. En Macs con 16 GB cabe el 3B; el 7B requiere configuraciones de 32 GB o superiores.
- Despliegue: framework MLX y la aplicación Quantum Video Upscaler (https://github.com/exalandru/Quantum-Video-Upscaler), que instala estos pesos. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Pasos de difusion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SeedVR2-8bit-mlx (este) | 3B / 7B | DiT + VAE, restauracion de video | 1 | Apache-2.0 | MLX, Apple Silicon |
| SeedVR2 original (ByteDance-Seed) | 3B / 7B | DiT + VAE, restauracion de video | 1 | Apache-2.0 | PyTorch, CUDA |
| exalandru/seedvr2-6bit-mlx | 3B / 7B | Misma conversion, cuantizacion 6 bits | 1 | Apache-2.0 | MLX, Apple Silicon |

No se dispone de datos de benchmarks para comparar el rendimiento numérico frente a alternativas como Real-ESRGAN o modelos de restauración de vídeo multi-paso; esa comparación no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No incluye los embeddings de texto de condicionamiento (`pos_emb.pt`, `neg_emb.pt`); sin ellos el pipeline completo de SeedVR2 no puede ejecutarse tal cual y hay que obtenerlos del repositorio original.
- El DiT debe correr en bfloat16: usar fp16 provoca desbordamiento numérico en esta red.
- La cuantización a 8 bits introduce una pérdida de fidelidad respecto a los pesos fp32 originales; no se han publicado métricas de esa degradación.
- Es una conversión de pesos, no un modelo entrenado: cualquier sesgo o alucinación proviene del SeedVR2 original y no está caracterizado en esta ficha.
- Riesgo de artefactos generados en la restauración: los modelos generativos de vídeo pueden inventar detalle inexistente, especialmente en caras y texto.
- Licencia Apache-2.0 heredada, que permite uso comercial, pero exige conservar avisos de copyright y marcar los ficheros modificados (sección 4(b)); SeedVR2 es copyright de ByteDance Ltd.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni informes de producción.
- Solo funciona en Apple Silicon con MLX; no es portable a CUDA sin reconversión.

## Enlaces

- Hugging Face: https://huggingface.co/exalandru/SeedVR2-8bit-mlx
- Variante 6 bits: https://huggingface.co/exalandru/seedvr2-6bit-mlx
- Modelo base 3B: https://huggingface.co/ByteDance-Seed/SeedVR2-3B
- Modelo base 7B: https://huggingface.co/ByteDance-Seed/SeedVR2-7B
- Repositorio oficial SeedVR2: https://github.com/ByteDance-Seed/SeedVR
- Aplicación Quantum Video Upscaler: https://github.com/exalandru/Quantum-Video-Upscaler
- Framework MLX: https://github.com/ml-explore/mlx
- Paper: https://arxiv.org/abs/2506.05301
