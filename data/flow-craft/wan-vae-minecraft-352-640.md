# flow-craft/wan-vae-minecraft-352-640

## Resumen

`wan-vae-minecraft-352-640` es un VAE de vídeo (clase `AutoencoderKLWan` de diffusers) derivado de `Wan-AI/Wan2.2-TI2V-5B-Diffusers`, publicado por el proyecto FlowCraft. Su propósito no es generar vídeo por sí mismo, sino reconstruir fotogramas de Minecraft a resolución 352×640: el codificador es idéntico al del modelo público de Wan, mientras que el decodificador se ha ajustado de forma fina sobre gameplay de Minecraft.

El problema que resuelve es de calidad de reconstrucción con latentes compartidos: al mantener el codificador intacto, los latentes producidos son compatibles con los del VAE original, de modo que cualquier pipeline de generación que use ese espacio latente puede beneficiarse de un decodificador más nítido para escenas de Minecraft, con especial mejora en elementos pequeños como la mirilla (crosshair) y la interfaz.

Su relevancia actual es práctica: forma parte del entrenamiento y la inferencia de FlowCraft, un modelo del mundo (world model) autorregresivo y rápido para Minecraft de horizonte largo. El modelo tiene 704.688.668 parámetros y el repositorio ocupa 2,8 GB en safetensors con licencia Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VAE de vídeo `AutoencoderKLWan` (autoencoder convolucional/espacial-temporal con latentes continuos, derivado de Wan2.2 TI2V 5B) |
| Parámetros totales | 704.688.668 (0,7 mil millones aproximadamente) |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica: no es un modelo de lenguaje; el VAE opera fotograma a fotograma o en clips) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (soporte lingüístico no aplica; entrada y salida son vídeo RGB) |
| Licencia | Apache-2.0 (hereda la del modelo base `Wan-AI/Wan2.2-TI2V-5B-Diffusers`) |
| Formato de pesos | safetensors (librería diffusers) |

## Arquitectura y entrenamiento

El modelo es un VAE de vídeo `AutoencoderKLWan`, el componente de espacio latente de la familia Wan2.2. Se ha ajustado únicamente el decodificador (`finetune: decoder`); el codificador no se ha modificado y continúa produciendo los mismos latentes que el VAE público de Wan2.2-TI2V-5B. La resolución de entrenamiento es 352×640 (alto × ancho).

El entrenamiento se realizó sobre fotogramas muestreados de vídeos de gameplay de Minecraft liberados por el proyecto Video-Pre-Training de OpenAI (`openai/Video-Pre-Training`), con episodios en RGB y sin condicionamiento por acciones. La configuración publicada indica `max_steps` de 150.000, lote efectivo de 1 con 2 pasos de acumulación, LR de 1e-5 con AdamW (betas 0,9 / 0,999), precisión mixta en bfloat16, 512 clips de validación y 1.024 de test. La función de pérdida combina L1 con peso 3,0, LPIPS (red VGG, sobre fotogramas) con peso 3,0 y KL con peso 3e-6; no hay pérdida temporal (peso 0,0) ni GAN adversaria. El mejor punto de control se guardó en el paso 51.000, con `val/loss` mínimo de 1,06140953818957. El script de ajuste fino no forma parte de la publicación de código.

## Capacidades

- Reconstrucción de fotogramas de vídeo de Minecraft a 352×640 a partir de latentes.
- Codificación a espacio latente con el mismo esquema que el VAE de Wan2.2-TI2V-5B (compatibilidad de latentes con el modelo público).
- Reconstrucción más nítida que el decodificador público de elementos finos de la interfaz y de la mirilla (crosshair).
- Integración directa en diffusers mediante `AutoencoderKLWan.from_pretrained`.
- Uso como componente de un world model autorregresivo (FlowCraft) para vídeo de horizonte largo.
- Sin capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, visión general ni audio: es un VAE de vídeo, no un LLM ni un VLM.

## Casos de uso

- Reconstrucción de vídeo de Minecraft en pipelines de world models: decodificar latentes generados por FlowCraft a 352×640 con mejor calidad perceptual que el decodificador por defecto, gracias a la reducción de artefactos en bordes y elementos finos.
- Evaluación de modelos del mundo: usar el par codificador/decodificador para medir PSNR y SSIM de predicciones frente a clips reales de Minecraft (32,06 dB / 0,909 SSIM en el conjunto de validación de 8 episodios reservados).
- Investigación en video tokenizers: servir de línea base de reconstrucción específica de dominio para comparar esquemas de compresión latente de vídeo frente al VAE generalista de Wan.
- Generación y evaluación de datos sintéticos de Minecraft: reconstruir clips sintéticos producidos por modelos autorregresivos para alimentar bases de datos de latentes como `flowcraft-wm/minecraft-latents-352-640-v2`.
- Prototipado de edición en espacio latente: al conservar el codificador original, se pueden reutilizar latentes precalculados con el VAE público y sustituir solo el decodificador en un pipeline de difusión existente.
- Benchmark de calidad de reconstrucción por dominio: comparar métricas PSNR/SSIM/LPIPS de decodificadores ajustados frente al original con el mismo conjunto de fotogramas de Minecraft.

## Benchmarks y rendimiento

Métricas de reconstrucción publicadas por el autor sobre clips de 65 fotogramas de ocho episodios reservados:

| Modelo | PSNR (dB) | SSIM |
|---|---|---|
| `flow-craft/wan-vae-minecraft-352-640` (decodificador ajustado) | 32,06 | 0,909 |
| Decodificador público de Wan2.2-TI2V-5B | 28,73 | 0,880 |

`val/loss` mínimo registrado durante el entrenamiento: 1,06140953818957 en el paso 51.000. No se han publicado resultados de benchmarks adicionales (LPIPS, FVD u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo pesa unos 2,8 GB en safetensors; cargado en float32 ocupa aproximadamente 2,8 GB de VRAM (704,7 M de parámetros × 4 bytes), más las activaciones del decodificador, que dependen de la longitud del clip y de la resolución (352×640).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para clips cortos; se recomienda una RTX 3090/4090 (24 GB) para procesar clips largos en float32 sin fragmentar.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o superiores (RTX 3060 Ti/3070, RTX 4060 Ti 16 GB, RTX 4070) para clips moderados; en 6 GB puede requerir reducir la longitud del clip.
- Opciones de despliegue: diffusers (`AutoencoderKLWan.from_pretrained`), integración como subcarpeta `vae` en pipelines de Wan2.2-TI2V-5B-Diffusers. No se documenta soporte de llama.cpp, Ollama, vLLM ni TGI (no aplica a un VAE).
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Rendimiento (PSNR / SSIM) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flow-craft/wan-vae-minecraft-352-640` | 704,7 M | 352×640, clips de vídeo | 32,06 dB / 0,909 | Apache-2.0 | Hugging Face |
| VAE público de `Wan-AI/Wan2.2-TI2V-5B-Diffusers` | no disponible (mismo esquema) | 352×640, clips de vídeo | 28,73 dB / 0,880 | Apache-2.0 | Hugging Face |
| Otros VAE de vídeo de dominio específico (p. ej. de modelos del mundo de Minecraft) | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa documentada por el autor es frente al decodificador público de Wan2.2-TI2V-5B, con una mejora de 3,33 dB de PSNR y 0,029 de SSIM a igualdad de codificador.

## Limitaciones y advertencias

- Especialización de dominio: el decodificador está ajustado solo a Minecraft a 352×640; fuera de ese dominio o resolución puede degradarse frente al VAE público de Wan.
- Solo decodificador: el codificador es el original de Wan2.2-TI2V-5B, por lo que cualquier mejora se limita a la reconstrucción y no a la codificación.
- Riesgo de alucinación visual: como cualquier VAE con pérdida perceptual LPIPS, puede introducir detalle verosímil pero incorrecto en texturas finas, especialmente a resoluciones distintas de 352×640.
- Sesgos: los datos de entrenamiento provienen exclusivamente de gameplay de Minecraft de OpenAI VPT; texturas, HUD y mods no presentes en ese conjunto pueden reconstruirse peor.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificación, pero se hereda la licencia y las condiciones del modelo base `Wan-AI/Wan2.2-TI2V-5B-Diffusers`; conviene revisar también los términos de uso del proyecto Video-Pre-Training de OpenAI como fuente de datos.
- Reproducibilidad limitada: el script de ajuste fino no se ha publicado, aunque sí los hiperparámetros.
- Sin datos de cuantización: no se documentan versiones en FP16, BF16 o 8 bits para el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flow-craft/wan-vae-minecraft-352-640
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- Documentación de `AutoencoderKLWan` en diffusers: https://huggingface.co/docs/diffusers/main/en/api/models/autoencoderkl_wan
- Dataset de latentes: https://huggingface.co/datasets/flowcraft-wm/minecraft-latents-352-640-v2
- Proyecto FlowCraft: https://huggingface.co/flowcraft-wm
- Página del proyecto FlowCraft: https://flowcraft-wm.github.io
- Repositorio Video-Pre-Training de OpenAI: https://github.com/openai/Video-Pre-Training
- Cita (preprint arXiv, ID no disponible): Scannell, Aidan; Garcin, Samuel; Chang, Paul Edmund; Bell, Peter; Storkey, Amos (2026). «FlowCraft: A Fast Autoregressive Video World Model for Long-Horizon Minecraft».
