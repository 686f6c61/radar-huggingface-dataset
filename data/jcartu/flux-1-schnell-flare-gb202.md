# jcartu/FLUX.1-schnell-FLARE-gb202

## Resumen

FLUX.1-schnell-FLARE-gb202 es un núcleo de inferencia compilado para el motor Flare (v0.7.4) a partir del modelo de difusión texto-a-imagen FLUX.1-schnell de Black Forest Labs. No es un modelo nuevo entrenado desde cero, sino un empaquetado nativo del checkpoint original optimizado específicamente para GPUs Blackwell SM120 (arquitectura gb202) en configuración de una sola GPU (tp1). Lo publica el usuario jcartu bajo el sello LocalInferenceLab.

El interés técnico reside en la ausencia total de dependencias Python en tiempo de servicio: el núcleo implementa contratos nativos de difusión (DIFFUSION_ENCODE, DIFFUSION_DENOISE, DIFFUSION_DECODE), decodificación determinista de ruido Philox4x32-10 capturable en grafos CUDA y un transcodificador CLIP-BPE dentro del grafo. El backbone DiT es FluxTransformer2DModel de 12B parámetros con 19 bloques double-stream y 38 single-stream, acompañado de los codificadores de texto T5-XXL y CLIP-L.

Genera imágenes en 4 pasos (rango 1 a 8) en resoluciones de 1024x1024, 1280x768 y 768x1280, con latencias medidas de 1,43 a 1,50 segundos por imagen en SM120 y un consumo de VRAM de 42,93 GiB en BF16. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT FluxTransformer2DModel) con VAE AutoencoderKL y codificadores T5-XXL + CLIP-L |
| Parametros totales | 12B en el backbone DiT (el dato de 3.075.936 del safetensors corresponde a un componente del empaquetado, no al modelo completo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | T5-XXL con seq=256; CLIP-L con seq=77 |
| Tipos de cuantizacion | BF16 (nucleo); el tag indica 8-bit; VAE decodifica en FP32 upcast |
| Idiomas soportados | No disponible (el prompt se procesa via T5-XXL y CLIP-L, que soportan principalmente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (nucleo Flare, flare-v0.7.4) |

## Arquitectura y entrenamiento

El modelo subyacente es FLUX.1-schnell, un transformer de difusion (DiT) destilado para generacion en pocos pasos. El backbone FluxTransformer2DModel tiene 12B parametros organizados en 19 bloques double-stream y 38 bloques single-stream, con atencion 24x128 y RoPE de 3 ejes, y opera sin guidance embeds (guidance_embeds=false). El pipeline incluye dos codificadores de texto (T5-XXL de 24 capas con d_model=4096 y CLIP-L de 12 capas con hidden=768), un VAE AutoencoderKL de 16 canales (scaling=0.3611, shift=0.1159) y el scheduler FlowMatchEulerDiscreteScheduler con shift=1.0 en modo distilled sin CFG.

Este empaquetado concreto no aporta entrenamiento nuevo: es una compilacion del checkpoint original. La innovacion esta en el runtime: contratos nativos de difusion, ruido determinista Philox4x32-10 capturado en grafo y keyed por seed, transcodificador CLIP-BPE dentro del grafo CUDA, y cero dependencia de Python en serving. La paridad con la implementacion de referencia en diffusers se mide en PSNR 25,19 dB y coseno 0,990202. El modelo base fue destilado por Black Forest Labs; no se detalla en la informacion disponible la composicion exacta del dataset ni el proceso de RLHF/DPO del upstream.

## Capacidades

- Generacion de imagenes texto-a-imagen en 4 pasos por defecto (rango configurable de 1 a 8).
- Resoluciones soportadas: 1024x1024 (por defecto), 1280x768 (apaisado) y 768x1280 (retrato).
- Procesamiento nativo de prompt en texto crudo mediante T5-XXL y CLIP-L con transcodificador CLIP-BPE en grafo.
- Generacion determinista por seed (Philox4x32-10), reproducible entre ejecuciones.
- Servicio HTTP con endpoint POST /v1/images/generations compatible con el formato de la API de imagenes.
- Soporte de streaming de eventos de progreso paso a paso (stream: true).
- Salida en b64_json o formato de imagen RGB de 8 bits (IMAGE_RGB_U8).
- Sin capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada ni audio.

## Casos de uso

- Generacion de imagenes en produccion de baja latencia: con 1,43-1,50 s por imagen a 4 pasos en SM120, es adecuado para APIs de generacion interactiva donde el tiempo de respuesta es critico.
- Prototipado de conceptos visuales: iteracion rapida sobre prompts con semilla fija para comparar variaciones controladas de un mismo concepto.
- Generacion de assets para diseno grafico: produccion de imagenes en formato apaisado (1280x768) para banners y cabeceras web.
- Contenido para redes sociales en formato vertical: la resolucion 768x1280 cubre directamente stories y reels sin recorte posterior.
- Pipelines de generacion por lotes en infraestructura Blackwell: al no depender de Python en serving, se integra en despliegues contenerizados con menor superficie de ataque y arranque mas predecible.
- Servicio de imagenes autohospedado con API compatible: el endpoint /v1/images/generations permite sustituir proveedores cloud manteniendo el mismo contrato de cliente.
- Investigacion en inferencia de difusion: la paridad documentada frente a diffusers (PSNR 25,19 dB) y el ruido determinista lo hacen util para reproducir experimentos y validar optimizaciones de runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP score, etc.) en la informacion disponible. Los datos de rendimiento medidos que si se documentan son los siguientes:

| Metrica | Valor |
|---|---|
| Latencia fria 1024x1024 (4 pasos, SM120) | 1,50 s |
| Latencia caliente 1024x1024 (4 pasos, SM120) | 1,49 s |
| Latencia caliente 1280x768 (4 pasos, SM120) | 1,43 s |
| Latencia caliente 768x1280 (4 pasos, SM120) | 1,48 s |
| VRAM cargada en GPU | 42,93 GiB |
| Tamano del nucleo en disco | 31,45 GiB |
| Paridad vs diffusers (PSNR) | 25,19 dB |
| Paridad vs diffusers (coseno) | 0,990202 |

## Requisitos de hardware

- VRAM estimada para inferencia: 42,93 GiB en BF16 segun la model card; el tag 8-bit sugiere que existe una variante de menor huella, pero no se detalla su consumo.
- GPU objetivo: Blackwell SM120 (gb202), configuracion de una sola GPU (tp1). El nucleo esta compilado exclusivamente para sm_120.
- GPUs consumer: no se confirma compatibilidad con RTX 4090 (Ada, sm_89) ni con generaciones anteriores; el binario esta compilado para SM120 y no se documenta fallback. La VRAM de 42,93 GiB excede ademas la de cualquier GPU consumer actual.
- Despliegue: exclusivamente mediante el runtime Flare >= 0.7.4 (flare run / flare inspect), con endpoint HTTP integrado. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1,43-1,50 s por imagen a 4 pasos en SM120; no se publica throughput agregado bajo concurrencia.
- Reproduccion del empaquetado: comando ignition export flux-schnell con --no-compile y --autotune-effort off.

## Comparativa con modelos similares

| Modelo | Parametros (backbone) | Contexto de texto | Pasos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLUX.1-schnell-FLARE-gb202 | 12B (DiT) | T5 seq=256 + CLIP seq=77 | 4 (1-8) | Apache 2.0 | Solo runtime Flare, GPU SM120 |
| FLUX.1-schnell (original) | 12B (DiT) | T5 seq=256 + CLIP seq=77 | 4 | Apache 2.0 | diffusers, ComfyUI, APIs |
| FLUX.1-dev (original) | 12B (DiT) | T5 seq=256 + CLIP seq=77 | 20-50 | No comercial | diffusers, ComfyUI, APIs |

La comparacion con otros modelos de difusion de la misma categoria (SD3.5, Stable Diffusion XL) no esta disponible en la informacion proporcionada. Frente al FLUX.1-schnell original, este empaquetado no cambia la calidad del modelo, solo el runtime y el hardware objetivo; frente a FLUX.1-dev, pierde flexibilidad de pasos y licencia permisiva a cambio de velocidad.

## Limitaciones y advertencias

- Dependencia de hardware muy restrictiva: compilado unicamente para Blackwell SM120 (gb202); no funciona en GPUs Ada, Ampere ni anteriores sin recompilacion.
- Requiere el runtime Flare >= 0.7.4; no hay soporte documentado para otros motores de inferencia.
- VRAM de 42,93 GiB en BF16: inviable en GPUs consumer y en muchas configuraciones de servidor de gama media.
- El prompt se procesa con T5-XXL y CLIP-L, orientados al ingles; el rendimiento multilingue no esta documentado y probablemente sea limitado.
- Riesgo de sesgos y alucinaciones visuales heredado del modelo base FLUX.1-schnell; no se documentan evaluaciones de sesgo en esta ficha.
- La licencia Apache 2.0 cubre los pesos y el empaquetado, pero el uso comercial debe verificar igualmente las condiciones del modelo base upstream.
- El repositorio no registra descargas ni likes y fue creado recientemente; no hay evidencia de uso en produccion ni de validacion independiente mas alla de la firma del publicador LocalInferenceLab.
- Solo se soportan tres resoluciones fijas; no se documenta generacion a otras dimensiones.
- El dato de parametros totales del safetensors (3.075.936) no corresponde al backbone de 12B, lo que puede confundir en auditorias de tamano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jcartu/FLUX.1-schnell-FLARE-gb202
- Modelo base FLUX.1-schnell: https://huggingface.co/black-forest-labs/FLUX.1-schnell
- Repositorio del runtime Flare: https://github.com/NVIDIA/hyperflare-inference
