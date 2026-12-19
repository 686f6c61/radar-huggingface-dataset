# jcartu/WARMIND-FLUX.1-schnell-DUO-FLARE-gb202

## Resumen

WARMIND-FLUX.1-schnell-DUO-FLARE-gb202 es un core de inferencia de difusion para generacion de imagenes a partir de texto, derivado de `black-forest-labs/FLUX.1-schnell` (licencia Apache 2.0) y publicado por el usuario jcartu. No es un modelo entrenado desde cero: es un paquete compilado para el runtime Flare v0.7.4 de NVIDIA (hyperflare-inference) dirigido especificamente a GPUs Blackwell SM120 (`gb202`, `sm_120`, `tp1`), que integra el backbone DiT de FLUX.1-schnell junto con los dos codificadores de texto (T5-XXL y CLIP-L) y el decodificador VAE en un unico core servible sin runtime de Python.

Su rasgo diferencial es el mecanismo WARMIND DUO: una direccion de steering ortogonal de rango 1 aplicada de forma simultanea sobre T5-XXL y CLIP-L, expuesta como parametro `steering_scale` (FP32, rango [0.0, 1.0], por defecto 0.0). Con un unico core cargado se obtiene salida 100% identica bit a bit a la version stock cuando `steering_scale=0.0` y una salida modulada cuando se sube el valor, sin recargar el modelo ni anadir VRAM.

Es relevante para desarrolladores que despliegan generacion de imagenes en hardware Blackwell y necesitan control fino del comportamiento del modelo por peticion (por ejemplo, mitigacion de contenido no deseado) manteniendo latencias de alrededor de 1,5 segundos por imagen a 1024x1024 en 4 pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente con backbone DiT `FluxTransformer2DModel` (19 bloques double-stream + 38 single-stream, 24x128, RoPE de 3 ejes, `guidance_embeds=false`) |
| Parametros totales | Backbone DiT de 12B; parametros totales del core no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; secuencia de texto T5-XXL de 256 tokens y CLIP-L de 77 tokens |
| Tipos de cuantizacion | BF16 (core en BF16, decodificacion VAE con upcast a FP32); tag del repo indica 8-bit, sin detalle adicional disponible |
| Idiomas soportados | No disponibles (prompts en texto libre via T5-XXL y CLIP-L) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core Flare propietario del runtime (safetensors como tag del repo); tamano en disco 31,45 GiB |

## Arquitectura y entrenamiento

El core empaqueta el checkpoint `black-forest-labs/FLUX.1-schnell` en el formato de contratos de Flare v0.7.4: `DIFFUSION_ENCODE`, `DIFFUSION_DENOISE`, `DIFFUSION_DECODE`, `STATE_ROWS` con cero KV y lectura de salida `IMAGE_RGB_U8`. El pipeline es el estandar de FLUX.1-schnell: codificacion de prompt con T5-XXL (24 capas, `d_model=4096`, secuencia 256, entrada `PROMPT_RAW_TEXT`) y CLIP-L (12 capas, `hidden=768`, secuencia 77) mediante un transcoder CLIP-BPE en GPU capturable en CUDA graph; denoising con `FlowMatchEulerDiscreteScheduler` (`shift=1.0`, sin CFG, 4 pasos por defecto, rango 1..8); y decodificacion con `AutoencoderKL` de 16 canales de Flux (`scaling=0.3611`, `shift=0.1159`). El ruido es determinista, Philox4x32-10 capturado en grafo y sembrado con el `seed` de la peticion.

La innovacion tecnica es el steering WARMIND DUO (`flare-diffusion-steering-v1`): un subespacio ortonormal de rango 1, insensible al token BOS, calibrado en bucle cerrado sobre 10 capas activas de `DIFFUSION_ENCODE` (capas 13-18 de T5-XXL y 5-8 de CLIP-L), con coseno de inocuidad de 0.9800 en T5 y 0.9966 en CLIP y una reduccion del 12,42% del subespacio de rechazo. El bypass de escala cero usa `torch.where` para ser seguro con CUDA graphs. No se dispone de informacion sobre el dataset de entrenamiento de FLUX.1-schnell ni sobre procesos de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de imagenes texto-a-imagen en resoluciones 1024x1024 (por defecto), 1280x768 y 768x1280.
- Generacion destilada en 4 pasos sin classifier-free guidance, con rango configurable de 1 a 8 pasos.
- Ruido determinista por semilla (`seed`), lo que permite reproducibilidad exacta entre ejecuciones.
- Steering por peticion mediante `steering_scale` en [0.0, 1.0], aplicado simultaneamente a T5-XXL y CLIP-L, con salida identica a stock en 0.0.
- Aislamiento entre peticiones: verificado SHA-256 identico en la secuencia 0.0 -> 1.0 -> 0.0, sin contaminacion de estado.
- Servicio sin runtime de Python: el core expone contratos nativos de Flare y anuncia `steering_scale` via `GET /v1/models`.
- Transcoder CLIP-BPE en grafo GPU en BF16, compatible con captura de CUDA graphs.
- No se documentan capacidades de vision de entrada, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Generacion de imagenes en produccion sobre Blackwell: el core sirve peticiones texto-a-imagen con latencia en caliente de 1,52-1,56 s a 1024x1024 y 4 pasos, adecuado para APIs de generacion bajo demanda en GPUs SM120.
- Moderacion y control de contenido por peticion: ajustando `steering_scale` entre 0.0 y 1.0 se modula la respuesta del modelo (reduccion del 12,42% del subespacio de rechazo) sin recargar pesos ni duplicar el uso de VRAM.
- Comparativas A/B reproducibles: la salida determinista por semilla y la identidad SHA-256 con la version stock permiten auditar el efecto del steering (MAE 15,61 con prompt estandar, 4,39 con prompt limite) en pipelines de evaluacion.
- Servicio de baja latencia con CUDA graphs: al estar el transcoder y el ruido capturados en grafo, es adecuado para entornos donde el overhead de lanzamiento de kernels es critico.
- Despliegue en infraestructura de un solo tensor paralelo: el core `gb202-tp1` esta pensado para una GPU SM120, simplificando el aprovisionamiento frente a configuraciones multi-GPU.
- Generacion de variaciones controladas de un mismo prompt: fijando prompt y semilla y variando solo `steering_scale` se obtienen pares de imagenes comparables para seleccion de estilo o ajuste de comportamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos son de verificacion del propio core:

| Metrica | Valor |
|---|---|
| Latencia en caliente (1024x1024, 4 pasos, SM120) | 1,52 s (`steering_scale=0.0`) / 1,56 s (`steering_scale=1.0`) |
| Identidad con core stock (`scale=0.0`) | 100% SHA-256 identico (bb5249b6eec26511...) |
| Aislamiento entre peticiones (0.0 -> 1.0 -> 0.0) | 100% SHA-256 identico |
| Delta A/B (0.0 vs 1.0), prompt estandar | MAE 15,61; PSNR 18,32 dB; 99,71% de pixeles cambiados |
| Delta A/B (0.0 vs 1.0), prompt limite | MAE 4,39; PSNR 25,73 dB |
| Coseno de inocuidad del steering | 0,9800 (T5) / 0,9966 (CLIP) |
| Reduccion del subespacio de rechazo | 12,42% |

## Requisitos de hardware

- VRAM cargada en GPU: 42,11 GiB segun la model card; el core ocupa 31,45 GiB en disco.
- GPU objetivo: Blackwell SM120 (`sm_120`, `gb202-tp1`), es decir, la generacion GB202 de NVIDIA; no es ejecutable en arquitecturas anteriores.
- No cabe en GPU de consumo de gama actual (RTX 4090 es Ada, no SM120, y ademas 42,11 GiB superan sus 24 GB); se requiere hardware Blackwell con al menos 42,11 GiB de VRAM disponible.
- Despliegue: runtime Flare v0.7.4 o superior (hyperflare-inference), con contratos nativos y sin runtime de Python para servir.
- Paralelismo: `tp1` (un solo tensor paralelo); no se documentan configuraciones multi-GPU.
- Latencia: 1,52 s con `steering_scale=0.0` y 1,56 s con `steering_scale=1.0` a 1024x1024 y 4 pasos en SM120; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WARMIND-FLUX.1-schnell-DUO-FLARE-gb202 | DiT 12B + T5-XXL + CLIP-L (total no disponible) | 1024x1024, 1280x768, 768x1280; 4 pasos | 1,52-1,56 s por imagen en SM120 | Apache 2.0 | Core Flare para SM120 |
| black-forest-labs/FLUX.1-schnell | DiT 12B | Resoluciones FLUX estandar; 4 pasos | No disponible en la informacion | Apache 2.0 | Pesos originales en Hugging Face |
| jcartu/FLUX.1-schnell-FLARE-gb202 | Mismo backbone | Mismas resoluciones | Identico bit a bit a este core con `steering_scale=0.0` | Apache 2.0 | Core Flare stock para SM120 |
| FLUX.1-dev | No disponible | No disponible | No disponible | No comercial | Pesos en Hugging Face |

## Limitaciones y advertencias

- El core esta compilado exclusivamente para Blackwell SM120 (`gb202-tp1`); no funciona en GPUs Ada, Hopper ni anteriores.
- Requiere Flare v0.7.4 o superior; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- El consumo de VRAM (42,11 GiB) impide su ejecucion en GPUs de consumo actuales.
- El steering WARMIND DUO modula el comportamiento del modelo, pero no se documentan garantias de eliminacion de contenido no deseado; la reduccion del subespacio de rechazo es del 12,42%, no del 100%.
- El modelo hereda los sesgos y riesgos de alucinacion visual de FLUX.1-schnell; no se proporcionan evaluaciones de sesgo en la informacion disponible.
- No se documentan idiomas soportados ni evaluaciones multilingues.
- El tag del repositorio indica 8-bit, pero la model card describe el core en BF16; la discrepancia no se aclara en la informacion disponible.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base FLUX.1-schnell y el runtime Flare pueden tener condiciones propias que deben revisarse antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/WARMIND-FLUX.1-schnell-DUO-FLARE-gb202
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.1-schnell
- Core stock companion: https://huggingface.co/jcartu/FLUX.1-schnell-FLARE-gb202
- GitHub del autor: https://github.com/jcartu
- WARMIND Hub: https://github.com/jcartu/WARMIND
- Runtime Flare (hyperflare-inference): https://github.com/NVIDIA/hyperflare-inference
- Coleccion de cores SM120: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Coleccion Flare Native Diffusion: https://huggingface.co/collections/jcartu/flare-native-diffusion-stock-and-warmind-duo-6b1d2d458764a3cd46505b6d
- Discord Local Inference Lab: https://discord.gg/localinferencelab
