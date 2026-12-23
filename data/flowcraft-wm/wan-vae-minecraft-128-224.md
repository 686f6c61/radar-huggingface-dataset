# flowcraft-wm/wan-vae-minecraft-128-224

## Resumen

`wan-vae-minecraft-128-224` es un autoencoder variacional (VAE) para vídeo desarrollado por flowcraft-wm, obtenido al ajustar finamente el decodificador del VAE de `Wan-AI/Wan2.2-TI2V-5B-Diffusers` (`AutoencoderKLWan`) sobre vídeo de Minecraft a resolución 128x224. El codificador permanece sin cambios, por lo que genera exactamente los mismos latentes que el VAE público; la mejora se concentra en la reconstrucción, donde el decodificador ajustado reproduce con más nitidez elementos pequeños como la mirilla (crosshair) y la interfaz del juego.

Forma parte del proyecto FlowCraft, un modelo del mundo (world model) autorregresivo en tiempo real para Minecraft a largo horizonte. Su relevancia radica en que los latentes del conjunto de datos `flowcraft-wm/minecraft-latents-128-224-v2` se codificaron con este VAE, de modo que cualquier pipeline que entrene o evalúe sobre esos latentes debe usar este decodificador para obtener reconstrucciones fieles. El modelo se distribuye con licencia Apache-2.0 y formato safetensors compatible con la librería `diffusers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE para vídeo (`AutoencoderKLWan`), decodificador ajustado finamente; codificador sin cambios |
| Parametros totales | 704.688.668 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; VAE de vídeo, ventana de 65 fotogramas en evaluación) |
| Tipos de cuantizacion | no disponible (el autor carga los pesos en `float32`) |
| Idiomas soportados | no disponible (modelo de imagen/vídeo, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería `diffusers`) |

## Arquitectura y entrenamiento

El modelo es un VAE de vídeo del tipo `AutoencoderKLWan`, el mismo componente que emplea la familia Wan 2.2 TI2V-5B. Solo se ha ajustado finamente el decodificador (`"finetune": "decoder"`), manteniendo congelado el codificador para preservar la compatibilidad de los latentes con el VAE público. El entrenamiento se realizó sobre fotogramas muestreados de los vídeos de gameplay de Minecraft publicados por el proyecto Video Pre-Training de OpenAI (dataset minerl), a resolución 128x224 (alto x ancho), sin condicionamiento por acciones.

La función de pérdida combina L1 (peso 3.0), KL (peso 3e-6) y LPIPS con red VGG (peso 3.0), sin pérdida temporal ni GAN. Se entrenó con precisión mixta en bfloat16, `batch_size` 12, tasa de aprendizaje 1e-5, semilla 123 y un máximo de 150.000 pasos; el mejor checkpoint se guardó en el paso 42.500 con `val/loss` de 0,6624. La configuración de datos usa ventanas de 17 fotogramas de contexto y 16 de predicción, con 512 clips de validación y 1.024 de test.

## Capacidades

- Reconstrucción de vídeo de Minecraft a 128x224 píxeles (alto x ancho) a partir de latentes.
- Codificación de fotogramas de Minecraft a latentes compatibles bit a bit con el VAE público de Wan 2.2 TI2V-5B.
- Reconstrucción más nítida de detalles finos (mirilla, interfaz) que el decodificador público.
- Evaluación de calidad de reconstrucción mediante PSNR, SSIM y LPIPS.
- Integración directa con `diffusers` (`AutoencoderKLWan.from_pretrained`).
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: es un componente de compresión/descompresión de vídeo, no un modelo de lenguaje.

## Casos de uso

- Entrenamiento de world models sobre Minecraft: el VAE codifica los fotogramas a latentes compactos y el decodificador los reconstruye al final del pipeline; usar este decodificador es obligatorio para que los latentes de `minecraft-latents-128-224-v2` se reconstruyan con la calidad esperada.
- Evaluación de modelos generativos de vídeo: permite medir PSNR/SSIM/LPIPS de fotogramas generados frente a los originales en el dominio Minecraft con una referencia de reconstrucción más fiel (32,44 dB frente a 29,25 dB del decodificador público).
- Compresión de datasets de gameplay: reduce el almacenamiento de clips de Minecraft a latentes de baja dimensión y los recupera con detalle suficiente para conservar la interfaz y la mirilla.
- Investigación en world models autorregresivos: sirve como componente de visión en arquitecturas que predicen latentes futuros (como FlowCraft) y necesitan decodificar predicciones a vídeo para inspección visual.
- Análisis de vídeo de agentes en Minecraft: al reconstruir con precisión la interfaz y la mirilla, facilita tareas posteriores de detección de HUD o seguimiento de la posición del cursor.
- Prototipado de pipelines de difusión de vídeo: al ser compatible con `AutoencoderKLWan`, se puede sustituir el VAE público en pipelines de Wan 2.2 TI2V-5B cuando el dominio objetivo sea Minecraft.
- Generación de clips de validación para comparativas: permite reconstruir clips de 65 fotogramas de episodios no vistos y comparar visualmente decodificadores.

## Benchmarks y rendimiento

Métricas de reconstrucción publicadas por el autor sobre clips de 65 fotogramas de ocho episodios no vistos (hold-out):

| Metrica | Este VAE (decoder ajustado) | VAE publico Wan 2.2 TI2V-5B |
|---|---|---|
| PSNR | 32,44 dB | 29,25 dB |
| SSIM | 0,892 | 0,854 |
| LPIPS | no disponible | no disponible |

Mejor `val/loss` durante el entrenamiento: 0,6624 en el paso 42.500.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 704,7 M de parámetros en `float32` (unos 2,8 GB de pesos) se puede ejecutar en GPUs de consumo con 8-12 GB de VRAM, dependiendo de la resolución y del número de fotogramas procesados por lote.
- GPU recomendadas: no disponibles en la documentación; el entrenamiento se realizó en CUDA con precisión mixta bfloat16.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más (por ejemplo, RTX 3070/4060 en adelante), aunque el autor no publica requisitos oficiales.
- Opciones de despliegue: `diffusers` con `AutoencoderKLWan.from_pretrained`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un VAE de vídeo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento (PSNR / SSIM) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flowcraft-wm/wan-vae-minecraft-128-224` | 704,7 M | 128x224, clips de 65 fotogramas en evaluacion | 32,44 dB / 0,892 | Apache-2.0 | Hugging Face (288 descargas) |
| VAE publico de `Wan-AI/Wan2.2-TI2V-5B-Diffusers` | no disponible | misma arquitectura `AutoencoderKLWan` | 29,25 dB / 0,854 (en Minecraft) | Apache-2.0 | Hugging Face |
| Otros VAE de video (p. ej. los de familias de difusion de video) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El ajuste está especializado en Minecraft a 128x224; fuera de ese dominio o resolución la calidad de reconstrucción puede degradarse respecto al VAE público.
- El decodificador se entrenó sin condicionamiento por acciones ni pérdida temporal, por lo que la coherencia temporal entre fotogramas no se optimizó explícitamente.
- Riesgo de artefactos en escenas no representadas en el dataset (efectos, iluminación atípica, otras interfaces).
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del dataset subyacente (vídeos de OpenAI Video Pre-Training) si se redistribuyen datos derivados.
- El script de ajuste fino no forma parte de la publicación de código; solo se proporciona la configuración de entrenamiento.
- El campo `pipeline` no está definido en el Hub y no se publican idiomas soportados (no aplica).
- El modelo no es un generador: no produce vídeo desde texto ni desde ruido, solo codifica y decodifica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flowcraft-wm/wan-vae-minecraft-128-224
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- Documentación de `AutoencoderKLWan` en diffusers: https://huggingface.co/docs/diffusers/main/en/api/models/autoencoderkl_wan
- Dataset de latentes: https://huggingface.co/datasets/flowcraft-wm/minecraft-latents-128-224-v2
- Página del proyecto FlowCraft: https://flowcraft-wm.github.io
- Repositorio OpenAI Video Pre-Training: https://github.com/openai/Video-Pre-Training
- Organización en Hugging Face: https://huggingface.co/flowcraft-wm
