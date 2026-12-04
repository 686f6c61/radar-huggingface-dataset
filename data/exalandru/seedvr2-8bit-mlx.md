# exalandru/seedvr2-8bit-mlx

## Resumen

SeedVR2 es un modelo de restauracion y superresolucion de video desarrollado por ByteDance Seed, publicado bajo licencia Apache 2.0. Resuelve el problema de la restauracion de video en un solo paso mediante un esquema de *diffusion adversarial post-training* (segun el paper arXiv:2506.05301), lo que permite mejorar resolucion, nitidez y calidad perceptual de clips degradados sin pipelines iterativos de difusion costosos.

Esta ficha concreta corresponde a la conversion a **MLX 8-bit** realizada por el usuario exalandru para ejecucion en Apple Silicon (chips M-series). Incluye tres variantes del DiT (3B, 7B y 7B *sharp*) mas un VAE compartido en fp16, todos derivados de los checkpoints oficiales en PyTorch fp32 de ByteDance. La cuantizacion MLX affine de 8 bits con group size 64 reduce el peso de los modelos manteniendo el DiT en bfloat16, que es obligatorio porque fp16 desborda en esta red.

Es relevante para desarrolladores que quieran ejecutar restauracion de video localmente en Mac sin GPU NVIDIA, integrar el modelo en herramientas como Quantum Video Upscaler, o experimentar con variantes 3B/7B segun el equilibrio calidad/velocidad que necesiten.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) + VAE, restauracion de video one-step |
| Parametros totales | 3B (variante 3B) / 7B (variantes 7B y 7B sharp) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de video, no de texto) |
| Tipos de cuantizacion | 8 bits affine, group size 64 (DiT); VAE en float16; resto de tensores en bfloat16 |
| Idiomas soportados | no disponible (no aplica; modelo visual) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

SeedVR2 emplea un transformer de difusion (DiT) combinado con un VAE para la reconstruccion de fotogramas de video. El paper describe un entrenamiento de *diffusion adversarial post-training* que permite restaurar video en un solo paso, evitando las decenas de pasos de muestreo tipicas de los modelos de difusion clasicos. Esta conversion no entrena ni hace fine-tuning: parte de los checkpoints EMA oficiales en fp32 (`seedvr2_ema_3b.pth`, `seedvr2_ema_7b.pth`, `seedvr2_ema_7b_sharp.pth` y `ema_vae.pth`) y los transforma a safetensors MLX.

La cuantizacion aplica MLX affine de 8 bits con group size 64 a todos los pesos Lineal de los bloques transformer (`attn.proj_qkv`, `attn.proj_out`, `mlp.*`), empaquetados como `uint32` con escalas y sesgos en bfloat16. Embeddings, normalizaciones, modulacion adaptativa, biases y proyecciones de entrada/salida se mantienen en bfloat16. El VAE se conserva en float16. Los nombres de tensor coinciden con los oficiales y los ficheros son safetensors deterministas. No se incluyen los embeddings de texto de condicionamiento (`pos_emb.pt`, `neg_emb.pt`).

## Capacidades

- Restauracion de video en un solo paso: mejora de calidad, nitidez y resolucion de clips degradados.
- Superresolucion de video (upscaling) con salida visual mejorada.
- Variante *sharp* (7B) orientada a resultados mas nitidos que la 7B estandar.
- Tres tamanos de DiT (3B, 7B, 7B sharp) para equilibrar calidad y coste computacional.
- Ejecucion nativa en Apple Silicon mediante MLX.
- Integracion con la aplicacion Quantum Video Upscaler (que instala estos pesos).
- No incluye capacidades de texto, vision general, audio ni tool calling; es un modelo exclusivamente video-to-video.

## Casos de uso

- Restauracion de archivo audiovisual: recuperar metraje antiguo o comprimido usando la variante 7B en un Mac con suficiente memoria unificada, aprovechando la mejora perceptual del post-entrenamiento adversarial.
- Superresolucion de clips para redes sociales: procesar video de baja resolucion con la variante 3B para obtener resultados rapidos en un MacBook con chip M-series.
- Preprocesado para pipelines de vision por computador: limpiar y aumentar resolucion de video antes de pasarlo a modelos de deteccion o segmentacion, reduciendo artefactos de compresion.
- Integracion en Quantum Video Upscaler: usar estos pesos como backend por defecto para la funcion de upscaling de la aplicacion de escritorio.
- Prototipado e investigacion en restauracion de video: comparar 3B frente a 7B y 7B sharp en un mismo dataset para medir el compromiso calidad/velocidad.
- Edicion y postproduccion local en Mac: restaurar tomas para montaje sin depender de servicios en la nube, manteniendo el material en local.
- Evaluacion de cuantizacion MLX: medir la perdida de calidad entre fp32 original y 8-bit affine group size 64 en tareas de restauracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas comparativas (PSNR, SSIM, LPIPS u otras) para esta conversion MLX 8-bit frente a los checkpoints originales ni frente a otros modelos.

## Requisitos de hardware

- VRAM/memoria unificada estimada: la variante 3B ocupa 3,66 GB de pesos DiT mas 0,50 GB de VAE; la 7B y la 7B sharp ocupan 8,84 GB de DiT mas 0,50 GB de VAE. A esto hay que sumar memoria para activaciones y fotogramas en proceso.
- Hardware objetivo: Apple Silicon (chips M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX.
- Cabe en GPU de consumo Apple: si, siempre que la memoria unificada sea suficiente; la 3B es viable en configuraciones de 16 GB, mientras que la 7B requiere preferiblemente 24-32 GB o mas para margen de activaciones.
- No esta pensado para GPU NVIDIA; para esas plataformas habria que usar los checkpoints PyTorch originales de ByteDance.
- Opciones de despliegue: MLX (libreria `mlx`), Quantum Video Upscaler como frontend de escritorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Plataforma |
|---|---|---|---|---|---|
| SeedVR2 8-bit MLX (esta ficha) | 3B / 7B | no aplica | Restauracion video one-step, DiT+VAE | Apache 2.0 | Apple Silicon (MLX) |
| SeedVR2 original (ByteDance-Seed) | 3B / 7B | no aplica | Restauracion video one-step, DiT+VAE | Apache 2.0 | PyTorch (CUDA) |
| seedvr2-6bit-mlx (exalandru) | 3B / 7B | no aplica | Misma conversion, cuantizacion 6 bits | Apache 2.0 | Apple Silicon (MLX) |

No se dispone de datos de benchmarks para comparar rendimiento numerico entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de video; no procesa texto, audio ni tareas multimodales generales.
- La cuantizacion 8-bit puede introducir diferencias de calidad frente a los checkpoints fp32 originales; no se documentan metricas de esa perdida.
- El DiT debe ejecutarse en bfloat16: fp16 desborda en esta red, por lo que no es posible reducir precision a fp16 sin romper la inferencia.
- No se incluyen los embeddings de texto de condicionamiento (`pos_emb.pt`, `neg_emb.pt`); quien quiera reproducir el pipeline completo debe obtenerlos de los repositorios oficiales de ByteDance.
- Solo funciona en Apple Silicon via MLX; no es portable a CUDA sin reconvertir.
- Riesgo de artefactos o alucinacion visual en escenas muy degradadas, aunque no se documenta cuantitativamente.
- La licencia Apache 2.0 permite uso comercial, pero se deben mantener los avisos de copyright de ByteDance y las notas de modificacion (seccion 4(b)) indicadas en la model card.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria publica de esta conversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/exalandru/seedvr2-8bit-mlx
- Variante 6-bit MLX: https://huggingface.co/exalandru/seedvr2-6bit-mlx
- Modelo base 3B: https://huggingface.co/ByteDance-Seed/SeedVR2-3B
- Modelo base 7B: https://huggingface.co/ByteDance-Seed/SeedVR2-7B
- Repositorio oficial SeedVR: https://github.com/ByteDance-Seed/SeedVR
- Aplicacion Quantum Video Upscaler: https://github.com/exalandru/Quantum-Video-Upscaler
- MLX (Apple): https://github.com/ml-explore/mlx
- Paper: https://arxiv.org/abs/2506.05301
