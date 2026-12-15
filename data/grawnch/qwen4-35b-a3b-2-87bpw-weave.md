# Grawnch/Qwen4-35B-A3B-2.87bpw-Weave

## Resumen

Qwen4-35B-A3B-2.87bpw-Weave es una cuantizacion vectorial de pila completa del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario Grawnch bajo el esquema propietario Weave WV-v6.6. El modelo base cuenta con 56,82B de parametros totales (incluyendo una tabla Per-Layer Embedding de 20,5B, una torre de vision de 27 bloques, un drafter DFlash2 SWZ4 y una capa MTP oficial), y esta cuantizacion lo comprime a 2,868 bits por peso en el MoE enrutado, consiguiendo que los pesos activos (14,01 GiB) quepan al 100% en una GPU de consumo de 16 GB de VRAM.

La propuesta tecnica diferencial es el tratamiento separado de la tabla PLE (20,5B de parametros), que se mantiene fuera de la VRAM en RAM del host o en NVMe con O_DIRECT, mientras que el nucleo denso, el MoE enrutado, la torre de vision, el MTP y el drafter residen integramente en GPU. El autor reporta una KLD ciega de 0,09248 (PLE Q4_0) o 0,09123 (PLE Q8_0) frente a logits BF16 puros, y un 28/30 (93,33%) en MathArena/aime_2025 con esfuerzo de razonamiento xhigh.

Es relevante ahora porque demuestra que un MoE multimodal de ~57B puede ejecutarse en una GPU consumer de 16 GB con perdida de calidad medible y acotada, compitiendo con cuantizaciones de la misma clase (Unsloth UD-IQ2_S, ISTA IQ3_XXS, EXL3 2.65bpw) con entre un 18,8% y un 28,4% menos de KLD segun los datos del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal con torre de vision de 27 bloques, nucleo denso con QSA/Head y GDN, capa MTP y drafter DFlash2 |
| Parametros totales | 56,82B (incluye 20,5B de tabla Per-Layer Embedding) |
| Parametros activos | No disponible (el nombre del modelo indica A3B, ~3B activos, sin desglose oficial en la model card) |
| Longitud de contexto | 128k (evaluado a 128k en AIME 2025) |
| Tipos de cuantizacion | Weave WV-v6.6: MoE enrutado 2,868 bpw (4B38 / VQ4096 / VQ8 + SVD-8), nucleo denso SWZ8 + 4B38, vision SWZ8 (8,5 bpw), MTP VQ4096/VQ8 + SWZ8, drafter SWZ4, PLE en Q4_0 (4,5 bpw) o Q8_0 (8,5 bpw) |
| Idiomas soportados | No disponible (evaluacion OOD multilingue en zh, ja, de, es, fr) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (shards en disco; repo de 49,3 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con capacidad multimodal: incorpora una torre de vision de 27 bloques, un nucleo denso con atencion QSA/Head y capas GDN, una capa MTP (multi-token prediction) de una capa fechada el 7 de diciembre, y un drafter DFlash2 en cuantizacion SWZ4 con b_draft=8 para decodificacion especulativa. La tabla Per-Layer Embedding (PLE) de 20,5B de parametros se gestiona de forma independiente al resto de pesos, lo que permite su colocacion en RAM del host o en SSD/NVMe con O_DIRECT y un anillo LRU en RAM de <= 1 GiB, con un coste reportado de < 1-3% en TPS.

La cuantizacion Weave WV-v6.6 aplica cuantizacion vectorial (VQ4096/VQ8) con descomposicion SVD-8 sobre el MoE enrutado, SWZ8 sobre el nucleo denso y la torre de vision, y precision Q4_0 o Q8_0 sobre la tabla PLE. El autor no detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La evaluacion de la cuantizacion se realiza contra logits BF16 puros del modelo de referencia (Grawnch/Qwen4-35B-A3B-BF16-Reference-Logits) en 49.120 tokens de cuatro dominios (wt2_test, c4_val, math_heldout, code_heldout) sin solapamiento exacto de 12-gramas, mas una auditoria OOD multilingue y de codigo/JSON de 32.744 tokens.

## Capacidades

- Generacion de texto y conversacion multi-turno con ventana de contexto de 128k.
- Razonamiento avanzado con modo de esfuerzo configurable (reasoning_effort=xhigh evaluado en AIME 2025).
- Capacidades multimodales de vision: la torre de vision SWZ8 (8,5 bpw) permite VQA y procesamiento de imagenes (smoke check con 100 tokens visuales superado).
- Generacion de codigo en multiples lenguajes (Rust, C++, TypeScript, SQL, Go evaluados en la auditoria OOD).
- Salida estructurada JSON y tool calling (dominio json_toolcall evaluado).
- Decodificacion especulativa integrada mediante drafter DFlash2 SWZ4 y capa MTP, con batching continuo B=30 en el runtime wv-serve.
- Multilingue: evaluacion OOD en chino, japones, aleman, espanol y frances.
- Soporte de cuantizacion selectiva de la tabla PLE (Q4_0 o Q8_0) para ajustar el equilibrio entre RAM del host y calidad.

## Casos de uso

- Razonamiento matematico de alta dificultad en local: el modelo obtiene 28/30 en AIME 2025 con esfuerzo xhigh, por lo que es adecuado para resolver problemas de competicion o verificacion matematica en estaciones de trabajo con GPU de 16 GB, manteniendo la tabla PLE en RAM del host.
- Asistente de codigo multilingue en produccion: la auditoria OOD cubre Rust, C++, TypeScript, SQL y Go con KLD de 0,0415 a 0,1188, lo que lo hace utilizable en pipelines de revision de codigo y generacion de tests donde se requiera baja latencia y residencia total en GPU.
- Generacion de JSON estructurado y tool calling: el dominio json_toolcall evaluado (KLD 0,1128 con PLE Q8_0) permite integrar el modelo como backend de agentes que emiten llamadas a funciones en formato JSON.
- Analisis de documentos con imagenes (VQA): la torre de vision de 27 bloques en SWZ8 (0,56 GiB) permite extraer texto y responder preguntas sobre capturas, diagramas o formularios sin salir de la GPU.
- Atencion al cliente multilingue: la ventana de 128k y el soporte evaluado en zh, ja, de, es y fr permiten gestionar conversaciones largas con contexto acumulado en varios idiomas.
- Despliegue en portatiles o estaciones con GPU consumer de 16 GB: al residir los pesos activos en 14,01 GiB y la PLE en RAM/NVMe, es viable ejecutar un MoE de ~57B en hardware no servidor, con la opcion --no-vision para liberar 0,56 GiB adicionales.
- Evaluacion comparativa de cuantizaciones: el modelo sirve como referencia practica para medir el impacto de la cuantizacion vectorial frente a esquemas GGUF/EXL3 en tareas de matemáticas y codigo.

## Benchmarks y rendimiento

Evaluacion ciega de 4 dominios (49.120 tokens) frente a logits BF16 puros:

| Modelo/Cuantizacion | VRAM | KLD | Top-1 | wt2_test | c4_val | math | code |
|---|---:|---:|---:|---:|---:|---:|---:|
| ISTA Q2_K_XL (Q8_0) | 14,31 GiB | 0,15318 | 86,36% | 0,1901 | 0,1226 | 0,1268 | 0,1670 |
| EXL3 2.65bpw | 12,62 GiB | 0,12742 | 86,85% | 0,1659 | 0,1113 | 0,1174 | 0,0926 |
| ISTA IQ3_XXS (Q8_0) | 15,31 GiB | 0,12136 | 87,99% | 0,1455 | 0,0960 | 0,1077 | 0,1375 |
| Unsloth UD-IQ2_S (IQ4_NL) | 13,90 GiB | 0,11390 | 87,94% | 0,1500 | 0,1011 | 0,0950 | 0,0861 |
| Unsloth UD-IQ2_S (Q8_0) | 13,90 GiB | 0,11346 | 87,77% | 0,1503 | 0,1011 | 0,0944 | 0,0836 |
| Weave 2.87bpw (Q4_0) | 14,01 GiB | 0,09248 | 89,44% | 0,1186 | 0,0748 | 0,0937 | 0,0744 |
| Weave 2.87bpw (Q8_0) | 14,01 GiB | 0,09123 | 89,35% | 0,1189 | 0,0738 | 0,0925 | 0,0694 |
| ISTA IQ3_S (Q8_0) | 16,31 GiB | 0,08979 | 89,26% | 0,1148 | 0,0739 | 0,0869 | 0,0745 |
| Unsloth UD-Q2_K_XL (Q8_0) | 15,89 GiB | 0,08246 | 89,68% | 0,1095 | 0,0710 | 0,0732 | 0,0605 |

Auditoria OOD multilingue, codigo y JSON (32.744 tokens):

| Modelo/Cuantizacion | OOD KLD | Top-1 | zh | ja/de/es/fr | Rust | C++ | TS/SQL | JSON |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Weave 3.95bpw (Q8_0) | 0,06917 | 91,19% | 0,1200 | 0,0714 | 0,0508 | 0,0289 | 0,0154 | 0,0753 |
| Weave 2.87bpw (Q8_0) | 0,17400 | 86,46% | 0,3419 | 0,1812 | 0,1175 | 0,0739 | 0,0415 | 0,1128 |
| Weave 2.87bpw (Q4_0) | 0,17576 | 86,34% | 0,3486 | 0,1810 | 0,1188 | 0,0734 | 0,0411 | 0,1133 |
| Weave 2.32bpw (Q4_0) | 0,23252 | 84,03% | 0,4148 | 0,2953 | 0,1516 | 0,0931 | 0,0612 | 0,1339 |

AIME 2025 (MathArena/aime_2025, 30 problemas, xhigh, B=30, q8 Paged KV):

| Modelo/Tier | Score | Precision | AIME I | AIME II | Tokens medios/max | Tiempo (B=30) | tok/s |
|---|---:|---:|---:|---:|---:|---:|---:|
| Weave 3.95bpw (128k) | 29/30 | 96,67% | 14/15 | 15/15 | 13.246 / 130.048 | 12m 19s | 537,6 |
| Weave 2.87bpw (128k) | 28/30 | 93,33% | 14/15 | 14/15 | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM de inferencia: 14,01 GiB totales de pesos activos residiendo al 100% en GPU (12,60 GiB para 40 capas mas vision, MTP y drafter).
- Desglose de VRAM: MoE enrutado 10,82 GiB, nucleo denso 2,35 GiB, torre de vision 0,56 GiB (desactivable con --no-vision), capa MTP 0,33 GiB, drafter DFlash2 0,40 GiB, embeddings 0,50 GiB (GPU o CPU UVA).
- Tabla PLE fuera de GPU: 10,73 GiB en Q4_0 o 20,27 GiB en Q8_0, en RAM del host (UVA) o en NVMe con O_DIRECT y anillo LRU de <= 1 GiB.
- GPU recomendadas: cualquier GPU consumer de 16 GB de VRAM (el autor menciona sm120 en los tags, sin detallar modelos concretos). No se especifican A100, H100 ni RTX 4090 en la informacion disponible, aunque por capacidad de VRAM encajan.
- RAM del host recomendada: <= 32 GB con PLE Q4_0; 32 GB o mas con PLE Q8_0; alternativa en NVMe con coste de < 1-3% en TPS.
- Opciones de despliegue: runtime wv-serve (wv_runtime v1.5.12) con batching continuo B=30, q8 Paged KV, DFlash2 SWZ4 (b_draft=8) y MTP; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 537,6 tok/s con B=30 en Weave 3.95bpw para AIME 2025; para 2.87bpw no se reporta tok/s en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD (4 dominios) | VRAM | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Weave 2.87bpw (Q8_0) | 56,82B (MoE) | 128k | 0,09123 | 14,01 GiB | Apache-2.0 | Hugging Face |
| Unsloth UD-IQ2_S (Q8_0) | 56,82B (MoE) | no disponible | 0,11346 | 13,90 GiB | Apache-2.0 (heredada) | Hugging Face |
| ISTA IQ3_XXS (Q8_0) | 56,82B (MoE) | no disponible | 0,12136 | 15,31 GiB | Apache-2.0 (heredada) | Hugging Face |
| EXL3 2.65bpw | 56,82B (MoE) | no disponible | 0,12742 | 12,62 GiB | Apache-2.0 (heredada) | Hugging Face |

El autor reporta reducciones de KLD de entre el 18,8% y el 19,6% frente a Unsloth UD-IQ2_S (13,90 GiB), del 24,8% frente a ISTA IQ3_XXS (15,31 GiB) y del 28,4% frente a EXL3 2.65bpw, dentro de 12,60 GiB para 40 capas (14,01 GiB totales con vision, MTP y DFlash2). Frente a Unsloth UD-Q2_K_XL (Q8_0) y ISTA IQ3_S (Q8_0), estas ultimas obtienen KLD ligeramente inferior (0,08246 y 0,08979) pero con mayor huella de VRAM (15,89 GiB y 16,31 GiB).

## Limitaciones y advertencias

- Los datos de benchmarks y KLD proceden exclusivamente del autor de la cuantizacion; no se han verificado de forma independiente en la informacion disponible.
- La evaluacion OOD muestra un deterioro notable en chino (KLD 0,3419 en Weave 2.87bpw frente a 0,1200 en 3.95bpw), por lo que el rendimiento multilingue en CJK puede degradarse mas que en otros idiomas.
- La tabla PLE de 20,5B de parametros no cabe en la GPU: requiere RAM del host o NVMe con O_DIRECT, lo que introduce dependencia del almacenamiento y un coste de < 1-3% en TPS.
- El modelo base no detalla composicion del dataset, numero de tokens de entrenamiento ni proceso de alineacion (RLHF/DPO), lo que limita la evaluacion de sesgos y riesgo de alucinacion.
- La cuantizacion a 2,87 bpw implica perdida de precision frente al BF16 de referencia (KLD 0,09123-0,09248), con mayor impacto en dominios fuera de distribucion.
- El despliegue depende de un runtime propietario (wv-serve / wv_runtime v1.5.12) y de un esquema de cuantizacion Weave no estandar; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- La licencia Apache-2.0 del modelo base se hereda, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B antes de uso comercial.
- El numero de descargas (111) y likes (0) es muy bajo, por lo que la validacion comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Grawnch/Qwen4-35B-A3B-2.87bpw-Weave
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Logits de referencia BF16: https://huggingface.co/Grawnch/Qwen4-35B-A3B-BF16-Reference-Logits
