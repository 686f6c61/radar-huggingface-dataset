# Jugan1996/Qwen3.5-9B-WarpBit-H4

## Resumen

Qwen3.5-9B-WarpBit-H4 es una cuantizacion de 4 bits del modelo Qwen/Qwen3.5-9B publicada por el usuario Jugan1996 usando la tecnologia WarpBit v0.6 en su variante H4-Chirp. Se trata de un checkpoint de inferencia (no de un modelo nuevo entrenado) que reduce el peso en GPU de aproximadamente 18,0 GiB en BF16 a 4,30 GiB, una compresion de 4,19x, sin emplear datos de calibracion ni destilacion. El autor declara que el proceso es 100% data-free: cada proyeccion lineal se pre-rota con F2-Chirp (H_128 D_F2 H_128) y se cuantiza a INT4 simetrico por grupos de 128 en tiles de Tensor Core.

El checkpoint esta pensado para despliegue de alta concurrencia en GPUs de consumo: segun la model card, en una unica RTX 3060 de 12 GB con vLLM 0.34+ alcanza hasta 415,67 tok/s en decodificacion concurrente (contexto de 1K, batch 16) y deja unos 7,7 GiB libres para cache KV. El repo ocupa 9,2 GB en disco y la libreria declarada es vLLM, con soporte adicional de ROCm/HIP mediante compilacion single-source del runtime WarpBit.

La relevancia practica es que permite ejecutar un modelo de ~9B parametros en GPUs de 8-12 GB con throughput agregado alto, algo que el modelo base en BF16 no permite (OOM en 12 GB). Es importante senalar que el runtime WarpBit se distribuye bajo AGPL-3.0 con licencia comercial separada, aunque los pesos del checkpoint declaran Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-9B, con 24 de 32 capas de tipo GDN (O(1) segun la model card) |
| Parametros totales | ~9B (heredados del modelo base Qwen/Qwen3.5-9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el autor reporta 79.133 tokens de KV en 4K disponibles en 12 GB y extension con WarpInf-F2 hasta 1.390.976 tokens GPU-resident |
| Tipos de cuantizacion | INT4 simetrico group-128 (4,125 b/w efectivos, H4-Chirp); KV cache opcional a 2 bits con WarpInf-F2 |
| Idiomas soportados | en, zh (segun metadatos de la model card) |
| Licencia | apache-2.0 (pesos); runtime WarpBit AGPL-3.0 / comercial |
| Formato de pesos | no disponible explicitamente; libreria vllm, repo de 9,2 GB |

## Arquitectura y entrenamiento

El checkpoint no es un modelo entrenado desde cero: es una cuantizacion post-entrenamiento del modelo base Qwen/Qwen3.5-9B. Segun la model card, cada proyeccion lineal se pre-rota con una transformacion F2-Chirp (H_128 D_F2 H_128, ejecutada en ~3,5 microsegundos mediante un kernel CUDA register-only sin SMEM) y se cuantiza con INT4 simetrico group-128 optimizado por MSE en tiles Warp-Major para Tensor Core. El proceso es 100% data-free: no hay GPTQ, no hay dataset de calibracion y no hay destilacion posterior.

La model card menciona que 24 de las 32 capas del modelo base son GDN (O(1)), lo que reduce el coste de atencion en contextos largos. El runtime incluye ademas WarpInf-F2, un motor de contexto extendido con compresion KV de 2 bits (Max-Lloyd) que reduce el KV de 1M tokens de 32,0 GiB FP16 a 4,50 GiB, con extension opcional a NVMe via os.pread. No se proporcionan datos sobre el dataset de entrenamiento original del modelo base ni sobre si hubo RLHF o DPO, ya que esa informacion pertenece a Qwen y no aparece en la model card.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y matematicas: el autor reporta 92,0% en GSM8K (n=25) y 96,0% en ARC-Challenge (n=50).
- Generacion de codigo Python: 90,0% pass@1 en una suite de tests unitarios con exec() real (n=10).
- Comprension lectora y QA booleano: 92,0% en BoolQ (n=50) y 98,0% en ARC-Easy (n=50).
- Decodificacion concurrente de alto throughput en vLLM con CUDA Graphs y chunked decode (m <= 32).
- Contexto extendido mediante WarpInf-F2: 1.390.976 tokens GPU-resident en 6,5 GiB libres, con extension a NVMe (10M+ tokens) y recuperacion NIAH 5/5 a 1M tokens segun el autor.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Despliegue en GPU de consumo: ejecutar un modelo de ~9B en una RTX 3060 de 12 GB o similar (8-12 GB) gracias a los 4,30 GiB de pesos, dejando espacio para cache KV y batching.
- Servicio de chat de alta concurrencia: con 415,67 tok/s agregados a batch 16 y contexto 1K, es adecuado para endpoints de atencion al cliente o asistentes con muchos usuarios simultaneos en hardware modesto.
- Procesamiento de documentos largos: el soporte de WarpInf-F2 con 1,39M tokens GPU-resident permite resumir o consultar corpus extensos sin salir de VRAM, con extension a NVMe para casos mayores.
- Generacion de codigo en pipelines: el 90% pass@1 en Python y la integracion con vLLM permiten usarlo como generador en tareas de autocompletado o sintesis de tests en CI/CD.
- Razonamiento matematico y QA: el 92% en GSM8K y 96% en ARC-Challenge lo hacen util para tutoria automatica o resolucion de problemas en ingles y chino.
- Evaluacion de cuantizacion: como referencia reproducible de cuantizacion data-free (sin calibracion) para comparar tecnicas de compresion de pesos en modelos de ~9B.
- Prototipado en AMD ROCm: el mismo checkpoint corre en RX 7900 XTX / W7900D y RX 9070 XT mediante el build HIP del runtime, util para entornos sin NVIDIA.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (zero-shot, plantilla de chat oficial de Qwen, splits oficiales de test):

| Benchmark | Resultado | Protocolo |
|---|---|---|
| WikiText-2 Test PPL | 9,6035 | wikitext-2-raw-v1 test Parquet (32 x 512 = 16.352 tokens) |
| ARC-Easy | 98,0% (49/50) | test oficial, n=50 |
| ARC-Challenge | 96,0% (48/50) | test oficial, n=50 |
| BoolQ | 92,0% (46/50) | validacion oficial, n=50 |
| GSM8K | 92,0% (23/25) | test main oficial, n=25 |
| Python pass@1 | 90,0% (9/10) | suite de tests con exec() real |

Throughput medido en una RTX 3060 12 GB con vLLM 0.34+:

| Contexto | B=1 | B=2 | B=4 | B=8 | B=16 |
|---|---|---|---|---|---|
| 1024 tokens | 67,77 tok/s | 128,39 tok/s | 226,00 tok/s | 383,66 tok/s | 415,67 tok/s |
| 4096 tokens | 66,18 tok/s | 117,29 tok/s | 207,37 tok/s | 269,77 tok/s | no disponible |

Nota: las muestras de evaluacion son muy pequenas (n=10 a n=50) y la PPL de WikiText-2 usa un protocolo no estandar (16.352 tokens, contexto 512), por lo que los resultados deben interpretarse con cautela.

## Requisitos de hardware

- VRAM para pesos: 4,30 GiB en GPU (INT4 H4-Chirp); el repo en disco ocupa 9,2 GB.
- VRAM total recomendada: 8-12 GB para inferencia con cache KV; el autor reporta ~7,7 GiB libres en una tarjeta de 12 GB y 79.133 tokens KV en 4K.
- GPUs NVIDIA soportadas: sm_80, sm_86, sm_89, sm_90 (Ampere, Ada, Hopper) y sm_120 (Blackwell) segun la model card.
- GPUs AMD ROCm/HIP: RX 7900 XTX y W7900D 48 GB (gfx1100), RX 9070 XT (gfx1201).
- GPU de consumo: si, cabe en RTX 3060 12 GB y en tarjetas de 8 GB o mas con margen reducido para KV.
- Despliegue: vLLM >= 0.34 (libreria declarada), con CUDA Graphs; build HIP para ROCm.
- Latencia y throughput: 67,77 tok/s a B=1 y 415,67 tok/s a B=16 en contexto 1K; 66,18 tok/s a B=1 en contexto 4K.
- Contexto extendido: WarpInf-F2 requiere ~6,5 GiB libres en GPU para 1,39M tokens y usa NVMe como Tier-2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-WarpBit-H4 | ~9B | no disponible (base); 1,39M con WarpInf-F2 | INT4 H4-Chirp, 4,30 GiB | Apache-2.0 (pesos) / AGPL-3.0 (runtime) | Hugging Face, ModelScope |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | BF16, ~18,0 GiB | Apache-2.0 | Hugging Face |
| Otras cuantizaciones INT4 de Qwen3.5-9B (GPTQ, AWQ) | ~9B | no disponible | INT4 con calibracion | Apache-2.0 (segun el modelo base) | no disponible en la informacion |

No se dispone de datos de benchmarks de las alternativas en la informacion proporcionada, por lo que no es posible comparar rendimiento numerico entre ellas.

## Limitaciones y advertencias

- Las evaluaciones del autor usan muestras muy pequenas (n=10 a n=50) y una PPL de WikiText-2 con protocolo no estandar; los porcentajes no son directamente comparables con evaluaciones estandar de la literatura.
- El runtime WarpBit esta bajo AGPL-3.0 con licencia comercial separada; el uso en produccion comercial del runtime puede requerir licencia adicional aunque los pesos sean Apache-2.0.
- El checkpoint depende de vLLM >= 0.34 y de kernels CUDA/HIP especificos de WarpBit; no es un GGUF generico y no se indica compatibilidad con llama.cpp u Ollama.
- La cuantizacion es data-free (sin calibracion), lo que puede degradar tareas sensibles a precision frente a cuantizaciones calibradas; no se reportan comparativas contra el modelo base en BF16.
- Idiomas limitados a ingles y chino segun los metadatos; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente al modelo base; no se reportan mitigaciones especificas.
- El soporte de tool calling, agentes y modo thinking no esta documentado en la model card.
- El modelo base Qwen3.5-9B y su arquitectura GDN se describen solo parcialmente; no se detallan sesgos conocidos ni datos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/Qwen3.5-9B-WarpBit-H4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Licencia comercial WarpBit: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- Telemetria v0.6: https://github.com/Lishu-Technologies/WarpBit/blob/main/results/v0.6/README.md
- Documentacion de hardware: https://github.com/Lishu-Technologies/WarpBit/blob/main/docs/HARDWARE.md
- Espejo en ModelScope: https://modelscope.cn/models/jugan96/Qwen3.5-9B-WarpBit-H4
