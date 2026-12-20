# flowcraft-wm/wan-vae-minecraft-352-640

## Resumen

`wan-vae-minecraft-352-640` es un VAE (autoencoder variacional) de vídeo afinado por el usuario `flowcraft-wm` a partir del VAE incluido en `Wan-AI/Wan2.2-TI2V-5B-Diffusers`. No es un modelo generativo de texto ni un modelo de difusión completo: su función es comprimir y reconstruir fotogramas de vídeo de Minecraft en un espacio latente, a una resolución fija de 352x640 (alto x ancho). Con 704.688.668 parámetros y un repositorio de 2,8 GB en formato safetensors, se integra en la librería `diffusers` mediante la clase `AutoencoderKLWan`.

El modelo se entrenó sobre fotogramas muestreados de los vídeos de gameplay de Minecraft publicados por el proyecto Video Pre-Training de OpenAI (dataset `minerl`, ruta `1x-technologies/worldmodel_raw_data`), y se afinó únicamente el decodificador (`finetune: "decoder"`) durante 51.000 pasos con un objetivo que combina L1, KL, LPIPS (red VGG) y pérdida temporal. Los latentes del dataset `flowcraft-wm/minecraft-latents-352-640-v2` se codificaron con este mismo VAE, lo que lo convierte en una pieza de infraestructura del proyecto FlowCraft, un world model autorregresivo de vídeo para Minecraft a largo plazo.

Su relevancia actual es acotada pero clara: para cualquiera que entrene o evalúe world models de vídeo sobre Minecraft, disponer de un VAE especializado en esa resolución y ese dominio evita el coste de reentrenar un codificador desde cero y garantiza consistencia entre el espacio latente de entrenamiento y el de decodificación. La licencia Apache-2.0, heredada del modelo base, facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | AutoencoderKLWan (VAE de vídeo, submodelo `vae` de Wan2.2-TI2V-5B) |
| Parametros totales | 704.688.668 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; procesa clips de vídeo) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; la model card usa `torch.float32`) |
| Idiomas soportados | no disponible (modelo de vídeo, sin componente lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería `diffusers`) |

## Arquitectura y entrenamiento

El modelo es un `AutoencoderKLWan`, el VAE de vídeo que acompaña al modelo de difusión Wan2.2-TI2V-5B. Codifica secuencias de fotogramas RGB a un espacio latente y las reconstruye; en el pipeline de FlowCraft se usa para codificar el vídeo de Minecraft a latentes y para decodificar los latentes generados por el world model. La resolución de entrenamiento es fija: 352x640 (alto x ancho).

El afinado se realizó solo sobre el decodificador, partiendo de los pesos del VAE de `Wan-AI/Wan2.2-TI2V-5B-Diffusers` (subcarpeta `vae`, `torch_dtype: float32`). La configuración de entrenamiento usa un batch de 1 con acumulación de gradiente de 2 pasos, learning rate de 1e-05 con betas (0,9; 0,999), precisión mixta en bfloat16, `torch.compile` con backend inductor en modo `max-autotune`, y un máximo de 150.000 pasos del que se guardó el checkpoint en el paso 51.000. La función de pérdida pondera L1 (3,0), KL (3e-06), LPIPS sobre VGG aplicado a fotogramas (3,0) y una pérdida temporal (0,5); no se usó GAN (`use_gan: false`). La mejor métrica registrada es `val/loss = 1,06140953818957` en el paso 51.000. El script de reproducción es `scripts/finetune_wan_vae.py` en el commit `056f3a6172e738c84ef0c0922ac3531a3cf4fbe9`.

## Capacidades

- Codificación y decodificación de vídeo RGB de Minecraft a resolución 352x640 (alto x ancho).
- Reconstrucción de fotogramas independiente de las acciones del agente: el VAE se entrena para reconstruir episodios sin condicionamiento en acciones.
- Compresión a espacio latente compatible con el pipeline de `AutoencoderKLWan` de `diffusers`, lo que permite usarlo como VAE de un modelo de difusión o de un world model autorregresivo.
- Integración directa con `diffusers` mediante `AutoencoderKLWan.from_pretrained(...)`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión de propósito general, tool calling, capacidades de agente ni multilingüismo: es un componente de compresión de vídeo, no un modelo de lenguaje.

## Casos de uso

- Entrenamiento de world models de vídeo en Minecraft: el VAE codifica los fotogramas del dataset a latentes y el world model aprende a predecir la evolución de esos latentes; usar el mismo VAE en entrenamiento e inferencia evita desajustes de espacio latente.
- Reproducción de experimentos de FlowCraft: los latentes de `flowcraft-wm/minecraft-latents-352-640-v2` se generaron con este VAE, por lo que es necesario para decodificar y visualizar resultados de ese dataset.
- Evaluación de calidad de reconstrucción: con las métricas configuradas (PSNR, SSIM, LPIPS sobre 256 muestras) se puede medir la fidelidad de reconstrucción de un clip de Minecraft antes de invertir en entrenar un modelo generativo aguas arriba.
- Aumento de datos para investigación en agentes de Minecraft: codificar y decodificar clips permite generar variantes latentes o filtrar episodios por calidad de reconstrucción.
- Prototipado de pipelines de vídeo en `diffusers`: sirve como VAE de referencia para probar un pipeline de difusión de vídeo a 352x640 sobre dominio Minecraft sin necesidad de un VAE genérico.
- Compresión de datasets de gameplay para almacenamiento o transporte: al reducir fotogramas RGB a latentes, se disminuye el volumen de datos de entrenamiento de world models, a costa de la pérdida de reconstrucción medida por `val/loss`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la métrica de validación del entrenamiento: `val/loss = 1,06140953818957` en el paso 51.000 (modo mínimo). La configuración de evaluación define PSNR, SSIM y LPIPS con 256 muestras, pero no se incluyen sus valores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 704,7 millones de parámetros, en float32 los pesos ocupan aproximadamente 2,8 GB; en bfloat16 o float16, unos 1,4 GB. A ello hay que sumar la memoria de activaciones, que depende de la longitud del clip y de la resolución 352x640.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño de pesos, el modelo cabe en GPU de consumo con al menos 6-8 GB de VRAM en precisión reducida, aunque la model card no lo confirma.
- Cabe en consumer GPU: previsiblemente sí (RTX 3060 12 GB, RTX 4070, RTX 4090) en float16/bfloat16; no confirmado por el autor.
- Opciones de despliegue: `diffusers` con `AutoencoderKLWan.from_pretrained`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un VAE de vídeo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| `flowcraft-wm/wan-vae-minecraft-352-640` | 704,7 M | 352x640 (alto x ancho), vídeo Minecraft | Apache-2.0 | Hugging Face, `diffusers` |
| VAE de `Wan-AI/Wan2.2-TI2V-5B-Diffusers` (modelo base) | no disponible | resolución nativa de Wan2.2-TI2V-5B | Apache-2.0 | Hugging Face, `diffusers` |
| `flowcraft-wm/minecraft-latents-352-640-v2` (dataset de latentes) | no aplica (dataset) | 352x640, latentes codificados con este VAE | no disponible | Hugging Face Datasets |

El modelo base es la referencia directa: este VAE es un afinado del decodificador del VAE de Wan2.2-TI2V-5B sobre Minecraft a 352x640. No se dispone de datos comparativos de rendimiento frente a otros VAE de vídeo (por ejemplo, de otros modelos de difusión de vídeo) en la información proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente con gameplay de Minecraft (dataset OpenAI VPT / `minerl`); su rendimiento fuera de ese dominio no está caracterizado y previsiblemente será peor.
- Resolución fija: 352x640 (alto x ancho). No hay evidencia de generalización a otras resoluciones o relaciones de aspecto.
- Solo se afinó el decodificador; el codificador conserva los pesos del modelo base, lo que puede introducir asimetrías entre codificación y decodificación.
- No es un modelo de lenguaje: no genera texto, no razona y no tiene capacidades de agente ni de tool calling.
- Riesgo de artefactos de reconstrucción: al ser un VAE con pérdida L1 + LPIPS + temporal, la reconstrucción no es exacta; los detalles finos de texturas de Minecraft pueden perderse o suavizarse.
- Sesgos: no se documentan sesgos específicos, pero el dataset proviene de un único videojuego y de un único proyecto de captura (OpenAI VPT), lo que limita la diversidad de estilos visuales.
- Licencia Apache-2.0 heredada del modelo base: permite uso comercial, pero conviene verificar las condiciones del dataset de origen (OpenAI VPT / `minerl`) si se redistribuyen datos derivados.
- Repositorio pequeño en adopción (157 descargas, 1 like en el momento de la consulta) y creado en 2026: ecosistema y soporte limitados.
- No se han publicado métricas de reconstrucción (PSNR, SSIM, LPIPS) pese a estar configuradas en el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flowcraft-wm/wan-vae-minecraft-352-640
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- Dataset de latentes: https://huggingface.co/datasets/flowcraft-wm/minecraft-latents-352-640-v2
- Organización FlowCraft: https://huggingface.co/flowcraft-wm
- Página del proyecto FlowCraft: https://www.aidanscannell.com/flowcraft/
- Documentación de `AutoencoderKLWan` en diffusers: https://huggingface.co/docs/diffusers/main/en/api/models/autoencoderkl_wan
- Repositorio OpenAI Video Pre-Training: https://github.com/openai/Video-Pre-Training
- Cita: Scannell, Garcin, Chang, Bell y Storkey (2026), "FlowCraft: A Real-Time Autoregressive Video World Model for Long-Horizon Minecraft", arXiv preprint (ID no disponible).
