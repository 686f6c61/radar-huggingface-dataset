# Grawnch/Qwen4-35B-A3B-2.95bpw-Weave

## Resumen

Qwen4-35B-A3B-2.95bpw-Weave es una cuantizacion de 2.950 bits por peso (bpw) del modelo multimodal Qwen4-35B-A3B de Qwen, publicada por el usuario Grawnch bajo el formato propietario Weave WV-v8.0. El objetivo es comprimir un modelo MoE de 56.82B parametros totales (incluyendo una tabla PLE de 20.5B y una torre de vision de 27 bloques) hasta un tamano que quepa integramente en una GPU de consumo de 16 GB de VRAM, con un pico medido de 14.77 GiB en CUDA.

La cuantizacion emplea QTIP-V2 con formato V2_IRW8x4_S2 (L=16, bits mixtos 2B5..3B5) para los expertos enrutados del MoE, mantiene el nucleo denso (capas GDN/QSA, expertos compartidos y lm_head) en SWZ8 a 8.5 bpw, conserva los embeddings en BF16 sin perdida y usa SWZ8 para la torre de vision. Incluye un drafter DFlash2 en SWZ4 para decodificacion especulativa y tablas PLE con mmap zero-copy desde disco.

Su relevancia radica en que demuestra que un modelo MoE multimodal de mas de 56B parametros puede ejecutarse a 254 tok/s en una GPU Blackwell de 16 GB, con una divergencia KL de 0.07025 frente a los logits BF16 nativos en 81,864 posiciones evaluadas, superando a cuantizaciones anteriores de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con capas GDN/QSA, torre de vision de 27 bloques y tabla PLE |
| Parametros totales | 56.82B (incluye 20.5B de tabla PLE) |
| Parametros activos | 3B (top-8 sobre 256 expertos en 40 capas) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QTIP-V2 V2_IRW8x4_S2 (2.950 bpw en MoE), SWZ8 (8.5 bpw en nucleo denso y vision), SWZ4 (drafter), BF16 (embeddings), ple_q8_0 / ple_amax_lut4 (tablas PLE) |
| Idiomas soportados | no disponible (evaluado en ingles, chino, japones, aleman, espanol y frances) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (42 shards, 14.71 GiB en disco) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE multimodal con 40 capas que combinan GDN y QSA, 256 expertos enrutados con top-8 y expertos compartidos, ademas de una torre de vision de 27 bloques. La tabla PLE (Per-Layer Embedding) aporta 20.5B parametros adicionales que se almacenan fuera de la VRAM y se acceden via mmap zero-copy desde disco.

La cuantizacion WV-v8.0 aplica QTIP-V2 con formato V2_IRW8x4_S2 (L=16, bits mixtos 2B5..3B5) y un pulido R1 sobre los expertos enrutados, mientras que el nucleo denso (capas GDN/QSA, expertos compartidos y lm_head) se mantiene en SWZ8 a 8.5 bpw. Los embeddings se conservan en BF16 sin perdida. El drafter DFlash2 en SWZ4 (b_draft=8) permite decodificacion especulativa con paridad exacta 96/96. La evaluacion se realizo contra logits BF16 nativos en 81,864 posiciones sin solapamiento de 12-gramas con la calibracion.

## Capacidades

- Generacion de texto y razonamiento multimodal (pipeline image-text-to-text).
- Procesamiento de imagenes mediante torre de vision de 27 bloques (SWZ8, verificada en VQA).
- Generacion de codigo en Python, Rust, C++, TypeScript, SQL y Go (evaluada con KLD entre 0.021 y 0.057).
- Razonamiento matematico (KLD 0.05608 en Math Held-Out, Top-1 93.73%).
- Soporte de tool calling y salida JSON (evaluado con KLD 0.08899, Top-1 94.40%).
- Capacidades multilingues: chino, japones, aleman, espanol y frances evaluados.
- Decodificacion especulativa mediante drafter DFlash2 integrado.
- Ejecucion en CUDA (Blackwell sm120), Vulkan 1.3, CPU (AVX-512 VBMI2+VNNI) y Metal.

## Casos de uso

- Asistente multimodal en GPU de consumo: el modelo cabe en 14.77 GiB de VRAM con n_cold_in_ram=0, lo que permite desplegar un MoE de 56.82B en tarjetas de 16 GB para tareas de imagen-texto en local.
- Generacion de codigo en produccion: con KLD 0.05144 en Python y 95.26% Top-1, es adecuado para autocompletado y generacion de codigo en pipelines de CI/CD con tool calling.
- Atencion al cliente multimodal: la torre de vision y el soporte de tool calling permiten gestionar conversaciones que incluyan imagenes y llamadas a funciones.
- Razonamiento matematico asistido: con 93.73% Top-1 en Math Held-Out, sirve para tutoria y resolucion de problemas paso a paso.
- Procesamiento de documentos con imagenes: el pipeline image-text-to-text permite extraer informacion de capturas, formularios y diagramas.
- Despliegue en servidores sin GPU: la ejecucion en CPU pura a 44.75 tok/s (EPYC 9654, 48 cores) habilita inferencia en entornos sin acelerador.
- Evaluacion de cuantizaciones: las metricas KLD por dominio permiten comparar tiers (12GB, 16GB, ULTRA) para elegir el equilibrio calidad/memoria.

## Benchmarks y rendimiento

Evaluacion de cuantizacion (KLD frente a logits BF16 nativos, 81,864 posiciones):

| Dominio | Posiciones | KLD | PPL | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|
| WikiText-2 Test | 16,376 | 0.07958 | 6.4173 | 89.21% | 99.35% |
| C4 Validation | 16,376 | 0.05201 | 11.0194 | 89.74% | 99.54% |
| Math Held-Out | 8,184 | 0.05608 | 2.0178 | 93.73% | 99.85% |
| Code Held-Out (Python) | 8,184 | 0.05144 | 1.9413 | 95.26% | 99.68% |
| 4-Domain Blind Micro Mean | 49,120 | 0.06179 | 5.1928 | 91.15% | 99.55% |
| Chinese Prose (zh) | 8,188 | 0.14089 | 10.9071 | 84.21% | 98.62% |
| Multilingual Prose (JA/DE/ES/FR) | 8,188 | 0.08846 | 7.3819 | 88.30% | 99.29% |
| Rust Code | 4,092 | 0.05747 | 3.1155 | 92.86% | 99.63% |
| C++ Code | 4,092 | 0.03710 | 2.4963 | 95.21% | 99.73% |
| TypeScript / SQL / Go | 4,092 | 0.02123 | 1.9189 | 96.68% | 99.88% |
| JSON / Tool-Call | 4,092 | 0.08899 | 1.7352 | 94.40% | 99.02% |
| 6-Domain OOD Micro Mean | 32,744 | 0.08295 | 4.4998 | 90.52% | 99.26% |
| ALL-10 Combined Micro Mean | 81,864 | 0.07025 | — | — | — |

Rendimiento medido:

| Backend | Hardware | Raw B=1 | DFlash2 | Prefill PF-512 | Prefill PF-2048 |
|---|---|---:|---:|---:|---:|
| CUDA | RTX PRO 6000 (Blackwell) | 254.0-254.6 tok/s | 775.3-813.9 tok/s | 16,440-16,570 tok/s | 29,126-29,356 tok/s |
| Vulkan 1.3 | RTX 6000 Ada | 122.1 tok/s | 150.0 tok/s | 2,346 tok/s | 3,872 tok/s |
| CPU | 48c EPYC 9654 AVX-512 | 44.75 tok/s | no disponible | 177.3 tok/s | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM pico en CUDA: 14.77 GiB con n_cold_in_ram=0 (--vram-budget-gb 15).
- VRAM pico en Vulkan: 14.20-14.79 GiB.
- GPU recomendadas: RTX PRO 6000 (Blackwell sm120) para maximo rendimiento; RTX 6000 Ada via Vulkan; cualquier GPU de 16 GB o mas.
- Cabe en GPU de consumo de 16 GB; no cabe en GPUs de 12 GB sin usar el tier 2.10bpw.
- Tablas PLE: 10.73 GiB (ple_amax_lut4) o 20.27 GiB (ple_q8_0) en disco con mmap zero-copy, sin consumo de VRAM.
- Opciones de despliegue: runtime wv_runtime >= v1.5.33 con backends CUDA, Vulkan, CPU y Metal; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de rendimiento (254 tok/s raw y 775-814 tok/s con DFlash2 en Blackwell).

## Comparativa con modelos similares

| Modelo | BPW MoE | VRAM CUDA | ALL-10 KLD | OOD-6 KLD | Licencia |
|---|---:|---:|---:|---:|---|
| Qwen4-35B-A3B-2.10bpw-Weave (12GB) | 2.096 | 10.91 GiB | 0.15150 | 0.18187 | Apache 2.0 |
| Qwen4-35B-A3B-2.95bpw-Weave (16GB) | 2.950 | 14.77 GiB | 0.07025 | 0.08295 | Apache 2.0 |
| Qwen4-35B-A3B-3.95bpw-WV8-Weave (ULTRA) | 3.951 | 20.09 GiB | 0.03836 | 0.04271 | Apache 2.0 |

Frente a WV-v6.6 2.87bpw, la version 2.95bpw reduce el ALL-10 KLD un 49.3% (0.07025 frente a 0.13868) y supera al WV-v6.6 Ultra de 24 GB en OOD-6 (0.08295 frente a 0.09595) con solo 14.77 GiB de VRAM.

## Limitaciones y advertencias

- La cuantizacion a 2.95 bpw introduce divergencia frente al modelo BF16 nativo; el KLD es especialmente alto en chino (0.14089) y en JSON/tool-call (0.08899).
- Requiere un runtime propietario (wv_runtime >= v1.5.33) con libreria custom; no es compatible con vLLM, llama.cpp ni Ollama segun la informacion disponible.
- Las tablas PLE (10.73 o 20.27 GiB) deben residir en disco con mmap; el rendimiento depende del almacenamiento.
- La torre de vision es opcional (--no-vision) y se carga de forma lazy; sin ella se pierden capacidades multimodales.
- La evaluacion se limita a KLD y perplejidad; no hay benchmarks estandar publicados que permitan comparar directamente con otros modelos.
- El modelo base Qwen4-35B-A3B no detalla composicion del dataset ni proceso de RLHF/DPO en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el runtime y formato Weave son desarrollos del autor sin documentacion publica de soporte.
- No se han publicado datos sobre sesgos, alucinacion o longitud de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/Grawnch/Qwen4-35B-A3B-2.95bpw-Weave
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tier 12GB: https://huggingface.co/Grawnch/Qwen4-35B-A3B-2.10bpw-Weave
- Tier ULTRA: https://huggingface.co/Grawnch/Qwen4-35B-A3B-3.95bpw-WV8-Weave
