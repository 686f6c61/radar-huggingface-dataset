# jcartu/FLUX.1-schnell-FLARE-gb202

## Resumen

FLUX.1-schnell-FLARE-gb202 es un paquete de inferencia ("core") para el modelo de difusion texto-a-imagen FLUX.1-schnell de Black Forest Labs, compilado por el usuario jcartu (LocalInferenceLab) para el runtime Flare v0.7.4 sobre GPU NVIDIA Blackwell SM120 (gb202). No es un modelo nuevo ni un fine-tune de pesos: es un artefacto de despliegue que empaqueta los pesos originales de FLUX.1-schnell con contratos nativos de difusion de Flare (DIFFUSION_ENCODE, DIFFUSION_DENOISE, DIFFUSION_DECODE) para servir imagenes sin runtime Python.

El modelo subyacente, FLUX.1-schnell, es un transformer de difusion (DiT) de 12B parametros con backbone FluxTransformer2DModel (19 bloques double-stream y 38 single-stream, RoPE de 3 ejes), destilado para generar en 4 pasos sin classifier-free guidance. El core ocupa 31,45 GiB en disco y requiere 42,93 GiB de VRAM cargado en BF16, con latencias medidas de 1,49-1,50 s por imagen 1024x1024 en una unica GPU SM120.

Su relevancia es de nicho: permite ejecutar FLUX.1-schnell con CUDA graphs y encoders T5-XXL y CLIP-L nativos en hardware Blackwell de consumo/prosumer (RTX 50xx, gb202), con una API compatible con POST /v1/images/generations. La licencia Apache 2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) FluxTransformer2DModel: 19 bloques double-stream + 38 single-stream, 24x128, RoPE de 3 ejes, guidance_embeds=false |
| Parametros totales | 12B (backbone DiT); encoders T5-XXL y CLIP-L adicionales |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (texto-a-imagen); secuencia de texto T5-XXL de 256 tokens y CLIP-L de 77 tokens |
| Tipos de cuantizacion | BF16 (core cargado en BF16; tag 8-bit en metadatos, sin detalle de esquema) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetado como core Flare v0.7.4 (31,45 GiB en disco) |

## Arquitectura y entrenamiento

El core envuelve el checkpoint black-forest-labs/FLUX.1-schnell. La parte generativa es un DiT de 12B con 19 bloques double-stream y 38 single-stream, atencion con RoPE de 3 ejes y sin embeddings de guidance (guidance_embeds=false), lo que refleja que el modelo esta destilado para funcionar sin CFG. El scheduler es FlowMatchEulerDiscreteScheduler con shift=1.0, 4 pasos por defecto y rango de 1 a 8 pasos. El decoder VAE es un AutoencoderKL de 16 canales de Flux (scaling=0.3611, shift=0.1159) con upcast a FP32 y salida IMAGE_RGB_U8.

Los encoders de texto son T5-XXL (24 capas, d_model=4096, secuencia 256) y CLIP-L (12 capas, hidden=768, secuencia 77), ejecutados nativamente en Flare v0.7.4 mediante PROMPT_RAW_TEXT y un transcoder CLIP-BPE en GPU capturable en CUDA graph. El ruido es determinista con Philox4x32-10 capturado en grafo y clave por seed. La paridad frente a diffusers reportada es PSNR 25,19 dB y coseno 0,990202. No se detallan datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO); son los del modelo base y no se reproducen en la informacion disponible.

## Capacidades

- Generacion de imagenes texto-a-imagen en resoluciones 1024x1024 (por defecto), 1280x768 y 768x1280.
- Generacion en 4 pasos (rango configurable de 1 a 8) sin classifier-free guidance, gracias a la destilacion del modelo base.
- Ruido determinista por seed (Philox4x32-10), lo que permite reproducibilidad exacta de una generacion.
- Servido via API HTTP compatible con POST /v1/images/generations, con respuesta en b64_json y eventos de progreso mediante stream=true.
- Ejecucion nativa en Flare v0.7.4 sin runtime Python, con contratos DIFFUSION_ENCODE, DIFFUSION_DENOISE y DIFFUSION_DECODE.
- Captura en CUDA graphs para reducir latencia en inferencia repetida.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de difusion puro.

## Casos de uso

- Generacion de imagenes en produccion sobre GPU Blackwell SM120: el core se sirve con `flare run` y expone un endpoint HTTP, adecuado para microservicios de generacion de imagenes con latencias de ~1,5 s por imagen 1024x1024.
- Prototipado rapido de prompts: al ser determinista por seed y generar en 4 pasos, permite iterar prompts comparando exactamente la misma semilla.
- Generacion de assets para diseno y marketing: resoluciones cuadrada, apaisada y vertical cubren formatos habituales de redes y web sin reescalado.
- Pipelines de datos sinteticos: el throughput de ~1,5 s por imagen y la reproducibilidad por seed facilitan la generacion de datasets de imagenes etiquetadas.
- Evaluacion de infraestructura de inferencia: sirve como benchmark reproducible de rendimiento en hardware gb202/SM120 frente a diffusers.
- Despliegue en entornos sin Python: al no requerir runtime Python para servir, encaja en contenedores minimos o sistemas embebidos con GPU Blackwell.
- Comparacion de tecnicas de steering: el autor publica un par DUO con la misma semilla para comparar variantes de control, util en investigacion de guiado.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Latencia cold 1024x1024, 4 pasos (SM120) | 1,50 s |
| Latencia warm 1024x1024, 4 pasos (SM120) | 1,49 s |
| Latencia warm 1280x768, 4 pasos (SM120) | 1,43 s |
| Latencia warm 768x1280, 4 pasos (SM120) | 1,48 s |
| Paridad vs diffusers (PSNR / coseno) | 25,19 dB / 0,990202 |
| VRAM cargada | 42,93 GiB |
| Tamano en disco | 31,45 GiB |

No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP score, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 42,93 GiB cargado en BF16 segun el autor.
- GPU objetivo: NVIDIA Blackwell SM120 (gb202, sm_120), una unica GPU (gb202-tp1).
- No cabe en GPU consumer de generaciones anteriores (RTX 30xx/40xx) por arquitectura y por VRAM; en Blackwell de 48 GiB o superior (p. ej. RTX PRO 6000 Blackwell o similares) es el escenario previsto.
- Opciones de despliegue: runtime Flare >= v0.7.4 (`flare inspect` y `flare run`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~1,43-1,50 s por imagen a 4 pasos en SM120 (medido por el autor).
- CUDA graphs capturados para reducir overhead; ruido Philox determinista.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / pasos | Licencia | Disponibilidad |
|---|---|---|---|---|
| FLUX.1-schnell-FLARE-gb202 (este) | 12B DiT + T5-XXL + CLIP-L | 4 pasos, 1024x1024 / 1280x768 / 768x1280 | Apache 2.0 | Core Flare para SM120 |
| FLUX.1-schnell (base) | 12B DiT + T5-XXL + CLIP-L | 4 pasos, resoluciones variables | Apache 2.0 | Pesos safetensors, diffusers |
| FLUX.1-dev | 12B DiT | 20-50 pasos, CFG | Licencia no comercial | Pesos safetensors, diffusers |
| Stable Diffusion 3.5 Large | ~8B | 28-40 pasos | Licencia comunitaria | Pesos safetensors, diffusers |

La comparativa se limita a datos publicos del modelo base y alternativas conocidas; no hay benchmarks de calidad comparativos en la informacion disponible.

## Limitaciones y advertencias

- Es un artefacto de despliegue especifico de hardware: solo funciona en GPU Blackwell SM120 con Flare >= v0.7.4; no es portable a otras GPU ni runtimes.
- Requiere 42,93 GiB de VRAM, lo que excluye GPU consumer de 24 GiB o menos.
- No hay datos de calidad de imagen publicados; la paridad con diffusers (PSNR 25,19 dB) mide fidelidad numerica, no calidad perceptiva.
- Riesgo de sesgos y alucinacion visual inherente al modelo base FLUX.1-schnell; no se documentan mitigaciones en la informacion disponible.
- No se especifican idiomas soportados ni cobertura multilingue de prompts.
- La licencia Apache 2.0 del modelo base permite uso comercial, pero el core depende de Flare v0.7.4 y de NVIDIA HyperFlare; conviene revisar sus terminos.
- El tag 8-bit aparece en metadatos pero el core se carga en BF16; no hay detalle de cuantizacion real.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.
- El recuento de parametros del repo no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/FLUX.1-schnell-FLARE-gb202
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.1-schnell
- GitHub del autor: https://github.com/jcartu
- WARMIND Hub: https://github.com/jcartu/WARMIND
- Flare (NVIDIA HyperFlare): https://github.com/NVIDIA/hyperflare-inference
- Coleccion SM120 Cores: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Coleccion Flare Native Diffusion: https://huggingface.co/collections/jcartu/flare-native-diffusion-stock-and-warmind-duo-6b1d2d458764a3cd46505b6d
- Par DUO: https://huggingface.co/jcartu/WARMIND-FLUX.1-schnell-DUO-FLARE-gb202
- Discord LocalInferenceLab: https://discord.gg/localinferencelab
