# Grawnch/Qwen3.8-Flash-Next-2.94bpw-Weave

## Resumen

Qwen3.8-Flash-Next-2.94bpw-Weave es una cuantización extrema del modelo Qwen/Qwen3.8-Flash-Next (180B parámetros totales, arquitectura MoE con 512 expertos enrutados + 1 compartido, 48 capas híbridas GDN/QSA y 4-stream mHC), publicada por el usuario Grawnch bajo licencia Apache 2.0. El modelo emplea la técnica propietaria "WV-v6.3" con co-destilación global E2E de etapa 3 para comprimir los pesos BF16 originales hasta 2,94 bits por peso (bpw), reduciendo el peso en GPU a 50,17 GB y el total del repositorio a 78,97 GB (incluyendo un N-Gram PLE Q4_0 de 28,80 GB y un drafter especulativo DFlash2 autocontenido).

La relevancia de esta ficha radica en que permite ejecutar un modelo de 180B parámetros en una GPU de 96 GB (RTX PRO 6000 Blackwell, sm_120a) con decodificación especulativa DFlash2, alcanzando 317,19 tok/s en modo B=1 (frente a 119,23 tok/s sin especulación) y 967,45 tok/s agregados en B=16. El modelo está orientado a text-generation, conversación, tool calling y razonamiento multilingüe, y requiere el runtime propietario `wv_runtime` (wv-serve) en lugar de stacks estándar como llama.cpp o vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida GDN/QSA (48 capas, 512 expertos enrutados + 1 compartido, 4-stream mHC) |
| Parametros totales | 180B (modelo base Qwen3.8-Flash-Next) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (max-seq configurado en ejemplo de ejecución; needle recall verificado a 16,7K) |
| Tipos de cuantizacion | WV-v6.3 a 2,94 bpw (4D VQ-4096 hot experts, 4-Coset VQ8 cold experts, Top-24 SVD, PQ-1 lm_head BF16); PLE en Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con runtime propietario wv_runtime) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next presenta una arquitectura MoE híbrida con 48 capas que alternan mecanismos GDN (Gated Delta Network) y QSA, 512 expertos enrutados más un experto compartido y un esquema 4-stream mHC. La cuantización WV-v6.3 se construye desde pesos BF16 puros aplicando VQ-4096 de 4 dimensiones a los expertos "hot", VQ8 de 4 cosets a los expertos "cold", preludio L00..L07 con al menos 3,00 bpw, descomposición SVD Top-24 y un lm_head en BF16 con PQ-1. Sobre esa base se aplica una co-destilación global E2E de etapa 3 durante 1,00 época con 524K tokens frente al profesor BF16 puro, sin añadir overhead adicional.

El resultado es una compresión a 2,94 bpw que, según el autor, mejora la fidelidad frente a la cuantización post-entrenamiento pura (PTQ): la divergencia KL en All_Val_16384 baja de 0,121953 a 0,116815 (-4,21%) y la perplejidad pasa de 2,9470 a 2,8633, ligeramente por debajo del BF16 de referencia (2,8962). El paquete incluye además un drafter especulativo DFlash2 autocontenido que habilita decodificación especulativa con paridad greedy 96/96.

## Capacidades

- Generación de texto conversacional en modo multi-turno con contexto de hasta 32K tokens.
- Razonamiento matemático y generación de código (evaluado en SelfGen_MathCode con 94,94% de Top-1 agreement frente a BF16).
- Soporte de tool calling y function calling, heredado del modelo base Qwen3.8-Flash-Next.
- Razonamiento multi-paso y uso en agentes, con modo "thinking" del modelo base (etiquetas think) y un guard de colapso Type-A activado por defecto en wv-serve.
- Decodificación especulativa DFlash2 integrada, con throughput de hasta 429,6 tok/s en matemáticas y 416,6 tok/s en secuencias de 512 tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Prefill acelerado con Tensor Cores: 5.706 tok/s a 2K, 6.991 tok/s a 8K, 6.601 tok/s a 16,7K y 6.930 tok/s a 32K.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 32K tokens y un guard de colapso think por defecto en wv-serve, lo que reduce el riesgo de bucles de razonamiento en producción.
- Generación de código en pipelines de CI/CD: con tool calling y 260,4 tok/s en modo especulativo para código, puede integrarse en revisión de PRs, generación de tests o parches automáticos.
- Razonamiento matemático de alta precisión: los 429,6 tok/s en tareas matemáticas con DFlash2 y el 94,94% de Top-1 agreement en SelfGen_MathCode lo hacen adecuado para tutores o validadores de demostraciones.
- Despliegue en GPU consumer de gama alta: el modo híbrido DMA simulado en RTX 5090 32 GiB alcanza 149,7 tok/s en matemáticas y 122,1 tok/s en código con un 86,2% de hit ratio, lo que permite ejecutar el modelo en estaciones de trabajo con 32 GB de VRAM.
- Servicio batch de alto rendimiento: el bucle C++ especulativo en B=16 rinde 967,45 tok/s agregados (B=8: 598,7; B=4: 588,1; B=2: 477,4), adecuado para APIs de generación masiva.
- Análisis de documentos largos: el needle recall 3/3 PASS a 16,7K tokens y el prefill de 6.930 tok/s a 32K permiten resumir y consultar contratos, informes o bases de código extensas.
- Generación de JSON estructurado: 352,2 tok/s en modo especulativo para JSON, útil en extracción de datos y pipelines de integración con APIs.

## Benchmarks y rendimiento

| Metrica (16.376 tokens no vistos vs BF16 puro) | WV-v6.3 2,94 bpw + E2E | WV-v6.3 2,94 bpw PTQ |
|---|---:|---:|
| Tamano (GPU / total con PLE) | 50,17 GB / 78,97 GB (+0 B) | 50,17 GB / 78,97 GB |
| Blind All_Val_16384 KLD | 0,116815 (-4,21%) | 0,121953 |
| Blind All_Val_16384 PPL (BF16 = 2,8962) | 2,8633 (dPPL = -0,0329) | 2,9470 (+0,0509) |
| Top-1 Token Agreement | 91,00% | 90,70% |
| WT2_2048 KLD / PPL (BF16 = 2,1310) | 0,188910 / 2,1396 (dPPL = +0,0087) | — |
| External_HeldOut KLD / dPPL | 0,071088 / -0,3154 | — |
| SelfGen_MathCode KLD / Top-1 | 0,018350 / 94,94% | — |

| Rendimiento en RTX PRO 6000 96GB (sm_120a) | Medido (v22.9.0) |
|---|---:|
| Greedy Parity (96 pasos) | 96/96 PASS |
| Plain B=1 CUDA Graph Decode | 119,23 tok/s (53,78 GiB VRAM residente) |
| B=1 DFlash2 Greedy Speculative Decode | 317,19 tok/s medio (Math 429,6; 512-tok 416,6; JSON 352,2; Code 260,4; Prose 226,6) |
| Batched C++ Spec Loop (B=16) | 967,45 tok/s agregados (B=8 598,7; B=4 588,1; B=2 477,4) |
| TC-Prefill (2K / 8K / 16,7K / 32K) | 5.706 / 6.991 / 6.601 / 6.930 tok/s |
| 16,7K Long-Context Needle Recall | 3/3 PASS |
| RTX 5090 32 GiB Hybrid DMA simulado (86,2% hit) | Math 149,7 / Code 122,1 / Prose 120,8 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 53,78 GiB residentes en GPU para el modo B=1 con CUDA Graph; el repositorio completo ocupa 78,97 GB, de los cuales 50,17 GB son pesos en GPU y 28,80 GB corresponden al N-Gram PLE Q4_0.
- GPU recomendadas: RTX PRO 6000 96 GB (sm_120a) para el rendimiento medido; RTX 5090 32 GiB funciona en modo híbrido DMA simulado con 86,2% de hit ratio y 120-150 tok/s.
- Compatibilidad: NVIDIA sm_70 y sm_75..sm_120a en Linux y Windows, según el runtime wv_runtime v1.5.24.
- Opciones de despliegue: exclusivamente `wv-serve` (runtime propietario `Grawnch/wv-runtime-binaries`) con soporte de DFlash2, prefix caching y guard de colapso think. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 119,23 tok/s en B=1 sin especulación; 317,19 tok/s con DFlash2 en B=1; 967,45 tok/s agregados en B=16; prefill entre 5.706 y 6.991 tok/s según longitud.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-2.94bpw-Weave | 180B (MoE) | 32K | 2,94 bpw WV-v6.3 | apache-2.0 | wv_runtime (propietario) |
| Qwen/Qwen3.8-Flash-Next (BF16) | 180B (MoE) | no disponible | BF16 | apache-2.0 | vLLM, TGI, etc. |
| no disponible | — | — | — | — | — |

No se dispone de datos de otros modelos comparables en la información proporcionada. La comparación principal es frente al propio modelo base BF16, del que esta cuantización se separa en 0,0329 puntos de perplejidad en All_Val_16384 y mantiene un 91,00% de Top-1 agreement.

## Limitaciones y advertencias

- Requiere el runtime propietario `wv_runtime` (wv-serve); no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y la integración en stacks estándar.
- La cuantización a 2,94 bpw introduce pérdida de fidelidad: 91,00% de Top-1 agreement frente a BF16 implica un 9% de divergencia en la predicción del siguiente token.
- El repositorio ocupa 78,97 GB, de los cuales 28,80 GB son el PLE Q4_0; el despliegue completo exige al menos 96 GB de VRAM para el modo medido o soluciones híbridas DMA en GPUs de 32 GB.
- El autor reporta métricas propias (KLD, PPL, Top-1 agreement) sin benchmarks estándar publicados (MMLU, HumanEval, GSM8K), lo que dificulta la comparación independiente.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento multilingüe sin evaluación adicional.
- Riesgo de alucinación inherente al modelo base y acentuado por la compresión; se recomienda validación en producción.
- El guard de colapso think Type-A está activado por defecto en wv-serve, pero su comportamiento en otros runtimes no está documentado.
- La licencia Apache 2.0 permite uso comercial, pero el runtime propietario asociado puede tener sus propias condiciones no detalladas en la información disponible.
- El modelo fue creado en diciembre de 2026 y actualizado días después; el ecosistema de herramientas y la validación comunitaria son limitados (327 descargas, 0 likes).

## Enlaces

- Hugging Face: https://huggingface.co/Grawnch/Qwen3.8-Flash-Next-2.94bpw-Weave
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Runtime wv-runtime-binaries: https://huggingface.co/Grawnch/wv-runtime-binaries
