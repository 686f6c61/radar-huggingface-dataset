# flowcraft-wm/wan-vae-minecraft-352-640

## Resumen

`wan-vae-minecraft-352-640` es un VAE (autoencoder variacional) para vídeo derivado de `Wan-AI/Wan2.2-TI2V-5B-Diffusers`, publicado por `flowcraft-wm`. En concreto, se ha reentrenado (fine-tuning) únicamente el decodificador sobre vídeo de Minecraft a resolución 352×640, manteniendo intacto el codificador del modelo base. Esto significa que produce los mismos latentes que el VAE público de Wan 2.2, pero reconstruye con mayor nitidez elementos pequeños como la mirilla (crosshair) y la interfaz del juego.

El modelo forma parte del proyecto FlowCraft, un world model autorregresivo para Minecraft (Scannell et al., 2026), y se distribuye como componente del pipeline: los latentes del dataset `flowcraft-wm/minecraft-latents-352-640-v2` fueron codificados con este VAE. Su relevancia práctica es directa para quien entrene modelos de vídeo o world models en el dominio Minecraft: sustituye al VAE de Wan 2.2 sin cambiar la representación latente, pero mejora la calidad de reconstrucción de forma medible.

Con 704.688.668 parámetros (unos 705 M) y un repo de 2,8 GB, es un componente compacto frente al modelo de difusión completo (5B). La licencia Apache-2.0 y el formato safetensors con soporte en `diffusers` facilitan su integración en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE de vídeo (`AutoencoderKLWan` de diffusers), codificador congelado y decodificador reentrenado |
| Parametros totales | 704.688.668 (aproximadamente 705 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (VAE de vídeo; entrenado con fragmentos de 17 frames de contexto y 16 de predicción, evaluación con predicciones de 60 frames) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; los pesos se publican en float32 (según la configuración de entrenamiento) |
| Idiomas soportados | No disponible (modelo de visión/vídeo, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería `diffusers`) |

## Arquitectura y entrenamiento

El modelo es un `AutoencoderKLWan`, el autoencoder espaciotemporal empleado en la familia Wan 2.2. El VAE original se tomó del subdirectorio `vae` de `Wan-AI/Wan2.2-TI2V-5B-Diffusers` y solo se actualizaron los pesos del decodificador (`finetune: decoder`), de modo que la función de codificación —y por tanto el espacio latente— permanece idéntica a la del modelo público.

El fine-tuning se realizó sobre el dataset MiniNerl (Minecraft VPT de OpenAI), con resolución de entrenamiento 352×640 (alto×ancho), ventanas de 17 frames de contexto y predicción de 16 frames, `batch_size` 1 con acumulación de gradientes de 2 pasos, `learning_rate` 1e-5, `bfloat16` con AMP y un máximo de 150.000 pasos. La función de pérdida combinó L1 (peso 3,0), pérdida KL (peso 3e-6) y LPIPS con red VGG sobre frames (peso 3,0), sin pérdida temporal ni GAN. La mejor métrica de validación (`val/loss` = 1,0614) se alcanzó en el paso 51.000, que es el checkpoint publicado.

Los resultados reportados en la model card: sobre 65 frames de vídeo de ocho episodios no vistos, el decodificador afinado alcanza 32,06 dB PSNR y 0,909 SSIM, frente a 28,73 dB y 0,880 del decodificador público. La mejora es de aproximadamente 3,3 dB en PSNR y 0,029 en SSIM.

## Capacidades

- Reconstrucción de vídeo: decodifica latentes de Wan 2.2 a fotogramas RGB a 352×640.
- Codificación de vídeo: al conservar el codificador original, produce latentes compatibles con el VAE público de Wan 2.2.
- Mayor fidelidad en detalles pequeños de Minecraft (crosshair, HUD, interfaz) gracias al decodificador afinado.
- Integración directa con `diffusers` mediante `AutoencoderKLWan.from_pretrained(..., torch_dtype=torch.float32)`.
- Compatible con datos precomputados del proyecto FlowCraft (`flowcraft-wm/minecraft-latents-352-640-v2`).
- No es un modelo de texto ni de razonamiento: no dispone de tool calling, agentes, capacidades multilingües ni generación de lenguaje.

## Casos de uso

- Entrenamiento de world models en Minecraft: el VAE sirve como componente de codificación/decodificación para modelos autorregresivos como FlowCraft, manteniendo la compatibilidad latente con Wan 2.2 mientras se mejora la calidad visual de los fotogramas reconstruidos.
- Generación de vídeo condicionada por imagen en Minecraft: cualquier pipeline basado en `Wan2.2-TI2V-5B-Diffusers` puede sustituir este VAE por el público para obtener decodificaciones más nítidas sin reentrenar el modelo de difusión, dado que los latentes son idénticos.
- Investigación de compresión latente en vídeo: permite comparar el rendimiento del decodificador afinado frente al base usando PSNR y SSIM sobre clips de Minecraft, con un protocolo reproducible (65 frames, ocho episodios de validación).
- Evaluación de world models: al decodificar latentes del dataset `minecraft-latents-352-640-v2`, se pueden inspeccionar visualmente las predicciones del modelo autorregresivo con fidelidad en detalles pequeños relevantes para el juego.
- Prototipado rápido de agentes视觉 en Minecraft: la reconstrucción nítida de la interfaz y la mirilla facilita inspecciones visuales del estado del juego en análisis cualitativos.
- Benchmark de decodificadores VAE: como referencia de mejor decodificador en 352×640, útil para cuantificar cuánto mejora un VAE afinado respecto a un generico en un dominio concreto (Minecraft).

## Benchmarks y rendimiento

| Modelo | PSNR (dB) | SSIM |
|---|---|---|
| `wan-vae-minecraft-352-640` (decodificador afinado) | 32,06 | 0,909 |
| VAE público de `Wan2.2-TI2V-5B-Diffusers` (decodificador base) | 28,73 | 0,880 |

Evaluación sobre clips de 65 frames de ocho episodios no vistos; el mejor `val/loss` (1,0614) se obtuvo en el paso 51.000. No se reportan otros benchmarks (MMLU, HumanEval, GSMs, etc.) por ser un componente de vídeo.

## Requisitos de hardware

- VRAM estimada: el modelo pesa aproximadamente 705 M de parámetros; en float32 el checkpoint ocupa unos 2,8 GB, por lo que la inferencia completa en float32 requiere en torno a 3-4 GB de VRAM según el tamaño del batch y los frames procesados.
- GPU recomendadas: cualquier GPU con 8 GB o más, incluidas RTX 3060/4060/4070/4090. En model cards de referencia no hay requisitos específicos.
- Cabe en GPU de consumo: sí, en tarjetas consumer actuales con 8 GB o más (RTX 3070, RTX 4060, RTX 4090, etc.), procesando secuencias de frames de forma por bloques si el tamaño de ventana crece.
- Opciones de despliegue: `diffusers` (librería declarada), compatible con pipelines de Wan 2.2; no se indica soporte específico para vLLM, llama.cpp, Ollama ni TGI (son herramientas para LLMs, no para VAE de vídeo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Resolución | Licencia | Notas |
|---|---|---|---|---|---|
| `wan-vae-minecraft-352-640` | ~705 M | VAE de vídeo en Minecraft | 352×640 | Apache-2.0 | Decodificador afinado; 32,06 dB PSNR |
| VAE de `Wan-AI/Wan2.2-TI2V-5B-Diffusers` | ~705 M (misma arquitectura) | VAE de vídeo generalista | Cualquiera soportada | Apache-2.0 | 28,73 dB PSNR en Minecraft |
| Otros VAEs de vídeo (p. ej. de modelos del mismo rango) | No disponible | VAE de vídeo | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

La única comparativa directa disponible es frente al VAE público de Wan 2.2, del cual deriva.

## Limitaciones y advertencias

- Sesgos: el modelo se ha entrenado específicamente con vídeo de Minecraft (OpenAI VPT); su desempeño en otros dominios visuales no se ha evaluado y puede degradarse respecto al VAE base.
- Riesgo de alucinación: al ser un VAE, no genera contenido semántico nuevo; su error se manifiesta como artefactos de reconstrucción, no como invención de contenido. No obstante, los detalles finos fuera del dominio Minecraft no están garantizados.
- Limitaciones de contexto o idioma: no aplica en idioma por ser un modelo de visión. La ventana de entrenamiento es de 17 frames de contexto y 16 de predicción; secuencias mucho más largas pueden requerir procesamiento por fragmentos.
- Restricciones de licencia: Apache-2.0, sin restricciones para uso comercial más allá de los términos estándar de la licencia. El modelo base también es Apache-2.0.
- Caveats para producción: la representación latente es idéntica a la del VAE público, por lo que el reemplazo es directo; sin embargo, el script de fine-tuning no se ha publicado, lo que limita la reproducibilidad completa del entrenamiento. Las métricas se han medido sobre Minecraft y no hay evaluación fuera de dominio. El repo ocupa 2,8 GB y el modelo se publica en float32, lo que aumenta los requisitos de memoria frente a versiones en bfloat16.

## Enlaces

- Hugging Face: https://huggingface.co/flowcraft-wm/wan-vae-minecraft-352-640
- Dataset de latentes: https://huggingface.co/datasets/flowcraft-wm/minecraft-latents-352-640-v2
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- Documentación de `AutoencoderKLWan` en diffusers: https://huggingface.co/docs/diffusers/main/en/api/models/autoencoderkl_wan
- Proyecto FlowCraft: https://flowcraft-wm.github.io
- Repositorio de Video Pre-Training (OpenAI): https://github.com/openai/Video-Pre-Training
- Paper (preprint): Scannell, A., Garcin, S., Chang, P. E., Bell, P., Storkey, A. "FlowCraft: A Fast Autoregressive Video World Model for Long-Horizon Minecraft", arXiv preprint arXiv:<ARXIV-ID>, 2026.
