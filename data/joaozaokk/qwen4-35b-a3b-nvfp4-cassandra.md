# JoaoZaokk/Qwen4-35B-A3B-NVFP4-Cassandra

## Resumen

Qwen4-35B-A3B-NVFP4-Cassandra es una cuantización de precisión mixta del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario JoaoZaokk en Hugging Face. El paquete aplica una combinación estricta de NVFP4 (OCP FP4 E2M1, `group_size=16`), rotaciones Walsh-Hadamard (`H_128` / `H_16`), cuantización FP8 E4M3 e INT8 por fila, junto con técnicas de calibración denominadas Pure-KL, Cassandra y SIGReg. El objetivo es reducir el núcleo GPU del modelo de 70,033 GB en BF16 a 21,120 GB (3,32x de compresión), de modo que quepa en una única GPU de 24 GB como una RTX 3090.

El repositorio completo, incluyendo visión y MTP, ocupa 42,989 GB frente a los 113,647 GB del BF16 original. La tabla PLE N-gram, que en BF16 ocupa 40,96 GB y se descarga a CPU, queda en 21,120 GB en INT8 por fila sin consumir VRAM de GPU. El autor reporta una verificación round-trip bit-exacta (`max_abs_err = 0.0`) y una sobrecarga de perplejidad de solo +0,95% respecto al BF16 en cuatro dominios held-out, con una tasa de acuerdo top-1 del 90,20%.

La relevancia actual reside en que demuestra que un MoE de 35B parámetros activos puede desplegarse en hardware de consumo con pérdida mínima de calidad, y en que incluye un loader standalone en PyTorch puro (`qwen4_nvfp4_loader.py`) sin compilación C++ y kernels NVFP4 optimizados para Blackwell SM120.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer con atención lineal y completa, más tabla PLE N-gram descargada a CPU |
| Parametros totales | 42.093.291.091 (metadatos Hub); el autor denomina al modelo "35B MoE" |
| Parametros activos | 3B (según la nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 E2M1 `group_size=16` (247 capas con `H_128`, 27 con `H_16`), FP8 E4M3 por fila (167 capas), INT8 por fila (130 capas, incluidas 128 shards PLE N-gram en CPU); floor estricto de 4 bits |
| Idiomas soportados | no disponible (la evaluación incluye PT-BR con 20/20) |
| Licencia | apache-2.0 (heredada de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | safetensors (571 capas cuantizadas, 0 claves faltantes o extra) |

## Arquitectura y entrenamiento

El modelo base es un MoE de tipo Qwen4 con 42.093.291.091 parámetros totales y aproximadamente 3B activos por token. La cuantización se aplica sobre 571 capas: 247 usan NVFP4 con rotación Walsh-Hadamard `H_128`, 27 usan NVFP4 con `H_16`, 167 usan FP8 E4M3 por fila y 130 usan INT8 por fila, de las cuales 128 corresponden a los shards de la tabla PLE N-gram que se ejecuta en CPU. El `lm_head` se preserva en `int8_per_ch`.

El proceso de cuantización combina PTQ con técnicas de calibración Pure-KL, Cassandra y SIGReg, y rotaciones Walsh-Hadamard para reducir la curtosis de los pesos (de 0,4666 en BF16 a 0,0714 en el modelo cuantizado). El autor reporta verificación bit-exacta round-trip (`2D max_abs_err = 0.0`, `3D MoE expert max_abs_err = 0.0`, 0 NaN/Inf). No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento, con modo `reasoning_effort` configurable (evaluado con `"low"`).
- Razonamiento matemático: MATH-500 con 18/20 (90,0%) en la evaluación del autor.
- Generación de código: HumanEval con 24/24 (100%).
- Razonamiento científico: GPQA con 17/24 (70,83%).
- Capacidades multilingües: evaluación en portugués de Brasil (PT-BR) con 20/20 (100%).
- Capacidades de visión: el repositorio incluye módulo Vision según el recuento de tamaño total.
- Soporte de MTP (multi-token prediction) incluido en el paquete.
- Ejecución en GPU de 24 GB mediante loader standalone en PyTorch puro.
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Despliegue en estación de trabajo con GPU de consumo: el núcleo GPU de 21,12 GB cabe en una RTX 3090 de 24 GB, permitiendo ejecutar un MoE de 35B en local sin infraestructura de centro de datos.
- Inferencia de bajo coste en producción: la compresión de 3,32x respecto a BF16 reduce el coste de VRAM por instancia, lo que permite mayor densidad de modelos por servidor en GPUs de 24 GB o 48 GB.
- Razonamiento matemático y científico en local: los resultados de MATH-500 (90,0%) y GPQA (70,83%) lo hacen adecuado para asistentes de análisis técnico con requisitos de privacidad.
- Generación de código asistida: HumanEval al 100% en la evaluación del autor lo hace viable para autocompletado y generación de funciones en entornos con GPU limitada.
- Servicio multilingüe en portugués de Brasil: la puntuación de 20/20 en PT-BR lo respalda para atención al cliente y generación de contenido en ese idioma.
- Aceleración en Blackwell SM120: los microbenchmarks de kernels NVFP4 reportan speedups de 2,27x a 3,66x frente a BF16 en operadores de atención y MoE, útil para servir cargas de trabajo en RTX PRO 6000.
- Exportación y auditoría: el loader permite verificar la integridad de los 571 shards (`--verify --check-shards`) y exportar a BF16 estándar (`--export-bf16`, requiere ~114 GB de disco) para pipelines que necesiten pesos sin cuantizar.

## Benchmarks y rendimiento

Escalera KLD y PPL en cuatro dominios held-out (12.240 tokens, 48 secuencias):

| Escalón | Método | Núcleo GPU (GB) | Disco total (GB) | KLD ↓ | PPL ↓ | Acuerdo top-1 ↑ | Curtosis |
|---|---|---:|---:|---:|---:|---:|---:|
| 0 | BF16 oficial | 70,033 | 113,647 | 0,000000 | 4,6061 | 100,00% | 0,4666 |
| 1 | PTQ NVFP4 naive `g=16` | 19,977 | 41,400 | 0,125401 | 4,7030 | 88,57% | 0,4075 |
| 2 | PTQ Hadamard `H_128` + NVFP4 | 19,977 | 41,400 | 0,130729 | 4,7869 | 88,11% | 0,0934 |
| 3 | NVFP4 + `H_128` + Pure-KL + Cassandra + SIGReg | 21,120 | 42,989 | 0,098765 | 4,6497 | 90,20% | 0,0714 |

Duelo 1 contra 1 frente a GSQ-RCO IQ3_XXS (N=120, `temperature=0.0`, `seed=42`, `max_new_tokens=2048`):

| Modelo | Núcleo GPU | Micro (N=120) | Macro | GSM8K (32) | HumanEval (24) | GPQA (24) | MATH-500 (20) | PT-BR (20) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 oficial | 70,03 GB | 113/120 (94,17%) | 94,04% | 31/32 (96,88%) | 24/24 (100%) | 20/24 (83,33%) | 18/20 (90,0%) | 20/20 (100%) |
| NVFP4 Cassandra | 21,12 GB | 110/120 (91,67%) | 91,54% | 31/32 (96,88%) | 24/24 (100%) | 17/24 (70,83%) | 18/20 (90,0%) | 20/20 (100%) |
| GSQ-RCO IQ3_XXS | 15,54 GB | 110/120 (91,67%) | 91,21% | 31/32 (96,88%) | 24/24 (100%) | 19/24 (79,17%) | 16/20 (80,0%) | 20/20 (100%) |

Test de McNemar pareado NVFP4 frente a GSQ-RCO IQ3_XXS: 107 ambos pasan, 3 solo NVFP4, 3 solo GSQ, 7 ambos fallan (`p = 1.0000`). El autor señala que al reevaluar los 8 ítems limitados a 2048 tokens sin límite en GSQ, este subió a 115/120 (95,83%); los 8 ítems limitados de NVFP4 no se han reevaluado sin límite. Perplejidad WikiText-2 (`llama-perplexity`, 32 x 2048): ancla Q8_0 6,6649 frente a GSQ-RCO IQ3_XXS 6,7633 (+1,48%). WikiText-103: 10,3874 (BF16) a 10,4521 (+0,62%).

Microbenchmark de kernels NVFP4 en Blackwell SM120 (RTX PRO 6000):

| Operador (M x K x N) | BF16 (TF) | NVFP4 (TF) | Speedup |
|---|---:|---:|---:|
| LinAttn qkv (4096x2048x8192) | 358,6 | 1.312,9 | 3,66x |
| FullAttn q (4096x2048x4096) | 376,2 | 1.202,1 | 3,20x |
| MoE gate_up (4096x2048x1024) | 269,9 | 749,8 | 2,78x |
| MoE down (4096x512x2048) | 260,8 | 592,0 | 2,27x |

## Requisitos de hardware

- VRAM estimada para inferencia: 21,12 GB para el núcleo GPU en NVFP4; la tabla PLE N-gram (21,12 GB en INT8) se descarga a CPU y consume 0 GB de VRAM.
- GPU recomendadas: RTX 3090 (24 GB) según el autor; RTX PRO 6000 para aprovechar los kernels NVFP4 SM120 con speedups de 2,27x a 3,66x.
- Cabe en GPU de consumo: sí, en RTX 3090 de 24 GB; no se indica compatibilidad con GPUs de menos de 24 GB.
- Opciones de despliegue: loader standalone `qwen4_nvfp4_loader.py` en PyTorch puro (sin compilación C++), con `load_packed_model(..., device_map="cuda:0")`; exportación a BF16 safetensors con `--export-bf16` (requiere ~114 GB de disco). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible como cifras absolutas; los microbenchmarks reportan throughput de operadores en TFLOPS (hasta 1.312,9 TF en LinAttn qkv NVFP4).

## Comparativa con modelos similares

| Modelo | Núcleo GPU (GB) | Parámetros | Contexto | Micro (N=120) | Licencia | Disponibilidad |
|---|---:|---|---|---:|---|---|
| Qwen4-35B-A3B BF16 oficial | 70,03 | 42,09B totales | no disponible | 113/120 (94,17%) | apache-2.0 | Hugging Face |
| NVFP4 Cassandra (este repo) | 21,12 | 42,09B totales | no disponible | 110/120 (91,67%) | apache-2.0 | Hugging Face |
| GSQ-RCO IQ3_XXS | 15,54 | no disponible | no disponible | 110/120 (91,67%) | no disponible | Hugging Face |
| PTQ NVFP4 naive `g=16` | 19,98 | 42,09B totales | no disponible | no evaluado en duelo | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no tiene descargas ni likes en el momento de la consulta (0/0), lo que implica ausencia de validación comunitaria independiente.
- Los benchmarks son autoinformados por el autor; no consta replicación externa.
- La cuantización NVFP4 está optimizada para Blackwell SM120; en GPUs anteriores el rendimiento puede degradarse respecto a los speedups reportados.
- El suelo estricto de 4 bits en NVFP4, FP8 e INT8 impide reducir más el tamaño sin cambiar de esquema; el modelo ocupa 21,12 GB de VRAM, por lo que no cabe en GPUs de 16 GB.
- La tabla PLE N-gram requiere 21,12 GB de disco y ejecución en CPU; un despliegue sin CPU con suficiente memoria y ancho de banda puede degradar la latencia.
- La evaluación GPQA cae de 83,33% (BF16) a 70,83% (NVFP4 Cassandra), una pérdida de 12,5 puntos porcentuales que conviene considerar en tareas científicas.
- Ocho ítems de evaluación quedaron limitados a 2048 tokens y no se han reevaluado sin límite en NVFP4, por lo que la comparación con GSQ-RCO IQ3_XXS no es completamente homogénea.
- La licencia Apache 2.0 permite uso comercial, pero hereda las condiciones del modelo base Qwen/Qwen4-35B-A3B, que no se detallan en la información disponible.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos del modelo cuantizado.
- La exportación a BF16 requiere ~114 GB de disco libre y no está claro si el proceso es reversible sin pérdida.

## Enlaces

- Hugging Face: https://huggingface.co/JoaoZaokk/Qwen4-35B-A3B-NVFP4-Cassandra
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Loader standalone incluido en el repo: `qwen4_nvfp4_loader.py`
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
