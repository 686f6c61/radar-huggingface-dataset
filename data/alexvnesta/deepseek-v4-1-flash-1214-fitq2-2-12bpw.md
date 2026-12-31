# alexvnesta/DeepSeek-V4.1-Flash-1214-FITQ2-2.12bpw

## Resumen
DeepSeek-V4.1-Flash-1214-FITQ2-2.12bpw es una cuantizacion de 2,12 bits por peso (bpw) del modelo base DeepSeek-V4.1-Flash-1214, publicada por el usuario alexvnesta con la herramienta FITQ 2.0 v2.0.4. Se trata de una variante MoE multimodal (image-text-to-text) cuantizada sin podar ninguno de sus 384 expertos enrutados y sometida a un pase posterior de "heal" de 7 dominios que ajusta 30.803 escalas FP32 `s_row` por destilacion KL contra el profesor en BF16. La construccion completa ocupa 328,88 GiB en disco (353,13 GB) en 41 shards.

El objetivo de la ficha es ofrecer una alternativa cuantizada de muy bajo ancho de banda que quepa en dos GPU de 80 GB con contexto completo de 409,6K tokens y decodificacion especulativa nativa (borrador DSpark/MTP en formato `fq2p5`). Frente a variantes podadas con REAP, el autor afirma reducciones de KL de entre 5x y 17x y de 33x en KL multilingue. El checkpoint esta pensado para despliegue en vLLM 0.35.0 sobre A100 PCIe con tensor parallelism 2; el repositorio incluye manifiesto SHA-256 de integridad.

La relevancia actual reside en que permite ejecutar un MoE de gran escala con vision y contexto largo en hardware de gama datacenter accesible (A100), con tablas Engram en host (184,54 GiB int8row) y vision en BF16 descargada a CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text) derivado de DeepSeek-V4.1-Flash-1214, con torre de vision BF16 y decodificador MTP/DSpark de 3 etapas |
| Parametros totales | no disponible (el autor no publica el recuento total de parametros del modelo base) |
| Parametros activos | no disponible (se cita "A8 Activation Route" en la evaluacion, sin cifra explicita) |
| Longitud de contexto | 409,6K tokens (soporta 1.475.904 tokens KV en FP8 en HBM a TP=2, 3,60x el contexto) |
| Tipos de cuantizacion | FITQ 2.0 a 2,12 bpw; `fq2p5` para el borrador MTP; `plain8` LDLQ para `lm_head`; `int8row` para embeddings y tablas Engram |
| Idiomas soportados | no disponibles (la model card evalua un dominio "multilingual" pero no lista idiomas) |
| Licencia | MIT |
| Formato de pesos | FITQ 2.0 en 41 shards (39 base + 2 `mtpfq2p5`), manifiesto `fitq_manifest.json` y su `.sha256`; vision en BF16; no es safetensors ni GGUF estandar |

## Arquitectura y entrenamiento
El modelo base es un transformer con mezcla de expertos (MoE) y capacidad multimodal. La cuantizacion preserva los 384 expertos enrutados completos (sin poda REAP) y aplica `veau` de doble cara sobre `H_out` en los 15.360 expertos enrutados de la proyeccion `down`, ademas de un suelo de sensibilidad para los 24 expertos de vision mas sensibles. El borrador especulativo MTP/DSpark de 3 etapas (`mtp.0-2`) se almacena en `fq2p5` (5,16 GiB, MSE 0,0371 frente a 0,0725 de `fq2`). Tras la cuantizacion se aplica un pase `fitq heal` de 7 dominios con `steps=60`, `alpha=1.0`, que no anade bytes y reduce la KL pooled un 7,64% y la geometrica de dominios un 5,82%.

Los pesos de texto en GPU suman 138,21 GiB (69,10 GiB por GPU a TP=2), con `lm_head` en `plain8` LDLQ y embeddings en `int8row`. La torre de vision ocupa 0,90 GiB en BF16 y se descarga a CPU con prefetch asincrono de dos buffers. Las tablas Engram viven en host con 184,54 GiB en `int8row` y se sirven mediante cache LRU y streaming desde NVMe. No se dispone de detalles sobre los datos de entrenamiento originales del modelo base, el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades
- Generacion de texto multimodal (image-text-to-text) con torre de vision en BF16.
- Razonamiento multi-paso: el autor reporta 48/48 (100%) en un banco de razonamiento propio con trampas.
- Codigo y edicion de codigo: HumanEval Remix reportado a 57/60 (95,0%) con c=4.
- Tool calling y agencia multi-paso: 22/22 escenarios con 0 violaciones de distractores.
- Contexto largo fiable: NIAH multi-profundidad 9/9 PASS entre 39,9K y 138,1K.
- Decodificacion especulativa nativa (DSpark/MTP en `fq2p5`).
- Capacidad de "engram" (tablas de memoria externa en host) que amplian conocimiento recuperable sin ocupar VRAM.
- Multilingue: existe un dominio `multilingual` en la evaluacion del autor, pero la lista de idiomas no esta disponible.

## Casos de uso
- Atencion al cliente con contexto largo: el modelo mantiene 409,6K tokens de ventana, lo que permite pegar bases de conocimiento o historicos de conversacion extensos sin truncado.
- Copilot de codigo autoalojado: el 95% en HumanEval Remix y la decodificacion especulativa lo hacen viable en pipelines de generacion de codigo con latencia controlada (357,7 tok/s en greedy code-edit segun el autor).
- Agentes con uso de herramientas: los 22/22 escenarios de agencia reportados y el soporte de function calling permiten orquestaciones multi-paso con validacion de distractores.
- Analisis de documentos e imagenes (OCR/gestión documental): la torre de vision en BF16, cargada bajo demanda en CPU, permite procesar imagenes sin consumir VRAM permanente.
- Analisis de repositorios largos: 138K+ tokens validados por NIAH permiten ingerir ficheros y logs extensos para revision de seguridad o depuracion.
- Servicio multi-cliente en memoria: el KV FP8 de 1,48M tokens (3,60x el contexto) permite 3-4 streams concurrentes en dos A100 80GB.
- Razonamiento tecnico con modo thinking: el autor indica `effort=high` y tokens de salida medianos de 765 en su banco de razonamiento.

## Benchmarks y rendimiento

Evaluacion `fitq eval` sobre 72 documentos retenidos, 7 dominios, 78.695 tokens puntuados:

| Dominio | Docs | KL pre-HEAL | KL post-HEAL | ΔKL | Top-1 | HC flips (p>=0.90) | ΔPPL vs BF16 |
|---|---:|---:|---:|---:|---:|---:|---:|
| code | 10 | 0,00598 | 0,00574 | -3,98% | 98,63% | 0 | +0,28% |
| structured | 10 | 0,00870 | 0,00852 | -2,11% | 97,99% | 0 | +0,33% |
| stem | 10 | 0,01123 | 0,01047 | -6,74% | 97,34% | 1 | +0,49% |
| agentic | 11 | 0,01641 | 0,01574 | -4,05% | 96,28% | 1 | +0,27% |
| multilingual | 10 | 0,03843 | 0,03530 | -8,13% | 94,58% | 12 | +3,11% |
| chat | 11 | 0,04417 | 0,04108 | -6,99% | 91,38% | 1 | +1,43% |
| raw_anchor | 10 | 0,08348 | 0,07634 | -8,56% | 90,14% | 25 | +3,79% |
| Overall (Pooled / Geom) | 72 | 0,03362 / 0,02017 | 0,03105 / 0,01900 | -7,64% / -5,82% | 94,86% (Top-5 99,81%) | 40 (0,077%) | +1,66% |

Benchmarks en vivo en 2x A100 80GB PCIe con vLLM 0.35.0:

| Benchmark | Resultado | Notas |
|---|---|---|
| NIAH multiprofundidad frio (39,9K-138,1K) | 9/9 PASS | 7.011-7.107 tok/s entre 39,9K y 76,4K; 6.848 tok/s a 138,1K (20,2 s) |
| Razonamiento (48 preguntas + 12 trampas) | 48/48 (100%) | mediana 765 tokens, 8,4 s, max 9.789 |
| Agencia multi-paso con herramientas (22 escenarios) | 22/22 (100%) | 0 violaciones de distractores, 4,1 s medios |
| HumanEval Remix (60 tareas, c=4) | 57/60 (95,0%) | 100% respondidas, 27,0 s medios, p90 3.786 tokens |
| Decodificacion solo c=1 (T=1,0) | 138,8 tok/s (146-194 en sondas tecnicas; 357,7 en edicion greedy) | — |
| Decodificacion concurrente c=4 | 335-351 tok/s agregado (~90-105 por stream) | — |
| Prefill frio | 7.061 tok/s a 32K; 6.848 tok/s a 138K | 20,2 s a 138K; cacheado en 32K: 138.359 tok/s |

No se han publicado resultados de MMLU, GSM8K u otros benchmarks estandar conocidos en la informacion disponible; los numeros anteriores corresponden a evaluaciones propias del autor.

## Requisitos de hardware
- VRAM estimada: 143,37 GiB totales de pesos en GPU incluyendo MTP (~71,7 GiB por GPU con TP=2); pesos de texto 138,21 GiB.
- GPU recomendadas: 2x NVIDIA A100 80GB PCIe (sm_80) es la configuracion probada; con 1.475.904 tokens KV FP8 en HBM quedan libres aproximadamente 1,47 GiB por GPU para KV. No consta soporte probado en H100 ni en GPU consumer.
- No cabe en GPU consumer: los 71,7 GiB por GPU a TP=2 superan cualquier GPU consumer actual; ademas las tablas Engram requieren 184,54 GiB en host (RAM/NVMe).
- Despliegue: vLLM 0.35.0 con parches especificos SM80 y kernels CUDA `_fitq2_C.so`; cache Engram FastIO en C++. No hay soporte documentado para llama.cpp, Ollama ni TGI.
- Latencia y throughput: 138,8 tok/s en decodificacion solo (c=1, T=1,0); 335-351 tok/s agregado con c=4; prefill frio 7.061 tok/s a 32K.
- Almacenamiento: 328,88 GiB en disco (353,13 GB) en 41 shards, mas 184,54 GiB de tablas Engram en host para streaming NVMe.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Rendimiento reportado |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-FITQ2-2.12bpw | no disponible (MoE, 384 expertos) | 409,6K | FITQ 2.0 2,12 bpw | MIT | KL pooled 0,03105; PPL +1,66% vs BF16; HumanEval Remix 95% |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible en la info | BF16 | no disponible | referencia BF16 (PPL 1,954) |
| Variantes podadas REAP (cualquier formato) | no disponible | no disponible | diversa | no disponible | KL 5x-17x superior y KL multilingue 33x superior frente a esta cuantizacion, segun el autor |

No se dispone de datos cuantitativos de modelos comparables de terceros (por ejemplo, otras cuantizaciones del mismo base o alternativas de similar tamano) en la informacion proporcionada.

## Limitaciones y advertencias
- Es una cuantizacion de 2,12 bpw: la perdida de fidelidad existe (PPL +1,66% frente a BF16, deltas de hasta +3,79% en `raw_anchor` y +3,11% en multilingue), por lo que tareas sensibles a matices finos pueden degradarse.
- Los benchmarks son evaluaciones propias del autor (48 preguntas, 22 escenarios, 60 tareas, 72 documentos); no equivalen a suites estandar comparables (MMLU, GSM8K, HumanEval oficial).
- El despliegue depende de parches vLLM 0.35.0 y kernels CUDA especificos para SM80; no hay soporte documentado en otros backends ni arquitecturas GPU.
- Requiere al menos 2 GPU de 80 GB y 184,54 GiB de host para las tablas Engram; en produccion habria que planificar almacenamiento NVMe y cache RAM.
- Riesgo de alucinacion propio de los LLM: aunque NIAH 9/9 PASS indica buena fidelidad en contexto, no elimina el riesgo de invencion en generacion abierta.
- Idiomas no listados oficialmente; el dominio multilingue muestra el mayor numero de HC flips (12) despues de `raw_anchor` (25), lo que sugiere mayor sensibilidad a errores en lenguas no inglesas.
- La licencia MIT es permisiva para uso comercial, pero el modelo base original puede tener condiciones adicionales no detalladas en esta ficha.
- No hay numeros de parametros activos publicados, lo que dificulta estimar coste operativo por token en despliegues reales.

## Enlaces
- Hugging Face: https://huggingface.co/alexvnesta/DeepSeek-V4.1-Flash-1214-FITQ2-2.12bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Cuantizador FITQ: https://github.com/Morrowmake/fitq
- Parches vLLM SM80 y kernels: https://github.com/alexvnesta/hy41-fitq2-sm80/tree/fitq2-sm80
