# Grawnch/Qwen4-35B-A3B-2.87bpw-Weave

## Resumen

Qwen4-35B-A3B-2.87bpw-Weave es una cuantizacion vectorial de pila completa del modelo MoE multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario Grawnch bajo el formato propietario Weave (`WV-v6.6`). El objetivo es comprimir un modelo de 56,82B parametros totales (de los cuales 20,5B corresponden a una tabla Per-Layer Embedding) hasta que los pesos activos quepan integramente en una GPU de consumo de 16 GB de VRAM, con 14,01 GiB de VRAM activa total y 12,60 GiB para el cuerpo de 40 capas.

La ficha tecnica combina cuantizacion vectorial de los expertos enrutados del MoE (`2.868 bpw`, `4B38`/`VQ4096`/`VQ8` con SVD-8), un nucleo denso en `SWZ8`, torre de vision en `SWZ8` (8,5 bpw), un drafter especulativo `DFlash2` en `SWZ4` y un cabezal MTP de una capa. La tabla PLE (20,5B) se mantiene fuera de la GPU, en RAM del host o SSD/NVMe, en precision `Q4_0` o `Q8_0`.

Es relevante ahora porque demuestra que un MoE multimodal de ~57B parametros puede ejecutarse 100% residente en VRAM de consumo con una perdida de fidelidad frente al profesor BF16 (KLD de 0,09123-0,09248 en 4 dominios) inferior a la de cuantizaciones de referencia como Unsloth `UD-IQ2_S` o `ISTA IQ3_XXS`. El autor marca esta version como superseded por `WV-v8.0` (2,95 bpw), que reduce el KLD a 0,07025 (-49,3%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer con expertos enrutados, torre de vision de 27 bloques, MTP de 1 capa y drafter DFlash2) |
| Parametros totales | 56,82B (incluye tabla Per-Layer Embedding de 20,5B) |
| Parametros activos | ~3B (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Weave `WV-v6.6`: `2.868 bpw` en MoE enrutado (`4B38`/`VQ4096`/`VQ8` + SVD-8), `SWZ8` en nucleo denso, vision y embeddings, `SWZ4` en drafter, `Q4_0`/`Q8_0` en tabla PLE |
| Idiomas soportados | no disponible (la evaluacion OOD cubre zh, ja/de/es/fr, rust, c++, ts/sql/go y json) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (shards; repo de 49,3 GB, incluye `ple_q4_0.safetensors` y `ple_q8_0.safetensors`) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un Mixture-of-Experts multimodal con 56,82B parametros totales, de los cuales 20,5B pertenecen a una tabla Per-Layer Embedding (PLE) que se consulta por capa. Incluye una torre de vision de 27 bloques, un cabezal MTP (Multi-Token Prediction) de una capa fechado el 7 de diciembre y un drafter especulativo DFlash2 (`b_draft=8`) para decodificacion especulativa.

Esta publicacion no reentrena el modelo: es una cuantizacion post-entrenamiento con el esquema Weave `WV-v6.6`. Los expertos enrutados se comprimen a 2,868 bpw mediante cuantizacion vectorial (`VQ4096`/`VQ8`) con `4B38` y una correccion SVD de rango 8; el nucleo denso (QSA/Head y GDN) usa `SWZ8`; la torre de vision usa `SWZ8` a 8,5 bpw con coseno > 0,9999; el MTP de una capa usa `VQ4096`/`VQ8` + `SWZ8`; y el drafter usa `SWZ4`. La tabla PLE se sirve en `Q4_0` (4,5 bpw, 10,73 GiB) o `Q8_0` (8,5 bpw, 20,27 GiB), fuera de la VRAM, en RAM del host (UVA) o en SSD/NVMe con `O_DIRECT`. El autor indica que la evaluacion se hizo estrictamente desde los `.safetensors` en disco contra logits de un profesor BF16 puro (`Grawnch/Qwen4-35B-A3B-BF16-Reference-Logits`).

## Capacidades

- Generacion de texto y conversacion multi-turno (`pipeline_tag: text-generation`, tag `conversational`).
- Razonamiento matematico: 28/30 (93,33%) en MathArena/aime_2025 con `xhigh` y `B=30`.
- Codigo: evaluado en dominios Rust, C++, TypeScript/JavaScript, SQL y Go, con KLD OOD de 0,0739 (C++), 0,1175 (Rust) y 0,0415 (TS/SQL) en la variante `Q8_0`.
- Capacidad multimodal de vision: torre de vision de 27 bloques incluida; smoke check VQA con `vision_swz8` + `ple_q4_0` + 40L superado (100 tokens visuales, logits finitos, salida VQA coherente).
- Multilingue: evaluacion OOD en chino, japones, aleman, espanol y frances (KLD 0,1812 en `Q8_0`).
- Tool calling / JSON: evaluado en dominio `json_toolcall` (KLD 0,1128 en `Q8_0`).
- Decodificacion especulativa integrada mediante drafter `DFlash2` (`SWZ4`, `b_draft=8`).
- Cabezal MTP de una capa para prediccion multi-token.
- No se documentan explicitamente soporte de agentes multi-paso ni modo de razonamiento con etiquetas think en la informacion disponible.

## Casos de uso

- Inferencia local en GPU de consumo de 16 GB: el modelo cabe 100% en VRAM (`14,01 GiB` activos) con la tabla PLE en RAM del host, lo que permite ejecutar un MoE multimodal de ~57B en equipos como una RTX 4080/4090 o una GPU Blackwell de 16 GB sin depender de la nube.
- Razonamiento matematico de nivel competicion: con 28/30 en AIME 2025 en modo `xhigh`, es adecuado para resolver problemas de matematicas avanzadas en entornos offline o con requisitos de privacidad.
- Generacion y revision de codigo poliglota: los KLD OOD bajos en Rust, C++, TypeScript/SQL y Go lo hacen util para autocompletado y refactorizacion en pipelines de desarrollo con soporte de tool calling JSON.
- Asistentes multimodales con vision: la torre de vision en `SWZ8` (cos > 0,9999) permite VQA y descripcion de imagenes con la misma huella de VRAM, activable o desactivable con `--no-vision`.
- Despliegue en hosts con RAM limitada o NVMe: la tabla PLE puede residir en SSD con `O_DIRECT` y un anillo LRU caliente de <= 1 GiB en RAM, con un coste de throughput declarado de < 1-3% TPS, lo que facilita servir el modelo en servidores sin 32 GB de RAM libre.
- Evaluacion y reproducibilidad de cuantizaciones: al incluir evaluaciones KLD detalladas contra profesor BF16 y estar marcado como version de reproducibilidad (compatible con `wv_runtime <= v1.5.32`), sirve como referencia para comparar esquemas de cuantizacion en MoE multimodales.
- Generacion de JSON estructurado para function calling: el dominio `json_toolcall` evaluado con KLD 0,1128 lo respalda para integraciones de agentes y APIs.

## Benchmarks y rendimiento

Evaluacion blind en 4 dominios (49.120 tokens puntuados: `wt2_test`, `c4_val`, `math_heldout`, `code_heldout`, 0 solapamientos exactos de 12-gramas) contra profesor BF16 puro:

| Modelo/Tier (cuantizacion y PLE) | VRAM | KLD ↓ | Top-1 ↑ | wt2_test | c4_val | math | code |
|---|---:|---:|---:|---:|---:|---:|---:|
| ISTA Q2_K_XL (Q8_0) | 14,31 GiB | 0,15318 | 86,36% | 0,1901 | 0,1226 | 0,1268 | 0,1670 |
| EXL3 2.65bpw | 12,62 GiB | 0,12742 | 86,85% | 0,1659 | 0,1113 | 0,1174 | 0,0926 |
| ISTA IQ3_XXS (Q8_0) | 15,31 GiB | 0,12136 | 87,99% | 0,1455 | 0,0960 | 0,1077 | 0,1375 |
| Unsloth UD-IQ2_S (IQ4_NL) | 13,90 GiB | 0,11390 | 87,94% | 0,1500 | 0,1011 | 0,0950 | 0,0861 |
| Unsloth UD-IQ2_S (Q8_0) | 13,90 GiB | 0,11346 | 87,77% | 0,1503 | 0,1011 | 0,0944 | 0,0836 |
| **Weave 2.87bpw (Q4_0)** | **14,01 GiB** | **0,09248** | **89,44%** | **0,1186** | **0,0748** | **0,0937** | 0,0744 |
| **Weave 2.87bpw (Q8_0)** | **14,01 GiB** | **0,09123** | **89,35%** | **0,1189** | **0,0738** | **0,0925** | **0,0694** |
| ISTA IQ3_S (Q8_0) | 16,31 GiB | 0,08979 | 89,26% | 0,1148 | 0,0739 | 0,0869 | 0,0745 |
| Unsloth UD-Q2_K_XL (Q8_0) | 15,89 GiB | 0,08246 | 89,68% | 0,1095 | 0,0710 | 0,0732 | 0,0605 |

Segun el autor, Weave 2.87bpw reduce el KLD entre un 18,8% y un 19,6% frente a Unsloth `UD-IQ2_S` (13,90 GiB), un 24,8% frente a `ISTA IQ3_XXS` (15,31 GiB) y un 28,4% frente a `EXL3 2.65bpw`, dentro de 12,60 GiB de cuerpo 40L (14,01 GiB totales con vision, MTP y DFlash2).

Evaluacion OOD multilingue, codigo poliglota y JSON (32.744 tokens, 6 dominios sin fuga):

| Modelo/Tier (cuantizacion y PLE) | OOD KLD ↓ | Top-1 ↑ | zh | ja/de/es/fr | Rust | C++ | TS/SQL | JSON |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Weave 3.95bpw (Q8_0) | 0,06917 | 91,19% | 0,1200 | 0,0714 | 0,0508 | 0,0289 | 0,0154 | 0,0753 |
| **Weave 2.87bpw (Q8_0)** | **0,17400** | **86,46%** | **0,3419** | **0,1812** | **0,1175** | **0,0739** | **0,0415** | **0,1128** |
| **Weave 2.87bpw (Q4_0)** | **0,17576** | **86,34%** | **0,3486** | **0,1810** | **0,1188** | **0,0734** | **0,0411** | **0,1133** |
| Weave 2.32bpw (Q4_0) | 0,23252 | 84,03% | 0,4148 | 0,2953 | 0,1516 | 0,0931 | 0,0612 | 0,1339 |

Rendimiento adicional: 255-814 tok/s en Blackwell con `wv_runtime >= v1.5.33` (dato de la version WV-v8.0); para esta WV-v6.6 no se detalla throughput en la informacion disponible.

## Requisitos de hardware

- VRAM activa: 14,01 GiB totales (12,60 GiB cuerpo 40L + 0,56 GiB vision + 0,33 GiB MTP + 0,40 GiB drafter + 0,50 GiB embeddings); 0,00 GiB para la tabla PLE.
- GPU recomendadas: cualquier GPU con >= 16 GB de VRAM; el autor cita explicitamente GPUs de consumo de 16 GB y arquitectura Blackwell (`sm120`, tag `sm120`).
- Cabe en GPU de consumo: si, en GPUs de 16 GB (p. ej. RTX 4080/4090 o Blackwell de 16 GB) con `--ple-precision q4_0` y <= 32 GB de RAM de host.
- RAM de host: 10,73 GiB para PLE en `Q4_0`; 20,27 GiB para PLE en `Q8_0`. Alternativa en SSD/NVMe con `O_DIRECT` y anillo LRU caliente <= 1 GiB.
- Opciones de despliegue: runtime `wv_runtime` (versiones <= v1.5.32 para esta WV-v6.6), con flags `--ple-precision q4_0|q8_0|auto` y `--no-vision`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible para esta version (la WV-v8.0 cita 255-814 tok/s en Blackwell).

## Comparativa con modelos similares

| Modelo | Parametros | VRAM | KLD 4-dominios ↓ | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B 2.87bpw Weave (este) | 56,82B totales / ~3B activos | 14,01 GiB | 0,09123-0,09248 | apache-2.0 | Hugging Face (Grawnch) |
| Qwen4-35B-A3B 2.95bpw Weave WV-v8.0 | 56,82B totales / ~3B activos | 14,77 GiB | 0,07025 (ALL-10) | apache-2.0 | Hugging Face (Grawnch) |
| Qwen4-35B-A3B Unsloth UD-IQ2_S | 56,82B totales / ~3B activos | 13,90 GiB | 0,11346-0,11390 | apache-2.0 (base) | Hugging Face (Unsloth) |
| Qwen4-35B-A3B ISTA IQ3_XXS | 56,82B totales / ~3B activos | 15,31 GiB | 0,12136 | apache-2.0 (base) | Hugging Face (ISTA) |
| Qwen4-35B-A3B EXL3 2.65bpw | 56,82B totales / ~3B activos | 12,62 GiB | 0,12742 | apache-2.0 (base) | Hugging Face |

Todas las alternativas son cuantizaciones del mismo modelo base y comparten arquitectura, parametros y licencia; la diferencia esta en el esquema de cuantizacion, la VRAM y la fidelidad KLD. La WV-v8.0 es la sustituta recomendada por el propio autor.

## Limitaciones y advertencias

- Version marcada como superseded por el autor: se recomienda WV-v8.0 (2,95 bpw, KLD 0,07025, -49,3% frente a esta); esta ficha se mantiene para reproducibilidad y compatibilidad con `wv_runtime <= v1.5.32`.
- Requiere un runtime propietario (`wv_runtime`) para cargar los formatos `VQ4096`/`VQ8`/`SWZ8`/`SWZ4`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- La tabla PLE (20,5B) no cabe en VRAM: depende de 10,73-20,27 GiB de RAM de host o de acceso a SSD/NVMe, con un coste declarado de < 1-3% TPS.
- KLD OOD elevado en chino (0,3419 en `Q8_0`) frente al resto de dominios; el rendimiento en idiomas no latinos puede degradarse mas que en ingles o codigo.
- La evaluacion se limita a KLD y Top-1 frente al profesor BF16 y a AIME 2025; no se publican resultados en MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como toda cuantizacion agresiva a ~2,87 bpw, puede introducir artefactos en generaciones largas.
- La licencia apache-2.0 se hereda del modelo base; conviene verificar terminos del modelo base Qwen/Qwen4-35B-A3B antes de uso comercial.
- El repo ocupa 49,3 GB por incluir ambas precisiones de PLE y artefactos de evaluacion; el espacio en disco y el ancho de banda de carga son relevantes.
- Sesgos conocidos del modelo base no documentados en la informacion disponible.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Grawnch/Qwen4-35B-A3B-2.87bpw-Weave
- Version recomendada WV-v8.0: https://huggingface.co/Grawnch/Qwen4-35B-A3B-2.95bpw-Weave
- Logits de referencia BF16: https://huggingface.co/Grawnch/Qwen4-35B-A3B-BF16-Reference-Logits
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
