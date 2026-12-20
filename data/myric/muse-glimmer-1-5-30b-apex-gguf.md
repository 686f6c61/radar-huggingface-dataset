# Myric/Muse-Glimmer-1.5-30B-APEX-GGUF

## Resumen

Muse-Glimmer-1.5-30B-APEX-GGUF es una coleccion de cuantizaciones GGUF del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario Myric. Se trata de una cuantizacion "APEX" por tensor, generada directamente desde el maestro BF16 (no desde otra cuantizacion) mediante la herramienta `llama-quantize` con una matriz de importancia ponderada por codigo (`muse15-imatrix-code.gguf`). El resultado son cuatro niveles de tamano (4.9, 4.3, 3.7 y 3.1 bits por parametro) pensados para ejecutarse en llama.cpp.

El modelo base es un transformer de 52 capas y 27.854.794.240 parametros (etiquetado comercialmente como 30B) con arquitectura `muse-glimmer`. Esta version GGUF es **solo texto**: no incluye el codificador de percepcion de ~1.8B parametros ni el fichero `mmproj` necesarios para entrada de imagen o video. La relevancia de esta publicacion radica en que ofrece una escalera de cuantizaciones con validacion cuantitativa detallada (PPL, KLD, acuerdo de top-token y una suite agente de 42 tareas) y soporte de decodificacion especulativa con el drafter DFlash2.

La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales conocidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 52 capas, arquitectura `muse-glimmer` |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF K-quant por tensor: Q6_K, Q5_K, Q4_K, Q3_K, Q2_K; 52 `attn_q_norm` + 52 `attn_k_norm` fijados en F32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (4.9 bpw: 18.38 GB; 4.3 bpw: 16.14 GB; 3.7 bpw: 13.86 GB; 3.1 bpw: 11.61 GB) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura transformer de 52 capas con normalizacion de atencion (`attn_q_norm`, `attn_k_norm`). La cuantizacion APEX se realizo con un metodo de sensibilidad medida: se sondearon 2.090 probes de sensibilidad KL por tensor sobre activaciones de dequantizacion del BF16 para los 418 tensores de peso asignables. A partir de esa sensibilidad, `dynamic_apex.py --measured-menu` elige un tipo de cuantizacion (Q6_K, Q5_K, Q4_K, Q3_K o Q2_K) por tensor para alcanzar cada objetivo de tamano. Cada fichero `.recipe` documenta la asignacion exacta tensor por tensor.

El proceso de cuantizacion usa `llama-quantize --imatrix muse15-imatrix-code.gguf --tensor-type-file <recipe>` sobre el maestro BF16, con 731 tensores en total. La matriz de importancia ponderada por codigo se calculo sobre el maestro BF16 y se uso en todos los niveles. Se incluye tambien una matriz de calibracion de prosa general (`muse15-imatrix-v3.gguf`) para reproductores. No se dispone de informacion sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF/DPO).

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Modo de razonamiento (reasoning mode), verificado en la puerta de generacion previa a cada benchmark.
- Llamada a herramientas encadenada (chained tool-call gate), verificada en llama-server.
- Capacidades agente: la suite de validacion de 42 tareas / 253 casos de prueba pasa en todos los niveles.
- Decodificacion especulativa compatible con el drafter DFlash2 (asistente Q8_0 de 2.96 GB, no incluido en este repo).
- Capacidades multilingues: no disponible.
- Vision: no incluida en estos GGUF (requiere el `mmproj` del repo ggml-org/Muse-Glimmer-1.5-30B-GGUF).

## Casos de uso

- **Despliegue en hardware con memoria unificada o VRAM limitada**: el nivel 3.1 bpw (11.61 GB) permite ejecutar un modelo de ~27,85B en GPUs consumer de 16 GB o en equipos con memoria unificada, a costa de un KLD de 0.1023 frente al BF16.
- **Agentes con llamada a herramientas**: el modelo supera la puerta de tool-call encadenado y la suite agente de 42 tareas en todos los niveles, lo que lo hace adecuado para pipelines de agentes multi-paso con llama-server.
- **Generacion de codigo asistida**: la matriz de importancia ponderada por codigo (`muse15-imatrix-code.gguf`) prioriza la preservacion de calidad en tensores relevantes para codigo, lo que reduce la degradacion en tareas de programacion.
- **Inferencia acelerada con decodificacion especulativa**: emparejado con el drafter DFlash2 Q8_0, el nivel 4.3 alcanza 23.0 t/s efectivos y 32.1 t/s de decodificacion en una GB10, con una tasa de aceptacion del drafter de 0.640.
- **Servicio de chat conversacional de bajo coste**: el nivel 4.9 bpw (18.38 GB) mantiene un PPL de 6.7121 frente a 6.6847 del BF16 y un 96.05% de acuerdo de top-token, adecuado para atencion al cliente o asistentes conversacionales donde la fidelidad al modelo base es prioritaria.
- **Prototipado e investigacion reproducible**: los ficheros `.recipe` y las matrices de importancia permiten reproducir exactamente cada nivel de cuantizacion y comparar el impacto de la asignacion por tensor.

## Benchmarks y rendimiento

Resultados de validacion publicados por el autor (llama.cpp commit `b1c0806`, GB10 de 122 GB de memoria unificada):

| Modelo | PPL (512 chunks) | KLD mean | KLD p90 | KLD p99 | KLD max | Same top | RMS Δp | 42-task |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 master | 6.6847 ± 0.0474 | — | — | — | — | — | — | reference |
| APEX 4.9 bpw | 6.7121 ± 0.0476 | 0.0106 | 0.0220 | 0.1068 | 0.988 | 96.05% | 2.91% | 42/42 |
| APEX 4.3 bpw | 6.7527 ± 0.0480 | 0.0200 | 0.0433 | 0.2021 | 2.303 | 94.16% | 4.05% | 42/42 |
| APEX 3.7 bpw | 6.8912 ± 0.0492 | 0.0424 | 0.0937 | 0.4150 | 3.073 | 91.59% | 5.59% | 42/42 |
| APEX 3.1 bpw | 7.3194 ± 0.0535 | 0.1023 | 0.2297 | 1.0462 | 8.295 | 87.84% | 9.04% | 42/42 |
| NVFP4 oficial (referencia) | 6.8994 | 0.0507 | — | — | — | 91.24% | 6.33% | — |

Rendimiento solo en GB10, sin drafter (`llama-bench`, pp512 / tg128):

| Tier | pp512 (t/s) | tg128 (t/s) |
|---|---:|---:|
| 4.9 | 1099.6 | 11.46 |
| 4.3 | 1108.6 | 12.77 |
| 3.7 | 1032.6 | 14.74 |
| 3.1 | 930.0 | 17.48 |

Suite completa de 42 tareas con decodificacion especulativa (drafter DFlash2):

| Tier | Wall | Tokens/task | Prefill (t/s) | Decode (t/s) | Effective (t/s) | Aceptacion drafter |
|---|---:|---:|---:|---:|---:|---:|
| 4.9 | 1.43 h | 2,497 | 739.9 | 29.2 | 20.4 | 0.642 |
| 4.3 | 1.34 h | 2,639 | 772.7 | 32.1 | 23.0 | 0.640 |
| 3.7 | 1.34 h | 2,752 | 732.4 | 34.7 | 23.9 | 0.622 |
| 3.1 | 1.26 h | 2,973 | 701.8 | 37.8 | 27.4 | 0.611 |

## Requisitos de hardware

- **VRAM estimada para inferencia**: entre 11.61 GB (3.1 bpw) y 18.38 GB (4.9 bpw) solo para los pesos, mas overhead de contexto KV cache no especificado.
- **GPU recomendadas**: el autor valido en una NVIDIA GB10 con 122 GB de memoria unificada. Para los niveles inferiores (3.1 y 3.7 bpw) caben en GPUs consumer de 16 GB y 24 GB respectivamente; el nivel 4.9 bpw requiere al menos 24 GB de VRAM.
- **Cabe en GPU consumer**: si, en el nivel 3.1 bpw (11.61 GB) en GPUs de 16 GB como la RTX 4080/4090 o equivalentes; el nivel 3.7 bpw (13.86 GB) es ajustado en 16 GB y comodo en 24 GB.
- **Opciones de despliegue**: llama.cpp (commit `b1c0806` o posterior, diciembre de 2026), llama-server y llama-bench. Compatible con endpoints.
- **Latencia y throughput**: en GB10, pp512 entre 930 y 1108 t/s y tg128 entre 11.46 y 17.48 t/s segun nivel; con drafter DFlash2, decodificacion de 29.2 a 37.8 t/s y efectivo de 20.4 a 27.4 t/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---:|---|---|---|---|
| Muse-Glimmer-1.5-30B-APEX 4.9 bpw | 27,85B | no disponible | Apache 2.0 | GGUF 18.38 GB | PPL 6.7121, 96.05% same-top |
| Muse-Glimmer-1.5-30B-APEX 4.3 bpw | 27,85B | no disponible | Apache 2.0 | GGUF 16.14 GB | PPL 6.7527, 94.16% same-top |
| NVFP4 oficial (Meta) | 27,85B | no disponible | Apache 2.0 | NVFP4 17.62 GB | PPL 6.8994, 91.24% same-top |
| BF16 master | 27,85B | no disponible | Apache 2.0 | BF16 | PPL 6.6847 (referencia) |

No se dispone de datos de modelos comparables de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- **Solo texto**: estos GGUF no incluyen el codificador de percepcion ni el `mmproj`; para entrada de imagen o video hay que anadir el `mmproj-Muse-Glimmer-1.5-30B-Q8_0.gguf` del repo ggml-org/Muse-Glimmer-1.5-30B-GGUF.
- **Degradacion en el nivel 3.1 bpw**: el KLD max alcanza 8.295 y el acuerdo de top-token baja al 87.84%; el autor lo describe como un intercambio notable de calidad por tamano.
- **Idiomas no documentados**: no hay informacion sobre cobertura multilingue.
- **Contexto no documentado**: no se especifica la longitud de contexto soportada.
- **Emparejamiento del drafter**: los niveles APEX son derivados de BF16 y deben emparejarse con el drafter DFlash2 Q8_0 (2.96 GB, no incluido en este repo); usar el drafter NVFP4 con objetivos BF16 puede degradar la aceptacion.
- **Version de llama.cpp**: requiere el commit `b1c0806` o posterior (soporte de Muse-Glimmer y DFlash2, diciembre de 2026).
- **Riesgo de alucinacion**: no se han publicado evaluaciones especificas de alucinacion en la informacion disponible.
- **Licencia**: Apache 2.0, sin restricciones conocidas para uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Myric/Muse-Glimmer-1.5-30B-APEX-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF oficial con `mmproj`: https://huggingface.co/ggml-org/Muse-Glimmer-1.5-30B-GGUF
- Drafter DFlash2 (asistente): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- GGUF alternativo con drafter: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Commit de llama.cpp: https://github.com/ggml-org/llama.cpp/commit/b1c0806
