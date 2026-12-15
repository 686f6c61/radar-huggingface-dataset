# geoffsym/orcarouter_Qwen4-35B-A3B-abliterated-basalt

## Resumen

OrcaRouter Qwen4 35B A3B for Basalt es un empaquetado cuantizado del modelo `orcarouter/Qwen4-35B-A3B-abliterated`, un fine-tune del modelo base `Qwen/Qwen4-35B-A3B` de arquitectura MoE (Mixture of Experts) con 35.000 millones de parametros totales y 3.000 millones activos. Lo publica el usuario `geoffsym` en Hugging Face como adaptacion al motor de inferencia Basalt, manteniendo la disposicion de secciones de `jesdga/Qwen4-35B-A3B-Basalt` e incorporando un drafter de decodificacion especulativa `RadixArk/Qwen4-35B-A3B-Dflash2`.

El paquete se distribuye en dos formatos de cuantizacion propios de Basalt: NVFP4 (32,02 GiB) y MXFP8 (57,62 GiB), ambos con soporte multimodal image-text-to-text, contexto de hasta 1.048.576 tokens y cuantizacion KV en int8. Requiere Basalt 0.7.0+ (0.7.2+ para MXFP8) y GPU NVIDIA Blackwell (`sm_120`), lo que lo hace relevante para despliegues de alto rendimiento en hardware de ultima generacion, incluyendo tarjetas de 16 GB mediante streaming de expertos desde RAM del sistema.

La variante "abliterated" del modelo base elimina las direcciones de rechazo del modelo original, lo que afecta al comportamiento de seguridad y debe tenerse en cuenta en despliegues en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con atencion GDN y hyper-connections |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens (segun configuracion de servicio) |
| Tipos de cuantizacion | NVFP4 (32,02 GiB), MXFP8 (57,62 GiB); KV int8 o fp16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (`.basalt`), empaquetado propietario del motor Basalt |
| Pipeline | image-text-to-text (multimodal) |
| Tamano del repo | 96,3 GB |
| Modelo base | orcarouter/Qwen4-35B-A3B-abliterated (fine-tune de Qwen/Qwen4-35B-A3B) |
| Motor requerido | Basalt 0.7.0+ (MXFP8: 0.7.2+) |
| Hardware requerido | NVIDIA Blackwell (`sm_120`) |
| Drafter | RadixArk/Qwen4-35B-A3B-Dflash2 + capa MTP del checkpoint |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de tipo Mixture of Experts con 35.000 millones de parametros totales y 3.000 millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso equivalente. La model card menciona proyecciones de atencion, GDN (probablemente Gated Delta Network o similar) y shared-expert, ademas de hyper-connections (con codificacion `hc8`: codigos int8 con escala fp16 cada 32 valores). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base.

El empaquetado de `geoffsym` no reentrena el modelo, sino que cuantiza los pesos del fine-tune abliterated. En el pack NVFP4, los expertos enrutados se redondean con escalas de minimos cuadrados en lugar de la calibracion oficial (`--expert-stats`), lo que anade aproximadamente 0,007 KLD (0,4% top-1) respecto al pack calibrado, segun el autor. El pack MXFP8 cuantiza los expertos enrutados en MXFP8 (tipo 46) en todas las capas desde BF16, las proyecciones densas en bloques Q8_0, la cabeza de salida en int8 y la tabla n-gram en Q8_0. Ambos packs incluyen los pesos MTP actualizados de Qwen (publicados el 2026-12-07) y el drafter DFlash 2 para decodificacion especulativa.

## Capacidades

- Generacion de texto multimodal (image-text-to-text): procesa imagenes junto con texto de entrada.
- Razonamiento y generacion de codigo, matematicas y texto general, heredados del modelo base Qwen4.
- Decodificacion especulativa mediante drafter DFlash 2 y capa MTP, con tasas de aceptacion del 55,8% al 68,6% segun configuracion.
- Contexto extenso de hasta 1.048.576 tokens con cuantizacion KV int8.
- Vision dinamica (`--vision dynamic`) para procesamiento de imagenes.
- Comportamiento "abliterated": el fine-tune elimina las direcciones de rechazo del modelo original, lo que modifica las respuestas ante solicitudes sensibles.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imagenes adjuntas (capturas, fotos de producto) gracias a su pipeline image-text-to-text y a una ventana de hasta 1.048.576 tokens que permite mantener historiales largos sin truncar.
- Analisis de documentos extensos con imagenes: con contexto de 1M tokens y vision dinamica, es adecuado para procesar informes, contratos o manuales tecnicos que combinen texto e imagenes en una sola pasada.
- Generacion de codigo en pipelines de CI/CD: el modelo base Qwen4 esta orientado a codigo; el empaquetado Basalt permite servirlo con `basalt-inference serve` y alias configurables para integrarlo como endpoint en herramientas de revision o generacion de codigo.
- Despliegue en estaciones de trabajo con GPU Blackwell de 16 GB: gracias al streaming de expertos desde RAM del sistema (sin spill a SSD con 64 GB de host RAM), el pack MXFP8 cabe en tarjetas como la RTX 5060 Ti 16 GB, lo que permite inferencia local de un modelo de 35B en hardware consumer.
- Servicio de inferencia de alto throughput: con el pack NVFP4 y KV int8 se alcanzan 184,2 t/s de decodificacion y 1.858,9 t/s de prefill a 1M de contexto en una RTX 5060 Ti 16 GB, adecuado para aplicaciones interactivas con baja latencia.
- Procesamiento batch de imagenes y texto: el prefill de 1.786-1.859 t/s en NVFP4 permite procesar lotes grandes de peticiones multimodales en entornos de servidor con GPU Blackwell.
- Investigacion sobre modelos abliterated: util para estudiar el efecto de la eliminacion de direcciones de rechazo en modelos MoE cuantizados, comparando el comportamiento con el modelo base sin modificar.

## Benchmarks y rendimiento

Medidos por el autor en una RTX 5060 Ti 16 GB (64 GB DDR4, headless) con Basalt `0.7.2.47.g7792b906c` / `0.7.3.573.gaaec0942c`:

| Pack | Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptacion de draft | VRAM (GiB) | RAM (GiB) | Flags |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|
| NVFP4 | 262.144 | fp16 | 2.048 | 1.786,8 | 167,9 | 63,9% | 13,99 | 22,12 | `--vision dynamic` |
| NVFP4 | 1.048.576 | int8 | 2.048 | 1.858,9 | 184,2 | 68,6% | 13,99 | 22,30 | `--vision dynamic` |
| MXFP8 | 262.144 | fp16 | 2.048 | 750,8 | 94,4 | 59,1% | 13,94 | 31,68 | `--vision dynamic` |
| MXFP8 | 1.048.576 | int8 | 2.048 | 789,5 | 94,7 | 55,8% | 13,95 | 33,66 | `--vision dynamic` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA Blackwell (`sm_120`) obligatoria; el motor Basalt rechaza otros tipos de GPU.
- VRAM: 13,94-13,99 GiB en ambos packs con los flags de benchmark; el pack NVFP4 ocupa 32,02 GiB en disco y el MXFP8 57,62 GiB.
- RAM del sistema: 22,12-22,30 GiB para NVFP4 y 31,68-33,66 GiB para MXFP8 en los benchmarks; el autor indica que con 64 GB de host RAM no hay spill a SSD en tarjetas de 16 GB.
- Cabe en GPU consumer Blackwell de 16 GB (RTX 5060 Ti 16 GB verificado); para otras tarjetas Blackwell no hay datos en la informacion disponible.
- MXFP8 solo funciona en una unica GPU Blackwell: los modos multi-GPU peer y layer-split se rechazan al arrancar.
- Despliegue: `basalt-inference serve` con flags `--max-context`, `--kv int8`, `--vision dynamic` y `--vram-reserve-mib`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Throughput medido: hasta 184,2 t/s de decodificacion (NVFP4, 1M contexto, KV int8) y 1.858,9 t/s de prefill en el mismo escenario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| geoffsym/orcarouter_Qwen4-35B-A3B-abliterated-basalt | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | Basalt (NVFP4, MXFP8) | Este modelo; requiere Basalt 0.7.0+ y GPU Blackwell |
| jesdga/Qwen4-35B-A3B-Basalt | 35B totales / 3B activos | no disponible | no disponible | Basalt | Pack oficial de referencia del mismo modelo base sin abliterated; misma disposicion de secciones |
| orcarouter/Qwen4-35B-A3B-abliterated | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors (presumible) | Fine-tune abliterated sin cuantizar; modelo base de este empaquetado |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors | Modelo original de Qwen sin abliterated; incluye pesos MTP actualizados |

## Limitaciones y advertencias

- El modelo es una variante "abliterated": se han eliminado las direcciones de rechazo, por lo que puede generar contenido que el modelo original rechazaria. No es adecuado para aplicaciones con requisitos estrictos de seguridad sin capas de moderacion adicionales.
- La cuantizacion NVFP4 usa escalas de minimos cuadrados en lugar de la calibracion oficial, con una perdida aproximada de 0,007 KLD (0,4% top-1) respecto al pack calibrado.
- Dependencia fuerte de hardware: requiere GPU NVIDIA Blackwell (`sm_120`) y el motor Basalt; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- MXFP8 solo admite una unica GPU Blackwell; los modos multi-GPU peer y layer-split se rechazan al arrancar.
- En tarjetas de 16 GB, los expertos se transmiten desde RAM del sistema, lo que requiere al menos 64 GB de host RAM para evitar spill a SSD y puede limitar el rendimiento frente a configuraciones con mas VRAM.
- No se dispone de informacion sobre idiomas soportados ni sobre resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K).
- El comportamiento de tool calling, agentes y razonamiento multi-paso no esta documentado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento abliterated puede implicar riesgos legales o reputacionales segun el caso de uso.
- El modelo fue creado el 2026-12-11 y actualizado el 2026-12-15; el ecosistema Basalt y los pesos MTP son recientes y pueden cambiar.

## Enlaces

- Hugging Face: https://huggingface.co/geoffsym/orcarouter_Qwen4-35B-A3B-abliterated-basalt
- Modelo base (abliterated): https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack de referencia Basalt: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Documentacion de Basalt para Qwen4 35B A3B: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen4-35b-a3b.md
- Benchmarks de precision de Basalt: https://github.com/jesdga95/basalt/blob/main/docs/precision/qwen4-35b-a3b.md
