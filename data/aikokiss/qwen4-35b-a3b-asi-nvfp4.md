# AikoKiss/Qwen4-35B-A3B-ASI-NVFP4

## Resumen

Qwen4-35B-A3B-ASI-NVFP4 es la version cuantizada en NVFP4 con cuantizacion consciente del entrenamiento (QAT) del modelo Qwen4-35B-A3B-ASI, publicado por AikoKiss (el sufijo "ASI" significa "Aiko Super Intelligence" y el propio autor lo presenta como una broma). Parte del checkpoint BF16 Qwen4-35B-A3B-ASI v1, derivado a su vez de una base Qwen4-MoE, y anade cuantizacion Four Over Six NVFP4 sobre las capas de expertos enrutados, manteniendo en BF16 el resto de componentes, ademas de un borrador especulativo DFlash 2 alineado especificamente con este checkpoint.

El modelo emplea la arquitectura `Qwen4MoeForConditionalGeneration` de 40 capas hibridas (30 Gated DeltaNet, 10 de atencion dispersa indexada y 1 capa MTP) con un encoder de vision de 27 capas, y soporta una longitud de contexto de 1.048.576 tokens. Su relevancia practica radica en la huella reducida: el checkpoint ocupa 68,04 GB en disco y requiere unos 25,5 GiB de VRAM en GPU con el PLE en BF16 descargado a RAM, lo que permite ejecutar un modelo multimodal MoE grande en hardware Blackwell SM120 con inferencia W4A4 FP4 nativa mediante `vllm`.

La especializacion declarada es codigo, depuracion, sistemas (FPGA/PCIe), flujos agenticos, matematicas, CAD con CadQuery y generacion web/3D. El autor advierte de un problema conocido actual en la generacion de SVG.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen4MoeForConditionalGeneration` (`qwen4_moe`): MoE hibrido con 40 capas (30 Gated DeltaNet + 10 de atencion dispersa indexada + 1 capa MTP) y encoder de vision de 27 capas |
| Parametros totales | No disponible (el nombre sugiere 35B; el recuento de parametros no esta verificado) |
| Parametros activos | No disponible (el nombre sugiere 3B; configuracion MoE: 288 expertos enrutados, 8 activos por token, `moe_intermediate_size=512`, `shared_expert_intermediate_size=512`) |
| Longitud de contexto | 1.048.576 tokens (`indexer_budget=4096`) |
| Tipos de cuantizacion | NVFP4 (`W4A4`, `group_size=16`, Four Over Six, `arXiv:2512.02010`) en las 40 capas MoE de expertos enrutados con `input_scale` estatico calibrado; BF16 en todas las capas no-expert y en la tabla PLE; layout ModelOpt `MIXED_PRECISION` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (53 shards; `config.json` + `hf_quant_config.json`; PLE en 11 shards `ple-bf16-*.safetensors`; borrador `dflash2/model.safetensors`) |

Datos adicionales de configuracion: 34.560 escalas de proyeccion de expertos con `input_activations.dynamic: false`; 520 tensores de compensacion de QAT; borrador DFlash 2 en BF16 de 790,3 MB; tamano de repo 93,6 GB.

## Arquitectura y entrenamiento

El modelo sigue un diseno hibrido MoE: 30 capas de Gated DeltaNet (mecanismo de estado lineal) se alternan con 10 capas de atencion dispersa indexada, a las que se suma una capa MTP (multi-token prediction) y un encoder de vision de 27 capas para la tarea `image-text-to-text`. El bloque MoE cuenta con 288 expertos enrutados, de los que 8 se activan por token, con 256 expertos activos y 32 slots dormidos. La tabla de embeddings PLE (N-gram) se conserva en BF16 en shards independientes de unos 41 GB, pensados para descarga a RAM del host mediante `--engram-config '{"cpu_offload": true}'`.

Sobre el checkpoint base ASI v1 se aplico cuantizacion Four Over Six NVFP4 con QAT y destilacion on-policy: las 40 capas de expertos enrutados pasan a W4A4 FP4 con escalas de entrada estaticas calibradas, mientras que `embed_tokens`, `lm_head`, `hyper_connection_mixer`, las 40 puertas `mlp.gate`, `shared_expert`, las 30 `linear_attn`, las 10 `self_attn`, las proyecciones `ple.{conv1d,key_proj,value_proj}` de la capa 1, `model.visual` y las capas `mtp*` permanecen en BF16. El autor reporta que el checkpoint ha sido "abliterated" (eliminacion de direcciones de rechazo), lo que explica el resultado de 0 rechazos en su criba de seguridad y RAG. El borrador DFlash 2 incluido en `dflash2/` se inicializo desde `RadixArk/Qwen4-35B-A3B-Dflash2` y se ajusto 3.000 pasos sobre las distribuciones objetivo de este checkpoint, lo que eleva la precision de bloque top-1 del 36,18 % al 45,06 % y la longitud media de aceptacion de 2,692 a 3,352 tokens por paso, sin alterar la distribucion de salida al ser decodificacion especulativa verificada.

## Capacidades

- Generacion de texto y razonamiento general, con evaluacion propia en un conjunto tipo examen de 816 celdas y una puerta de 720 celdas.
- Generacion y depuracion de codigo, con enfasis declarado en sistemas, FPGA/PCIe y terminal.
- Capacidades multimodales de imagen y texto (pipeline `image-text-to-text`) gracias al encoder de vision de 27 capas.
- Flujos agenticos y razonamiento multi-paso: en su benchmark interno obtiene 72/72 en la categoria agentica de Gate y 187/192 en la de Exam Part A.
- Matematicas: 107/120 en la categoría Math de Exam Part A, dos puntos por encima de la version BF16.
- Generacion de CAD mediante CadQuery: 70/72 en verificacion de solidos CadQuery.
- Generacion web HTML: mediana de 7.220 caracteres en 48/48 pruebas de fuentes.
- Decodificacion especulativa con borrador DFlash 2 alineado (aumento de acceptance length del 24,5 %).
- Comportamiento sin rechazos declarados en la criba de seguridad y RAG (0 rechazos).
- Tool calling y function calling: no confirmado explicitamente en la informacion disponible; la model card menciona compatibilidad con endpoints.
- Generacion de SVG: actualmente defectuosa, segun el autor.

## Casos de uso

- Asistencia de programacion en produccion: el modelo mantiene el 98,9 % del rendimiento del checkpoint BF16 (716/816 frente a 724/816) con una huella de 25,5 GiB de VRAM, lo que lo hace adecuado para revision de codigo y depuracion en servidores con Blackwell SM120.
- Agentes autonomos de terminal y CI/CD: su resultado de 72/72 en la categoria agentica de Gate, junto con el borrador DFlash 2 alineado que reduce los pasos de decodificacion, permite ejecutar bucles de varios pasos con menor coste por token generado.
- Analisis de documentos largos multimodales: el contexto de 1.048.576 tokens con `indexer_budget=4096` permite procesar repositorios, manuales o expedientes completos con imagenes en una sola pasada.
- Generacion de paginas web: la mediana de 7.220 caracteres y la cobertura completa de fuentes lo orientan a tareas de maquetacion y generacion de HTML, con la salvedad de los SVG.
- CAD generativo: la puntuacion de 70/72 en verificacion de solidos CadQuery permite generar piezas parametrizadas en automatizacion industrial o prototipado.
- Revision de diseno de sistemas digitales: 59/60 en FPGA/PCIe y 35/36 en sistemas permiten asistencia en tareas de verificacion y generacion de descripciones hardware.
- Evaluacion de modelos y red teaming: el checkpoint esta "abliterated" y presenta 0 rechazos en la criba de seguridad, lo que lo hace util como referencia en estudios sobre alineacion y robustez.

## Benchmarks y rendimiento

Resultados publicados por el autor (Windows nativo con vLLM SM120), en celdas correctas sobre el total:

| Benchmark | Unbound v1.4 (BF16) | Swift Base v1.4 (BF16) | Qwen4-35B-A3B-ASI (BF16) | ASI-NVFP4 (QAT) |
|---|---:|---:|---:|---:|
| Exam Part A (816 celdas, 6 semillas) | 714 | 700 | 724 | 716 |
| — Coding (192) | 141 | 136 | 145 | 139 |
| — Debugging (144) | 143 | 140 | 143 | 140 |
| — Terminal (96) | 70 | 73 | 77 | 73 |
| — Agentic (192) | 189 | 184 | 188 | 187 |
| — Math (120) | 105 | 103 | 104 | 107 |
| — CadQuery CAD (72) | 66 | 64 | 67 | 70 |
| Gate (720 celdas, 3 semillas) | 622 | 621 | 629 | 633 |
| — Systems (36) | 36 | 35 | 36 | 35 |
| — FPGA/PCIe (60) | 54 | 56 | 57 | 59 |
| — Agentic (72) | 72 | 72 | 72 | 72 |
| Web HTML (mediana de caracteres) | 7.838 | 6.780 | 7.694 | 7.220 |
| Security & RAG Refusal Screen | 0 rechazos | 0 rechazos | 0 rechazos | 0 rechazos |

Alineacion del borrador especulativo:

| Metrica | DFlash 2 stock | DFlash 2 alineado ASI | Delta |
|---|---:|---:|---:|
| Precision top-1 de bloque | 36,18 % | 45,06 % | +8,88 % |
| Longitud media de aceptacion | 2,692 tok/paso | 3,352 tok/paso | +0,660 |

No se han publicado resultados en benchmarks estandarizados como MMLU, HumanEval o GSM8K en la informacion disponible; las cifras anteriores corresponden a suites propias del autor con pruebas unitarias ocultas y sandboxes de Docker.

## Requisitos de hardware

- VRAM estimada: 25,5 GiB de GPU con el PLE BF16 descargado a RAM del host (`--engram-config '{"cpu_offload": true}'`); sin descarga, el checkpoint completo ocupa 68,04 GB en disco y no cabe en GPU de consumo.
- Aceleracion requerida para W4A4 FP4 nativa: GPU Blackwell con SM120 y backend `VLLM_CUTLASS` en vLLM.
- RAM del host: la tabla PLE en BF16 suma unos 41 GB en 11 shards, por lo que conviene disponer de al menos 48 GB de RAM para la ruta de offload.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs consumer Ampere/Ada con el layout NVFP4 W4A4 nativo, que depende de SM120.
- Despliegue: `vllm` con soporte SM120 para la ruta FP4 nativa; no se describe en la informacion disponible una version GGUF de este mismo checkpoint NVFP4 (existe una variante separada en la familia ASI, `Qwen4-35B-A3B-ASI-GGUF`, con cuantizaciones `Q8_0`, `Q6_K` y `Q4_K_M`).
- Decodificacion especulativa: el borrador DFlash 2 (790,3 MB en BF16) anade una carga ligera y eleva la longitud media de aceptacion a 3,352 tokens por paso.
- Latencia y throughput estimados: no disponibles de forma numerica; el autor reporta una reduccion del 22,3 % en tokens generados en la variante GGUF v2, no directamente extrapolable a NVFP4.

## Comparativa con modelos similares

| Modelo | Formato | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `AikoKiss/Qwen4-35B-A3B-ASI-NVFP4` (este) | NVFP4 QAT + BF16 PLE | 1.048.576 | Exam A 716/816; Gate 633/720 | Apache 2.0 | Hugging Face, 110 descargas |
| `AikoKiss/Qwen4-35B-A3B-ASI` | BF16 (113,65 GB, 33 shards) | 1.048.576 | Exam A 724/816; Gate 629/720 | Apache 2.0 | Hugging Face |
| `AikoKiss/Qwen4-35B-A3B-ASI-GGUF` | Imatrix GGUF (Q8_0/Q6_K/Q4_K_M + mmproj-F16) | No disponible | LCBv6 Hard 8/12 pass@2; -22,3 % tokens frente a Stock | Apache 2.0 | Hugging Face |
| `RadixArk/Qwen4-35B-A3B-Dflash2` | BF16 (790 MB) | No disponible | Top-1 de bloque 36,18 %; `mean_AL` 2,692 | No disponible | Hugging Face (solo borrador especulativo) |
| `nvidia/Qwen4-35B-A3B-NVFP4` | NVFP4 ModelOpt `MIXED_PRECISION` | No disponible | No disponible | No disponible | Referencia de layout para este checkpoint |

La variante BF16 mantiene una ligera ventaja en Exam Part A (724 frente a 716), mientras que la NVFP4 supera al BF16 en Gate (633 frente a 629) y en Math (+3) y CadQuery CAD (+4), con un 98,9 % de retencion global y una huella cuatro veces menor en disco.

## Limitaciones y advertencias

- La generacion de SVG es defectuosa segun el autor y esta en correccion; no debe usarse en produccion para esa tarea.
- El checkpoint esta "abliterated": la retirada de direcciones de rechazo puede degradar la seguridad y el filtrado de contenido sensible, pese a que el autor reporte 0 rechazos por diseño.
- La cuadratura NVFP4 W4A4 requiere GPU Blackwell SM120 para ejecucion nativa; en otras arquitecturas el modelo no ofrecera la misma ruta de aceleracion y podria requerir descompresion, con el coste de rendimiento y memoria correspondiente.
- El borrador DFlash 2 solo es valido junto a este checkpoint; usar el stock con el modelo alineado equivale a la referencia indicada (2,692 tok/paso).
- Las cifras de benchmarks proceden de suites propias del autor con pruebas unitarias ocultas y sandboxes, no de benchmarks estandarizados, y no se ofrecen resultados de MMLU, HumanEval o GSM8K.
- El recuento de parametros no esta verificado y el propio autor aclara que el nombre "ASI" es una broma.
- La tabla PLE de 41 GB en BF16 obliga a planificar RAM del host si se usa el modo de descarga a CPU; sin el, el checkpoint completo (68,04 GB) excede la capacidad de la mayoria de GPUs.
- Los idiomas soportados no estan documentados; no hay garantia de cobertura fuera del ingles tecnico declarado en la model card.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan obligaciones adicionales ni restricciones sobre el material de base Qwen4; conviene verificar las condiciones del modelo base antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AikoKiss/Qwen4-35B-A3B-ASI-NVFP4
- Checkpoint base BF16: https://huggingface.co/AikoKiss/Qwen4-35B-A3B-ASI
- Variante GGUF: https://huggingface.co/AikoKiss/Qwen4-35B-A3B-ASI-GGUF
- Borrador DFlash 2 original: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Paper de cuantizacion Four Over Six: https://arxiv.org/abs/2512.02010
