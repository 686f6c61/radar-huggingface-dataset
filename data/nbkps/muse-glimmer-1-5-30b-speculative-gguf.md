# nbKPS/Muse-Glimmer-1.5-30B-Speculative-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Speculative-GGUF es un repositorio de complementos de decodificacion especulativa para el modelo `meta-models/Muse-Glimmer-1.5-30B`, publicado por el usuario nbKPS. No es un modelo generativo autonomo: contiene borradores (drafters) cuantizados en GGUF y un adaptador que proponen tokens candidatos, que luego son verificados por el modelo objetivo sin modificar. El objetivo es acelerar la inferencia local de un modelo de 30B y liberar VRAM para la cache KV.

El repositorio incluye dos enfoques: por un lado, cuantizaciones FITQ2 puras del asistente oficial `Muse-Glimmer-1.5-30B-assistant` (5 capas, 41 matrices empaquetadas en tiles FTQ2) en dos variantes de 3,12 bpw y 2,63 bpw; por otro, un adaptador SoloSpec sin drafter separado (LoRA de rango 256, convolucion causal dinamica y fusion de taps en capas 31-35 y 51) junto con un reranker LiteTree de 2 gramos de 20 MiB. Todo el tooling se ha construido en Rust con `kith-incubator` y se sirve con el motor C++20 `Annul`.

Su relevancia es practica: en una Radeon AI PRO R9700 de 32 GB, la configuracion FITQ2 DFlash-2 con KV de borrador en 4 bits reduce la huella del borrador en 48 ranuras concurrentes de 3,86 GiB a 1,00-1,15 GiB, devolviendo entre 2,71 y 2,86 GiB a la cache KV del modelo principal, con una tasa de generacion de 97,5-102,1 tok/s en HTTP en vivo frente a 48,9 tok/s de SoloSpec.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Complementos de decodificacion especulativa sobre transformer (DFlash-2 draft de 5 capas; adaptador SoloSpec con LoRA rango 256, conv causal dinamica y fusion de taps) |
| Parametros totales | 876.723.616 (metadatos del Hub para los pesos del repo); el modelo objetivo `Muse-Glimmer-1.5-30B` tiene 30B segun su nombre |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la ventana de borrador DFlash-2 configurada es de 512 tokens con `--dflash-swa-window 512`) |
| Tipos de cuantizacion | FITQ2 (3,12 bpw y 2,63 bpw), KV de borrador TurboQuant 4 bits (`tq4`), MXFP4 en el asistente oficial de referencia |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF y safetensors (LiteTree) |

## Arquitectura y entrenamiento

El repositorio agrupa dos mecanismos de decodificacion especulativa. El primero, FITQ2 DFlash-2, son cuantizaciones puras en Rust del asistente oficial `meta-models/Muse-Glimmer-1.5-30B-assistant`: 5 capas y 41 matrices empaquetadas en tiles `FTQ2`, sin fine-tuning ni ablation. En tiempo de carga, Annul lee solo 4,58 MiB de normas 1D y parametros de convolucion base del directorio del asistente, saltando su bloque de pesos MXFP4 de 1,52 GiB. El segundo, SoloSpec, es un adaptador sin drafter separado entrenado desde cero en Rust con `kith-incubator` mediante destilacion por coincidencia de logits sobre prompts de codigo, prosa tecnica, tool use en JSON y razonamiento generados a partir de `Muse-Glimmer-1.5-30B-FITQ2-3.03bpw.gguf`; se acompana de un reranker multiplicativo de 2 gramos LiteTree de rango 256 (20 MiB).

La verificacion es matematicamente sin perdida: los tokens candidatos se validan contra el modelo objetivo sin modificar, con verificacion greedy exacta a temperatura 0 y rechazo por muestreo Coupled Gumbel-Max a temperatura mayor que 0. La identidad, el comportamiento de seguridad y la plantilla de chat provienen estrictamente del modelo objetivo. El motor `Annul` usa verificacion en arbol con 32 nodos (`--verify-bucket 32 --coupled-gumbel`) y cache KV TurboQuant balanceada (`--kv-quant tq4 --kv-blendq balanced --prefill-iu4 --graphs`).

## Capacidades

- Aceleracion de decodificacion especulativa sin perdida sobre `Muse-Glimmer-1.5-30B`, con verificacion exacta a temperatura 0 y muestreo Coupled Gumbel-Max a temperatura mayor que 0.
- Dos modos de compromiso: DFlash-2 FITQ2 con KV de borrador en 4 bits (maxima velocidad) y SoloSpec sin KV de borrador (0 MiB de cache adicional por ranura).
- Servicio multiusuario concurrente: hasta 48 ranuras concurrentes con una huella de borrador de 1,00-1,15 GiB en la configuracion DFlash-2 FITQ2.
- Soporte de tool calling y salida JSON, segun el conjunto de prompts de entrenamiento y evaluacion del adaptador SoloSpec.
- Razonamiento y reparacion de codigo, con enfasis en codigo Rust, Python asincrono y planes de despliegue JSON.
- Capacidades multilingues limitadas al ingles (`en`).
- No incluye vision, audio ni modo de razonamiento explicito; las capacidades conversacionales y de seguridad heredan del modelo objetivo.

## Casos de uso

- Servicio local de generacion de codigo: el par DFlash-2 FITQ2 + KV de borrador en 4 bits permite servir un modelo de 30B en una GPU de 32 GB con 97,5-102,1 tok/s en HTTP en vivo, adecuado para asistentes de programacion en estacion de trabajo.
- Reparacion de software en pipelines internos: el adaptador SoloSpec se entreno sobre prompts de reparacion de codigo y prosa tecnica, por lo que encaja en tareas de parcheo y refactorizacion asistida con verificacion exacta de la salida.
- Tool calling en JSON: el conjunto de evaluacion incluye planes de despliegue en JSON, con un pico de 185,91 tok/s en la configuracion oficial de referencia; util para agentes que emiten llamadas estructuradas.
- Servicio multiusuario con contexto largo: al liberar 2,71-2,86 GiB de VRAM en 48 ranuras, el modelo principal dispone de mas cache KV para conversaciones concurrentes de contexto extendido.
- Despliegue en GPU de gama profesional: la configuracion medida en Radeon AI PRO R9700 de 32 GB sirve como referencia para entornos con VRAM ajustada donde el modelo objetivo de 30B no cabe con cache KV amplia.
- Seleccion de compromiso latencia/memoria: SoloSpec ofrece 48,9 tok/s con 0 MiB de KV de borrador por ranura, util cuando la prioridad es maximizar el pool de KV del modelo principal y no la velocidad punta.
- Evaluacion de tecnicas de decodificacion especulativa: el repositorio publica dos enfoques comparables sobre el mismo modelo objetivo y la misma maquina, lo que facilita reproducir mediciones apples-to-apples.

## Benchmarks y rendimiento

Mediciones en AMD Radeon AI PRO R9700 de 32 GB, mismo modelo objetivo (`Muse-Glimmer-1.5-30B-FITQ2-3.03bpw.gguf`), misma cache KV TurboQuant 4 bits balanceada y verificacion en arbol de 32 nodos. La suite HTTP de 4 prompts genera 256 tokens cada uno a temperatura 0,0.

| Configuracion | Single-stream (t=0,0) | 4 usuarios (t=0,0) | Media HTTP en vivo (4 prompts) | Pico JSON tool | Huella de borrador en 48 ranuras |
|---|---:|---:|---:|---:|---:|
| MXFP4 DFlash-2 oficial + KV FP16 (ventana 2048) | 61,95 tok/s (2,69/step) | 241,61 tok/s | 93,11 tok/s | 185,91 tok/s | 3,86 GiB |
| FITQ2 DFlash-2 + KV de borrador 4 bits | no disponible en el extracto | no disponible en el extracto | 97,5-102,1 tok/s | no disponible en el extracto | 1,00-1,15 GiB |
| SoloSpec (sin drafter) | no disponible en el extracto | no disponible en el extracto | 48,9 tok/s | no disponible en el extracto | 0 MiB |

La model card afirma que FITQ2 DFlash-2 con KV de borrador en 4 bits es mas rapido que MXFP4 en la media HTTP y reduce la huella de borrador entre 2,71 y 2,86 GiB. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM del modelo objetivo: no disponible en la informacion proporcionada; las mediciones se hicieron con el objetivo cuantizado `Muse-Glimmer-1.5-30B-FITQ2-3.03bpw.gguf`.
- VRAM de los complementos: DFlash-2 FITQ2 de 991 MiB (3,12 bpw) o 836 MiB (2,63 bpw); SoloSpec de 1,09 GiB mas LiteTree de 20 MiB.
- Huella de borrador en 48 ranuras concurrentes: 1,00-1,15 GiB con DFlash-2 FITQ2 y KV de borrador 4 bits; 0 MiB con SoloSpec.
- GPU de referencia: AMD Radeon AI PRO R9700 de 32 GB. No se proporcionan datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible; no se han publicado mediciones en tarjetas consumer.
- Motor de despliegue: exclusivamente `Annul` (`annul_muse_serve`, commit `c3d4946` o posterior). Las compilaciones estandar de `llama.cpp` no cargan estos overlays FTQ2 ni los adaptadores SoloSpec.
- Latencia y throughput: 97,5-102,1 tok/s en HTTP en vivo con DFlash-2 FITQ2 y 48,9 tok/s con SoloSpec; 61,95 tok/s single-stream y 241,61 tok/s con 4 usuarios para la referencia MXFP4 oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Speculative-GGUF (este repo) | 876.723.616 en pesos del repo; objetivo de 30B | no disponible | 97,5-102,1 tok/s HTTP (DFlash-2 FITQ2); 48,9 tok/s (SoloSpec) | apache-2.0 | Hugging Face, solo con Annul |
| MXFP4 DFlash-2 oficial + KV FP16 | no disponible | ventana de borrador 2048 | 93,11 tok/s HTTP; 61,95 tok/s single-stream | no disponible | asistente oficial `meta-models/Muse-Glimmer-1.5-30B-assistant` |
| Muse-Glimmer-1.5-30B-GGUF (cuantizaciones del objetivo) | 30B | no disponible | no disponible | no disponible | Hugging Face, por nbKPS |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere el motor `Annul` (commit `c3d4946` o posterior); no funciona con `llama.cpp` estandar ni con otros runners GGUF.
- Solo soporta ingles (`en`).
- El rendimiento se ha medido unicamente en una Radeon AI PRO R9700 de 32 GB; no hay datos para GPU NVIDIA ni para hardware de consumo.
- FITQ2 DFlash-2 necesita un directorio de asistente y consume 1,00-1,15 GiB de KV de borrador en 48 ranuras; SoloSpec evita ese consumo pero rinde aproximadamente la mitad en HTTP en vivo.
- La licencia del repositorio es Apache 2.0, pero el modelo objetivo esta sujeto a la Upstream Meta Muse Glimmer Usage Policy incluida en el repo (`USAGE_POLICY.md`), que debe revisarse antes de uso comercial.
- Las cuantizaciones FITQ2 son de 3 bits y 2,5 bits en MLP; aunque la verificacion es sin perdida, la calidad depende del modelo objetivo y de su cuantizacion.
- No se han publicado resultados de benchmarks estandar de calidad (MMLU, HumanEval, GSM8K); las cifras disponibles son solo de throughput.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.
- El adaptador SoloSpec se entreno con prompts generados a partir de una cuantizacion concreta del objetivo (`FITQ2-3.03bpw.gguf`); su comportamiento con otras cuantizaciones no esta documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nbKPS/Muse-Glimmer-1.5-30B-Speculative-GGUF
- Modelo objetivo: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Asistente oficial: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Cuantizaciones GGUF del objetivo: https://huggingface.co/nbKPS/Muse-Glimmer-1.5-30B-GGUF
- Motor Annul: https://github.com/Kith-Precision-Services/annul
- Tooling kith-incubator: https://github.com/Kith-Precision-Services/kith-incubator
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
