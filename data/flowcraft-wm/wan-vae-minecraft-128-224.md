# flowcraft-wm/wan-vae-minecraft-128-224

## Resumen

`wan-vae-minecraft-128-224` es un autoencoder variacional (VAE) para vídeo, afinado por el proyecto FlowCraft a partir del VAE de `Wan-AI/Wan2.2-TI2V-5B-Diffusers`. Su función no es generar vídeo de forma directa, sino codificar fotogramas de Minecraft (resolución 128x224, RGB) a un espacio latente compacto y reconstruirlos, sirviendo de pieza de compresión espacio-temporal para un modelo del mundo autorregresivo.

El modelo se entrenó sobre vídeos de gameplay del proyecto Video Pre-Training de OpenAI (dataset MineRL/VPT), reconstruyendo episodios de forma independiente de las acciones. Con 704,7 millones de parámetros y un ajuste fino únicamente del decodificador durante 42.500 pasos, alcanza un `val/loss` de 0,6624. Es relevante porque los latentes publicados en `flowcraft-wm/minecraft-latents-128-224-v2` se codificaron con este VAE, lo que lo convierte en la pieza de referencia para reproducir o extender el pipeline de FlowCraft en tareas de modelado del mundo en entornos discretos tipo Minecraft.

La ficha se basa exclusivamente en los metadatos del Hub y la model card; no hay información pública sobre benchmarks estándar ni sobre el rendimiento de reconstrucción en métricas PSNR/SSIM/LPIPS más allá del `val/loss` reportado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | AutoencoderKLWan (VAE de vídeo, variante de Wan 2.2) |
| Parametros totales | 704.688.668 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (VAE de vídeo; ventana temporal definida por `ctx_len_fr`/`pred_len_fr` en el entrenamiento: 17 y 16 fotogramas) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el ejemplo de uso carga en float32) |
| Idiomas soportados | no disponible (modelo de vídeo, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería `diffusers`) |

## Arquitectura y entrenamiento

El modelo es un `AutoencoderKLWan`, el VAE espacio-temporal que acompaña al modelo de difusión Wan 2.2 TI2V-5B. Codifica secuencias de vídeo RGB a latentes y las decodifica de vuelta; en el pipeline de FlowCraft actúa como compresor de fotogramas para el modelo del mundo autorregresivo, no como generador. El ajuste fino se aplicó solo al decodificador (`finetune: decoder`) con precisión mixta bfloat16, batch de 12, learning rate 1e-5 y 42.500 pasos guardados (el máximo configurado era 150.000).

La función de pérdida combina L1 (peso 3,0), KL (peso 3e-6) y LPIPS con red VGG (peso 3,0), sin término temporal (`temporal_w: 0.0`) y sin GAN (`use_gan: false`). Los datos provienen de vídeos de Minecraft de OpenAI Video Pre-Training, redimensionados a 128x224, con `ctx_len_fr` de 17 fotogramas y `pred_len_fr` de 16 en entrenamiento; la evaluación usa ventanas de 60 fotogramas con `eval_data_stride` 1. El mejor `val/loss` registrado es 0,6624489867687225 en el paso 42.500. El script de reproducción es `scripts/finetune_wan_vae.py` y el commit fuente `d42279d158f9a42a08a322c1947120e03fab25c9`.

## Capacidades

- Codificación y reconstrucción de vídeo RGB de Minecraft a resolución 128x224 (alto x ancho).
- Compresión a espacio latente utilizable por modelos del mundo autorregresivos (latentes compatibles con `flowcraft-wm/minecraft-latents-128-224-v2`).
- Reconstrucción independiente de acciones: no requiere condicionamiento por acción ni estado del entorno.
- Integración nativa con `diffusers` mediante `AutoencoderKLWan.from_pretrained(...)`.
- No es un modelo de texto: no tiene generación de lenguaje, tool calling, agentes ni capacidades multilingües.
- No incluye modo de razonamiento ni etiquetas think.

## Casos de uso

- Compresión de gameplay de Minecraft para entrenamiento de modelos del mundo: el VAE convierte clips RGB de 128x224 en latentes compactos que reducen el coste de secuencias largas en el entrenamiento de modelos autorregresivos como FlowCraft.
- Reproducción del pipeline de FlowCraft: al ser el VAE con el que se generaron los latentes públicos `minecraft-latents-128-224-v2`, permite reconstruir el dataset de latentes y validar experimentos del paper.
- Evaluación de calidad de reconstrucción en dominios discretos: útil para medir PSNR, SSIM y LPIPS sobre clips de Minecraft y comparar variantes de VAE en ese dominio concreto.
- Preprocesado de datasets de vídeo para investigación en world models: codificar clips de MineRL/VPT a latentes antes de entrenar modelos de predicción de estado.
- Prototipado de agentes visuales en entornos Minecraft: servir de módulo de percepción comprimida en pipelines que aprenden políticas o modelos de transición sobre observaciones visuales.
- Benchmarking de VAEs de vídeo en baja resolución: referencia para comparar arquitecturas de autoencoder espacio-temporal en un dominio concreto y reproducible (128x224, Minecraft).
- Generación de latentes para modelos de difusión o autorregresivos condicionados por vídeo: el VAE actúa como encoder/decoder estándar en pipelines de `diffusers`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al no ser un modelo de lenguaje. El único dato de rendimiento reportado es la métrica de validación del entrenamiento:

| Metrica | Valor | Paso |
|---|---|---|
| val/loss (min) | 0,6624489867687225 | 42500 |

La configuración de entrenamiento habilita métricas PSNR, SSIM y LPIPS con 256 muestras de validación, pero sus valores no se publican en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 704,7 M de parámetros en float32 (como en el ejemplo de carga) los pesos ocupan aproximadamente 2,8 GB, más activaciones de vídeo (secuencias de 17 a 60 fotogramas a 128x224).
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos 8-12 GB de VRAM debería poder cargar el modelo en float32 para clips cortos.
- Cabe en GPU de consumo: previsiblemente sí en RTX 3090/4090 y GPUs con 16 GB o más, aunque no hay datos publicados de consumo real.
- Opciones de despliegue: `diffusers` (librería declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un VAE de vídeo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| flowcraft-wm/wan-vae-minecraft-128-224 | 704,7 M | 128x224, ventanas de 17-60 fotogramas | Apache-2.0 | Hugging Face, diffusers |
| Wan-AI/Wan2.2-TI2V-5B-Diffusers (VAE base) | no disponible (VAE del modelo de 5B) | resolución nativa de Wan 2.2 | Apache-2.0 | Hugging Face, diffusers |
| Otros VAEs de vídeo (p. ej. los de Stable Video Diffusion o CogVideoX) | no disponible en la información proporcionada | resoluciones distintas | no disponible | Hugging Face |

La comparativa se limita al modelo base declarado; no hay datos públicos en la información proporcionada sobre alternativas específicas para Minecraft.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente con vídeos de Minecraft (OpenAI VPT) a 128x224; su rendimiento fuera de ese dominio o resolución no está garantizado.
- Solo se ajustó el decodificador; el encoder permanece el del VAE base de Wan 2.2, lo que puede limitar la adaptación del espacio latente al dominio Minecraft.
- Sin término temporal en la pérdida (`temporal_w: 0.0`) y sin GAN: la coherencia temporal entre fotogramas no se optimiza explícitamente y puede degradarse en secuencias largas.
- Riesgo de artefactos de reconstrucción en texturas finas o movimientos rápidos propios de Minecraft; no hay métricas PSNR/SSIM/LPIPS publicadas para cuantificarlo.
- Licencia Apache-2.0 heredada del modelo base; permite uso comercial, pero conviene verificar las condiciones del dataset de entrenamiento (OpenAI VPT/MineRL) para usos derivados.
- No es un modelo generativo de texto ni de vídeo por sí mismo: no debe esperarse generación de vídeo directa, solo codificación y reconstrucción.
- Los latentes solo son compatibles con el pipeline de FlowCraft y con el VAE base de Wan 2.2; mezclar latentes de otros VAEs producirá reconstrucciones incorrectas.
- Sin información sobre sesgos, idiomas ni comportamiento fuera de Minecraft; la model card no documenta evaluaciones de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flowcraft-wm/wan-vae-minecraft-128-224
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- Dataset de latentes: https://huggingface.co/datasets/flowcraft-wm/minecraft-latents-128-224-v2
- Organización FlowCraft: https://huggingface.co/flowcraft-wm
- Página del proyecto FlowCraft: https://www.aidanscannell.com/flowcraft/
- Documentación de AutoencoderKLWan en diffusers: https://huggingface.co/docs/diffusers/main/en/api/models/autoencoderkl_wan
- Repositorio Video-Pre-Training de OpenAI: https://github.com/openai/Video-Pre-Training
