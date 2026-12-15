# geoffsym/ukisai_Swift-Qwen4-35B-A3B-basalt

## Resumen

`geoffsym/ukisai_Swift-Qwen4-35B-A3B-basalt` es un paquete de cuantizacion en formato Basalt de `ukisai/Swift-Qwen4-35B-A3B`, un fine-tune de `Qwen/Qwen4-35B-A3B` con arquitectura MoE (35B parametros totales, 3B activos). Lo publica el usuario geoffsym y ofrece dos variantes empaquetadas: `NVFP4` (32,02 GiB) y `MXFP8` (57,62 GiB), optimizadas para GPU NVIDIA Blackwell (`sm_120`).

El modelo resuelve el problema de desplegar un MoE multimodal de 35B en hardware de consumo o de gama alta con un solo dispositivo: el pack NVFP4 cabe en una GPU de 16 GB (13,97 GiB de VRAM medidas) con streaming de expertos desde RAM del sistema, y alcanza 181,7 tokens/s de decodificacion a 1.048.576 tokens de contexto con KV cache en int8. Es relevante porque combina cuantizacion de expertos (NVFP4 o MXFP8), decodificacion especulativa con drafter DFlash 2 y soporte de vision dinamica en un unico motor de inferencia.

La ficha cubre los datos publicados en la model card del autor; los detalles del modelo base (entrenamiento, idiomas, capacidades exactas) no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos; el modelo base incluye proyecciones GDN y hyper-connections segun los scripts de conversion) |
| Parametros totales | 35B (segun el nombre del modelo) |
| Parametros activos | 3B (segun el sufijo A3B) |
| Longitud de contexto | 1.048.576 tokens (configuracion de ejemplo y benchmarks a 1M) |
| Tipos de cuantizacion | NVFP4 (expertos en 4 bits, escalas por minimos cuadrados) y MXFP8 (expertos en MXFP8 tipo 46; proyecciones densas Q8_0; hyper-connections hc8; head int8; tabla n-gram Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (`.basalt`), libreria `basalt` |
| Tamano de los packs | NVFP4: 34.384.266.336 bytes (32,02 GiB); MXFP8: 61.871.688.896 bytes (57,62 GiB) |
| Modelo base | ukisai/Swift-Qwen4-35B-A3B (fine-tune de Qwen/Qwen4-35B-A3B) |
| Drafter | RadixArk/Qwen4-35B-A3B-Dflash2 + capa MTP del checkpoint |
| Requisitos de motor | Basalt 0.7.0+ (MXFP8 requiere 0.7.2+), NVIDIA Blackwell `sm_120` |
| Pipeline | image-text-to-text (multimodal) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B parametros con 3B activos por token, derivado de `Qwen/Qwen4-35B-A3B` y afinado por ukisai. Los scripts de conversion del pack revelan componentes internos: proyecciones de atencion, proyecciones GDN (probablemente modulos de atencion lineal o recurrente), expertos compartidos, hyper-connections (`hc8`) y una tabla n-gram para prompt lookup (`--ple-q`). El checkpoint incluye ademas una capa MTP (multi-token prediction) actualizada por Qwen el 2026-12-07, verificada byte a byte contra `jesdga/Qwen4-35B-A3B-Basalt`.

El pack anade decodificacion especulativa mediante el drafter `RadixArk/Qwen4-35B-A3B-Dflash2`, con tasas de aceptacion de borrador medidas entre 57,7% y 72,6% segun pack y configuracion de contexto. La cuantizacion NVFP4 de los expertos enrutados se hizo con escalas por minimos cuadrados en lugar de la calibracion oficial (`--expert-stats`), que exigia ejecutar los pesos en BF16 en vLLM y no era viable en el hardware del autor; el coste declarado es de unos 0,007 KLD (0,4% top-1) frente al pack calibrado, aun asi por delante de la regla NVFP4 por defecto de NVIDIA Model Optimizer. No hay datos publicados sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento (heredadas del modelo base Qwen4-35B-A3B; sin detalles publicados en esta ficha).
- Procesamiento multimodal image-text-to-text: el pipeline declarado es `image-text-to-text` y la configuracion de servicio usa `--vision dynamic`.
- Contexto largo de hasta 1.048.576 tokens con KV cache en int8 (`--kv int8`).
- Decodificacion especulativa integrada con drafter DFlash 2 y capa MTP del checkpoint.
- Capacidades de codigo, matematicas, tool calling y agentes: no disponibles en la informacion proporcionada (corresponden al modelo base, no documentadas aqui).
- Idiomas: no disponible.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo admite 1.048.576 tokens de contexto y vision dinamica, por lo que puede procesar informes, contratos o expedientes con figuras y tablas en una sola pasada sin trocear el contenido.
- Asistente multimodal en GPU de consumo: con el pack NVFP4 cabe en 16 GB de VRAM (13,97 GiB medidos) y 22 GiB de RAM del sistema, lo que permite desplegar un MoE de 35B en una RTX 5060 Ti o similar con streaming de expertos.
- Servicio de alta concurrencia en Blackwell: a 1M de contexto el pack NVFP4 rinde 2.049,7 tokens/s de prefill y 181,7 tokens/s de decodificacion, adecuado para APIs interactivas con muchos usuarios.
- Procesamiento por lotes de vision y texto: el prefill de ~2.000 tokens/s permite clasificar o resumir lotes de imagenes con texto asociado en pipelines offline.
- Razonamiento de contexto largo con coste de memoria controlado: la KV cache en int8 mantiene el consumo en 13,98 GiB de VRAM incluso a 1.048.576 tokens, util para agentes que acumulan historial extenso.
- Despliegue en entornos con RAM limitada: el pack MXFP8 necesita 33,85-34,75 GiB de RAM del sistema frente a 21,96-22,32 GiB del NVFP4, por lo que NVFP4 es la opcion para hosts de 32 GB o menos.
- Evaluacion comparativa de cuantizaciones: los dos packs permiten medir el compromiso precision/rendimiento (NVFP4 ~2x mas rapido que MXFP8 en decodificacion, con menor tasa de aceptacion del drafter).

## Benchmarks y rendimiento

Medidos en una RTX 5060 Ti de 16 GB (64 GB DDR4, headless) con Basalt 0.7.3.175.g000b22f0e / 0.7.3.96.gbe8125f3b:

| Pack | Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptacion de drafter | VRAM (GiB) | RAM (GiB) | Flags |
|---|---:|---|---:|---:|---:|---:|---:|---:|---|
| NVFP4 | 262.144 | fp16 | 2.048 | 1.935,0 | 166,1 | 58,9% | 13,97 | 21,96 | `--vision dynamic` |
| NVFP4 | 1.048.576 | int8 | 2.048 | 2.049,7 | 181,7 | 57,7% | 13,98 | 22,32 | `--vision dynamic` |
| MXFP8 | 262.144 | fp16 | 2.048 | 701,2 | 91,0 | 68,3% | 13,92 | 33,85 | `--vision dynamic` |
| MXFP8 | 1.048.576 | int8 | 2.048 | 743,3 | 92,0 | 72,6% | 13,93 | 34,75 | `--vision dynamic` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de calidad es la perdida de ~0,007 KLD (0,4% top-1) del pack NVFP4 frente a la calibracion oficial.

## Requisitos de hardware

- VRAM: 13,92-13,98 GiB medidas en ambos packs con `--vram-reserve-mib 1024` y vision dinamica; los expertos se transmiten desde RAM del sistema en tarjetas de 16 GB sin vertido a SSD con 64 GB de RAM de host.
- RAM del sistema: 21,96-22,32 GiB para NVFP4; 33,85-34,75 GiB para MXFP8.
- GPU: obligatoriamente NVIDIA Blackwell (`sm_120`), p. ej. RTX 5060 Ti 16 GB (la usada en los benchmarks). No se soportan GPUs anteriores ni multi-GPU.
- MXFP8 en un solo dispositivo: el motor rechaza al arrancar modos multi-GPU peer y layer-split.
- Opciones de despliegue: solo Basalt (`basalt-inference serve`), version 0.7.0+ para NVFP4 y 0.7.2+ para MXFP8. No hay soporte de vLLM, llama.cpp, Ollama ni TGI para estos packs.
- Latencia y throughput: ver tabla de benchmarks; prefill de 701-2.050 t/s y decodificacion de 91-182 t/s segun pack y contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| geoffsym/ukisai_Swift-Qwen4-35B-A3B-basalt (NVFP4) | 35B MoE (3B activos) | 1.048.576 | Basalt | Apache 2.0 | 32,02 GiB, 13,97 GiB VRAM, 181,7 t/s decode a 1M |
| geoffsym/ukisai_Swift-Qwen4-35B-A3B-basalt (MXFP8) | 35B MoE (3B activos) | 1.048.576 | Basalt | Apache 2.0 | 57,62 GiB, 13,92 GiB VRAM, 92,0 t/s decode a 1M |
| jesdga/Qwen4-35B-A3B-Basalt | 35B MoE (3B activos) | no disponible | Basalt | no disponible | Pack de referencia con la misma estructura de secciones; calibracion NVFP4 oficial |
| ukisai/Swift-Qwen4-35B-A3B | 35B MoE (3B activos) | no disponible | safetensors (presumible) | Apache 2.0 | Fine-tune base sin cuantizar |
| Qwen/Qwen4-35B-A3B | 35B MoE (3B activos) | no disponible | safetensors | Apache 2.0 | Modelo original de Qwen |

La comparativa con alternativas fuera del ecosistema Qwen4/Basalt no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total de Basalt y de NVIDIA Blackwell (`sm_120`): no funciona en GPUs Ampere, Ada ni Hopper, ni en CPU, ni con motores estandar como vLLM o llama.cpp.
- Sin soporte multi-GPU: los packs MXFP8 rechazan modos peer y layer-split al arrancar; NVFP4 esta pensado para un solo dispositivo.
- Precision del pack NVFP4 inferior a la calibracion oficial: los expertos enrutados usan escalas por minimos cuadrados, con ~0,007 KLD (0,4% top-1) de perdida adicional.
- La cuantizacion de expertos a 4 bits puede degradar tareas sensibles a precision (matematicas, codigo, vision fina); no hay benchmarks de calidad publicados que lo cuantifiquen.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; deben evaluarse en el modelo base.
- Idiomas soportados no documentados en esta ficha.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el fine-tune deben cumplir tambien sus propias condiciones (ambos Apache 2.0 segun la model card).
- El contexto de 1M requiere KV cache en int8 para mantenerse en ~14 GiB de VRAM; con fp16 el consumo crece y puede exceder tarjetas de 16 GB.
- Requiere 22-35 GiB de RAM de host para el streaming de expertos; hosts con menos memoria pueden sufrir vertido a SSD o fallos.

## Enlaces

- Hugging Face: https://huggingface.co/geoffsym/ukisai_Swift-Qwen4-35B-A3B-basalt
- Modelo base (fine-tune): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack de referencia Basalt: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Documentacion de Basalt para Qwen4 35B A3B: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen4-35b-a3b.md
- Benchmarks de precision de Basalt para Qwen4: https://github.com/jesdga95/basalt/blob/main/docs/precision/qwen4-35b-a3b.md
