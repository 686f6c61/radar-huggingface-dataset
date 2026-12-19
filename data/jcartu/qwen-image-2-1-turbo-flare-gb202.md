# jcartu/Qwen-Image-2.1-Turbo-FLARE-gb202

## Resumen

Qwen-Image-2.1-Turbo-FLARE-gb202 es un core de difusion nativo para Flare v0.7.4 publicado por el usuario jcartu (LocalInferenceLab), derivado del checkpoint Qwen/Qwen-Image-2.1-Turbo de Qwen. No es un modelo nuevo: es un empaquetado optimizado para GPUs Blackwell SM120 (gb202, un solo dispositivo) que permite servir generacion texto-a-imagen sin runtime de Python, con contratos de inferencia nativos (DIFFUSION_ENCODE, DIFFUSION_DENOISE, DIFFUSION_DECODE) y soporte de salida RGBA de 4 canales.

El modelo base combina un backbone de texto Qwen3-VL (36 capas, BF16) con un DiT QwenImage21Transformer2DModel de 7B (32 capas, 32x128, RoPE de 3 ejes) y un decodificador VAE AutoencoderKLQwenImage21 con z_dim=64. Usa un scheduler FlowMatch Euler destilado sin CFG en 8 pasos y una arquitectura causal_condition=True que precalcula el prefijo K/V en t=0, de modo que los 8 pasos de denoising son target-only. Es relevante porque reduce la generacion a 2,77 s en caliente a 1024x1024 y expone una API compatible con /v1/images/generations.

El checkpoint ocupa 27,85 GiB en disco y carga 40,36 GiB de VRAM, por lo que esta orientado a estaciones de trabajo con Blackwell y no a GPUs de consumo. La licencia heredada es Qwen Research, con restricciones para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion: text encoder Qwen3-VL (36 capas) + DiT QwenImage21Transformer2DModel (7B, 32 capas, 32x128, RoPE 3 ejes) + VAE AutoencoderKLQwenImage21 (z_dim=64) |
| Parametros totales | DiT 7B; total del conjunto no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusion, no de texto) |
| Tipos de cuantizacion | BF16 en el core; tag 8-bit en el repo; no se detallan otras cuantizaciones |
| Idiomas soportados | No disponibles (prompts en ingles y japones en los ejemplos de la model card) |
| Licencia | Qwen Research License (campo license: other, license_name: qwen-research) |
| Formato de pesos | safetensors (core Flare v0.7.4) |
| Tamano del repo | 29,9 GB (core en disco: 27,85 GiB) |
| VRAM cargada | 40,36 GiB |
| Hardware objetivo | Blackwell SM120 (sm_120, gb202-tp1) |
| Runtime minimo | Flare 0.7.4 |
| Scheduler | 8 pasos FlowMatch Euler, destilado sin CFG |
| Resoluciones soportadas | 1024x1024 (por defecto), 1536x1024, 1024x1536 |
| Salida | RGBA U8 nativo (PNG/WebP con alfa; JPEG via RGBX) |
| Paridad vs diffusers | PSNR 33,70 dB, coseno 0,999220 |

## Arquitectura y entrenamiento

El core es un pipeline de difusion de tres etapas. El text encoder es un backbone Qwen3-VL de 36 capas (pre-final-norm) que descarta 14 tokens de sistema y opera en BF16. El DiT es QwenImage21Transformer2DModel de 7B con 32 capas, dimension 32x128 y RoPE de tres ejes; emplea la arquitectura causal_condition=True, que precalcula el prefijo K/V una sola vez en t=0 dentro de DIFFUSION_ENCODE y ejecuta los 8 pasos de denoising en modo target-only. El decodificador es AutoencoderKLQwenImage21, un VAE 2D de fotograma unico con z_dim=64 que produce IMAGE_RGBA_U8 de forma nativa, lo que permite transparencia real en PNG y WebP.

El scheduler es FlowMatch Euler destilado sin CFG en 8 pasos (sample_sigmas). El ruido es determinista: Philox4x32-10 capturado en grafo y con clave derivada del seed de la peticion. El core usa contratos nativos de Flare v0.7.4 (DIFFUSION_ENCODE, DIFFUSION_DENOISE, DIFFUSION_DECODE, STATE_ROWS con cero KV) y no requiere runtime de Python para servir. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si hubo RLHF, DPO o preferencia humana en el modelo base.

## Capacidades

- Generacion texto-a-imagen en tres resoluciones: 1024x1024, 1536x1024 (paisaje) y 1024x1536 (retrato).
- Salida con canal alfa real (RGBA de 4 canales) en PNG y WebP; conversion automatica a RGB en JPEG.
- Generacion determinista por seed mediante ruido Philox4x32-10 capturado en grafo.
- Inferencia en 8 pasos de denoising sin CFG, lo que reduce el coste por imagen.
- Servicio HTTP compatible con POST /v1/images/generations y respuesta en b64_json.
- Ejecucion sin runtime de Python (core nativo Flare).
- Prompting multilingue en los ejemplos (ingles y japones), aunque no se declaran idiomas oficiales.
- No se documentan capacidades de edicion de imagen, inpainting, control por profundidad, tool calling ni agentes.

## Casos de uso

- Generacion de imagenes de producto con fondo transparente: el soporte nativo RGBA U8 en PNG y WebP permite producir recortes con alfa real sin postprocesado, util para catalogos y tiendas.
- Prototipado rapido de conceptos visuales: con 2,77 s por imagen a 1024x1024 en caliente, un disenador puede iterar decenas de variantes por minuto variando solo el seed.
- Creacion de assets para interfaces: formatos paisaje y retrato fijos (1536x1024 y 1024x1536) encajan con banners, cabeceras y tarjetas sin reescalado.
- Servicio interno de generacion de imagenes: el endpoint /v1/images/generations permite integrarlo en un backend existente como microservicio sin dependencias de Python.
- Generacion reproducible en pipelines de datos: el ruido determinista por seed y la paridad con diffusers (PSNR 33,70 dB, coseno 0,999220) facilitan la reproducibilidad de datasets sinteticos.
- Render de carteleria y rotulacion bilingue: los ejemplos de la model card muestran texto en ingles y japones, util para prototipos de senaletica.
- Evaluacion de infraestructura Blackwell: sirve como referencia para medir throughput y latencia de cores Flare SM120 en un entorno gb202-tp1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIPScore, etc.) en la informacion disponible. Los unicos datos de rendimiento son de latencia y paridad numerica con diffusers:

| Metrica | Valor |
|---|---|
| Latencia en frio, 1024x1024, 8 pasos, SM120 | 2,83 s |
| Latencia en caliente, 1024x1024, 8 pasos, SM120 | 2,77 s |
| Latencia en caliente, 1536x1024, 8 pasos, SM120 | 4,76 s |
| Latencia en caliente, 1024x1536, 8 pasos, SM120 | 4,67 s |
| Paridad vs diffusers (PSNR) | 33,70 dB |
| Paridad vs diffusers (coseno) | 0,999220 |
| Tamano del core en disco | 27,85 GiB |
| VRAM cargada | 40,36 GiB |

## Requisitos de hardware

- VRAM: 40,36 GiB cargados segun la model card; el core en disco ocupa 27,85 GiB.
- GPU: exclusivamente Blackwell SM120 (sm_120, gb202-tp1). No se declara soporte para A100, H100 ni RTX 4090.
- GPU de consumo: no cabe en ninguna GPU de consumo actual por la VRAM requerida y por el objetivo arquitectonico SM120.
- Despliegue: Flare 0.7.4 o superior (flare inspect, flare run, servidor HTTP en 127.0.0.1:8000). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato de core.
- Latencia: 2,83 s en frio y 2,77 s en caliente a 1024x1024 con 8 pasos; 4,76 s y 4,67 s en caliente para 1536x1024 y 1024x1536 respectivamente.
- Throughput: no disponible.
- Reproduccion: ignition export qwen-image-2.1-turbo --repo-id jcartu/Qwen-Image-2.1-Turbo-FLARE-gb202 --gpus 0 --no-compile --autotune-effort off.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Resoluciones | Licencia | Hardware | Notas |
|---|---|---|---|---|---|---|
| Qwen-Image-2.1-Turbo-FLARE-gb202 (este) | Core de difusion Flare | DiT 7B + text encoder Qwen3-VL + VAE | 1024x1024, 1536x1024, 1024x1536 | Qwen Research | Blackwell SM120, 40,36 GiB VRAM | 8 pasos, RGBA nativo, sin Python |
| Qwen/Qwen-Image-2.1-Turbo | Modelo base de difusion | DiT 7B + text encoder Qwen3-VL + VAE | No disponible | Qwen Research | No disponible | Checkpoint upstream sin empaquetar para Flare |
| jcartu/WARMIND-Qwen-Image-2.1-Turbo-DUO-FLARE-gb202 | Core de difusion Flare (variante DUO) | No disponible | No disponible | Qwen Research | Blackwell SM120 | Par de comparacion con steering por mismo seed |

No se dispone de datos de benchmarks de calidad para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Licencia Qwen Research: restringe el uso comercial; es necesario revisar el archivo LICENSE del repositorio antes de cualquier despliegue en produccion.
- Dependencia de hardware: solo funciona en Blackwell SM120 (gb202-tp1) con Flare >= 0.7.4; no es portable a otras GPU ni a otros runtimes.
- VRAM elevada: 40,36 GiB cargados impiden su uso en GPUs de consumo o en GPUs de centro de datos no Blackwell.
- Riesgo de alucinacion visual: como todo modelo de difusion texto-a-imagen, puede generar texto ilegible, anatomias incorrectas o detalles incoherentes con el prompt; no se aportan metricas de fidelidad.
- Idiomas: no se declaran idiomas oficiales; los ejemplos usan ingles y japones, pero no hay garantia de calidad en otros idiomas.
- Sesgos: no se documentan sesgos conocidos ni evaluaciones de seguridad del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que implica poca validacion comunitaria.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- No se documenta soporte para edicion, inpainting, control de estructura ni tool calling.
- El campo de licencia del repo es "other" con license_name "qwen-research"; conviene verificar la compatibilidad con el uso previsto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jcartu/Qwen-Image-2.1-Turbo-FLARE-gb202
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Variante DUO: https://huggingface.co/jcartu/WARMIND-Qwen-Image-2.1-Turbo-DUO-FLARE-gb202
- GitHub del autor: https://github.com/jcartu
- WARMIND Hub: https://github.com/jcartu/WARMIND
- Flare (NVIDIA hyperflare-inference): https://github.com/NVIDIA/hyperflare-inference
- Coleccion de cores SM120: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Coleccion Flare native diffusion: https://huggingface.co/collections/jcartu/flare-native-diffusion-stock-and-warmind-duo-6b1d2d458764a3cd46505b6d
- Discord LocalInferenceLab: https://discord.gg/localinferencelab
