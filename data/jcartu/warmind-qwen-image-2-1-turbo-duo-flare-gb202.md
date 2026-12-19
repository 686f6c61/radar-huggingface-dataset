# jcartu/WARMIND-Qwen-Image-2.1-Turbo-DUO-FLARE-gb202

## Resumen

WARMIND-Qwen-Image-2.1-Turbo-DUO-FLARE-gb202 es un core de difusion compilado en formato Flare v0.7.4 por el autor jcartu a partir del checkpoint Qwen/Qwen-Image-2.1-Turbo. No es un modelo entrenado desde cero, sino una reempaquetado nativo para GPU Blackwell SM120 (gb202) que expone el modelo base como un core de inferencia sin runtime Python, con soporte para contratos DIFFUSION_ENCODE, DIFFUSION_DENOISE y DIFFUSION_DECODE.

Su rasgo diferencial es el mecanismo WARMIND DUO de steering por subespacio ortogonal de rango 1, aplicado en 8 capas del encoder de texto (Qwen3-VL, capas 16-18 y 23-27). Permite alternar entre comportamiento Stock (steering_scale 0.0) y comportamiento steered (steering_scale 1.0) en la misma carga del modelo, sin recargar pesos ni consumir VRAM adicional, y con salida determinista verificada por SHA-256.

El modelo resuelve un problema concreto de despliegue: servir generacion text-to-image de alta resolucion con control fino de comportamiento por peticion en hardware Blackwell, manteniendo latencias de ~2.8 s por imagen a 1024x1024 en 8 pasos. Su relevancia actual es acotada: depende de Flare >= 0.7.4 y de GPU SM120, y la licencia heredada qwen-research restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion DiT (QwenImage21Transformer2DModel) con encoder de texto Qwen3-VL y VAE AutoencoderKLQwenImage21 |
| Parametros totales | No disponible (repo de 29.9 GB; el DiT se describe como 7B, pero el total no se especifica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se menciona formato de 8-bit en tags; el core en disco ocupa 27.85 GiB) |
| Idiomas soportados | No disponibles |
| Licencia | qwen-research (heredada de Qwen/Qwen-Image-2.1-Turbo) |
| Formato de pesos | Core nativo Flare v0.7.4 (safetensors en el repo); sin runtime Python |

## Arquitectura y entrenamiento

El core envuelve el checkpoint Qwen/Qwen-Image-2.1-Turbo sin reentrenamiento adicional. La arquitectura subyacente es un transformer de difusion (DiT) de 7B con 32 capas de dimension 32x128, RoPE de 3 ejes y prefijo K/V cacheado en t=0. El encoder de texto es un backbone Qwen3-VL de 36 capas (pre-final-norm) en BF16 que descarta 14 tokens de sistema. El decoder VAE es AutoencoderKLQwenImage21 con z_dim=64 y decodificacion 2D de un solo fotograma, con salida nativa IMAGE_RGBA_U8 (soporta PNG/WebP con transparencia y JPEG RGBX automatico). El scheduler es FlowMatch Euler de 8 pasos, destilado sin CFG.

La innovacion tecnica del core es el steering WARMIND DUO: un subespacio ortonormal de rango 1 inmune al BOS-sink (flare-diffusion-steering-v1) aplicado en 8 capas activas durante DIFFUSION_ENCODE, calibrado en bucle cerrado con una reduccion del 30.74% del subespacio de rechazo y un coseno minimo de 0.9804 en prompts benignos. El bypass de escala cero usa torch.where para ser compatible con CUDA graphs. El ruido es determinista (Philox4x32-10 capturado en grafo y keyed por seed). El core emplea causal_condition=True para prefiltrar el prefijo K/V una sola vez en t=0 y ejecutar los 8 pasos de denoising solo sobre el target. Datos de entrenamiento (tokens, composicion, RLHF/DPO) no disponibles: el autor no entrena el modelo base.

## Capacidades

- Generacion text-to-image en resoluciones 1024x1024 (por defecto), 1536x1024 y 1024x1536.
- Salida RGBA nativa con canal alfa, apta para PNG/WebP transparentes y JPEG RGBX.
- Steering por peticion mediante el parametro CORE_PARAMETER steering_scale (FP32, rango [0.0, 1.0], default 0.0), anunciado via GET /v1/models.
- Conmutacion Stock/steered sin recargar el modelo y sin fuga de estado entre peticiones (verificado SHA-256 en secuencia 0.0 -> 1.0 -> 0.0).
- Inferencia determinista por seed con ruido Philox4x32-10 capturado en grafo CUDA.
- Denoising en 8 pasos sin CFG (destilado), con prefijo K/V cacheado en t=0.
- Servido sin runtime Python mediante los contratos nativos de Flare v0.7.4.
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo thinking.

## Casos de uso

- Generacion de imagenes con transparencia para pipelines de diseno: la salida nativa IMAGE_RGBA_U8 permite producir PNG/WebP con alfa directamente, sin postprocesado de mascaras, en 8 pasos y ~2.8 s por imagen a 1024x1024.
- Servicio de generacion de imagenes con control de estilo por peticion: el parametro steering_scale permite ajustar el comportamiento del modelo entre Stock y steered en la misma carga, util para A/B testing o para ofrecer variantes de estilo a usuarios sin desplegar varios modelos.
- Despliegue en produccion sobre Blackwell SM120: al ser un core Flare sin runtime Python, se integra en servidores de inferencia con contratos DIFFUSION_ENCODE/DENOISE/DECODE y evita dependencias de Python en el camino critico.
- Generacion de assets para videojuegos y UI: las resoluciones 1536x1024 y 1024x1536 cubren formatos apaisados y verticales, y el canal alfa simplifica la integracion de sprites y elementos de interfaz.
- Evaluacion comparativa de tecnicas de steering: el core sirve como banco de pruebas reproducible (SHA-256 identico en Stock, delta medido MAE 4.00 / PSNR 27.27 dB en prompt estandar) para investigar control de comportamiento en modelos de difusion.
- Prototipado de flujos text-to-image de baja latencia: los ~2.8 s por imagen a 1024x1024 con 8 pasos permiten iteracion interactiva en entornos de diseno y demostraciones en vivo sobre GPU SM120.
- Generacion por lotes con reproducibilidad: el ruido determinista keyed por seed y la ausencia de fuga entre peticiones facilitan la regeneracion exacta de imagenes aprobadas en revisiones legales o de marca.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor reporta metricas internas de verificacion del steering y de latencia, no comparativas con otros modelos:

| Metrica | Valor |
|---|---|
| Latencia en caliente (1024x1024, 8 pasos, SM120) | 2.79 s (scale=0.0) / 2.82 s (scale=1.0) |
| Identidad Stock (scale=0.0 vs core Stock) | 100% SHA-256 byte-identical |
| Fuga entre peticiones (0.0 -> 1.0 -> 0.0) | 100% SHA-256 byte-identical |
| Delta A/B (0.0 vs 1.0), prompt estandar | MAE 4.00, PSNR 27.27 dB, 98.65% pixeles cambiados |
| Delta A/B (0.0 vs 1.0), prompt limite | MAE 3.49, PSNR 29.29 dB, 88.78% pixeles cambiados |
| Reduccion del subespacio de rechazo | 30.74% |
| Coseno minimo en prompts benignos | 0.9804 |

## Requisitos de hardware

- VRAM cargada en GPU: 39.12 GiB (dato del autor).
- Tamano del core en disco: 27.85 GiB (repo de 29.9 GB).
- GPU objetivo: Blackwell SM120 (gb202-tp1), es decir, gama RTX 50 / Blackwell de datacenter compatible con sm_120.
- No cabe en GPU consumer de generaciones anteriores (Ampere, Ada) ni en GPUs con menos de ~40 GiB de VRAM.
- Runtime minimo: Flare 0.7.4.
- Despliegue: core nativo Flare sin runtime Python; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 2.79-2.82 s por imagen 1024x1024 en 8 pasos sobre SM120 (dato del autor).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WARMIND-Qwen-Image-2.1-Turbo-DUO-FLARE-gb202 | No disponible (DiT 7B) | No disponible | Latencia 2.79-2.82 s a 1024x1024 en SM120 | qwen-research | Hugging Face, core Flare v0.7.4 |
| jcartu/Qwen-Image-2.1-Turbo-FLARE-gb202 (core Stock) | No disponible (DiT 7B) | No disponible | Mismo modelo base sin steering | qwen-research | Hugging Face, core Flare v0.7.4 |
| Qwen/Qwen-Image-2.1-Turbo (modelo base) | No disponible (DiT 7B) | No disponible | No disponible | qwen-research | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de difusion de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia qwen-research heredada del modelo base: restringe el uso comercial; revisar el archivo LICENSE antes de cualquier despliegue productivo.
- Dependencia estricta de hardware Blackwell SM120 (gb202-tp1): no es ejecutable en GPUs Ampere, Ada ni en aceleradores de otros fabricantes.
- Dependencia de Flare >= 0.7.4: no hay soporte documentado para otros runtimes de inferencia.
- El steering WARMIND DUO solo se ha calibrado y verificado en 8 capas del encoder de texto; su efecto fuera de los prompts de prueba (estandar y limite) no esta caracterizado.
- Riesgo de alucinacion visual y sesgos propios del modelo base Qwen-Image-2.1-Turbo: no se documentan evaluaciones de sesgo ni de seguridad en esta ficha.
- No se documentan idiomas soportados ni longitud de contexto del encoder de texto.
- El recuento de parametros del repo no esta verificado y no debe usarse para inferir VRAM.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion por terceros.
- Los datos de latencia son del autor y corresponden a un entorno SM120 concreto; no son extrapolables a otras configuraciones.

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/WARMIND-Qwen-Image-2.1-Turbo-DUO-FLARE-gb202
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Core Stock companion: https://huggingface.co/jcartu/Qwen-Image-2.1-Turbo-FLARE-gb202
- GitHub del autor: https://github.com/jcartu
- WARMIND Hub: https://github.com/jcartu/WARMIND
- Coleccion SM120 Cores: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Coleccion Flare native diffusion: https://huggingface.co/collections/jcartu/flare-native-diffusion-stock-and-warmind-duo-6b1d2d458764a3cd46505b6d
- Flare (NVIDIA hyperflare-inference): https://github.com/NVIDIA/hyperflare-inference
- Discord LiL: https://discord.gg/localinferencelab
