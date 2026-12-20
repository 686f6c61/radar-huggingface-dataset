# flow-craft/wan-vae-minecraft-352-640

## Resumen

`wan-vae-minecraft-352-640` es un autoencoder variacional (VAE) de vídeo derivado de `Wan-AI/Wan2.2-TI2V-5B-Diffusers`, publicado por el usuario `flow-craft` (proyecto FlowCraft). No es un modelo generativo completo: es el componente VAE que codifica y decodifica fotogramas de vídeo hacia y desde el espacio latente, con el decodificador ajustado (fine-tuned) específicamente sobre grabaciones de Minecraft a resolución 352×640.

El codificador se mantiene sin cambios respecto al VAE público de Wan2.2, por lo que produce exactamente los mismos latentes que el original; solo el decodificador ha sido reentrenado para reconstruir con mayor nitidez detalles pequeños como la mirilla (crosshair) y la interfaz del juego. Según la model card, sobre clips de 65 fotogramas de ocho episodios reservados alcanza 32,06 dB de PSNR y 0,909 de SSIM, frente a 28,73 dB y 0,880 del decodificador público.

Su relevancia radica en que forma parte de FlowCraft, un world model autorregresivo de vídeo para Minecraft de horizonte largo, y los latentes del dataset `flowcraft-wm/minecraft-latents-352-640-v2` se codificaron con este VAE. El repositorio ocupa 2,8 GB y declara 704.688.668 parámetros en los metadatos del Hub, bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE de vídeo (`AutoencoderKLWan` de diffusers), decodificador ajustado sobre el VAE de `Wan-AI/Wan2.2-TI2V-5B-Diffusers` |
| Parametros totales | 704.688.668 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de entrenamiento de 17 fotogramas de contexto y 16 de predicción, evaluación con 60 fotogramas |
| Tipos de cuantizacion | No disponible (pesos en safetensors; la model card usa `torch.float32`) |
| Idiomas soportados | No disponible (modelo de vídeo, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería `diffusers`) |

## Arquitectura y entrenamiento

El modelo es un VAE convolucional de vídeo del tipo `AutoencoderKLWan`, el mismo componente que emplea la familia Wan2.2. Se ha ajustado únicamente el decodificador (`"finetune": "decoder"`), manteniendo congelado el codificador, de modo que la representación latente es idéntica a la del VAE público de Wan2.2-TI2V-5B. La resolución de entrenamiento es 352×640 (alto×ancho).

Los datos provienen de los vídeos de gameplay de Minecraft publicados por el proyecto Video Pre-Training de OpenAI (`Video-Pre-Training`), con configuración de dataset `minerl` y ruta `1x-technologies/worldmodel_raw_data`. El entrenamiento se realizó en precisión mixta bfloat16 con acumulación de gradiente de 2 pasos, learning rate de 1e-5, AdamW (betas 0,9/0,999), hasta 150.000 pasos máximos y con el último checkpoint guardado en el paso 51.000 (mejor `val/loss` = 1,0614 en ese paso). La función de pérdida combina L1 (peso 3,0), KL (peso 3e-6) y LPIPS con red VGG sobre fotogramas (peso 3,0); no se usó pérdida temporal ni GAN. Se activó `torch.compile` con backend inductor en modo `max-autotune`. El script de fine-tuning no forma parte de la publicación, pero la configuración completa sí está incluida en la model card.

## Capacidades

- Codificación y decodificación de vídeo en el espacio latente del VAE de Wan2.2 (compatible con los latentes del VAE público).
- Reconstrucción de fotogramas a 352×640 con mayor fidelidad en detalles finos de Minecraft (mirilla, HUD, interfaz) que el decodificador original.
- Integración directa con `diffusers` mediante `AutoencoderKLWan.from_pretrained(...)`.
- Uso como componente de un world model de vídeo (FlowCraft) para Minecraft.
- No dispone de generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües: es un VAE de vídeo, no un modelo de lenguaje.
- No se documentan modos especiales (thinking, visión, audio) más allá de su función de autoencoder de vídeo.

## Casos de uso

- Reconstrucción de fotogramas de Minecraft en pipelines de world modeling: se codifican clips con el codificador original y se decodifican con este decodificador para obtener fotogramas más nítidos en la evaluación cualitativa y cuantitativa del modelo generativo.
- Entrenamiento de modelos autorregresivos de vídeo: los latentes del dataset `flowcraft-wm/minecraft-latents-352-640-v2` se generaron con este VAE, por lo que usarlo garantiza coherencia entre codificación y decodificación durante el entrenamiento e inferencia.
- Evaluación de calidad de reconstrucción: permite medir PSNR, SSIM y LPIPS sobre clips reservados (65 fotogramas, ocho episodios) y comparar frente al decodificador público de Wan2.2.
- Investigación en world models de videojuegos: sirve como base para estudiar cómo la calidad del decodificador afecta a la fidelidad de rollouts largos en entornos de Minecraft.
- Prototipado de compresión de vídeo en el espacio latente: al mantener el codificador original, se puede reutilizar cualquier pipeline existente de Wan2.2 y sustituir solo el decodificador para mejorar la salida visual.
- Generación de vídeo condicionada en pipelines Wan2.2-TI2V-5B: al ser compatible con `AutoencoderKLWan`, puede sustituir al VAE original en flujos de text/image-to-video cuando el dominio objetivo sea Minecraft a 352×640.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son métricas de reconstrucción del decodificador sobre 65 fotogramas de ocho episodios reservados:

| Metrica | Este VAE (decoder fine-tuned) | VAE publico Wan2.2 |
|---|---|---|
| PSNR | 32,06 dB | 28,73 dB |
| SSIM | 0,909 | 0,880 |
| val/loss (mejor, paso 51.000) | 1,0614 | No disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible; no aplican a un VAE de vídeo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 704,7 M de parámetros en float32 (como indica la model card) los pesos ocupan aproximadamente 2,8 GB, por lo que se necesita al menos esa cantidad más el espacio de activaciones para clips de vídeo.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con ≥4-6 GB de VRAM debería poder cargar los pesos, aunque el procesamiento de clips de 65 fotogramas a 352×640 incrementa el uso de memoria.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas como RTX 3060/4060 o superiores, aunque no se documenta oficialmente.
- Opciones de despliegue: `diffusers` con `AutoencoderKLWan` (uso indicado en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un VAE).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `flow-craft/wan-vae-minecraft-352-640` | 704,7 M | 352×640, clips de 17/16/60 fotogramas | PSNR 32,06 dB, SSIM 0,909 | Apache-2.0 | Hugging Face (157 descargas) |
| VAE publico de `Wan-AI/Wan2.2-TI2V-5B-Diffusers` | No disponible | 352×640 | PSNR 28,73 dB, SSIM 0,880 | Apache-2.0 | Hugging Face |
| Otros VAE de video (p. ej. de modelos de difusion de video) | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa disponible es únicamente frente al VAE público de Wan2.2, del que deriva; no se han encontrado otros VAE de vídeo comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un VAE de vídeo, no un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- El ajuste está especializado en Minecraft a 352×640; fuera de ese dominio o resolución la mejora frente al VAE público no está garantizada.
- El codificador no se ha modificado, por lo que los latentes son idénticos a los del VAE público; cualquier limitación del codificador original se hereda.
- Riesgo de artefactos de reconstrucción en escenas con movimiento rápido o detalles pequeños no representados en el dataset de entrenamiento (gameplay de OpenAI VPT).
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base `Wan-AI/Wan2.2-TI2V-5B-Diffusers`; conviene verificar las condiciones del modelo base.
- El script de fine-tuning no está incluido en la publicación, lo que dificulta la reproducción exacta del entrenamiento.
- No se documentan sesgos, idiomas ni cuantizaciones; el modelo se distribuye en float32, lo que incrementa el uso de memoria.
- La información de benchmarks se limita a métricas de reconstrucción (PSNR, SSIM, val/loss); no hay evaluación de calidad perceptual subjetiva ni de rendimiento en pipelines generativos completos.

## Enlaces

- Hugging Face: https://huggingface.co/flow-craft/wan-vae-minecraft-352-640
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- Documentación de `AutoencoderKLWan` en diffusers: https://huggingface.co/docs/diffusers/main/en/api/models/autoencoderkl_wan
- Dataset de latentes: https://huggingface.co/datasets/flowcraft-wm/minecraft-latents-352-640-v2
- Organización FlowCraft: https://huggingface.co/flowcraft-wm
- Página del proyecto: https://flowcraft-wm.github.io
- Repositorio Video-Pre-Training de OpenAI: https://github.com/openai/Video-Pre-Training
- Cita: Scannell, Garcin, Chang, Bell, Storkey (2026), "FlowCraft: A Real-Time Autoregressive Video World Model for Long-Horizon Minecraft", arXiv preprint (ID no disponible).
