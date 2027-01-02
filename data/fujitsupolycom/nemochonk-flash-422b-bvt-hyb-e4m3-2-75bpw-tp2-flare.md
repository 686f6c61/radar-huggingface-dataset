# FujitsuPolycom/NemoChonk-Flash-422B-BVT-HYB-E4M3-2.75bpw-TP2-FLARE

## Resumen

NemoChonk-Flash-422B-BVT-HYB-E4M3-2.75bpw-TP2-FLARE es un core de inferencia multimodal (vision + texto) preparado por FujitsuPolycom a partir del checkpoint cuantizado `eidonix/NemoChonk-Flash-422B-BVT-HYB-E4M3-2.75bpw`, que a su vez deriva del modelo base `mistralai/NemoChonk-Flash-422B-A24B-Preview`. Se distribuye empaquetado para el runtime HyperFlare/Flare (libreria `flare`, v0.8.0+) con tensor parallelism de grado 2 (`TP=2`) y un cabezal de decodificacion especulativa MTP-5 en NVFP4.

El modelo es un MoE multimodal de 422.000 millones de parametros totales y 24.000 millones activos, con vision Pixtral, cuantizado de forma puramente post-entrenamiento (`pure PTQ`, `0 QAD`) a 2,75 bits por peso mediante el esquema `BVT v4` (`hyb_n32k64` / `hash_msb_d2`). Su relevancia practica es que hace viable servir un modelo de esta escala, y con cache KV completamente en VRAM, sobre dos GPUs de gama workstation/escritorio: 2x RTX PRO 6000 Blackwell (`gb202`/`SM120`) o 2x DGX Spark (`gb10`/`SM121`).

La ficha corresponde a una publicacion reciente (creada el 29 de diciembre de 2026, actualizada el 30 de diciembre de 2026) con 265 descargas y 2 likes, bajo licencia `mistral-5-ecosystem-open-weight-license`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal transformer con vision Pixtral (familia Mistral 5 / NemoChonk); cuantizacion BVT v4 (`hyb_n32k64` / `hash_msb_d2`), E4M3/4 bits hibrido a 2,75 bpw |
| Parametros totales | 422B (segun nombre del modelo) |
| Parametros activos | 24B (segun nombre `A24B`) |
| Longitud de contexto | No especificada formalmente en la model card; cache KV medido de 2,52M tokens en `gb202` y 1,65M-1,81M tokens en `gb10` |
| Tipos de cuantizacion | BVT v4 a 2,75 bits por peso (pure PTQ, 0 QAD); MXFP8 en dense/GDP/LM-head; NVFP4 en cabezal MTP-5; E4M3 en pesos |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license_name: other) |
| Formato de pesos | Formato propietario de HyperFlare/Flare (`library_name: flare`); tamano del repo 344,5 GB; pesos cargados en GPU de 82,72 GiB (`gb202`) y 87,30 GiB (`gb10`) |

## Arquitectura y entrenamiento

La model card describe un modelo multimodal `image-text-to-text` sustentado en una arquitectura MoE de la familia Mistral 5, con torre de vision Pixtral y un mecanismo de decodificacion especulativa mediante cabezal `MTP-5` (multi-token prediction) cuantizado en NVFP4. El checkpoint original se distribuye cuantizado con el esquema `BVT v4`, que combina precision hibrida E4M3 y bits por peso reducidos (`2.75 bpw`) aplicados en post-entrenamiento puro (`0 QAD`), lo que implica que no hubo ajuste por cuantizacion (quantization-aware distillation).

El empaquetado de FujitsuPolycom no modifica los pesos: prepara "cores" para el runtime HyperFlare con paralelismo tensorial `TP=2`, kernels de prefill `M96/M192` sin spills, atencion con cache KV en VRAM y ramas de hardware diferenciadas para `gb202` (`SM120`, PCIe Gen5 P2P) y `gb10` (`SM121`, ConnectX-7 RoCEv2 200GbE en doble rail). En `gb202` se usa `DCP=2`, chunks de 4K y vision en modo 2-Way; en `gb10`, `DCP=1`, chunks de 8K y vision en modo 4-Way. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset, ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento sobre un modelo MoE de 422B con 24B activos.
- Procesamiento multimodal de imagen y texto (`image-text-to-text`) mediante vision Pixtral.
- Decodificacion especulativa con cabezal MTP-5 (`--mtp-draft-tokens 5`, o `2`/`0` en `gb10` segun el objetivo de throughput o de cache KV).
- Inferencia por lotes y concurrencia: hasta `C=16` en `gb202` y `C=32` en `gb10` segun configuracion de servicio.
- Cache KV exclusivamente en VRAM, con capacidad medida de 2,52M tokens (`gb202`) y de 1,65M a 1,81M tokens (`gb10`).
- Recall de contexto largo verificado al 100% en prueba NIAH en frio, segun la model card.
- Soporte de vision por particionado: 2-Way Vision en `gb202`, 4-Way Vision en `gb10`.
- Soporte de tool calling, agentes o modo de razonamiento explicito: no disponible en la model card.

## Casos de uso

- Servicio local de analisis documental multimodal: el modelo puede recibir paginas escaneadas como imagen junto con una instruccion textual y procesar lotes concurrentes (`C=16`/`C=32`) con cache KV de millones de tokens, util para extraccion de campos y resumenes de expedientes largos.
- Asistente de inspeccion visual en fabrica o laboratorio: Pixtral permite analizar imagenes de producto, capturas o fotos de equipos junto a texto de contexto, y la cuantizacion a 2,75 bpw reduce el coste frente a servir un modelo de 422B en precision alta.
- Procesamiento de manuales tecnicos extensos con tablas y figuras: la combinacion de contexto largo efectivo (cache KV de 1,65M-2,52M tokens) y vision permite consultar manuales completos en una misma sesion sin fragmentacion.
- Hosting on-premise en centros de datos con GPUs Blackwell de escritorio: adecuado cuando no hay acceso a nodos H100/B200 y el requisito es un modelo de gran escala sobre 2x RTX PRO 6000 o 2x DGX Spark.
- Prototipado de agentes que leen capturas de pantalla: el pipeline `image-text-to-text` permite alimentar capturas y texto en cada paso de un flujo multi-turno, siempre que el orquestador gestione el estado de la cache KV.
- Evaluacion comparativa de cuantizaciones: los cores `gb202` y `gb10` publicados, con metricas de prefill y decode documentadas, sirven como referencia reproducible para medir el coste de bajar a 2,75 bpw en modelos MoE de gran tamano.
- Despliegue en entorno de laboratorio cerrado: la firma de publisher (`FujitsuPolycom`, `publisher.json`) y la verificacion de los cores permiten un control de integridad de artefactos antes de cargarlos en produccion.

## Benchmarks y rendimiento

| Metrica | `gb202` (2x RTX PRO 6000, v4.1) | `gb10` (2x DGX Spark, v4.1) |
|---|---|---|
| Prefill 32K | 10.977 tok/s (2,985 s TTFT) | 2.608 tok/s |
| Prefill 128K | 10.682 tok/s (12,27 s TTFT) | 2.549 tok/s |
| Decode `C=1` (MTP-5) | 383,5 (JSON) / 233,3 (prosa) / 218,9 (`lil-bench`) | 64,3 (JSON) / 47,7 (Python) / 42,3-45,0 (`lil-bench`) |
| `C=1` por contexto | 218,9 (`0`) / 209,1 (`64K`) / 208,6 (`128K`) | no disponible |
| `C=8` por contexto | 906,6 (`0`) / 879,5 (`64K`) / 844,3 (`128K`) | no disponible |
| `C=16` por contexto | 1.388,3 (`0`) / 1.331,9 (`64K`) / 1.281,1 (`128K`) | 230,1 (`C=16` @ `64K`) |
| Pico agregado | 1.388,3 `lil-bench` / 1.484,1 tok/s greedy (`C=16`) | 238,3 tok/s (`C=32`, `MTP=2`) |
| Tiempo de arranque | 28,1-28,7 s | 18,9-19,8 s (en caliente) |
| Memoria cargada por GPU | 82,72 GiB | 87,30 GiB |
| Cache KV en VRAM | 2,52M tokens | 1,65M-1,81M tokens |
| Interconexion | PCIe P2P 56,4 GB/s bidireccional (111,1 GB/s all-to-all), 0,95 us de latencia | ConnectX-7 RoCEv2 200GbE doble rail |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u equivalentes) en la informacion disponible; las cifras anteriores son mediciones de rendimiento de inferencia publicadas por el autor.

## Requisitos de hardware

- VRAM: el modelo requiere exactamente 2 GPUs. Carga 82,72 GiB por GPU en `gb202` y 87,30 GiB por GPU en `gb10`.
- GPUs compatibles: 2x NVIDIA RTX PRO 6000 Blackwell 96 GB (`SM120`/`gb202`, PCIe P2P) o 2x NVIDIA DGX Spark 128 GB (`SM121`/`gb10`, ConnectX-7 RoCEv2).
- No cabe en GPUs de consumo (RTX 4090, 5090 ni similares): 82,72 GiB por GPU ya excede la VRAM de cualquier tarjeta consumer.
- Almacenamiento: NVMe local, ~156,2 GiB en `gb202` y ~163,8 GiB en `gb10`; la model card desaconseja explicitamente recursos de red o imagenes loopback.
- Opciones de despliegue: exclusivamente el runtime Flare (`v0.8.0+`, imagen `ghcr.io/local-inference-lab/flare:release`), lanzado con `flare run`. No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI.
- Configuracion de servicio: `--max-concurrency 16` y `--scheduler-policy balanced` en `gb202`; `--max-concurrency 32`, `--transfer-streams 16` y `--memory-limit -6G` en `gb10`; en `gb10` se recomienda `--mtp-draft-tokens 2 --mtp-adaptive-verification` para rendimiento maximo por lotes o `--mtp-draft-tokens 0` para maximizar la cache KV (1,81M tokens).
- Latencia y throughput: ver tabla de benchmarks; TTFT de 2,985 s a 32K y 12,27 s a 128K en `gb202`; arranque de 28,1-28,7 s en `gb202` y de 18,9-19,8 s en `gb10`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-BVT-HYB-E4M3-2.75bpw-TP2-FLARE | 422B totales / 24B activos | No especificado; cache KV de 1,65M-2,52M tokens | Prefill hasta 10.977 tok/s (`gb202`); 238,3 tok/s agregados (`gb10`) | mistral-5-ecosystem-open-weight-license | Hugging Face, 265 descargas |
| `eidonix/NemoChonk-Flash-422B-BVT-HYB-E4M3-2.75bpw` (checkpoint de origen) | 422B totales / 24B activos | no disponible | no disponible | no disponible | Hugging Face |
| `mistralai/NemoChonk-Flash-422B-A24B-Preview` (modelo base) | 422B totales / 24B activos | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos del mismo tamano o tarea | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico eje de comparacion con datos es dentro de la propia familia: este core anade el empaquetado `TP=2` para `gb202`/`gb10` y las mediciones de throughput, mientras que los checkpoints de origen no publican cifras en la informacion disponible.

## Limitaciones y advertencias

- Licencia `mistral-5-ecosystem-open-weight-license` bajo `license: other`: es imprescindible revisar `LICENSE.md` antes de cualquier uso comercial, ya que las condiciones especificas no aparecen en la informacion proporcionada.
- Dependencia total del runtime Flare: no hay pesos en safetensors ni GGUF publicados; el modelo solo se ejecuta con `flare v0.8.0+` y la configuracion de publisher (`publisher.json`).
- Requisito estricto de hardware: solo funciona en 2x RTX PRO 6000 Blackwell o 2x DGX Spark; no hay ruta de ejecucion alternativa documentada.
- El almacenamiento debe ser NVMe local; el uso de shares de red o imagenes loopback esta explicitamente desaconsejado.
- Idiomas soportados no disponibles: no se puede asumir calidad multilingue fuera del ingles sin evaluacion propia.
- Longitud de contexto nominal no declarada: la model card solo reporta capacidad de cache KV, no el limite de contexto de entrenamiento.
- Cuantizacion a 2,75 bpw sin QAD: es esperable cierta degradacion de calidad frente al checkpoint original, aunque no se publican cifras de evaluacion que la cuantifiquen.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de fiabilidad factual en la informacion disponible.
- Sesgos conocidos: no disponible.
- Verificacion de integridad limitada: la card cita cores verificados y firmados, pero no ofrece hashes de cada peso ni auditoria independiente.
- Volumen de adopcion muy bajo (265 descargas, 2 likes): no hay evidencia comunitaria de produccion ni reportes de problemas.

## Enlaces

- Hugging Face: https://huggingface.co/FujitsuPolycom/NemoChonk-Flash-422B-BVT-HYB-E4M3-2.75bpw-TP2-FLARE
- Modelo base cuantizado: https://huggingface.co/eidonix/NemoChonk-Flash-422B-BVT-HYB-E4M3-2.75bpw
- Modelo base original: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Runtime HyperFlare: https://github.com/NVIDIA/hyperflare-inference
- Benchmark `lil-bench` (`gb202`): https://flare.local-inference-lab.ai/bench/runs/W_L_EosERbHF
- Benchmark `lil-bench` (`gb10`): https://flare.local-inference-lab.ai/bench/runs/0C69EHNQD-N1
