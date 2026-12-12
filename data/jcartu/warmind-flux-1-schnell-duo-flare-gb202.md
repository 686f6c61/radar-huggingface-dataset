# jcartu/WARMIND-FLUX.1-schnell-DUO-FLARE-gb202

## Resumen

WARMIND-FLUX.1-schnell-DUO-FLARE-gb202 es un core de difusion de imagen a texto derivado de `black-forest-labs/FLUX.1-schnell` (licencia Apache 2.0), empaquetado por el usuario jcartu para el runtime propietario Flare v0.7.4 de NVIDIA (hyperflare-inference). No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue compilado especificamente para GPUs Blackwell SM120 (`gb202`, arquitectura GB202, p. ej. RTX 50xx de consumo) con captura de grafo CUDA y sin dependencia de Python en tiempo de servicio.

Su aportacion tecnica principal es el denominado WARMIND DUO: una direccion de steering ortogonal de rango 1 aplicada simultaneamente sobre los codificadores de texto T5-XXL y CLIP-L, controlable por peticion mediante el parametro `steering_scale` en el rango [0.0, 1.0]. Con `0.0` el core reproduce de forma byte a byte el modelo stock; con `1.0` aplica la modificacion de subspace. Esto permite servir dos modos desde una sola carga en VRAM, sin recarga ni fuga de estado entre peticiones.

El modelo conserva la generacion destilada en 4 pasos de FLUX.1-schnell y el backbone DiT de 12B, pero anade capas de infraestructura (transcoder CLIP-BPE en grafo, ruido Philox determinista, upcast FP32 del VAE) orientadas a inferencia de baja latencia en hardware SM120. Es relevante para quienes trabajan con despliegues de difusion de alto rendimiento en GPUs Blackwell y quieran experimentar con steering de subspace sin duplicar el coste de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) FluxTransformer2DModel, 19 bloques double-stream + 38 single-stream, 24 cabezas x 128 dim, RoPE de 3 ejes, guidance_embeds=false, BF16 |
| Parametros totales | 3.077.331 (segun safetensors del repo; el backbone DiT se declara como 12B en la model card, discrepancia no resuelta en la informacion disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | T5-XXL seq=256; CLIP-L seq=77 (longitud de tokens de texto, no contexto conversacional) |
| Tipos de cuantizacion | 8-bit (tag del repo); BF16 en pesos principales; FP32 en upcast del VAE |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (core Flare) |
| Tamano en disco | 31,45 GiB |
| VRAM cargada en GPU | 42,11 GiB |
| Arquitectura objetivo | Blackwell SM120 (`sm_120`, `gb202-tp1`) |
| Runtime minimo | Flare 0.7.4 |
| Codificadores de texto | T5-XXL (24 capas, d_model=4096, seq=256) + CLIP-L (12 capas, hidden=768, seq=77) |
| VAE | AutoencoderKL Flux de 16 canales, scaling=0.3611, shift=0.1159, decodificacion con upcast FP32 |
| Scheduler | FlowMatchEulerDiscreteScheduler, shift=1.0, CFG-free destilado, default_steps=4, rango 1..8 |
| Resoluciones | 1024x1024 (por defecto), 1280x768, 768x1280 |

## Arquitectura y entrenamiento

El core se construye sobre FLUX.1-schnell, un transformer de difusion destilado para generacion en pocos pasos (4 por defecto) y libre de classifier-free guidance. La model card no documenta un entrenamiento propio: describe un proceso de compilacion del checkpoint base hacia el formato nativo de Flare, con contratos `DIFFUSION_ENCODE`, `DIFFUSION_DENOISE`, `DIFFUSION_DECODE`, `STATE_ROWS` sin KV y lectura `IMAGE_RGB_U8`. El ruido se genera con Philox4x32-10 capturado en grafo y sembrado por la semilla de la peticion, lo que garantiza reproducibilidad bit a bit.

La innovacion principal es el steering WARMIND DUO: una direccion ortogonal de rango 1, inmune al efecto BOS-sink, aplicada en 10 capas activas de `DIFFUSION_ENCODE` (T5-XXL capas 13-18 y CLIP-L capas 5-8). La calibracion es de lazo cerrado, con coseno de armonia de 0.9800 en T5 y 0.9966 en CLIP, y una reduccion del 12,42 % del subspace de rechazo. El bypass a escala cero se implementa con `torch.where` seguro para captura de grafo CUDA. El pipeline incluye un transcoder CLIP-BPE en grafo que permite enviar texto crudo (`PROMPT_RAW_TEXT`) sin dependencia de Python en el servidor.

## Capacidades

- Generacion de imagen a partir de texto (text-to-image) con FLUX.1-schnell destilado en 4 pasos.
- Dos modos servidos desde una sola carga: stock (`steering_scale: 0.0`, identico byte a byte al core stock) y WARMIND steered (`steering_scale: 1.0`), con valores continuos intermedios en [0.0, 1.0].
- Control por peticion del steering sin recarga de modelo ni VRAM adicional y sin fuga de estado entre peticiones.
- Codificacion de prompt con T5-XXL y CLIP-L simultaneamente, con steering dual sobre ambos.
- Transcoder CLIP-BPE dentro del grafo CUDA, sin runtime Python en servicio.
- Generacion determinista por semilla (Philox4x32-10).
- Resoluciones soportadas: 1024x1024, 1280x768, 768x1280.
- No dispone de tool calling, function calling, agentes, vision de entrada, audio ni modo thinking: es exclusivamente text-to-image.

## Casos de uso

- Exploracion de estilos visuales controlados: ajustando `steering_scale` entre 0.0 y 1.0 se puede desplazar la salida hacia el subspace WARMIND manteniendo la misma semilla y prompt, util para iterar direcciones esteticas sin recargar el modelo.
- Servicio de generacion de imagenes de baja latencia en GPUs Blackwell: 1,52-1,56 s por imagen de 1024x1024 en 4 pasos permite atender peticiones interactivas en produccion.
- A/B testing de prompts y semillas en pipelines de evaluacion: el determinismo por semilla y la identidad byte a byte del modo stock facilitan comparaciones reproducibles entre versiones.
- Generacion de ilustracion editorial y conceptual: FLUX.1-schnell ofrece calidad fotorrealista e ilustrativa; el modo stock es adecuado para produccion convencional.
- Prototipado de investigacion en steering de subspace: el parametro `steering_scale` expuesto via `GET /v1/models` permite estudiar el efecto de la direccion ortogonal sobre T5 y CLIP de forma aislada.
- Despliegue en infraestructura NVIDIA con Flare: la integracion nativa con el runtime (contratos v0.7.4, grafo CUDA, sin Python) encaja en entornos que ya operan hyperflare-inference.
- Generacion de variantes de un mismo concepto con control fino: combinando semilla fija y escala de steering se obtienen familias de imagenes coherentes para moodboards o pruebas de direccion de arte.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Latencia caliente 1024x1024, 4 pasos, SM120 (`scale=0.0`) | 1,52 s |
| Latencia caliente 1024x1024, 4 pasos, SM120 (`scale=1.0`) | 1,56 s |
| Identidad stock (`scale=0.0` vs core stock) | 100 % SHA-256 byte-identico (`bb5249b6eec26511...`) |
| Cero fuga entre peticiones (`0.0 -> 1.0 -> 0.0`) | 100 % SHA-256 byte-identico |
| Delta A/B pareado (`0.0` vs `1.0`), prompt stock | MAE 15,61; PSNR 18,32 dB; 99,71 % pixeles cambiados |
| Delta A/B pareado (`0.0` vs `1.0`), prompt boundary | MAE 4,39; PSNR 25,73 dB; 99,71 % pixeles cambiados |
| Coseno de armonia T5 | 0,9800 |
| Coseno de armonia CLIP | 0,9966 |
| Reduccion del subspace de rechazo | 12,42 % |

No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP score, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM cargada en GPU: 42,11 GiB segun la model card; requiere por tanto GPU con al menos ~48 GB de memoria.
- Arquitectura objetivo: Blackwell SM120 (`sm_120`, `gb202-tp1`). No se declara compatibilidad con arquitecturas anteriores (Hopper, Ada, Ampere) en la informacion disponible.
- GPU recomendadas: modelos Blackwell con capacidad de 48 GB o superior (no se especifican SKU concretas en la model card). No cabe en GPUs de consumo con 24 GB o menos.
- Despliegue: exclusivamente mediante el runtime Flare >= 0.7.4 de NVIDIA (`flare inspect`, `flare run`, endpoint compatible con `/v1/images/generations`). No se menciona soporte para vLLM, llama.cpp, Ollama, TGI ni Diffusers.
- Latencia: 1,52 s (`scale=0.0`) y 1,56 s (`scale=1.0`) por imagen 1024x1024 en 4 pasos en SM120.
- Throughput: no disponible en la informacion proporcionada.
- Tamano del repositorio: 33,8 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tokens texto | Licencia | Hardware | Notas |
|---|---|---|---|---|---|
| WARMIND-FLUX.1-schnell-DUO-FLARE-gb202 | 3.077.331 (safetensors) / DiT 12B declarado | T5-XXL seq=256 + CLIP-L seq=77 | Apache 2.0 | Blackwell SM120, 42,11 GiB VRAM, runtime Flare | Steering dual por peticion, 4 pasos, determinista |
| black-forest-labs/FLUX.1-schnell (base) | ~12B | T5-XXL + CLIP-L | Apache 2.0 | GPU con ~24 GB+ en BF16 (orientativo) | Modelo original, sin steering, ecosistema Diffusers |
| jcartu/FLUX.1-schnell-FLARE-gb202 (companion) | no disponible | mismo esquema | Apache 2.0 | Blackwell SM120, runtime Flare | Core stock sin steering; identico byte a byte al modo `scale=0.0` |
| Modelos de difusion de ~12B comparables (p. ej. FLUX.1-dev) | ~12B | T5-XXL + CLIP-L | no comercial (FLUX.1-dev) | GPU con ~24 GB+ en BF16 (orientativo) | No verificado en la informacion disponible |

La comparativa con alternativas de la misma categoria fuera del ecosistema Flare no puede completarse con datos verificados: la informacion proporcionada solo cubre el modelo base y su companion stock.

## Limitaciones y advertencias

- Solo funciona sobre GPUs Blackwell SM120 con el runtime Flare v0.7.4 o superior; no es portable a Diffusers, ComfyUI, vLLM ni llama.cpp.
- Requiere 42,11 GiB de VRAM, lo que excluye GPUs de consumo y muchas GPUs de centro de datos de generaciones anteriores.
- El steering WARMIND DUO es una modificacion de subspace calibrada por el autor; sus efectos cualitativos (estilo, sesgos, coherencia) no estan evaluados con benchmarks publicos de calidad de imagen.
- No hay datos de sesgos, tasas de alucinacion visual ni evaluaciones multilingues en la informacion disponible.
- Los idiomas soportados no estan declarados; el comportamiento con prompts en castellano no esta verificado.
- Aunque la licencia es Apache 2.0, el runtime Flare es un componente de NVIDIA con sus propios terminos; verificar la licencia de hyperflare-inference antes de un despliegue comercial.
- El repositorio tiene 0 descargas y 0 likes, con fecha de creacion 2026-12-12: es un artefacto reciente y sin validacion comunitaria.
- Existe una discrepancia entre los 3.077.331 parametros del safetensors y los 12B declarados para el DiT; conviene verificar el contenido real del repo antes de integrarlo.
- El determinismo depende de la semilla y del hardware SM120; en otras configuraciones no esta garantizado.
- El modelo no ofrece tool calling, agentes ni entrada multimodal: es estrictamente text-to-image.

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/WARMIND-FLUX.1-schnell-DUO-FLARE-gb202
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.1-schnell
- Companion stock: https://huggingface.co/jcartu/FLUX.1-schnell-FLARE-gb202
- Runtime Flare: https://github.com/NVIDIA/hyperflare-inference
