# flowcraft-wm/wan-vae-minecraft-352-640

## Resumen

`wan-vae-minecraft-352-640` es un VAE (autoencoder variacional) de vídeo derivado del VAE de `Wan-AI/Wan2.2-TI2V-5B-Diffusers`, publicado por el usuario `flowcraft-wm` como parte del proyecto FlowCraft, un world model autorregresivo para Minecraft. El modelo no es un generador de vídeo completo: es únicamente el componente de codificación y decodificación latente, con el decodificador ajustado (fine-tuned) sobre grabaciones de Minecraft a resolución 352×640 (alto × ancho).

La innovación es acotada pero útil: el codificador se mantiene idéntico al público, por lo que los latentes son compatibles con los del VAE original, mientras que el decodificador reconstruye con más nitidez elementos pequeños como la mirilla (crosshair) y la interfaz del juego. Sobre clips de 65 fotogramas de ocho episodios reservados alcanza 32,06 dB de PSNR y 0,909 de SSIM, frente a 28,73 dB y 0,880 del decodificador público.

Es relevante para cualquiera que entrene o ejecute world models de vídeo sobre Minecraft con la familia Wan 2.2: permite reutilizar latentes ya calculados y obtener reconstrucciones más fieles sin cambiar el pipeline de difusión. Los latentes del dataset `flowcraft-wm/minecraft-latents-352-640-v2` se codificaron con este VAE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE de vídeo (`AutoencoderKLWan`, librería diffusers) |
| Parametros totales | 704.688.668 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre clips de vídeo) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; la model card usa `torch.float32`) |
| Idiomas soportados | No aplica (modelo de vídeo) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería diffusers) |

## Arquitectura y entrenamiento

El modelo es un `AutoencoderKLWan` de la familia Wan 2.2, con codificador y decodificador convolucionales que comprimen y reconstruyen vídeo en un espacio latente temporal y espacial. En este repositorio solo se ha ajustado el decodificador (`finetune: "decoder"`); el codificador no cambia, de modo que los latentes producidos son idénticos a los del VAE público de Wan 2.2 TI2V-5B.

El ajuste se realizó sobre vídeo RGB de Minecraft procedente del proyecto Video Pre-Training de OpenAI (dataset `minerl`, ruta `1x-technologies/worldmodel_raw_data`), a resolución 352×640, con clips de 17 fotogramas de contexto y 16 de predicción (60 fotogramas en evaluación). La función de pérdida combina L1 (peso 3,0), KL (peso 3e-6) y LPIPS con red VGG (peso 3,0), sin término temporal (peso 0,0) y sin GAN. Se entrenó con precisión mixta bfloat16, learning rate 1e-5, batch size 1 con acumulación de gradiente de 2 pasos, `torch.compile` con backend inductor y modo `max-autotune`, hasta el paso 51.000, donde se registró el mejor `val/loss` de 1,0614. El script de fine-tuning no se publica, aunque sí la configuración completa.

## Capacidades

- Codificación de vídeo a latentes y decodificación de latentes a vídeo RGB mediante `AutoencoderKLWan`.
- Reconstrucción de clips de vídeo a 352×640 con mayor fidelidad en detalles finos (mirilla, HUD) que el decodificador público de Wan 2.2.
- Compatibilidad de latentes con el VAE original de `Wan-AI/Wan2.2-TI2V-5B-Diffusers`, al no haberse modificado el codificador.
- Integración directa con la librería `diffusers` (`AutoencoderKLWan.from_pretrained`).
- No soporta generación de texto, tool calling, agentes, razonamiento ni capacidades multilingües: no es un modelo de lenguaje.
- No se documentan modos de pensamiento ni etiquetas think.

## Casos de uso

- Entrenamiento de world models de Minecraft: el VAE sirve para comprimir fotogramas de gameplay a latentes sobre los que entrenar modelos autorregresivos o de difusión, con la ventaja de que los latentes son compatibles con los de Wan 2.2.
- Reconstrucción de vídeo de gameplay en pipelines de investigación: al decodificar latentes generados por un world model se obtienen imágenes más nítidas en la interfaz y la mirilla, lo que facilita la evaluación cualitativa y cuantitativa de la fidelidad.
- Evaluación de modelos generativos de vídeo: el VAE permite medir PSNR, SSIM y LPIPS de reconstrucción sobre clips de Minecraft a 352×640, con métricas de referencia publicadas (32,06 dB PSNR, 0,909 SSIM).
- Preprocesado de datasets de vídeo: codificar episodios de Minecraft (por ejemplo, del dataset OpenAI VPT) a latentes bfloat16 para reducir el coste de almacenamiento y acelerar el entrenamiento posterior.
- Integración en pipelines de difusión de vídeo basados en Wan 2.2: sustituir el VAE público por este decodificador ajustado para mejorar la calidad visual de las muestras generadas sin cambiar el resto del pipeline.
- Investigación en world models de horizonte largo: el proyecto FlowCraft usa este VAE como pieza del pipeline de un modelo autorregresivo de vídeo para Minecraft, por lo que encaja en flujos de generación de trayectorias largas de gameplay.
- Reproducción de experimentos: la configuración de entrenamiento publicada permite replicar el ajuste del decodificador sobre el dataset `minerl` con las mismas métricas.

## Benchmarks y rendimiento

| Modelo | PSNR (dB) | SSIM | Condiciones |
|---|---|---|---|
| `wan-vae-minecraft-352-640` (decodificador ajustado) | 32,06 | 0,909 | 65 fotogramas, 8 episodios reservados |
| VAE público de `Wan-AI/Wan2.2-TI2V-5B-Diffusers` | 28,73 | 0,880 | 65 fotogramas, 8 episodios reservados |

Mejor `val/loss` registrado durante el entrenamiento: 1,0614 en el paso 51.000. No se han publicado más resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 704,7 millones de parámetros en float32 los pesos ocupan aproximadamente 2,8 GB, a los que hay que sumar activaciones de vídeo (clips de 352×640 con decenas de fotogramas), que pueden dominar el consumo.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño de pesos, el modelo cabe en GPUs de consumo con 8 GB o más en float32, aunque el procesamiento de clips largos a 352×640 exige más memoria.
- Cabe en consumer GPU: sí por tamaño de pesos; la viabilidad real depende de la longitud del clip y del dtype empleado.
- Opciones de despliegue: `diffusers` (librería declarada), con `torch.compile` (backend inductor, modo `max-autotune`) usado durante el entrenamiento. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un VAE de vídeo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| `wan-vae-minecraft-352-640` | 704,7 M | VAE de vídeo ajustado a Minecraft 352×640 | Apache-2.0 | Hugging Face (diffusers, safetensors) |
| VAE de `Wan-AI/Wan2.2-TI2V-5B-Diffusers` | No disponible | VAE de vídeo generalista | Apache-2.0 | Hugging Face (diffusers) |
| Otros VAE de vídeo (por ejemplo, de familias de difusión de vídeo) | No disponible | VAE de vídeo | Variable | No disponible en la información proporcionada |

La comparación directa disponible es con el VAE público de Wan 2.2, del que este modelo es un fine-tuning del decodificador: misma arquitectura y mismos latentes, pero mejor reconstrucción en Minecraft (32,06 dB frente a 28,73 dB de PSNR).

## Limitaciones y advertencias

- Especialización estrecha: el decodificador está ajustado solo a Minecraft a 352×640; fuera de ese dominio o resolución la calidad de reconstrucción puede degradarse respecto al VAE público.
- No es un generador: no produce vídeo desde texto, imagen o acciones; solo codifica y decodifica.
- Riesgo de alucinación en el sentido habitual de los LLM: no aplica, pero el decodificador puede reconstruir detalles plausibles en lugar de fieles en regiones de alta compresión.
- Sesgos de dominio: el ajuste se hizo sobre vídeo de OpenAI VPT, por lo que refleja la distribución de ese dataset (estilo, HUD y escenas concretas).
- Restricciones de licencia: Apache-2.0, la misma del modelo base; permite uso comercial con las obligaciones de atribución y aviso de la licencia.
- El script de fine-tuning no se publica, lo que dificulta reproducir exactamente el ajuste pese a estar disponible la configuración.
- En producción hay que verificar la compatibilidad de latentes con el pipeline de Wan 2.2 empleado, ya que el codificador no se ha modificado pero el decodificador sí.
- No se documentan requisitos de hardware ni latencias, por lo que el dimensionamiento debe medirse en el entorno objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flowcraft-wm/wan-vae-minecraft-352-640
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- Documentación de `AutoencoderKLWan` en diffusers: https://huggingface.co/docs/diffusers/main/en/api/models/autoencoderkl_wan
- Dataset de latentes: https://huggingface.co/datasets/flowcraft-wm/minecraft-latents-352-640-v2
- Organización FlowCraft: https://huggingface.co/flowcraft-wm
- Página del proyecto FlowCraft: https://flowcraft-wm.github.io
- Repositorio OpenAI Video-Pre-Training: https://github.com/openai/Video-Pre-Training
- Cita: Scannell, Garcin, Chang, Bell y Storkey, "FlowCraft: A Real-Time Autoregressive Video World Model for Long-Horizon Minecraft", arXiv preprint, 2026 (ID no disponible).
