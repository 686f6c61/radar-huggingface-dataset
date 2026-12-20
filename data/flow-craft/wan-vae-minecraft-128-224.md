# flow-craft/wan-vae-minecraft-128-224

## Resumen

`flow-craft/wan-vae-minecraft-128-224` es un VAE (autoencoder variacional) de vídeo derivado del VAE de `Wan-AI/Wan2.2-TI2V-5B-Diffusers`, publicado por el proyecto FlowCraft. No es un modelo generativo de texto ni de vídeo completo, sino el componente de codificacion y decodificacion de latentes que se usa en pipelines de difusion de vídeo. Su particularidad es que solo se ha reentrenado el decodificador sobre gameplay de Minecraft a resolucion 128x224, manteniendo el codificador congelado.

Al conservar el codificador original, los latentes producidos son identicos a los del VAE publico de Wan, por lo que el modelo es intercambiable en pipelines existentes sin recalcular latentes. La mejora se concentra en la reconstruccion: el decodificador afinado recupera con mas nitidez detalles pequenos como la mira (crosshair) y la interfaz de Minecraft.

La relevancia practica es directa: sobre clips de 65 fotogramas de ocho episodios reservados, el decodificador afinado alcanza 32,44 dB de PSNR y 0,892 de SSIM, frente a 29,25 dB y 0,854 del decodificador publico. Es un modelo de nicho, con 198 descargas y 0 likes en el momento de la consulta, orientado a proyectos de world models de video para Minecraft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE de video (`AutoencoderKLWan`), decodificador afinado sobre el VAE de Wan2.2-TI2V-5B |
| Parametros totales | 704.688.668 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de entrenamiento: 17 fotogramas de contexto y 16 de prediccion, evaluacion con hasta 60 fotogramas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo de vision, sin entrada de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

El modelo es un `AutoencoderKLWan` tomado del subdirectorio `vae` de `Wan-AI/Wan2.2-TI2V-5B-Diffusers`. Se ha aplicado un ajuste fino selectivo: solo el decodificador se entrena (`finetune: "decoder"`), mientras que el codificador permanece sin cambios. En los metadatos del Hub figuran 704.688.668 parametros totales y un tamano de repositorio de 2,8 GB.

El entrenamiento usa datos RGB de Minecraft procedentes del proyecto Video-Pre-Training de OpenAI (dataset `minerl`, ruta `1x-technologies/worldmodel_raw_data`), a resolucion 128x224 (alto x ancho). La funcion de perdida combina L1 (peso 3,0), LPIPS con red VGG (peso 3,0) y KL (peso 3e-6), sin perdida temporal (`temporal_w: 0.0`) y sin GAN (`use_gan: false`). Se entrena en bfloat16 con batch de 12, tasa de aprendizaje 1e-5, betas (0,9; 0,999) y un maximo de 150.000 pasos; el ultimo checkpoint guardado es el paso 42.500, donde se alcanza el mejor `val/loss` de 0,6624. Las metricas de validacion configuradas son PSNR, SSIM y LPIPS sobre 256 muestras.

## Capacidades

- Reconstruccion de video: decodifica latentes a fotogramas RGB; no genera video por si mismo ni acepta prompts de texto.
- Codificacion de video: el codificador es el original de Wan2.2-TI2V-5B, por lo que produce latentes compatibles con el VAE publico.
- Reconstruccion de detalles finos de interfaz: mejor fidelidad en elementos pequenos como la mira y la HUD de Minecraft.
- Salida de latentes en bfloat16 (`bfloat16_latents: true` en la configuracion de datos).
- Integracion con diffusers: carga directa mediante `AutoencoderKLWan.from_pretrained`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un componente de vision, no un modelo de lenguaje.

## Casos de uso

- World models de Minecraft: el VAE actua como codificador y decodificador de fotogramas en un pipeline autoregresivo de video, como el descrito en la publicacion de FlowCraft, donde la calidad de reconstruccion afecta directamente al error acumulado a largo plazo.
- Reentrenamiento de modelos de difusion de video: al mantener el codificador original, se puede sustituir el VAE publico por este sin regenerar los latentes del dataset, reduciendo el coste de reentrenamiento.
- Evaluacion de fidelidad visual en entornos de juego: permite medir PSNR, SSIM y LPIPS sobre clips de Minecraft con una referencia afinada al dominio, util para comparar checkpoints de un modelo generativo.
- Investigacion en compresion de video para entornos simulados: el modelo sirve como referencia de hasta que punto un VAE generico (Wan) pierde detalle en texturas y HUD de videojuegos frente a uno afinado.
- Generacion de datos sinteticos de gameplay: al decodificar latentes muestreados por un modelo de difusion, se obtienen fotogramas de Minecraft con interfaz mas nitida que con el decodificador por defecto.
- Pipelines de analisis de gameplay: codificar clips a latentes compactos en bfloat16 para almacenar o procesar grandes volumentes de video de Minecraft con menor coste que el video RGB.
- Prototipado de agentes de vision en entornos 3D: la mejora en la reconstruccion de la mira y la HUD facilita tareas posteriores de deteccion de elementos de interfaz en fotogramas reconstruidos.

## Benchmarks y rendimiento

Resultados de reconstruccion sobre clips de 65 fotogramas de ocho episodios reservados (Minecraft, 128x224):

| Metrica | Decodificador afinado | Decodificador publico de Wan |
|---|---|---|
| PSNR | 32,44 dB | 29,25 dB |
| SSIM | 0,892 | 0,854 |
| `val/loss` (paso 42.500) | 0,6624 | no disponible |

No se han publicado resultados de benchmarks en la informacion disponible para otras metricas (por ejemplo, LPIPS numerico en la model card).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 704.688.668 parametros; en float32 ocupa aproximadamente 2,8 GB de pesos, y en bfloat16 alrededor de 1,4 GB. Con activaciones de video a 128x224 y clips de decenas de fotogramas, la VRAM total depende del numero de fotogramas procesados a la vez y no esta cuantificada en la informacion disponible.
- GPU recomendadas: no disponible en la model card. Por tamano de pesos, cabe en GPUs de consumo como RTX 3090 o RTX 4090 en float32; en GPUs con menos VRAM seria necesario procesar clips mas cortos o usar bfloat16.
- Cabe en consumer GPU: si, segun el tamano de pesos; no hay datos oficiales de VRAM pico con lotes de video.
- Opciones de despliegue: diffusers con `AutoencoderKLWan` (unica via documentada). No hay indicacion de soporte para llama.cpp, Ollama, vLLM ni TGI, que no aplican a un VAE de video.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolucion | Rendimiento de reconstruccion | Licencia |
|---|---|---|---|---|---|
| `flow-craft/wan-vae-minecraft-128-224` | VAE de video afinado (Minecraft) | 704.688.668 | 128x224, clips de hasta 60 fotogramas en evaluacion | 32,44 dB PSNR, 0,892 SSIM | Apache-2.0 |
| VAE publico de `Wan-AI/Wan2.2-TI2V-5B-Diffusers` | VAE de video generico | no disponible | no disponible | 29,25 dB PSNR, 0,854 SSIM (misma evaluacion) | Apache-2.0 |
| Otros VAE de video para Minecraft | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente al VAE publico de Wan2.2-TI2V-5B, que es tambien su modelo base.

## Limitaciones y advertencias

- Dominio muy restringido: el decodificador esta afinado solo para Minecraft a 128x224; su comportamiento fuera de ese dominio y resolucion no esta documentado y puede degradarse respecto al VAE publico.
- No es un modelo generativo: no acepta texto ni genera video por si mismo; requiere un modelo de difusion o world model que produzca los latentes.
- Sin datos de sesgo ni de robustez fuera de la distribucion de entrenamiento (episodios de OpenAI VPT).
- Riesgo de alucinacion no aplica en el sentido habitual, pero la reconstruccion puede inventar o suavizar detalles en regiones con poca informacion; las metricas publicadas son medias sobre clips reservados.
- La licencia Apache-2.0 hereda la del modelo base; no se indican restricciones adicionales para uso comercial, pero conviene verificar los terminos del modelo base Wan2.2 y del dataset de OpenAI VPT.
- El script de ajuste fino no forma parte del codigo publicado, por lo que la reproducibilidad exacta depende de la configuracion incluida en la model card.
- Modelo con muy poca traccion (198 descargas, 0 likes) y sin pipeline declarado en el Hub; el soporte de la comunidad es limitado.
- La model card cita un preprint de FlowCraft con identificador de arXiv sin completar, por lo que la referencia bibliografica no es verificable tal cual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flow-craft/wan-vae-minecraft-128-224
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- Documentacion de `AutoencoderKLWan` en diffusers: https://huggingface.co/docs/diffusers/main/en/api/models/autoencoderkl_wan
- Dataset de latentes: https://huggingface.co/datasets/flowcraft-wm/minecraft-latents-128-224-v2
- Organizacion FlowCraft: https://huggingface.co/flowcraft-wm
- Pagina del proyecto FlowCraft: https://flowcraft-wm.github.io
- Repositorio Video-Pre-Training de OpenAI: https://github.com/openai/Video-Pre-Training
