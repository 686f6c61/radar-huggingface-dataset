# jcartu/WARMIND-Z-Image-Turbo-DUO-FLARE-gb202

## Resumen

WARMIND-Z-Image-Turbo-DUO-FLARE-gb202 es un núcleo de difusión text-to-image compilado para la arquitectura Blackwell SM120 (gb202) mediante el runtime Flare v0.7.4, derivado del checkpoint base Tongyi-MAI/Z-Image-Turbo (licencia Apache 2.0) y publicado por el usuario jcartu. Su particularidad es que incorpora un mecanismo de steering ortogonal por petición denominado WARMIND DUO, que permite alternar entre el comportamiento stock y una versión "steered" sin recargar el modelo ni consumir VRAM adicional.

El núcleo se sirve sin runtime de Python, expone los contratos nativos de Flare (DIFFUSION_ENCODE, DIFFUSION_DENOISE, DIFFUSION_DECODE) y añade un parámetro CORE_PARAMETER llamado steering_scale (FP32, rango [0.0, 1.0]) que controla de forma continua la intensidad del steering. El resultado es un checkpoint de 18,98 GiB en disco y 30,17 GiB de VRAM cargada, pensado para despliegue en GPU Blackwell SM120 con CUDA graphs.

Es relevante porque demuestra un patrón de inferencia de difusión con control por petición a coste cero de memoria y sin contaminación entre peticiones: el autor verifica que la secuencia 0.0 → 1.0 → 0.0 produce imágenes idénticas byte a byte (SHA-256) a la salida stock, lo que facilita A/B testing reproducible y despliegue multi-tenant sobre un único núcleo cargado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT ZImageTransformer2DModel (30 capas + 2 refinadores de ruido/contexto, dim=3840, 3D RoPE, BF16) con encoder de texto Qwen3-4B (35 capas, hidden_states[-2], BF16) y VAE decoder Flux AutoencoderKL de 16 canales |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusión text-to-image) |
| Tipos de cuantizacion | BF16 (encoder de texto y DiT), FP32 (decodificación VAE y steering_scale); el tag indica 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (núcleo Flare, 18,98 GiB en disco) |

## Arquitectura y entrenamiento

El modelo es un núcleo de difusión compilado a partir de Tongyi-MAI/Z-Image-Turbo, no un entrenamiento desde cero. La columna vertebral es un ZImageTransformer2DModel de 30 capas con dimensión 3840, 3D RoPE y dos refinadores adicionales (ruido y contexto), en BF16. El texto se codifica con Qwen3-4B (35 capas, extracción en hidden_states[-2], BF16, con plantilla PROMPT_JINJA nativa). La decodificación usa un AutoencoderKL de Flux de 16 canales con scaling=0.3611 y shift=0.1159, ejecutado en FP32 y devuelto como IMAGE_RGB_U8. El scheduler es FlowMatchEulerDiscreteScheduler con shift=3.0, CFG-free, 8 pasos por defecto (rango 1..16).

La innovación técnica es el steering WARMIND DUO: un subespacio ortonormal de rango 1 inmune al BOS-sink, aplicado en 8 capas activas de DIFFUSION_ENCODE (capas 16-19 y 24-27 del encoder Qwen3). El autor reporta una reducción del 64,33 % del subespacio de rechazo y un coseno mínimo de 0,9903 en prompts inocuos, con bypass de escala cero seguro para CUDA graphs mediante torch.where. El ruido es determinista (Philox4x32-10 capturado en grafo y sembrado por seed de petición). No se dispone de información sobre datos de entrenamiento, número de tokens ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de imágenes text-to-image en resoluciones 1024x1024 (por defecto), 1280x768 y 768x1280.
- Control continuo del steering por petición mediante steering_scale en [0.0, 1.0], con 0.0 equivalente bit a bit al núcleo stock.
- Inferencia CFG-free con 8 pasos por defecto (rango configurable 1..16).
- Ruido determinista por seed, reproducible byte a byte.
- Servicio HTTP sin runtime de Python, con anuncio de core_parameters en GET /v1/models.
- Compatibilidad con CUDA graphs y cero estado cruzado entre peticiones (verificado 0.0 → 1.0 → 0.0).
- No se documentan capacidades de tool calling, agentes, visión de entrada, audio ni multilingüismo explícito.

## Casos de uso

- A/B testing reproducible de prompts: manteniendo prompt y seed fijos y variando solo steering_scale, el equipo puede comparar salidas stock y steered con delta medido (MAE 17,49 en prompt stock, 7,25 en prompt límite) sin recargar el modelo.
- Servicio multi-tenant con un único núcleo cargado: distintos clientes pueden solicitar distintos valores de steering_scale en la misma instancia, ya que no hay contaminación entre peticiones ni sobrecoste de VRAM.
- Generación de imágenes en producción con latencia predecible: 2,71 s en stock y 2,72 s en steered a 1024x1024 y 8 pasos sobre SM120, adecuado para pipelines de contenido donde el coste por imagen es crítico.
- Investigación de alineación y control en modelos de difusión: el subespacio de steering calibrado (reducción del 64,33 % del subespacio de rechazo) sirve para estudiar cómo se modifica el comportamiento del modelo sin reentrenar.
- Despliegue en entornos Blackwell SM120 (gb202) con CUDA graphs: el núcleo está compilado específicamente para sm_120 y tp1, lo que evita overhead de compilación en caliente.
- Generación de variantes de una misma imagen base: fijando seed y prompt y barriendo steering_scale entre 0.0 y 1.0 se obtienen familias de imágenes coherentes para selección editorial.
- Integración en APIs compatibles con Flare: los contratos DIFFUSION_ENCODE/DENOISE/DECODE y la lectura IMAGE_RGB_U8 permiten enchufar el núcleo en servicios existentes sin escribir código Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí reporta métricas de verificación y latencia:

| Metrica | Valor |
|---|---|
| Latencia en caliente (1024x1024, 8 pasos, SM120, scale=0.0) | 2,71 s |
| Latencia en caliente (1024x1024, 8 pasos, SM120, scale=1.0) | 2,72 s |
| Identidad stock (scale=0.0 vs núcleo stock) | 100 % SHA-256 idéntico (a7b0b6108c83fb5d...) |
| Cero contaminación cruzada (0.0 → 1.0 → 0.0) | 100 % SHA-256 idéntico |
| Delta A/B (0.0 vs 1.0), prompt stock | MAE 17,49; PSNR 16,91 dB; 99,26 % píxeles cambiados |
| Delta A/B (0.0 vs 1.0), prompt límite | MAE 7,25; PSNR 24,86 dB |

## Requisitos de hardware

- VRAM cargada en GPU: 30,17 GiB según el autor; tamaño en disco del núcleo: 18,98 GiB.
- GPU objetivo: Blackwell SM120 (gb202-tp1), es decir, tarjetas de la generación Blackwell con compute capability sm_120.
- No cabe en GPU de consumo convencionales (RTX 4090, 24 GB) por el requisito de 30,17 GiB de VRAM cargada; se necesita una GPU Blackwell con al menos ~32 GB.
- Despliegue mediante el runtime Flare >= 0.7.4 (flare inspect / flare run), sin runtime de Python para servir.
- Compatible con CUDA graphs y con el contrato CORE_PARAMETER para steering por petición.
- Latencia estimada: ~2,7 s por imagen 1024x1024 a 8 pasos en SM120; no se reporta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WARMIND-Z-Image-Turbo-DUO-FLARE-gb202 | no disponible (núcleo de 18,98 GiB en disco) | no aplica (difusión) | 2,71-2,72 s por imagen 1024x1024 a 8 pasos en SM120 | Apache 2.0 | Hugging Face, requiere Flare >= 0.7.4 y SM120 |
| Tongyi-MAI/Z-Image-Turbo (base) | no disponible | no aplica (difusión) | no disponible | Apache 2.0 | Hugging Face |
| jcartu/Z-Image-Turbo-FLARE-gb202 (núcleo stock companion) | no disponible | no aplica (difusión) | no disponible | Apache 2.0 | Hugging Face, requiere Flare >= 0.7.4 y SM120 |

No se dispone de datos de benchmarks comparativos frente a otros modelos de difusión de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El núcleo está compilado exclusivamente para Blackwell SM120 (gb202-tp1); no es portable a otras arquitecturas sin recompilación.
- Requiere Flare >= 0.7.4 y 30,17 GiB de VRAM cargada, lo que excluye GPU de consumo habituales.
- El steering WARMIND DUO modifica la salida de forma sustancial (99,26 % de píxeles cambiados con scale=1.0); no es un ajuste cosmético y debe validarse por caso de uso.
- No se documentan sesgos conocidos, comportamiento multilingüe ni evaluación de alucinación visual en la información disponible.
- Aunque la licencia es Apache 2.0, el uso comercial está sujeto a las condiciones del modelo base Tongyi-MAI/Z-Image-Turbo y del runtime Flare.
- El recuento de parámetros no está verificado y no debe inferirse tamaño de pesos ni VRAM a partir de él.
- La model card está parcialmente truncada en la información proporcionada (sección Quick Start cortada), por lo que pueden existir detalles operativos no recogidos aquí.

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/WARMIND-Z-Image-Turbo-DUO-FLARE-gb202
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Núcleo stock companion: https://huggingface.co/jcartu/Z-Image-Turbo-FLARE-gb202
- GitHub del autor: https://github.com/jcartu
- Hub WARMIND: https://github.com/jcartu/WARMIND
- Colección SM120 Cores: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Colección Flare Diffusion: https://huggingface.co/collections/jcartu/flare-native-diffusion-stock-and-warmind-duo-6b1d2d458764a3cd46505b6d
- Runtime Flare (hyperflare-inference): https://github.com/NVIDIA/hyperflare-inference
- Discord Local Inference Lab: https://discord.gg/localinferencelab
