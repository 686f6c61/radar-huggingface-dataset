# Grawnch/Qwen4-35B-A3B-2.87bpw-Weave

## Resumen

Qwen4-35B-A3B-2.87bpw-Weave es una cuantizacion vectorial de precision mixta del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Grawnch bajo la tecnica propietaria Weave (WV-v6.6). El objetivo es comprimir un modelo MoE multimodal de gran tamano para que quepa de forma 100% residente en una GPU de consumo con 16 GB de VRAM, manteniendo una fidelidad cercana al modelo original en BF16. El autor reporta 14,01 GiB de pesos activos en GPU y un KLD de 0,09248 frente a logits puros en BF16.

El modelo base combina un backbone MoE con una torre de vision de 27 bloques, una tabla de embeddings por capa (PLE) de 20,5B de parametros y un drafter especulativo DFlash2, ademas de una capa MTP (multi-token prediction). La cuantizacion aplica distintos esquemas segun el componente: VQ4096/VQ8 con SVD-8 para los expertos enrutados, SWZ8 para el nucleo denso y la torre de vision, y Q4_0/Q8_0 para la tabla PLE, que se mantiene en RAM del host o en NVMe sin ocupar VRAM.

Es relevante porque demuestra que un modelo de 56,82B de parametros totales (con ~3B activos por token) puede ejecutarse en hardware de consumo manteniendo un rendimiento en razonamiento matematico de 28/30 en AIME 2025 segun la evaluacion del autor. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4) con torre de vision, MTP y drafter especulativo |
| Parametros totales | 56,82B (incluye tabla PLE de 20,5B) |
| Parametros activos | ~3B por token (denominacion A3B) |
| Longitud de contexto | 128k (segun evaluacion a 128k del autor) |
| Tipos de cuantizacion | Weave WV-v6.6: VQ4096/VQ8 + SVD-8 (MoE), SWZ8 (nucleo y vision), SWZ4 (drafter), Q4_0/Q8_0 (PLE) |
| Idiomas soportados | no disponible (el modelo base es multilingue; se evaluan zh, ja, de, es, fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards en disco, con ficheros `ple_q4_0.safetensors` y `ple_q8_0.safetensors`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) multimodal. La cuantizacion Weave distribuye la precision de forma asimetrica: los expertos enrutados se comprimen a 2,868 bpw mediante cuantizacion vectorial (VQ4096/VQ8) con una descomposicion SVD de rango 8; el nucleo denso (QSA/Head y capas GDN) usa SWZ8; la torre de vision de 27 bloques se mantiene a 8,5 bpw con coseno superior a 0,9999; el drafter DFlash2 usa SWZ4 con `b_draft=8`; y la tabla PLE de 20,5B se ofrece en dos variantes, Q4_0 (4,5 bpw, 10,73 GiB) y Q8_0 (8,5 bpw, 20,27 GiB), alojadas en RAM del host o en NVMe con `O_DIRECT` sin consumir VRAM.

La innovacion principal es el esquema de cuantizacion vectorial por bloques con residencia selectiva: los pesos activos caben en 14,01 GiB de VRAM (12,60 GiB para las 40 capas), mientras que la tabla PLE se sirve desde RAM UVA o SSD con un anillo LRU en RAM de hasta 1 GiB, con un coste de throughput estimado del 1-3%. El autor no detalla la composicion del dataset de entrenamiento ni si hubo RLHF/DPO, ya que se trata de una cuantizacion, no de un reentrenamiento. Incorpora decodificacion especulativa mediante el drafter DFlash2 y una capa MTP oficial del 7 de diciembre.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento matematico de nivel competicion (28/30 en AIME 2025 segun el autor, con `reasoning_effort="xhigh"`).
- Generacion de codigo en multiples lenguajes (Rust, C++, TypeScript, SQL, Go, JS) con fidelidad evaluada frente a BF16.
- Capacidades de vision: la torre de vision de 27 bloques se mantiene a 8,5 bpw y permite VQA multimodal (verificado con 100 tokens visuales).
- Soporte multilingue (evaluado en chino, japones, aleman, espanol y frances).
- Tool calling y salida estructurada en JSON (dominio `json_toolcall` evaluado).
- Modo de razonamiento con esfuerzo configurable (`reasoning_effort`).
- Decodificacion especulativa integrada (DFlash2) y prediccion multi-token (MTP).
- Compatible con servidor propio `wv-serve` (runtime `wv_runtime v1.5.12`) con Paged KV en q8 y batching continuo.

## Casos de uso

- Razonamiento matematico y cientifico en local: con 28/30 en AIME 2025 y modo `xhigh`, es adecuado para resolver problemas de competicion o asistencia a investigadores que necesiten un modelo potente sin depender de la nube.
- Asistente de codigo en estacion de trabajo: la fidelidad en Rust, C++ y TS/SQL (KLD de 0,0739 a 0,0415) permite usarlo como copiloto local en un equipo con GPU de 16 GB.
- Atencion al cliente multilingue: soporta conversaciones multi-turno con contexto de hasta 128k tokens y salida JSON para integracion con sistemas de ticketing.
- Agentes con tool calling: el soporte de `json_toolcall` y el modo de razonamiento multi-paso permiten construir agentes que encadenen llamadas a APIs en produccion.
- Analisis de documentos con vision: la torre de vision a 8,5 bpw permite extraer informacion de imagenes y capturas dentro de un pipeline de VQA.
- Despliegue en edge o en portatiles con GPU de 16 GB: al mantener la tabla PLE en RAM o NVMe, el modelo cabe en tarjetas como RTX 4080/4090/5080, lo que facilita prototipado sin servidores dedicados.
- Evaluacion de tecnicas de cuantizacion: sirve como referencia para comparar KLD y throughput frente a otras cuantizaciones (ISTA, EXL3, Unsloth) en el mismo rango de VRAM.

## Benchmarks y rendimiento

Evaluacion ciega en 4 dominios (49.120 tokens) frente a logits puros en BF16 del modelo de referencia:

| Modelo/version (cuantizacion y PLE) | VRAM | KLD ↓ | Top-1 ↑ | wt2_test | c4_val | math | code |
|---|---:|---:|---:|---:|---:|---:|---:|
| ISTA Q2_K_XL (Q8_0) | 14,31 GiB | 0,15318 | 86,36% | 0,1901 | 0,1226 | 0,1268 | 0,1670 |
| EXL3 2,65bpw | 12,62 GiB | 0,12742 | 86,85% | 0,1659 | 0,1113 | 0,1174 | 0,0926 |
| ISTA IQ3_XXS (Q8_0) | 15,31 GiB | 0,12136 | 87,99% | 0,1455 | 0,0960 | 0,1077 | 0,1375 |
| Unsloth UD-IQ2_S (IQ4_NL) | 13,90 GiB | 0,11390 | 87,94% | 0,1500 | 0,1011 | 0,0950 | 0,0861 |
| Unsloth UD-IQ2_S (Q8_0) | 13,90 GiB | 0,11346 | 87,77% | 0,1503 | 0,1011 | 0,0944 | 0,0836 |
| Weave 2,87bpw (Q4_0) | 14,01 GiB | 0,09248 | 89,44% | 0,1186 | 0,0748 | 0,0937 | 0,0744 |
| Weave 2,87bpw (Q8_0) | 14,01 GiB | 0,09123 | 89,35% | 0,1189 | 0,0738 | 0,0925 | 0,0694 |
| ISTA IQ3_S (Q8_0) | 16,31 GiB | 0,08979 | 89,26% | 0,1148 | 0,0739 | 0,0869 | 0,0745 |
| Unsloth UD-Q2_K_XL (Q8_0) | 15,89 GiB | 0,08246 | 89,68% | 0,1095 | 0,0710 | 0,0732 | 0,0605 |

Auditoria OOD multilingue, codigo poliglota y JSON (32.744 tokens):

| Modelo/version (cuantizacion y PLE) | KLD OOD ↓ | Top-1 ↑ | zh | ja/de/es/fr | Rust | C++ | TS/SQL | JSON |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Weave 3,95bpw (Q8_0) | 0,06917 | 91,19% | 0,1200 | 0,0714 | 0,0508 | 0,0289 | 0,0154 | 0,0753 |
| Weave 2,87bpw (Q8_0) | 0,17400 | 86,46% | 0,3419 | 0,1812 | 0,1175 | 0,0739 | 0,0415 | 0,1128 |
| Weave 2,87bpw (Q4_0) | 0,17576 | 86,34% | 0,3486 | 0,1810 | 0,1188 | 0,0734 | 0,0411 | 0,1133 |
| Weave 2,32bpw (Q4_0) | 0,23252 | 84,03% | 0,4148 | 0,2953 | 0,1516 | 0,0931 | 0,0612 | 0,1339 |

AIME 2025 (MathArena, 30 problemas, `xhigh`, B=30):

| Modelo/version (runtime y contexto) | Puntuacion | Precision | AIME I | AIME II | Tokens medios/max | Tiempo (B=30) | tok/s |
|---|---:|---:|---:|---:|---:|---:|---:|
| Weave 3,95bpw (128k) | 29/30 | 96,67% | 14/15 | 15/15 | 13.246 / 130.048 | 12m 19s | 537,6 |
| Weave 2,87bpw (128k) | 28/30 | 93,33% | no disponible | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: 14,01 GiB de pesos activos totales (12,60 GiB para las 40 capas del MoE y nucleo denso, 0,56 GiB vision, 0,33 GiB MTP, 0,40 GiB drafter, 0,50 GiB embeddings). Cabe en una GPU de 16 GB.
- La tabla PLE no ocupa VRAM: requiere 10,73 GiB (Q4_0) o 20,27 GiB (Q8_0) en RAM del host o en NVMe con `O_DIRECT`.
- RAM del host recomendada: hasta 32 GB con `--ple-precision q4_0`; 32 GB o mas con `q8_0`; alternativa en NVMe con anillo LRU de hasta 1 GiB.
- GPU recomendadas: RTX 4080, 4090, 5080 (16 GB), asi como A100/H100 para mayor throughput y contexto. El autor menciona `sm120` como arquitectura soportada.
- Opciones de despliegue: runtime propio `wv-serve` (`wv_runtime v1.5.12`) con Paged KV en q8 y batching continuo. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Throughput observado: 537,6 tok/s en AIME 2025 con B=30 y contexto de 128k para la variante de 3,95 bpw. La variante de 2,87 bpw no publica tok/s en la informacion disponible.
- Coste del anillo LRU en SSD/NVMe: 1-3% de throughput segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros totales/activos | Contexto | KLD (4 dominios) | VRAM | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| Weave 2,87bpw (Q8_0) | 56,82B / ~3B | 128k | 0,09123 | 14,01 GiB | Apache 2.0 | Hugging Face (Grawnch) |
| Unsloth UD-IQ2_S (Q8_0) | mismo base | no disponible | 0,11346 | 13,90 GiB | Apache 2.0 | Hugging Face (Unsloth) |
| ISTA IQ3_XXS (Q8_0) | mismo base | no disponible | 0,12136 | 15,31 GiB | Apache 2.0 | Hugging Face (ISTA) |
| EXL3 2,65bpw | mismo base | no disponible | 0,12742 | 12,62 GiB | Apache 2.0 | Hugging Face |

Weave 2,87bpw reduce el KLD entre un 18,8% y un 19,6% frente a Unsloth UD-IQ2_S, un 24,8% frente a ISTA IQ3_XXS y un 28,4% frente a EXL3 2,65bpw, con un consumo de VRAM de 14,01 GiB. Frente a Unsloth UD-Q2_K_XL (15,89 GiB, KLD 0,08246) el modelo de Weave queda por detras en fidelidad, pero ocupa menos VRAM y usa una tabla PLE fuera de GPU.

## Limitaciones y advertencias

- El KLD en dominios OOD (0,17400 en Q8_0) es notablemente superior al de la evaluacion en 4 dominios (0,09123), especialmente en chino (0,3419), lo que sugiere degradacion en textos no ingleses.
- La variante de 3,95 bpw obtiene mejor fidelidad OOD (0,06917) y AIME (29/30) que la de 2,87 bpw; la compresion agresiva tiene coste en calidad.
- El rendimiento en AIME y los benchmarks son cifras reportadas por el autor, no verificadas de forma independiente.
- No se detalla la composicion del dataset de entrenamiento ni si hubo RLHF/DPO; al ser una cuantizacion, hereda los sesgos y riesgos de alucinacion del modelo base Qwen4-35B-A3B.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los pesos derivados.
- Requiere el runtime propietario `wv-serve`; no hay soporte documentado para vLLM, llama.cpp u otros motores, lo que limita la portabilidad.
- La tabla PLE debe residir en RAM o NVMe; un host con menos de 32 GB de RAM obliga a usar la variante Q4_0 o el modo SSD con `O_DIRECT`, con impacto en latencia.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- No se especifican los idiomas oficialmente soportados en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Grawnch/Qwen4-35B-A3B-2.87bpw-Weave
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Logits de referencia BF16: https://huggingface.co/Grawnch/Qwen4-35B-A3B-BF16-Reference-Logits
- Benchmark AIME 2025: https://huggingface.co/datasets/MathArena/aime_2025
