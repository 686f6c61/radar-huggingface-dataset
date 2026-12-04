# exalandru/seedvr2-6bit-mlx

## Resumen

SeedVR2 es un modelo de restauracion y superresolucion de video en un solo paso desarrollado por ByteDance Seed, publicado bajo licencia Apache 2.0 y descrito en el paper arXiv:2506.05301. La variante aqui documentada, exalandru/seedvr2-6bit-mlx, es una conversion de los checkpoints oficiales en PyTorch a formato MLX con cuantizacion affine de 6 bits sobre Apple silicon, pensada para ejecutarse en Macs con chips de la serie M mediante la aplicacion Quantum Video Upscaler.

El repositorio empaqueta tres variantes del modelo DiT (3B, 7B y 7B sharp) junto con el VAE compartido, todos convertidos desde los pesos fp32 originales, no desde repacks de terceros. La innovacion principal del modelo original es el post-entrenamiento adversarial sobre difusion que permite restaurar video en un unico paso de muestreo, evitando las decenas de pasos tipicas de los modelos de difusion convencionales.

Es relevante ahora porque ofrece una via practica para restaurar metraje de baja calidad, antiguo o comprimido en hardware de consumo Apple, sin depender de GPUs NVIDIA ni de servicios en la nube. El tamano del repositorio es de 16,9 GB e incluye los pesos cuantizados, los metadatos de conversion (qvu-model.json) y los hashes SHA-256 de verificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) con VAE, post-entrenamiento adversarial, restauracion en un paso |
| Parametros totales | 3B (variante 3B) y 7B (variantes 7B y 7B sharp) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de video, no de texto) |
| Tipos de cuantizacion | 6 bits affine, group size 64 sobre pesos Linear del DiT; resto en bfloat16; VAE en float16 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (deterministas, nombres ordenados, alineados a 8 bytes) |

## Arquitectura y entrenamiento

El modelo original SeedVR2 emplea una arquitectura de difusion transformer (DiT) combinada con un VAE que opera en el espacio latente del video. La innovacion central descrita en el paper es el post-entrenamiento adversarial sobre difusion, que permite la restauracion en un solo paso: en lugar de iterar decenas de veces el proceso de denoising, el modelo aprende a producir directamente la salida restaurada. Esto reduce drasticamente el coste computacional por fotograma.

En esta conversion MLX no se ha realizado ningun entrenamiento, fine-tuning ni merging. Los pesos provienen de los checkpoints oficiales en fp32 (seedvr2_ema_3b.pth, seedvr2_ema_7b.pth, seedvr2_ema_7b_sharp.pth y ema_vae.pth) y se han transformado en dos pasos: cast a bfloat16/float16 de los tensores no cuantizados y cuantizacion affine a 6 bits con group size 64 de todos los pesos Linear de los bloques transformer (attn.proj_qkv, attn.proj_out, mlp.*), empaquetados como uint32 con escalas y sesgos en bfloat16. El DiT debe ejecutarse en bfloat16 porque fp16 desborda en esta red. Los embeddings de texto de condicionamiento (pos_emb.pt y neg_emb.pt) no estan incluidos en el repositorio.

## Capacidades

- Restauracion de video en un solo paso: recuperacion de detalle, reduccion de ruido y artefactos de compresion.
- Superresolucion de video: aumento de resolucion espacial manteniendo coherencia temporal.
- Tres variantes de calidad: 3B (mas ligera), 7B (equilibrada) y 7B sharp (orientada a nitidez).
- Procesamiento video-a-video (pipeline_tag: video-to-video).
- Ejecucion nativa en Apple silicon mediante MLX, con cuantizacion de 6 bits para reducir huella de memoria.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: no es un modelo de lenguaje.
- No dispone de capacidades multilingues ni de generacion de texto.
- No incluye modo thinking, vision general ni audio.

## Casos de uso

- Restauracion de archivo audiovisual: digitalizacion de metraje antiguo en 480p o VHS, aplicando la variante 7B para recuperar detalle facial y texturas sin introducir parpadeo temporal gracias al entrenamiento adversarial en video.
- Upcasting de contenido para redes sociales: subida de resolucion de clips de baja calidad a 1080p o 4K en un Mac Studio, aprovechando el paso unico para procesar lotes grandes en tiempo razonable.
- Limpieza de material comprimido: eliminacion de artefactos de bloque y ringing en videos reencodeados multiples veces, usando la variante 7B sharp cuando se prioriza nitidez sobre suavidad.
- Preprocesado para pipelines de vision por computador: mejora de la calidad de fotogramas antes de tareas de deteccion, seguimiento o reconocimiento, reduciendo falsos negativos por baja resolucion.
- Restauracion de grabaciones de vigilancia o drones: recuperacion de detalle en metraje de baja calidad para analisis forense, ejecutando el modelo 3B en Macs con menos memoria unificada.
- Prototipado e investigacion en edicion de video: integracion en flujos de trabajo con Quantum Video Upscaler para experimentar con restauracion en un solo paso sin infraestructura de GPU dedicada.
- Postproduccion en estudios pequenos: sustitucion de servicios en la nube por inferencia local en Apple silicon, con los pesos verificables por SHA-256 para auditoria de la cadena de custodia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (PSNR, SSIM, LPIPS ni comparativas con otros modelos de restauracion) para esta conversion MLX.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 3,3 GB para la variante 3B (2,83 GB de DiT + 0,50 GB de VAE) y unos 7,3 GB para las variantes 7B (6,80 GB + 0,50 GB), sin contar activaciones ni buffers de inferencia.
- GPU recomendadas: chips Apple silicon de la serie M. La variante 3B cabe en Macs con 16 GB de memoria unificada; las variantes 7B requieren 16-24 GB o mas para operar con margen.
- No esta pensado para GPUs NVIDIA ni AMD: la libreria es MLX, especifica de Apple silicon.
- Opciones de despliegue: MLX (libreria oficial), Quantum Video Upscaler (aplicacion que instala estos pesos) y conversion propia mediante qvu-engine.
- Latencia y throughput: no disponibles en la informacion proporcionada. Dependeran del chip (M1 a M4 Max/Ultra), de la resolucion de entrada y de la duracion del clip.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Pasos de muestreo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SeedVR2 6-bit MLX (este) | 3B / 7B | DiT + VAE, adversarial | 1 | Apache 2.0 | MLX, Apple silicon |
| SeedVR2 8-bit MLX (exalandru) | 3B / 7B | DiT + VAE, adversarial | 1 | Apache 2.0 | MLX, Apple silicon, mayor huella |
| SeedVR2 original (ByteDance) | 3B / 7B | DiT + VAE, adversarial | 1 | Apache 2.0 | PyTorch, GPU NVIDIA |
| Otros modelos de superresolucion de video | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de terceros no esta disponible en la informacion proporcionada; solo se pueden contrastar las variantes del propio SeedVR2.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni mantiene conversaciones; cualquier expectativa en ese sentido es erronea.
- Riesgo de artefactos y alucinacion visual: como modelo generativo, puede inventar detalle inexistente en caras, texto o patrones finos, especialmente con entradas muy degradadas.
- Los embeddings de condicionamiento de texto (pos_emb.pt y neg_emb.pt) no estan incluidos; deben obtenerse del repositorio original ByteDance-Seed/SeedVR2-3B para un uso completo.
- El DiT debe ejecutarse en bfloat16: usar fp16 provoca desbordamiento numerico en esta red.
- Dependencia exclusiva de Apple silicon y MLX: no hay soporte para CUDA ni ROCm en esta conversion.
- Sin datos de benchmarks publicados: no se puede garantizar calidad objetiva frente a otras alternativas sin evaluacion propia.
- Licencia Apache 2.0 permite uso comercial, pero exige conservar avisos de copyright y declarar los archivos modificados (seccion 4(b)); SeedVR2 es Copyright (c) 2025 ByteDance Ltd.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria, conviene verificar los SHA-256 antes de desplegar en produccion.
- Idiomas y sesgos: no aplica sesgo linguistico, pero si posibles sesgos visuales heredados del dataset de entrenamiento original, no documentados en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exalandru/seedvr2-6bit-mlx
- Variante 8 bits: https://huggingface.co/exalandru/seedvr2-8bit-mlx
- Modelo base 3B: https://huggingface.co/ByteDance-Seed/SeedVR2-3B
- Modelo base 7B: https://huggingface.co/ByteDance-Seed/SeedVR2-7B
- Repositorio oficial SeedVR2: https://github.com/ByteDance-Seed/SeedVR
- Aplicacion Quantum Video Upscaler: https://github.com/exalandru/Quantum-Video-Upscaler
- Libreria MLX: https://github.com/ml-explore/mlx
- Paper: https://arxiv.org/abs/2506.05301
