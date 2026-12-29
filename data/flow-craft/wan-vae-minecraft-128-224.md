# flow-craft/wan-vae-minecraft-128-224

## Resumen

`flow-craft/wan-vae-minecraft-128-224` es un autoencoder variacional (VAE) de vídeo derivado del VAE de `Wan-AI/Wan2.2-TI2V-5B-Diffusers`, cuyo decodificador ha sido afinado por el proyecto FlowCraft sobre grabaciones de Minecraft (dataset OpenAI VPT / minerl) a resolución 128x224 (alto x ancho). El codificador se mantiene sin cambios, de modo que genera space latentes idénticos a los del VAE público; solo cambia el decodificador, que reconstruye con más nitidez detalles pequeños como la mira (crosshair) y la interfaz del juego.

El modelo cuenta con 704.688.668 parámetros en pesos completos (unos 2,8 GB en el repositorio Hub, en `safetensors` para `diffusers`). Es relevante porque actúa como pieza de compresión/descompresión temporal en modelos del mundo de vídeo para Minecraft: los latentes del dataset `flowcraft-wm/minecraft-latents-128-224-v2` se codificaron con este VAE y forman parte del ecosistema FlowCraft, un modelo del mundo autorregresivo de horizonte largo para Minecraft.

La ganancia cuantificada frente al decodificador público es de +3,19 dB PSNR y +0,038 SSIM en clips de 65 fotogramas de ocho episodios no vistos (32,44 dB / 0,892 frente a 29,25 dB / 0,854). La licencia es Apache-2.0, la misma del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder variacional de vídeo (`AutoencoderKLWan`, de la familia Wan 2.2) |
| Parametros totales | 704.688.668 (pesos completos según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; se evalúa en clips de 65 fotogramas, con configuración de entrenamiento de 16 fotogramas predichos y 17 de contexto) |
| Tipos de cuantizacion | No disponible (los pesos se publican como safetensors; el ejemplo de uso carga en `torch.float32`, y el entrenamiento se realizó en `bfloat16` con AMP) |
| Idiomas soportados | No disponible (modelo de vídeo, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (compatible con `diffusers`) |

## Arquitectura y entrenamiento

El modelo es un `AutoencoderKLWan` extraído de la carpeta `vae` de `Wan-AI/Wan2.2-TI2V-5B-Diffusers`. Se ha afinado únicamente el decodificador (`finetune: decoder`) mientras el codificador mantiene los pesos originales. La resolución de entrenamiento es 128x224 (H x W). El entrenamiento se hizo con `bfloat16` y AMP, batch size 12, learning rate 1e-5, betas (0,9; 0,999), weight decay 0,0 y 42.500 pasos guardados sobre un máximo previsto de 150.000, con evaluación cada 500 pasos.

La función de pérdida combina L1 (peso 3,0), KL (3e-6), LPIPS con red VGG sobre fotogramas (peso 3,0) y un término temporal con peso 0,0; no se empleó GAN (`use_gan: false`). El dataset son fotogramas RGB muestreados de los vídeos de Minecraft de OpenAI Video-Pre-Training (minerl), reconstruidos de forma independiente a las acciones. La métrica de selección fue `val/loss` en modo mínimo, con valor 0,6624489867687225 en el paso 42500. El script de fine-tuning no forma parte de la publicación del código.

## Capacidades

- Codificación y decodificación de vídeo en el espacio latente propio del VAE de Wan 2.2, con tensores compatibles con el VAE público original al compartir codificador.
- Reconstrucción de fotogramas de gameplay de Minecraft con mayor fidelidad en detalles de baja agregación: mira, HUD e interfaz.
- Compatibilidad con el pipeline `diffusers` mediante `AutoencoderKLWan`.
- Uso como primera y última etapa (encode / decode) en pipelines de generación y predicción de vídeo, incluyendo modelos del mundo autorregresivos.
- No es un modelo generativo de texto ni de vídeo por sí mismo: no se le pueden pedir prompts, tool calling ni razonamiento.
- No dispone de modo de pensamiento, visión semántica, audio ni capacidades multilingües.

## Casos de uso

- Compresión de grabaciones de Minecraft para entrenamiento de modelos del mundo: el VAE codifica cada clip (por ejemplo, a 128x224) en latentes de baja dimensión, reduciendo el coste de almacenamiento y de entrenamiento de modelos posteriores como el de FlowCraft.
- Generación de vídeo condicionada por latentes: en una pipeline de difusión o de modelo autorregresivo, el decodificador reconstruye los fotogramas generados desde los latentes, mejorando la nitidez del HUD y del crosshair respecto al decodificador público.
- Evaluación y benchmarking de modelos de vídeo en Minecraft: se puede calcular PSNR, SSIM y LPIPS de reconstrucción sobre clips reservados para comparar variantes con el decodificador estándar.
- Investigación en world models: al compartir codificador con el VAE de Wan 2.2, los experimentos pueden cambiar el decodificador sin modificar la definición del espacio latente ni re-codificar datasets ya preparados como `flowcraft-wm/minecraft-latents-128-224-v2`.
- Preprocesado de datasets de vídeo de gameplay para entrenamiento de agentes: extracción de latentes estables y reproducibles de episodios de minerl (VPT) para modelos que predicen el futuro observado.
- Prototipado de reconstrucción en local: con 2,8 GB de pesos en `safetensors` y carga en `float32`, cabe en una GPU de consumo para pruebas de codificación/decodificación de clips cortos de 65 fotogramas.

## Benchmarks y rendimiento

| Metrica | flow-craft/wan-vae-minecraft-128-224 | Decodificador publico (Wan2.2 VAE) |
|---|---|---|
| PSNR (65 fotogramas, 8 episodios no vistos) | 32,44 dB | 29,25 dB |
| SSIM (mismo conjunto) | 0,892 | 0,854 |
| val/loss (min) | 0,6624489867687225 (paso 42500) | No disponible |

No se han publicado resultados adicionales de benchmarks (LPIPS numérico, comparación con otros VAE) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por tamaño de pesos, en `float32` (~2,8 GB de pesos) requiere al menos 3-4 GB de VRAM más el coste de activaciones de los fotogramas procesados, que depende de la longitud del clip y de la resolución (128x224).
- GPU recomendadas: cualquier GPU con suficiente VRAM para el tamaño de pesos y el batch de fotogramas; no hay recomendaciones específicas del autor.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 4 GB o más de VRAM para clips cortos a 128x224; no se proporcionan mediciones concretas.
- Opciones de despliegue: `diffusers` (clase `AutoencoderKLWan`, ejemplo oficial de carga con `from_pretrained`), integrable en pipelines de `diffusers`; no se menciona soporte en llama.cpp, Ollama, vLLM ni TGI (no aplica a un VAE de vídeo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Rendimiento VAE | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| flow-craft/wan-vae-minecraft-128-224 | VAE de video (decoder afinado) | 704.688.668 | 128x224 (entrenamiento), clips de 65 fotogramas en eval | 32,44 dB PSNR, 0,892 SSIM en Minecraft | Apache-2.0 | Hugging Face |
| Wan-AI/Wan2.2-TI2V-5B-Diffusers (VAE publico) | VAE de video | No disponible | No disponible | 29,25 dB PSNR, 0,854 SSIM en Minecraft | Apache-2.0 | Hugging Face |
| Otros VAE de video entrenados en Minecraft | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo está especializado en Minecraft a 128x224; su decodificador se afinó solo en ese dominio y resolución, por lo que en otros contenidos puede no ofrecer mejoras frente al VAE público.
- El codificador no ha cambiado: cualquier requisito de latentes compatibles con Wan 2.2 se mantiene, pero no se ha modificado la capacidad de compresión del VAE.
- Los datos de entrenamiento provienen de vídeos de gameplay de OpenAI VPT; pueden reflejar sesgos del dataset (estilo visual, condiciones de captura, tipos de escenas).
- Riesgo de artefactos de reconstrucción en regiones de movimiento rápido o escenas no representadas en el dataset.
- No se ha publicado script de fine-tuning ni configuración de reproducibilidad completa, lo que limita la replicación exacta.
- La licencia Apache-2.0 permite uso comercial, pero procede revisar las obligaciones del modelo base y de los datos humanos subyacentes.
- No se han publicado datos de cuantización ni de despliegue en motores de inferencia distintos de `diffusers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flow-craft/wan-vae-minecraft-128-224
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- Documentación de `AutoencoderKLWan`: https://huggingface.co/docs/diffusers/main/en/api/models/autoencoderkl_wan
- Dataset de latentes asociado: https://huggingface.co/datasets/flowcraft-wm/minecraft-latents-128-224-v2
- Proyecto FlowCraft en Hugging Face: https://huggingface.co/flowcraft-wm
- Página del proyecto FlowCraft: https://flowcraft-wm.github.io
- Dataset OpenAI Video-Pre-Training (Minecraft): https://github.com/openai/Video-Pre-Training
