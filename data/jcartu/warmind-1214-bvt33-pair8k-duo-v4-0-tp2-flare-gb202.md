# jcartu/WARMIND-1214-BVT33-PAIR8K-DUO-v4.0-TP2-FLARE-gb202

## Resumen

WARMIND-1214 BVT v3.3 PAIR8K DUO v4.0 es un paquete de runtime FLARE, firmado con Ed25519, que empaqueta una cuantizacion de 2,600 bpw del modelo base DeepSeek-V4.1-Flash-1214 para ejecucion en VRAM pura sobre dos GPU Blackwell RTX PRO 6000 de 96 GB (SM120) en perfil `gb202-tp2-dcp2` (`TP=2`, `DCP=2`). Lo publica el usuario jcartu dentro de su iniciativa WARMIND (repositorio Black Armory), y toma como fuente la cuantizacion QAD v2.2 PAIR8K de Festr, de 543,6 mil millones de parametros totales en arquitectura MoE.

El problema que resuelve es servir un modelo MoE multimodal de gran escala con una ventana de contexto muy larga en un nodo de dos GPU, anadiendo sobre la cuantizacion base un banco de borradores especulativos MTP-7 BVT v3.2, bypass post-FFN en etapa 3, vision multimodal nativa de cuatro vias y un mecanismo de steering por peticion (`duo`) sin recarga de pesos. Segun las mediciones del autor, alcanza 4,49 millones de tokens de KV en VRAM pura (174.592 mas que el PAIR8K original), 34.371 tok/s de prefill en frio para 128K y 1.376,5 tok/s de decodificacion con concurrencia 16.

Es relevante porque muestra una via practica para explotar hardware SM120 de 96 GB con licencia MIT y cuantizacion agresiva, aunque su despliegue depende por completo del runtime propietario FLARE (>= v0.7.9) y de una configuracion de dos GPU de gama profesional, no de un consumidor convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base DeepSeek-V4.1-Flash-1214) con banco especulativo MTP-7 y bypass post-FFN en etapa 3; multimodal vision de 4 vias |
| Parametros totales | 543,6B (pesos QAD v2.2 PAIR8K completos); recuento del repo sin verificar |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1.048.576 tokens (envelope de servicio); KV en GPU de 4,49M tokens con DCP=2 |
| Tipos de cuantizacion | 2,6000 bpw (QAD v2.2 PAIR8K); 8-bit (etiqueta del repo) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (runtime FLARE, libreria `flare`, `flare >= v0.7.9`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MoE del base DeepSeek-V4.1-Flash-1214, con la columna no-MoE reentrenada segun la fuente PAIR8K de Festr, y una cuantizacion QAD v2.2 a 2,6000 bpw aplicada sobre los pesos completos de 543,6B. Sobre esa base, el paquete WARMIND incorpora un banco de borradores especulativos MTP-7 BVT v3.2 (decodificacion especulativa con anchos 1..8), un bypass post-FFN en etapa 3, `DCP=2` para KV en VRAM pura y steering inline por peticion (`steering_scale`, etiquetado como DUO) que no requiere recargar pesos.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO especificos para este paquete. El autor atribuye al run QAD v2.2 original el valor de KL OOD15 de 0,02582, que sirve como referencia de calidad de la cuantizacion. El artefacto se distribuye con firma de produccion Ed25519 (4 firmas verificadas, publisher jcartu), `model.safetensors` con SHA-256 `066b73618ab005898eb74d0a9a07594e7311de222f67a0b3defb9a3c70d587b9`, y repositorio de 402,5 GB.

## Capacidades

- Generacion de texto y razonamiento sobre un modelo MoE de 543,6B cuantizado a 2,6000 bpw.
- Capacidad multimodal image-text-to-text con vision nativa de cuatro vias (`image_concurrency=4`).
- Decodificacion especulativa con `MTP-7` (widths 1..8), `spec_cap=64` y `spec_budget=48`.
- Steering por peticion (`steering_scale`) para ajustar el comportamiento sin recargar pesos.
- Contexto largo de hasta 1.048.576 tokens en servicio, con prefill en bloques de 8.192 (`prefill_chunk=8,192`).
- Soporte de concurrencia hasta `C=16` con el envelope verificado.
- Capacidades de tool calling, function calling y agentes: no indicadas explicitamente en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos con vision: ingesta de informes PDF con imagenes y tablas en ventanas de hasta 1M de tokens, aprovechando el KV de 4,49M y la concurrencia de imagenes 4.
- Asistentes de atencion al cliente de multiples turnos: `C=16` en decodificacion (1.376,5 tok/s medidos) permite servir varios hilos simultaneos en un nodo de dos GPU.
- Procesamiento por lotes con prefill largo: 34.371 tok/s en prefill de 128K reduce el TTFT a 3,813 s, adecuado para pipelines que reinyectan prompts masivos.
- Revision de codigo y generacion asistida en un nodo interno: el autor reporta 355,1 tok/s en streaming de codigo; util como servicio de completado en despliegue on-premise.
- Evaluacion de investigacion sobre cuantizacion MoE: el paquete expone QAD v2.2 PAIR8K y MTP-7 con numeros de KL y soak comparables frente a variantes stock (BVT v3.2, TrellisMX v8).
- Servicio de compresion de contexto NIAH: supera 60/60 pruebas de need-in-a-haystack segun el autor, aplicable a verificacion de recuperacion en contextos largos.
- Experimento de steering conductual: el control `duo` por peticion permite probar variantes de comportamiento (8/8 segun el autor) sin redespregar el modelo.

## Benchmarks y rendimiento

| Metrica | WARMIND-1214 v4.0 | Stock PAIR8K 2.600 | BVT v3.2 2.500 | TrellisMX v8 2.500 | WARMIND v3.5.1 |
|---|---:|---:|---:|---:|---:|
| KL OOD15 (upstream) | 0,02582 | 0,02582 | 0,03536 | 0,03321 | PTQ (93,94% GPQA) |
| Prefill 128K en frio | 34.371 tok/s (3,813 s) | 31.805 tok/s (4,14 s) | 32.300 tok/s | 30.700 tok/s | 33.689 tok/s |
| Decode C=1 (0K/128K) | 270,4 / 274,2 | 269,8 / 252,5 | no disponible | 251,1 (0K) | 274,7 / 272,5 |
| Decode C=8 (0K/128K) | 930,1 / 934,5 | 975,5 / 992,2 | no disponible | 839,6 | 996,9 / 983,4 |
| Decode C=16 (0K/128K) | 1.376,5 / 1.375,0 | 1.428,5 / 1.439,7 | 1.531 / 1.505 | 992,0 / 1.036 | 1.483,4 / 1.441,9 |
| KV en GPU | 4,49M | 4,31M | 10,98M | 6,84M | 16,63M (C=32) |
| Soak (Est/Hot/LAVD/Vis) | 30/30 · 30/30 · 10/10 · 12/12 + 60/60 NIAH | 30/30 · 30/30 · 10/10 · 12/12 | 30/30 · 30/30 · 10/10 · 12/12 | 29/30 · 30/30 · 10/10 · 12/12 | 0 loops (93,5K), 12/12 Vis |
| Inline DUO | 8/8 | no | no | no | 8/8 |

No hay resultados de MMLU, HumanEval o GSM8K en la informacion disponible. Las cifras anteriores provienen de mediciones del autor sobre 2 x 96 GB SM120 y del run QAD v2.2 original.

## Requisitos de hardware

- Verificado sobre 2 x 96 GB Blackwell RTX PRO 6000 (SM120), en perfil `gb202-tp2-dcp2` con `TP=2` y `DCP=2`.
- Requiere un tier adicional de 188,8 GiB denominado Engram en RAM de host o cache en disco.
- Repositorio de 402,5 GB, por lo que el almacenamiento local debe contemplar ese tamano mas la copia de runtime.
- Opciones de despliegue: exclusivamente runtime FLARE `>= v0.7.9`; no se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- No cabe en GPU de consumidor: el envelope exige dos aceleradores de gama profesional de 96 GB.
- Rendimiento medido: prefill 128K en frio 34.371 tok/s (3,813 s), decode C=1 de 270,4 a 274,2 tok/s, C=8 de 930,1 a 934,5 tok/s y C=16 en torno a 1.376 tok/s.

## Comparativa con modelos similares

| Alternativa | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WARMIND-1214 v4.0 (este) | 543,6B MoE | 1.048.576 | KL 0,02582, C=16 1.376,5 tok/s, KV 4,49M | MIT | HF, runtime FLARE |
| WARMIND-1214 v3.5.1 | no disponible | 1.048.576 | C=16 1.483,4 tok/s, KV 16,63M, C=32 | no disponible | HF, mismo runtime |
| LIL Stock PAIR8K 2.600 (Festr) | 543,6B MoE | 1.048.576 | KL 0,02582, C=16 1.428,5 tok/s, sin DUO | no disponible | HF |
| LIL BVT v3.2 2.500 QAD (Festr) | no disponible | no disponible | KL 0,03536, C=16 1.531 tok/s | no disponible | HF |

La eleccion segun el autor se reduce a dos opciones: v4.0 por precision y prefill mas rapido, y v3.5.1 por mayor pool de KV y concurrencia C=32; el resto de variantes solo ofrecen stock sin steering DUO.

## Limitaciones y advertencias

- Sesgos conocidos no documentados en la informacion disponible.
- Riesgo de alucinacion no cuantificado; el autor solo aporta KL de cuantizacion y pruebas de NIAH.
- El modelo depende de FLARE `>= v0.7.9` y del binario firmado; no es portable a otros runtimes habituales.
- El tamano de pesos es solo la mitad de la historia: requiere 188,8 GiB extra de RAM o cache en disco para el tier Engram.
- El recuento de parametros del repo esta sin verificar; no debe inferirse VRAM o tamano real de pesos aparte de lo reportado.
- Algunos datos clave (idiomas, parametros activos, dataset de entrenamiento) no estan publicados.
- La licencia MIT cubre el paquete, pero conviene revisar las condiciones del modelo base DeepSeek y de la cuantizacion de terceros antes de uso comercial.
- Cualquier cifra de rendimiento esta medida en 2 x 96 GB SM120; en otras GPU los numeros no son extrapolables.

## Enlaces

- [Repositorio Hugging Face](https://huggingface.co/jcartu/WARMIND-1214-BVT33-PAIR8K-DUO-v4.0-TP2-FLARE-gb202)
- [Modelo base DeepSeek-V4.1-Flash-1214](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)
- [WARMIND Hub (GitHub)](https://github.com/jcartu/WARMIND)
- [Coleccion WARMIND en Hugging Face](https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3)
- [Bench lil-bench estandar/1](https://docker.local-inference-lab.ai/bench/runs/XYL96f-hF5pD)
- [WARMIND-1214 v3.5.1](https://huggingface.co/jcartu/WARMIND-1214-BVT31-DUO-v3.5-TP2-FLARE-gb202)
- [WARMIND-1214 DUO CSF v3.5](https://huggingface.co/jcartu/WARMIND-1214-DUO-FLARE-gb202)
