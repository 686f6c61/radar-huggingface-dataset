# Grawnch/Qwen4-35B-A3B-2.32bpw-Weave

## Resumen

Qwen4-35B-A3B-2.32bpw-Weave es una cuantizacion vectorial de pila completa (formato propietario "Weave", version WV-v6.6) del modelo MoE multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario Grawnch. El objetivo es comprimir un modelo de 56,82B parametros totales (de los cuales 20,5B corresponden a una tabla Per-Layer Embedding y el resto a un MoE con 3B activos) hasta que el nucleo de texto quepa integramente en una GPU de consumo de 12 GB de VRAM (11,04 GiB para el nucleo de texto, 11,90 GiB incluyendo torre de vision y MTP), delegando la tabla PLE a RAM del host o a NVMe.

La relevancia de esta ficha es doble: por un lado demuestra que es posible ejecutar un MoE de ~57B parametros en una GPU consumer manteniendo una fidelidad de distribucion (KLD frente a logits BF16 de referencia) notablemente superior a cuantizaciones GGUF de 2 bits equivalentes; por otro, el propio autor marca este checkpoint como obsoleto en favor de una version WV-v8.0 de 2,10 bpw, por lo que aqui se conserva principalmente por reproducibilidad de benchmarks y compatibilidad con versiones antiguas del runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con atencion QSA, capas GDN, torre de vision de 27 bloques, cabezal MTP de 1 capa (7 dic) y drafter DFlash2 |
| Parametros totales | 56,82B (incluye 20,5B de tabla Per-Layer Embedding) |
| Parametros activos | 3B (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Vector quantization Weave WV-v6.6: VQ4096/VQ8 + SVD-8 en MoE enrutado (2,317 bpw), SWZ8 en nucleo denso y torre de vision, VQ4096/VQ8 + SWZ8 en MTP, SWZ4 en drafter, PLE en Q4_0 (4,5 bpw) o Q8_0 (8,5 bpw) |
| Idiomas soportados | no disponible (la evaluacion OOD cubre zh, ja, de, es, fr, rust, c++, ts/js/sql/go y json) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (shards, repo de 47,0 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos que combina atencion QSA y capas GDN (probablemente un bloque hibrido atencion/Gated DeltaNet), con un total de 56,82B parametros de los cuales solo 3B se activan por token. Una particularidad estructural es la Per-Layer Embedding (PLE), una tabla de 20,5B parametros que en la cuantizacion Weave se mantiene fuera de la VRAM (en RAM del host o en disco con O_DIRECT) y se consulta por token. El modelo base incluye tambien una torre de vision de 27 bloques y un cabezal MTP (Multi-Token Prediction) de una capa fechado el 7 de diciembre.

Esta ficha no es un reentrenamiento sino una cuantizacion post-entrenamiento realizada por Grawnch mediante cuantizacion vectorial (VQ4096/VQ8 con residual SVD-8 en los expertos enrutados, SWZ8 en el nucleo denso y SWZ4 en el drafter de decodificacion especulativa). No se dispone de informacion sobre el dataset de entrenamiento original de Qwen4-35B-A3B, ni sobre si hubo RLHF o DPO, ni sobre el numero de tokens de preentrenamiento. La innovacion tecnica destacable es el esquema de residencia en dos niveles: nucleo de texto en GPU (11,04 GiB) y PLE en host/NVMe, junto con un drafter DFlash2 SWZ4 para decodificacion especulativa y soporte de MTP.

## Capacidades

- Generacion de texto conversacional y de proposito general (pipeline text-generation).
- Razonamiento matematico avanzado: el autor reporta 27/30 (90,00%) en MathArena/aime_2025 con reasoning_effort="xhigh".
- Capacidades multimodales de vision: la torre de vision de 27 bloques se conserva en SWZ8 (8,5 bpw, coseno 0,9997) y ocupa 0,56 GiB; el autor reporta una prueba de humo VQA con salida coherente.
- Generacion de codigo en multiples lenguajes: la auditoria OOD cubre Rust, C++, TypeScript, JavaScript, SQL y Go.
- Soporte de tool calling y JSON estructurado: dominio json_toolcall evaluado explicitamente en la auditoria OOD.
- Capacidad multilingue: dominios zh y ja/de/es/fr evaluados en la auditoria OOD.
- Modo de razonamiento con esfuerzo configurable (reasoning_effort="xhigh" en las evaluaciones).
- Decodificacion especulativa mediante drafter DFlash2 SWZ4 (b_draft=8) y cabezal MTP de 1 capa.

## Casos de uso

- Inferencia local de un MoE de ~57B en GPU consumer de 12 GB: el nucleo de texto cabe en 11,04 GiB y la PLE se sirve desde RAM UVA o NVMe con O_DIRECT, lo que permite ejecutar el modelo en equipos con RTX 3060 12 GB, RTX 4070 o similares.
- Razonamiento matematico y resolucion de problemas: con reasoning_effort="xhigh" el modelo alcanza 27/30 en AIME 2025, adecuado para asistencia en problemas de competicion o verificacion de derivaciones.
- Asistente de programacion multilingue: la fidelidad medida en dominios Rust, C++, TS/JS/SQL/Go (KLD 0,0612 en TS/SQL y 0,1516 en Rust con PLE Q4_0) lo hace utilizable para autocompletado y generacion de codigo en esos lenguajes.
- Generacion de llamadas a herramientas y salidas JSON: el dominio json_toolcall presenta KLD 0,1339 con PLE Q4_0, suficiente para pipelines de agentes que emiten JSON estructurado.
- Analisis de imagenes y VQA en local: la torre de vision integrada (0,56 GiB) permite consultas visuales sin enviar datos a la nube, con la salvedad de que el autor solo reporta una prueba de humo.
- Despliegue en entornos con RAM limitada y NVMe rapido: manteniendo la PLE en SSD con O_DIRECT y un anillo LRU de <=1 GiB en RAM, el coste reportado es de <1-3% en TPS, util para servidores de bajo presupuesto.
- Reproduccion de benchmarks de cuantizacion: al conservarse este checkpoint pese a estar superado por WV-v8.0, sirve para reproducir las evaluaciones KLD publicadas frente a logits BF16 de referencia.

## Benchmarks y rendimiento

Evaluacion ciega de 4 dominios (49.120 tokens puntuados) frente a logits BF16 de referencia:

| Modelo/tier (cuantizacion y PLE) | VRAM | KLD ↓ | Top-1 ↑ | wt2_test | c4_val | math | code |
|---|---:|---:|---:|---:|---:|---:|---:|
| Strata Compact (Q8_0) | 11,88 GiB | 0,32955 | 80,14% | 0,4787 | 0,2722 | 0,2472 | 0,2281 |
| EXL3 2.17bpw | 10,68 GiB | 0,21803 | 82,65% | 0,2836 | 0,1979 | 0,1868 | 0,1582 |
| ISTA IQ2_S (Q8_0) | 13,31 GiB | 0,19549 | 84,38% | 0,2389 | 0,1677 | 0,1617 | 0,1980 |
| Unsloth UD-IQ2_XXS (IQ4_NL) | 11,90 GiB | 0,16706 | 84,94% | 0,2208 | 0,1536 | 0,1343 | 0,1193 |
| Unsloth UD-IQ2_XXS (Q8_0) | 11,90 GiB | 0,16606 | 85,02% | 0,2206 | 0,1533 | 0,1328 | 0,1158 |
| Weave 2.32bpw (Q4_0) | 11,90 GiB | 0,14894 | 86,39% | 0,1942 | 0,1329 | 0,1301 | 0,1094 |
| Weave 2.32bpw (Q8_0) | 11,90 GiB | 0,14742 | 86,49% | 0,1928 | 0,1323 | 0,1280 | 0,1061 |

Auditoria OOD multilingue, codigo y JSON (32.744 tokens):

| Modelo/tier | OOD KLD ↓ | Top-1 ↑ | zh | ja/de/es/fr | Rust | C++ | TS/SQL | JSON |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Weave 3.95bpw (Q8_0) | 0,06917 | 91,19% | 0,1200 | 0,0714 | 0,0508 | 0,0289 | 0,0154 | 0,0753 |
| Weave 2.87bpw (Q8_0) | 0,17400 | 86,46% | 0,3419 | 0,1812 | 0,1175 | 0,0739 | 0,0415 | 0,1128 |
| Weave 2.32bpw (Q4_0) | 0,23252 | 84,03% | 0,4148 | 0,2953 | 0,1516 | 0,0931 | 0,0612 | 0,1339 |

Resultados adicionales reportados por el autor: AIME 2025 27/30 (90,00%) con reasoning_effort="xhigh", B=30, temperatura 1,0 y top_p 0,95; frente a Unsloth UD-IQ2_XXS la reduccion de KLD es del 10,85% (PLE Q4_0) y del 11,23% (PLE Q8_0), con +1,47% de acuerdo Top-1 (Top-5 98,54% en Q4 y 98,55% en Q8) y KLD macro por dominio de 0,14165 (Q4) y 0,13983 (Q8).

## Requisitos de hardware

- VRAM de inferencia: 11,04 GiB para el nucleo de texto + cabezal; 11,90 GiB en configuracion completa con torre de vision y MTP; 10,53 GiB en modo 40L segun el autor. La PLE ocupa 0,00 GiB de VRAM.
- RAM del host: 16-32 GB con PLE en Q4_0 (10,73 GiB en UVA) o 32 GB+ con PLE en Q8_0 (20,27 GiB). Alternativa: PLE en NVMe con O_DIRECT y anillo LRU de <=1 GiB.
- GPU recomendadas: cualquier GPU con 12 GB o mas; el autor menciona explicitamente Blackwell con el tag sm120 para el runtime wv_runtime >= v1.5.33 (la version WV-v8.0 reporta 262-686 tok/s en Blackwell). No se detallan requisitos para Ampere o Ada.
- Cabe en GPU consumer: si, en tarjetas de 12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4070 Ti, RTX 4080, RTX 4090).
- Opciones de despliegue: servidor propio wv-serve / wv_runtime (v1.5.12 usado en las evaluaciones, <=1.5.32 para compatibilidad con este checkpoint). No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se reportan cifras concretas para esta version WV-v6.6; la version WV-v8.0 reporta 262-686 tok/s en Blackwell.
- Requisito de memoria adicional: el repo pesa 47,0 GB porque incluye ambas variantes de PLE (ple_q4_0.safetensors y ple_q8_0.safetensors).

## Comparativa con modelos similares

| Modelo | Parametros | VRAM | KLD (4 dominios) | Licencia | Notas |
|---|---|---|---|---|---|
| Weave 2.32bpw (Q4_0/Q8_0) | 56,82B totales, 3B activos | 11,90 GiB | 0,14894 / 0,14742 | apache-2.0 | Requiere wv_runtime |
| Unsloth UD-IQ2_XXS (IQ4_NL/Q8_0) | 56,82B totales, 3B activos | 11,90 GiB | 0,16706 / 0,16606 | apache-2.0 (heredada) | Cuantizacion GGUF, ecosistema llama.cpp |
| ISTA IQ2_S (Q8_0) | 56,82B totales, 3B activos | 13,31 GiB | 0,19549 | apache-2.0 (heredada) | Ocupa mas VRAM que Weave |
| EXL3 2.17bpw | 56,82B totales, 3B activos | 10,68 GiB | 0,21803 | apache-2.0 (heredada) | Menor huella, peor fidelidad |
| Strata Compact (Q8_0) | 56,82B totales, 3B activos | 11,88 GiB | 0,32955 | apache-2.0 (heredada) | Peor fidelidad del grupo |

Todos los comparables derivan del mismo modelo base Qwen/Qwen4-35B-A3B, por lo que la comparacion mide calidad de cuantizacion y no capacidad del modelo. Weave 2.32bpw obtiene el menor KLD de la tabla a igualdad de VRAM que Unsloth UD-IQ2_XXS, pero exige un runtime especifico (wv_runtime) que no es el ecosistema estandar GGUF.

## Limitaciones y advertencias

- Checkpoint marcado como obsoleto por el propio autor: la version recomendada es Grawnch/Qwen4-35B-A3B-2.10bpw-Weave (WV-v8.0), con -22,9% de KLD en ALL-10 y menor huella (10,91 GiB de VRAM en vivo).
- Dependencia de un runtime propietario (wv_runtime / wv-serve) con restriccion de version: incompatible con wv_runtime >= v1.5.33 para este checkpoint.
- La fidelidad degrada de forma notable en dominios fuera de distribucion: KLD OOD de 0,23252 frente a 0,14894 en los 4 dominios de evaluacion; el chino es el dominio mas afectado (KLD 0,4148).
- La PLE debe residir en RAM del host o en NVMe; en maquinas con menos de 16 GB de RAM o sin SSD rapido el rendimiento puede degradarse.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modelo base es de tipo conversacional y los datos de evaluacion son de fidelidad de distribucion, no de exactitud factual.
- No se dispone de informacion sobre sesgos conocidos ni sobre el dataset de entrenamiento del modelo base.
- La licencia apache-2.0 se hereda del modelo base; no se indican restricciones adicionales del autor de la cuantizacion.
- Las pruebas de vision reportadas se limitan a una prueba de humo (100 tokens visuales, logits finitos, salida VQA coherente); no hay evaluacion de vision a escala.
- La longitud de contexto no esta documentada en la informacion disponible; las evaluaciones usan 180k en AIME 2025, pero no se confirma como contexto maximo oficial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Grawnch/Qwen4-35B-A3B-2.32bpw-Weave
- Version recomendada WV-v8.0: https://huggingface.co/Grawnch/Qwen4-35B-A3B-2.10bpw-Weave
- Logits BF16 de referencia: https://huggingface.co/Grawnch/Qwen4-35B-A3B-BF16-Reference-Logits
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Benchmark MathArena/aime_2025: https://huggingface.co/datasets/MathArena/aime_2025
