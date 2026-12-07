# flow-craft/wan-vae-minecraft-128-224

## Resumen

`wan-vae-minecraft-128-224` es un autoencoder de vídeo (VAE) afinado a partir del VAE incluido en `Wan-AI/Wan2.2-TI2V-5B-Diffusers`, el modelo de generación de vídeo texto-imagen-a-vídeo de Alibaba. Lo desarrolla el grupo `flow-craft` (Aidan Scannell y colaboradores) como componente del proyecto FlowCraft, un world model autorregresivo en tiempo real para Minecraft. No es un modelo generativo de texto ni de imágenes: es el codificador/decodificador latente que traduce fotogramas RGB de gameplay a un espacio latente comprimido y viceversa.

El problema que resuelve es concreto: los world models de vídeo necesitan un VAE que reconstruya con fidelidad dominios visuales muy específicos (en este caso, el estilo voxel de Minecraft) a una resolución baja pero eficiente (128x224 píxeles, H×W) y con 17 fotogramas de contexto. El VAE original de Wan 2.2 está entrenado en vídeo natural general; este afinado especializa el decodificador en el dominio Minecraft usando el dataset de OpenAI VPT (Video Pre-Training), de modo que los latentes del dataset `minecraft-latents-128-224-v2` se generan con este mismo VAE.

Es relevante ahora porque forma parte de la infraestructura de un world model interactivo (FlowCraft) y porque demuestra una práctica habitual: reutilizar un VAE preentrenado de un modelo de vídeo grande y afinarlo solo en el decodificador para un dominio concreto, manteniendo la licencia Apache-2.0 del modelo base. El checkpoint tiene 704.688.668 parámetros y ocupa 2,8 GB en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | AutoencoderKLWan (VAE convolucional 3D para vídeo, encoder/decoder con atención espacial; implementado en diffusers) |
| Parametros totales | 704.688.668 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de vídeo de 17 fotogramas de contexto y 16 de predicción en entrenamiento (resolución 128x224, H×W) |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en float32; el modelo base admite bfloat16) |
| Idiomas soportados | no aplica (modelo de vídeo, sin capacidad lingüística) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería diffusers) |

## Arquitectura y entrenamiento

El modelo es un `AutoencoderKLWan`, el VAE del pipeline Wan 2.2: un autoencoder variacional con encoder y decoder convolucionales 3D que comprime vídeo a latentes y los reconstruye. Se inicializa desde la subcarpeta `vae` de `Wan-AI/Wan2.2-TI2V-5B-Diffusers` en float32 y se afina **solo el decodificador** (`finetune: decoder`), congelando el resto. El entrenamiento usa precisión mixta bfloat16, batch de 12, learning rate 1e-5 con AdamW (betas 0.9/0.999, sin weight decay) y un máximo de 150.000 pasos, de los cuales el checkpoint guardado corresponde al paso 42.500.

La función de pérdida combina L1 (peso 3,0), KL (peso 3e-6) y LPIPS con red VGG aplicada sobre fotogramas (peso 3,0); no se usa pérdida temporal (peso 0,0) ni GAN (`use_gan: false`). Los datos provienen del dataset Minecraft de OpenAI VPT (`minerl`), con vídeo RGB de gameplay redimensionado a 128x224; el VAE se entrena para reconstruir episodios independientemente de las acciones. La validación usa 512 clips y el test 1.024 clips. La mejor métrica registrada es `val/loss` = 0,6624 en el paso 42.500. El script de reproducción es `scripts/finetune_wan_vae.py` (commit `d42279d`).

## Capacidades

- Reconstrucción y compresión de vídeo: codifica fotogramas RGB de Minecraft a latentes y los decodifica de vuelta, con resolución nativa 128x224 (H×W).
- Codificación de secuencias de vídeo: trabaja con ventanas de 17 fotogramas de contexto y hasta 16 de predicción (60 en evaluación).
- Generación de latentes para entrenamiento de world models: produce los latentes del dataset `flow-craft/minecraft-latents-128-224-v2`.
- Integración con diffusers: se carga con `AutoencoderKLWan.from_pretrained(...)` y encaja en pipelines de difusión de vídeo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, texto ni audio.
- No tiene capacidades multilingües ni modo thinking: es un componente de visión/vídeo, no un modelo de lenguaje.
- Especialización de dominio: su ventaja frente al VAE base es la fidelidad de reconstrucción en el estilo visual de Minecraft.

## Casos de uso

- World models de videojuegos: el VAE comprime el estado visual de Minecraft a latentes de baja dimensión que alimentan el modelo autorregresivo FlowCraft; es exactamente su función en el proyecto original.
- Entrenamiento de modelos de difusión de vídeo en dominio Minecraft: sirve como VAE de un pipeline que genere clips de gameplay, ya que está afinado para reconstruir ese estilo visual con pérdida LPIPS baja.
- Preprocesado de datasets de vídeo: codificar grandes volúmenes de gameplay (por ejemplo, el dataset de OpenAI VPT) a latentes para reducir almacenamiento y acelerar el entrenamiento, como hace el dataset `minecraft-latents-128-224-v2`.
- Investigación en compresión latente de vídeo: permite estudiar el compromiso entre resolución 128x224, tasa de compresión y calidad de reconstrucción (PSNR, SSIM, LPIPS) en un dominio controlado.
- Reconstrucción y superresolución de gameplay: decodificar latentes para evaluar la pérdida de detalle en texturas voxel y bordes, útil para calibrar VAEs en dominios sintéticos.
- Base para afinados en otros juegos o dominios: al ser un decodificador afinable con Apache-2.0, se puede reutilizar la receta (`finetune: decoder`, L1 + LPIPS) para adaptar el VAE a otros entornos con estética de bloques o retro.
- Prototipado de pipelines diffusers de vídeo: como componente ligero (704 M parámetros) para probar flujos de encode/decode sin cargar el modelo generativo completo de 5B.

## Benchmarks y rendimiento

La model card solo publica la métrica de validación del entrenamiento:

| Metrica | Valor | Paso |
|---|---|---|
| val/loss (min) | 0,6624489867687225 | 42.500 |

El config de entrenamiento habilita métricas de reconstrucción (PSNR, SSIM, LPIPS sobre 256 muestras), pero sus valores no se publican en la información disponible. No se han publicado resultados de benchmarks comparativos en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint son 704,7 M parámetros en float32, unos 2,8 GB de pesos; en inferencia con activaciones para ventanas de 17-60 fotogramas a 128x224 se estima un uso moderado, aunque el valor exacto no está disponible.
- GPU recomendadas: cualquier GPU con al menos 8-12 GB de VRAM; una RTX 4090 o A100/H100 sobran para este componente aislado. Para entrenar el decodificador con batch 12 y bfloat16 se recomienda 24 GB o más.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 (12/8 GB) y superiores, siempre que se ajuste el tamaño de la ventana de vídeo.
- Opciones de despliegue: diffusers (vía `AutoencoderKLWan`), con soporte de `torch.compile` (deshabilitado en el entrenamiento original); no se documenta soporte GGUF/llama.cpp/Ollama por ser un VAE de vídeo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion / contexto | Dominio | Licencia |
|---|---|---|---|---|
| wan-vae-minecraft-128-224 | 704,7 M | 128x224, ventanas de 17-60 fotogramas | Minecraft (VPT) | Apache-2.0 |
| VAE de Wan-AI/Wan2.2-TI2V-5B-Diffusers (base) | no disponible (misma familia) | resolución nativa del pipeline Wan 2.2 | vídeo natural general | Apache-2.0 |
| VAE de Stable Video Diffusion | no disponible | 576x1024 típico | vídeo natural general | no disponible en esta ficha |

La comparación cuantitativa de rendimiento entre estos VAEs no está disponible en la información proporcionada; la diferencia principal es la especialización de dominio y la resolución baja de este checkpoint.

## Limitaciones y advertencias

- Es un VAE, no un modelo generativo: no produce texto, código ni respuestas; solo codifica y decodifica vídeo.
- Dominio muy restringido: afinado exclusivamente en gameplay de Minecraft a 128x224; su rendimiento fuera de ese dominio o resolución no está garantizado.
- Solo se afina el decodificador: el encoder permanece el del modelo base, por lo que la distribución latente no se ha reoptimizado para Minecraft.
- Sin pérdida temporal ni GAN en el entrenamiento: puede haber inconsistencias o suavizado entre fotogramas en secuencias largas; el config fija `temporal_w: 0.0`.
- Riesgo de artefactos de reconstrucción en texturas finas o movimientos rápidos, típico de VAEs a resolución baja; no se publican valores de PSNR/SSIM/LPIPS para cuantificarlo.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del dataset de OpenAI VPT usado en el entrenamiento.
- Adopción muy baja (50 descargas, 0 likes) y proyecto de investigación: sin garantías de mantenimiento ni soporte.
- El checkpoint guardado (paso 42.500) no es el final del entrenamiento planificado (150.000 pasos); puede no ser el óptimo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flow-craft/wan-vae-minecraft-128-224
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- Documentación de AutoencoderKLWan en diffusers: https://huggingface.co/docs/diffusers/main/en/api/models/autoencoderkl_wan
- Dataset de latentes: https://huggingface.co/datasets/flow-craft/minecraft-latents-128-224-v2
- Organización FlowCraft: https://huggingface.co/flow-craft
- Página del proyecto FlowCraft: https://www.aidanscannell.com/flowcraft/
- Repositorio de OpenAI Video Pre-Training: https://github.com/openai/Video-Pre-Training
- Paper citado (FlowCraft, arXiv, ID no disponible): arXiv preprint, año 2026
