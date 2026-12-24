# abliter8-ai/Mistral-NanoChonk-95B-A7B-GSQ-RCO-faf

## Resumen
Mistral NanoChonk 95B-A7B GSQ-RCO-faf es un empaquetado cuantizado del modelo multimodal `mistralai/NemoChonk-Nano-95B-A7B-Preview` de Mistral AI, publicado por el usuario `abliter8-ai` bajo la libreria de inferencia `fastasfuck` (posteriormente renombrada `faf`). Es un modelo de arquitectura mixta de expertos (MoE) de 95.000 millones de parametros totales con aproximadamente 7.000 millones activos por token, con capacidad de entrada imagen-texto (pipeline `image-text-to-text`) y disenado para ejecutarse en hardware AMD Strix Halo (`gfx1151`, ROCm).

El paquete combina el tronco denso en `HT4`, cabeza y latentes en `Q8_G64` y expertos en `MXFP4`, manteniendo los 913 tensores del modelo base, y sustituye los 15 tensores del drafter MTP por un drafter especulativo de profundidad 5 bautizado `c4-d5-r3b`, destilado sobre rollouts del objetivo GSQ-RCO de Crucible. Su relevancia radica en que permite decodificacion especulativa y decodificacion por lotes multi-stream sobre una APU con memoria unificada, sin necesidad de fork propio gracias a la integracion en `faf 2.1.0` (PR #111) y en Crucible `v0.51.2+`.

El repo ocupa 57,4 GB y se distribuye bajo la licencia `mistral-5-ecosystem-open-weight-license`. Es una variante especializada orientada a maximizar throughput en hardware concreto, no un lanzamiento generalista de Mistral AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) multimodal; tronco denso HT4, expertos MXFP4, cabeza/latentes Q8_G64, drafter MTP de profundidad 5 (`c4-d5-r3b`) |
| Parametros totales | 95B (segun el identificador del modelo; no disponible el desglose exacto) |
| Parametros activos | ~7B (A7B) |
| Longitud de contexto | no disponible (la model card menciona pruebas de prefill entre 4K y 128K, sin declarar el maximo oficial) |
| Tipos de cuantizacion | GSQ-RCO: tronco HT4, cabeza/latentes Q8_G64, expertos MXFP4; 929/929 hashes de componentes validados |
| Idiomas soportados | no disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como `other` en HF) |
| Formato de pesos | `.faf` (FastAsFuck / `faf`), empaquetado con 913 tensores base y 15 tensores MTP; existe GGUF portable en repo hermano |

## Arquitectura y entrenamiento
El modelo es una arquitectura MoE multimodal derivada de `mistralai/NemoChonk-Nano-95B-A7B-Preview`: 95B parametros totales, ~7B activos, con un tronco denso cuantizado a HT4 y expertos cuantizados a MXFP4. Sobre el modelo base, `abliter8-ai` solo modifica los 15 tensores del drafter MTP, sustituyendolos por un drafter especulativo de profundidad 5 denominado `c4-d5-r3b`, destilado a partir de rollouts generados por su objetivo Crucible `C4` GSQ-RCO. Segun la model card, los 512 bias de router en FP32 estan verificados byte a byte y pasan los 929 hashes de componentes.

La innovacion tecnica clave es doble: por un lado, la cuantizacion GSQ-RCO con mezcla de formatos (HT4 + Q8_G64 + MXFP4) que reduce el peso residente a decenas de gigabytes permitiendo cargarlo en pools de memoria unificada; por otro, la decodificacion especulativa con MTP de profundidad 5 integrada en el motor `faf`, junto con decodificacion por lotes multi-stream y arbitraje justo de prefill (PR #111, fusionado upstream en `faf 2.1.0`, con una mejora medida de +9,1% a +13,3% en prefill de Mistral 5 Nano entre 4K y 128K). No se detalla en la informacion disponible el dataset de entrenamiento del modelo base (tokens, composicion, RLHF/DPO).

## Capacidades
- Generacion de texto y razonamiento general con ~7B parametros activos sobre un pool de 95B (MoE).
- Capacidad multimodal de entrada imagen-texto (pipeline `image-text-to-text`; vision tipo Pixtral segun la model card).
- Decodificacion especulativa nativa mediante drafter MTP de profundidad 5 (`c4-d5-r3b`).
- Decodificacion concurrente multi-stream con arbitraje justo de prefill.
- Soporte de tool calling / function calling: no disponible explicitamente en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente.
- Capacidades multilingues: no disponibles (sin listado de idiomas).
- Uso de etiquetas think: no disponible.
- Integracion con Open WebUI y `omp` mediante el instalador `euroKitty`.

## Casos de uso
- Inferencia local de vision-lenguaje en un APU AMD Strix Halo (`gfx1151` con ROCm): el pipeline `image-text-to-text` permite describir, resumir o extraer informacion de imagenes sin GPU NVIDIA, usando los pools de memoria unificada de 32/64/128 GB.
- Servidor de chat multi-usuario en hardware unico: la decodificacion concurrente escala hasta `C=16` (406,1 tok/s con `Hyperflare b12x` en 2× DGX Sparks) y hasta `C=4` con 251,6 tok/s, lo que permite atender varias sesiones simultaneas en un nodo.
- Asistente de linea de comandos o WebUI local: la integracion con `omp` y Open WebUI del instalador `euroKitty` facilita desplegar un asistente con contexto largo (prefill medido hasta 128K) en escritorio.
- Aceleracion de decodificacion de modelos Mistral 5 Nano en produccion: el drafter MTP de profundidad 5 se apoya en `faf 2.1.0+` para obtener decodificacion especulativa; en RTX PRO 6000 se mide 277,1 tok/s con `d=4`.
- Investigacion sobre cuantizacion hibrida GSQ-RCO: los 929/929 hashes de componentes y los 512 bias de router verificados permiten reproducir experimentos de cuantizacion y comparar con el repo GGUF portable.
- Integracion en pipelines de vision industrial o documental: procesar imagenes y texto conjuntamente en un nodo con memoria unificada, con la opcion de exportar a GGUF para portabilidad via `llama.cpp`.
- Portabilidad a entornos sin `faf`: el repo hermano `abliter8-ai/Mistral-NanoChonk-95B-A7B-GSQ-RCO` en GGUF permite ejecutar el mismo modelo en `llama.cpp` cuando no se dispone de ROCm ni del motor `faf`.

## Benchmarks y rendimiento
La model card no publica resultados de MMLU, HumanEval, GSM8K ni snapshots de calidad. Si publica mediciones de throughput (decodificacion greedy, T=0):

| Hardware | Motor y cuantizacion | Prefill (tok/s) | Decode solo C=1 (tok/s) | Concurrencia | Huella residente |
|---|---|---:|---:|---|---|
| NVIDIA RTX PRO 6000 96 GB | TensorFold CUDA (3.16 / 3.02 / 2.18) | 8.070–8.438 (4K) | 277,1 (`3.02`, `d=4`) · 224,2 (`3.16`) · 203,5 (8b DFlash2) | 5,5× vs fallback (139,0 vs 25,2) | 31,0–41,5 GiB VRAM |
| 2× DGX Spark 128 GB, RoCEv2 TP=2 | Hyperflare b12x (2.18 / 3.16) | 5.622 / 5.565 (32K) | 104,1 / 97,7 | 251,6 / 210,3 (C=4) · 457,5 pk / 406,1 (C=16) | 28–31,9M tokens KV MXFP8 |

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria unificada: entre 31,0 GiB y 41,5 GiB de VRAM en una RTX PRO 6000 (dependiendo de cuantizacion y configuracion); la model card incluye graficas de huella residente frente a pools de 32, 64 y 128 GB.
- Hardware objetivo principal: AMD Strix Halo (`gfx1151`) con ROCm y memoria unificada; tambien soportado en NVIDIA con TensorFold CUDA y en 2× DGX Spark con RoCEv2 TP=2.
- No cabe en GPUs de consumo con 24 GB (RTX 4090) en esta cuantizacion; el repo ocupa 57,4 GB y la huella residente medida ronda 31–41,5 GiB.
- Despliegue: motor `faf` (`faf-server`, `faf-webui`, `ghcr.io/cheblan/faf:2.1.0`), overlay de drafter Crucible `v0.51.2+`, TensorFold CUDA y Hyperflare b12x. Para `llama.cpp` hay que usar el repo GGUF hermano `abliter8-ai/Mistral-NanoChonk-95B-A7B-GSQ-RCO`.
- Instalacion automatizada con `euroKitty`: `uv tool install --prerelease=allow --with hf-xet euroKitty && eurokitty install --engine faf --yes`.
- Latencia y throughput: ver tabla de benchmarks; prefill hasta 8.438 tok/s en 4K con TensorFold CUDA y decode solo de 277,1 tok/s en RTX PRO 6000; en 2× DGX Spark 104,1 tok/s en C=1 y hasta 457,5 tok/s en C=16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **Mistral-NanoChonk-95B-A7B-GSQ-RCO-faf** (este) | 95B totales / ~7B activos | no disponible (prefill probado hasta 128K) | 277,1 tok/s (RTX PRO 6000, decode solo); 8.438 tok/s prefill 4K | mistral-5-ecosystem-open-weight-license | HF (`.faf`) |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` (base) | 95B / ~7B | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | HF |
| `Cheblan/NemoChonk-Nano-95B-A7B-Preview-faf` (pack upstream) | 95B / ~7B | no disponible | no disponible en detalle; base del pack con HT4 + Q8_G64 + MXFP4 | heredada del base | HF |
| `abliter8-ai/Mistral-NanoChonk-95B-A7B-GSQ-RCO-cruc` (overlay + drafters Crucible, hasta 100,1 tok/s) | 95B / ~7B | no disponible | hasta 100,1 tok/s en Strix Halo | heredada del base | HF |
| `abliter8-ai/Mistral-NanoChonk-95B-A7B-GSQ-RCO` (GGUF portable) | 95B / ~7B | no disponible | no disponible | heredada del base | HF (`llama.cpp`) |

## Limitaciones y advertencias
- No se han publicado resultados de benchmarks de calidad, ni listado de idiomas soportados, ni evaluacion de sesgos; cualquier afirmacion sobre calidad se basa solo en la model card del proyecto.
- Riesgo de alucinacion: no evaluado; el modelo no incluye informacion de calibracion o evaluacion de veracidad.
- Orientado a hardware concreto (AMD Strix Halo / ROCm gfx1151); su uso optimo depende de `faf 2.1.0+` y de drafter/overlays de Crucible, por lo que sin esas piezas el rendimiento cae al del fallback (se menciona 25,2 tok/s frente a 139,0 tok/s en el caso NVIDIA).
- Formato `.faf` propietario: no es directamente consumible por `transformers`, `vLLM` ni `llama.cpp`; para portabilidad hay que usar el repo GGUF hermano.
- Licencia `mistral-5-ecosystem-open-weight-license`: no es una licencia permisiva tipo Apache 2.0; el uso comercial requiere revisar sus terminos y restricciones concretas (no detalladas en la informacion disponible).
- La modificacion se limita al drafter MTP; no se documenta ningun ajuste de calidad, abliteracion efectiva ni evaluacion de seguridad del pack, pese a la referencia a adaptadores de abliteracion en el instalador `euroKitty`.
- La model card afirma que no se requiere fork, pero el ecosistema depende de repositorios de terceros (`Cheblan/faf`, `jaedync/crucible-strix-halo`) que pueden cambiar y romper compatibilidad.
- No hay informacion sobre longitud de contexto maxima oficial ni sobre consumo de memoria KV a maximos; las cifras de concurrency y KV (28–31,9M tokens KV MXFP8) corresponden a un caso concreto (2× DGX Spark).

## Enlaces
- Hugging Face: https://huggingface.co/abliter8-ai/Mistral-NanoChonk-95B-A7B-GSQ-RCO-faf
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Pack upstream de pesos: https://huggingface.co/Cheblan/NemoChonk-Nano-95B-A7B-Preview-faf
- Motor `faf` (antes `fastasfuck`): https://github.com/Cheblan/faf
- PR de decodificacion multi-stream y prefill justo: https://github.com/Cheblan/fastasfuck/pull/111
- Imagen del motor: `ghcr.io/cheblan/faf:2.1.0`
- Overlay Crucible y drafters: https://huggingface.co/abliter8-ai/Mistral-NanoChonk-95B-A7B-GSQ-RCO-cruc
- Crucible Strix Halo: https://github.com/jaedync/crucible-strix-halo/pull/177
- GGUF portable: https://huggingface.co/abliter8-ai/Mistral-NanoChonk-95B-A7B-GSQ-RCO
- Repo hermano (scripts, recetas, benchmarks): https://github.com/abliter8-ai/abliter8-ai-Mistral-NanoChonk-95B-A7B-GSQ-RCO
- Coleccion en Hugging Face: https://huggingface.co/collections/abliter8-ai/abliter8-ai-nanochonk-95b-a7b-gsq-rco
- Instalador `euroKitty`: https://github.com/abliter8-ai/euroKitty
- Showcase de hardware y resultados: https://artifacts.abliter8.ai/reports/nemochonk-nano-exl3-gsq-rco-results.html
- Foro/archivo fork: https://github.com/abliter8-ai/fastasfuck
- Paper citado: arxiv:2604.18556
- Paper citado: arxiv:2605.00649
