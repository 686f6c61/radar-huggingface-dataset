# flow-craft/wan-vae-minecraft-352-640

## Resumen

`wan-vae-minecraft-352-640` es un autoencoder variacional (VAE) de vídeo afinado por el proyecto FlowCraft a partir del VAE incluido en `Wan-AI/Wan2.2-TI2V-5B-Diffusers`. No es un modelo generativo de texto ni de imagen de propósito general: es el componente de compresión latente que codifica y decodifica fotogramas de gameplay de Minecraft a una resolución de 352x640 (alto x ancho), y que sirve de base para el world model autorregresivo de FlowCraft descrito en su preprint de 2026.

El modelo resuelve un problema muy concreto: los VAE genéricos de Wan2.2 están entrenados con datos naturales y no reconstruyen bien la estética voxel, las texturas repetitivas y los cambios de cámara bruscos del gameplay de Minecraft. Este fine-tune del decodificador sobre el dataset OpenAI VPT (Video Pre-Training) reduce el error de reconstrucción en ese dominio y produce latentes que alimentan el dataset `flow-craft/minecraft-latents-352-640-v2`.

Arquitectura `AutoencoderKLWan` con 704,7 millones de parámetros, pesos en safetensors y licencia Apache-2.0. Es una pieza de infraestructura para pipelines de vídeo, no un modelo para invocar directamente en tareas de NLP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | AutoencoderKLWan (VAE 3D con encoder/decoder convolucional y cuantizacion latente) |
| Parametros totales | 704.688.668 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (contexto de 17 fotogramas en entrenamiento, prediccion de 16) |
| Tipos de cuantizacion | no disponible (entrenado y publicado en float32) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

Se parte del submodelo `vae` de `Wan-AI/Wan2.2-TI2V-5B-Diffusers`, un `AutoencoderKLWan` que comprime vídeo a un espacio latente espacio-temporal. El fine-tune congela el encoder y entrena únicamente el decodificador (`"finetune": "decoder"`), con dtype float32, AMP en bfloat16, batch size 1 y acumulacion de gradiente de 2 pasos, learning rate 1e-5 con AdamW (betas 0.9/0.999) y hasta 150.000 pasos; el checkpoint publicado corresponde al paso 51.000.

La funcion de perdida combina L1 (peso 3.0), KL (3e-6), LPIPS sobre VGG aplicado a fotogramas (peso 3.0) y una penalizacion temporal (peso 0.5); no se usa discriminador GAN. Los datos provienen del dataset OpenAI VPT (`1x-technologies/worldmodel_raw_data`, tareas `all`), con ventanas de 17 fotogramas de contexto y 16 de prediccion, validacion de 512 clips y test de 1024 clips. El resize de entrenamiento es 352x640 y las metricas de validacion registradas son PSNR, SSIM y LPIPS. La mejor perdida de validacion reportada es 1.0614 en el paso 51.000. Se activa `torch.compile` con backend inductor y modo `max-autotune`.

## Capacidades

- Codificacion y decodificacion de fotogramas de gameplay de Minecraft a 352x640 en el espacio latente de Wan2.2.
- Reconstruccion de vídeo con coherencia temporal dentro de ventanas cortas (contexto de 17 fotogramas).
- Generacion de latentes compatibles con el dataset `flow-craft/minecraft-latents-352-640-v2`.
- Integracion directa con la libreria `diffusers` mediante `AutoencoderKLWan.from_pretrained`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales.

## Casos de uso

- Entrenamiento de world models de Minecraft: el VAE proporciona latentes comprimidos que reducen el coste computacional de entrenar modelos autorregresivos de vídeo sobre gameplay, como el propio FlowCraft.
- Preprocesado de datasets de vídeo: convertir clips de gameplay a latentes almacenables en disco con mucha menor huella que el vídeo RGB, usando el VAE como codificador en pipelines offline.
- Reconstruccion y evaluacion de calidad visual: medir PSNR, SSIM y LPIPS de reconstrucciones para comparar variantes de VAE o preprocesados sobre el mismo dominio.
- Investigacion en compresion de vídeo neuronal: servir de baseline afinado para estudiar el impacto del dominio (Minecraft) en la calidad de reconstruccion frente al VAE original de Wan2.2.
- Base para fine-tunes en otros juegos o entornos voxel: al estar liberado en Apache-2.0 y con script de reproduccion, se puede reentrenar el decodificador sobre otros datasets de gameplay.
- Generacion condicionada por acciones en pipelines de investigacion: combinado con un modelo de difusion o autorregresivo que opere en el espacio latente de Wan2.2, permite sintetizar fotogramas de Minecraft condicionados por acciones del agente.
- Reproduccion de experimentos: el repo incluye el script `scripts/finetune_wan_vae.py` y el commit de origen, lo que facilita replicar el entrenamiento con la misma configuracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta la metrica interna de validacion `val/loss = 1.06140953818957` en el paso 51.000, junto con la configuracion para calcular PSNR, SSIM y LPIPS, pero sin valores publicados.

## Requisitos de hardware

- VRAM estimada para inferencia: en float32, los 704,7 M de parametros ocupan unos 2,8 GB solo en pesos; con activaciones y buffers de vídeo se recomienda al menos 8-12 GB de VRAM para clips cortos.
- GPU recomendadas: RTX 3090, RTX 4090, A100, H100 para entrenamiento o inferencia a mayor resolucion y lotes mayores; cualquier GPU con 8 GB o mas para inferencia en clips cortos.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090 y similares con al menos 8 GB.
- Opciones de despliegue: `diffusers` (via `AutoencoderKLWan`), integracion en pipelines de PyTorch; no se documenta soporte nativo en llama.cpp, Ollama, vLLM ni TGI (no aplica a un VAE de vídeo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| flow-craft/wan-vae-minecraft-352-640 | 704,7 M | 17 fr contexto / 16 fr prediccion | Apache-2.0 | Hugging Face, diffusers |
| Wan-AI/Wan2.2-TI2V-5B-Diffusers (VAE original) | no disponible en la informacion | no disponible | Apache-2.0 | Hugging Face, diffusers |
| Otros VAE de vídeo para world models | no disponible | no disponible | no disponible | no disponible |

La comparacion cuantitativa con el VAE original de Wan2.2 u otros VAE de vídeo no esta disponible en la informacion proporcionada; la diferencia esperada es de calidad de reconstruccion en el dominio Minecraft, no de tamano ni de licencia.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente sobre gameplay de Minecraft del dataset OpenAI VPT; su rendimiento fuera de ese dominio no esta caracterizado.
- Solo se ha afinado el decodificador; el encoder permanece el original de Wan2.2, por lo que la distribucion latente no cambia respecto al modelo base.
- Riesgo de artefactos en escenas no vistas: texturas, iluminacion o movimientos de camara atipicos pueden reconstruirse con menor fidelidad.
- No es un modelo generativo: no produce texto, no responde a prompts y no debe evaluarse con benchmarks de NLP.
- Sin datos publicados de benchmarks estandar (PSNR, SSIM, LPIPS) en la model card, solo la perdida de validacion interna.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base Wan2.2 y conviene verificar las condiciones del mismo antes de desplegarlo en produccion.
- El checkpoint publicado corresponde al paso 51.000 de 150.000 planificados; puede existir margen de mejora con entrenamiento adicional.
- La resolucion esta fijada a 352x640; otras resoluciones requieren reescalado y pueden degradar la calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flow-craft/wan-vae-minecraft-352-640
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- Dataset de latentes: https://huggingface.co/datasets/flow-craft/minecraft-latents-352-640-v2
- Pagina del proyecto FlowCraft: https://www.aidanscannell.com/flowcraft/
- Documentacion de AutoencoderKLWan en diffusers: https://huggingface.co/docs/diffusers/main/en/api/models/autoencoderkl_wan
- Repositorio OpenAI Video Pre-Training: https://github.com/openai/Video-Pre-Training
- Perfil del autor: https://huggingface.co/flow-craft
