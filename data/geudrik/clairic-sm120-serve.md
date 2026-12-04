# geudrik/clairic-sm120-serve

## Resumen

`geudrik/clairic-sm120-serve` es un stack de servicio (serving stack) publicado en Hugging Face por el usuario geudrik, no un modelo de pesos entrenado desde cero. Su proposito es desplegar de forma concurrente el modelo base `Cloudflare/clairic` sobre una GPU NVIDIA RTX PRO 6000 Blackwell Server Edition (arquitectura `sm_120`, 188 SMs, 95,03 GiB de GDDR7 visibles), empleando SGLang `v0.5.23` con un conjunto de parches, kernels Triton especificos para SM120, scripts de cuantizacion y arneses de benchmark.

El repositorio incluye el motor de servicio, los kernels Triton para SM120, el pipeline de cuantizacion (FP8 y NVFP4) y un diff unificado sobre SGLang `v0.5.23`. Se acompana de dos checkpoints cuantizados del backbone: `geudrik/clairic-27b-fp8-sm120` (28,75 GiB de backbone, 1,80x mas pequeno que BF16) y `geudrik/clairic-27b-nvfp4-sm120` (20,85 GiB de backbone, 2,48x mas pequeno), lo que sugiere un modelo de aproximadamente 27B parametros.

La relevancia actual radica en que documenta con detalle tecnico el comportamiento no invariante al tamano de batch en cuantizacion NVFP4 sobre Blackwell, identificando la causa raiz en las proyecciones BF16 no cuantizadas (cuBLAS cambia su estrategia de reduccion `split-K` segun el numero total de tokens `M`) y recomendando FP8 para servicio concurrente en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal (referencias a `linear_attn` y `MambaRadixCache`), base `Cloudflare/clairic` |
| Parametros totales | aproximadamente 27B (deducido del nombre de los checkpoints `clairic-27b-*`; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (referencia), FP8 (ModelOpt per-tensor), NVFP4 (FlashInfer `fp4_quantize` + CUTLASS `mm_fp4`) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (el repositorio contiene codigo, parches y scripts; los pesos residen en los repos `clairic-27b-fp8-sm120` y `clairic-27b-nvfp4-sm120`) |

## Arquitectura y entrenamiento

El modelo base `Cloudflare/clairic` presenta una arquitectura hibrida: la traza de operadores menciona capas `linear_attn` (atencion lineal) junto con capas `mlp` y proyecciones densas, y el stack de servicio integra `MambaRadixCache`, lo que apunta a un diseno que combina mecanismos de atencion lineal tipo Mamba con capas transformer convencionales. El checkpoint cuantizado expone 52 capas interiores en NVFP4 y una capa de vocabulario; la tokenizacion es BPE de la familia Qwen3.5.

El repositorio no documenta el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO). Lo que si documenta es el pipeline de cuantizacion post-entrenamiento: conversion a FP8 con ModelOpt (GEMM per-tensor) y a NVFP4 con el cuantizador de FlashInfer y GEMM de CUTLASS. La innovacion tecnica destacable es el analisis de invariancia de batch: los operadores cuantizados (FP8 y NVFP4) resultan 100,00% bit-exactos e invariantes al batch (`max_abs = 0.000000` en prefill `M = 231, 468, 1404` y decode `M = 1, 2, 8`), pero las proyecciones BF16 no cuantizadas introducen varianza a partir de `layers.0.linear_attn.in_proj_ba` (`[M, 5120] -> [M, 96]`, `max_abs = 0.03125`, `mean_abs = 0.00192`). Una perturbacion de 1 ULP en BF16 (`rel_rms = 0.00133`) que entra en `layers.4.mlp` hace que el 0,180% de las activaciones de `fp4_quantize` crucen un escalon discreto E2M1, amplificando la diferencia relativa 40,70x en una MLP NVFP4 frente a 4,14x en BF16.

## Capacidades

- Extraccion estructurada (structured extraction): el caso de uso central documentado, con suites de seleccion de 51 campos y suites held-out de 79 campos, incluyendo campos de tipo `estimate`/`forecast`.
- Procesamiento multimodal: la etiqueta `multimodal` figura en la model card del stack.
- Generacion de texto y razonamiento: heredado del modelo base `Cloudflare/clairic`; no se detallan capacidades especificas adicionales.
- Servicio concurrente: soporte de batching concurrente (`C > 1`) con `--max-running-requests 48`, `--chunked-prefill-size 16384` y pool de slots aislado en el frontend.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Extraccion estructurada de facturas: el stack esta calibrado y validado sobre cargas de facturas mixtas con campos de inventario, importes y previsiones; con el checkpoint FP8 alcanza 51/51 campos de la suite de seleccion y 79/79 campos held-out dentro de tolerancia, con los 11 campos `estimate`/`forecast` a menos del 1,86% de la referencia BF16.
- Servicio concurrente de extraccion en produccion: con el checkpoint FP8 y los valores por defecto del CLI se obtienen 1,318 req/s (8,40 campos/s, 5,87x la referencia) a concurrencia `C = 8`, manteniendo `MambaRadixCache` y CUDA graphs, lo que lo hace adecuado para pipelines de ingestion documental de alto volumen.
- Despliegue en VRAM limitada: el checkpoint NVFP4 reduce el backbone a 20,85 GiB (frente a 51,75 GiB en BF16), permitiendo servir el modelo en una unica RTX PRO 6000 con margen para cache KV y overhead del motor.
- Evaluacion y benchmarking de kernels: el repositorio incluye microbenchmarks de kernels Triton SM120, barridos de concurrencia con `N = 32` y 3 repeticiones, y tablas de calibracion de 8 y 12 casos, util para equipos que validen cuantizacion sobre Blackwell.
- Validacion de determinismo en inferencia: el modo `--enable-deterministic-inference --linear-attn-prefill-backend triton` permite colapsar la varianza de batch a un unico estado float bit-identico, util para auditoria de respuestas en entornos regulados.
- Reproduccion de resultados frente a BF16: los arneses de benchmark permiten comparar fidelidad de campos y deriva de confianza (mediana a 3 ejecuciones de 0,0064-0,0125 en FP8 y 0,0338-0,0577 en NVFP4) antes de adoptar una cuantizacion en produccion.

## Benchmarks y rendimiento

Los datos publicados comparan los checkpoints cuantizados contra la referencia BF16 sobre la suite de seleccion (51 campos) y la suite held-out disjunta (79 campos), con 3 repeticiones y `N = 32` peticiones por nivel de concurrencia.

| Metrica | FP8 (`clairic-27b-fp8-sm120`) | NVFP4 (`clairic-27b-nvfp4-sm120`) | Referencia BF16 |
|---|---|---|---|
| Tamano backbone | 28,75 GiB (1,80x menor) | 20,85 GiB (2,48x menor) | 51,75 GiB |
| Tamano total | 29,02 GiB | 21,12 GiB | 52,02 GiB |
| Suite de seleccion (51 campos) | 51/51 | 50/51 | 51/51 |
| Suite held-out (79 campos) | 79/79 | 76/79 | 79/79 |
| Precision ground-truth (12 casos) | no disponible | 69/71 (97,2%) | no disponible |
| Throughput a `C = 8` | 1,318 req/s (8,40 campos/s, 5,87x) | 1,768 req/s (11,27 campos/s, 7,87x) | referencia |
| Throughput HTTP FastAPI a `C = 8` | no disponible | 1,748 req/s (11,14 campos/s, 7,78x) | no disponible |
| Deriva de confianza (mediana 3 ejecuciones) | 0,0064-0,0125 | 0,0338-0,0577 (max 0,6860-0,7974) | 0 |
| Fallos en bucle de estres `C = 2` | 0/30 (0,0%) | no disponible (flips del 23-31% en facturas multi-item especificas) | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 29,02 GiB totales con FP8 y 21,12 GiB totales con NVFP4, sobre una GPU con 95,03 GiB visibles; el motor reserva `--mem-fraction-static 0.80` y `--max-mamba-cache-size 180`.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell Server Edition (`sm_120`, 188 SMs, GDDR7). Los kernels Triton y los parches de SGLang estan especificamente dirigidos a esta arquitectura.
- Cabe en GPU consumer: no disponible; el stack esta calibrado para Blackwell `sm_120` de gama profesional/servidor, no se documenta soporte en RTX 4090 u otras consumer.
- Opciones de despliegue: SGLang `v0.5.23` con el parche `patches/sglang-v0.5.23-clairic-sm120.patch`; imagen de referencia `lmsysorg/sglang:v0.5.23-cu130`; frontend FastAPI para servicio HTTP; variables de control `CLAIRIC_FUSED_SAMPLER=0`, `disable_radix_cache=True`, `disable_prefill_cuda_graph=True`.
- Latencia y throughput estimados: 1,318 req/s (FP8) y 1,768 req/s (NVFP4) a `C = 8`; 1,748 req/s sobre HTTP con NVFP4. No se publican latencias p50/p99.

## Comparativa con modelos similares

La informacion disponible no permite comparar con modelos externos de la misma categoria; la comparacion publicada es interna entre las dos cuantizaciones del mismo backbone.

| Variante | Parametros | Contexto | Throughput `C = 8` | Suite seleccion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `clairic-27b-fp8-sm120` | aprox. 27B | no disponible | 1,318 req/s | 51/51 | apache-2.0 | Hugging Face |
| `clairic-27b-nvfp4-sm120` | aprox. 27B | no disponible | 1,768 req/s | 50/51 | apache-2.0 | Hugging Face |
| `Cloudflare/clairic` (BF16) | aprox. 27B | no disponible | referencia | 51/51 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sensibilidad a batching concurrente en NVFP4: bajo `C > 1` el checkpoint NVFP4 invierte respuestas limite en aproximadamente el 0,4% de respuestas en cargas de facturas mixtas y hasta el 23-31% bajo co-batching dirigido a `C = 2` en facturas multi-item que empiezan por "Folders; Desk lamps".
- Causa raiz no atribuible al stack: revertir el parche y desactivar los hooks reproduce log-probabilidades identicas a 8 decimales y los mismos flips, confirmando que los kernels Triton, los hooks de `Sampler`/`LogitsProcessor`, `MambaRadixCache` y los bitmasks de `xgrammar` no causan la deriva.
- Amplificacion de cuantizacion: la no invariancia de batch entra por proyecciones BF16 no cuantizadas; una perturbacion de 1 ULP puede amplificarse 40,70x en una MLP NVFP4 frente a 4,14x en BF16, desplazando logits de vocabulario hasta 3,33 nats (`mean_abs = 0,418`) entre `B = 1` y `B = 6`.
- Recomendacion para produccion concurrente: usar el checkpoint FP8, que evita la amplificacion de escalon E2M1 y logro 0/30 fallos en el mismo bucle de estres `C = 2`.
- Deriva de confianza mayor en NVFP4: mediana a 3 ejecuciones de 0,0338-0,0577 y maximo de 0,6860-0,7974, frente a 0,0064-0,0125 en FP8.
- El modo determinista (`--enable-deterministic-inference --linear-attn-prefill-backend triton`) elimina la varianza de batch pero desactiva `RadixCache` sobre atencion FlashInfer y revela que el checkpoint NVFP4 predice mal de forma determinista 3 de 12 facturas "Folders; Desk lamps" incluso con `B = 1`.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion general: no disponible en la informacion proporcionada; la validacion publicada se limita a extraccion estructurada.
- Limitaciones de contexto e idioma: no disponible en la informacion proporcionada.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero la licencia del modelo base `Cloudflare/clairic` no se detalla en la informacion disponible y debe verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su validacion se limita a una unica GPU y a cargas de extraccion estructurada.

## Enlaces

- Repositorio del stack: https://huggingface.co/geudrik/clairic-sm120-serve
- Informe tecnico completo: https://huggingface.co/geudrik/clairic-sm120-serve/blob/main/ENGINEERING_REPORT.md
- Checkpoint FP8: https://huggingface.co/geudrik/clairic-27b-fp8-sm120
- Checkpoint NVFP4: https://huggingface.co/geudrik/clairic-27b-nvfp4-sm120
- Modelo base: https://huggingface.co/Cloudflare/clairic
- Parche SGLang: patches/sglang-v0.5.23-clairic-sm120.patch (dentro del repositorio del stack)
