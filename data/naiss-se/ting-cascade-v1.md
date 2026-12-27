# naiss-se/ting-cascade-v1

## Resumen
`naiss-se/ting-cascade-v1` es un sistema de decision en cascada de tres niveles con calibracion conformal, desarrollado por NAISS y Renaissance Labs para la revision de expedientes del sector publico sueco, auditoria de calidad y modelado de recompensas RLVR. No es un modelo neuronal monolitico: es un repositorio que empaqueta la configuracion, el enrutador y los artefactos de evaluacion que combinan tres modelos especializados (Tier 0, Tier 1 y Tier 2) con umbrales de abandono (abstencion) calibrados estadisticamente.

La cascada procesa cada consulta en sueco por niveles de coste creciente: un cabezal de embeddings rapido resuelve los casos rutinarios, un modelo bidireccional de 8.490 millones de parametros atiende los casos intermedios y un modelo de 31.000 millones de parametros con LoRA gestiona las apelaciones mas complejas. Segun la model card, esta combinacion alcanza un 97,28 % de precision automatizada con una cobertura del 98,08 % y una latencia modelada de 96,1 ms, un resultado relevante porque demuestra que la calibracion conformal permite desviar solo los casos inciertos a modelos grandes sin perder precision.

El repositorio tiene un tamano de 0,0 GB (contiene principalmente JSON, Python y PDF), se publica bajo licencia Apache-2.0 y esta orientado a clasificacion de texto en sueco (`sv`). Su interes practico reside en que separa explicitamente el marco de decision calibrado de los pesos de cada tier, que se distribuyen en repositorios independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cascada de decision de 3 niveles con calibracion conformal (enrutador `cascade_router.py` + `cascade_config.json`) sobre modelos transformer; Tier 1 flagship es un modelo bidireccional de 8,49B |
| Parametros totales | No aplicable al repositorio de cascada; Tier 0: 0,4B; Tier 1 flagship: 8,49B (alternativa Tier 1: 4B); Tier 2: 31B con LoRA |
| Parametros activos | No disponible (no se documenta arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los modelos integrantes se publican presumiblemente en BF16/FP16 y adaptadores LoRA) |
| Idiomas soportados | Sueco (`sv`) |
| Licencia | Apache-2.0 para el repositorio de cascada. Componentes: Nemotron-3.5-Decision-8B bajo OpenMDW-1.1; `ting-qwen35-4b-v1` bajo Apache-2.0; Tier 2 basado en Gemma-4-31B-it (licencia de Gemma) |
| Formato de pesos | El repositorio de cascada no contiene pesos (`cascade_config.json`, `cascade_router.py`, `rl_judge.py`, informes JSON/MD y PDF). Los pesos de cada tier se descargan de repositorios Hugging Face separados |
| Pipeline | `text-classification` |
| Libreria | `transformers` |
| Tamano del repo | 0,0 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La cascada aplica tres niveles secuenciales con enrutamiento por abstencion conformal. El Tier 0 (`naiss-se/ting-saga-0.4b-v1`, construido sobre el embedding `naiss-se/sv-embed-saga-v2`) es un cabezal de embeddings con tres semillas que resuelve entre el 35,2 % y el 50,7 % del trafico en menos de 10 ms. Los casos con probabilidad insuficientemente calibrada se escalan al Tier 1, que por defecto es `naiss-se/ting-nemotron35-8b-v1`, un modelo bidireccional de 8,49B derivado de `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16`; existe una alternativa compacta, `naiss-se/ting-qwen35-4b-v1`, que es un LoRA de 82 MB sobre Qwen3.5-4B. El Tier 2 (`naiss-se/ting-gemma4-31b-v1`, LoRA sobre Gemma-4-31B-it) recibe los casos de apelacion mas dificiles y genera motivaciones legales estructuradas en sueco. El componente `rl_judge.py` implementa un `CascadeRLJudge` con compuerta conformal utilizado en el entrenamiento GRPO de la familia Hemma.

Los datos de calibracion y de entrenamiento del verificador proceden de fuentes con licencia abierta o de dominio publico sueco (CC0 / PSI). La model card indica explicitamente que se excluyeron libros con derechos de autor, sentencias judiciales suecas (`COURTS`), decisiones del Justitieombudsman (`jo_tillsyn`) y todos los conjuntos de evaluacion. No se detalla el numero de tokens de entrenamiento, la composicion completa del dataset ni si se empleo RLHF o DPO en cada tier; si se menciona RLVR (reinforcement learning with verifiable rewards) como uno de los propositos del sistema y GRPO en el entrenamiento de Hemma. La innovacion tecnica principal es la calibracion de probabilidades (ECE de 0,0088 en el Tier 1) combinada con prediccion conformal para decidir cuando un modelo debe abstenerse y delegar en el nivel siguiente.

## Capacidades
- Clasificacion de texto en sueco orientada a revision de expedientes del sector publico, auditoria de calidad y evaluacion de decisiones administrativas.
- Razonamiento por niveles con abstencion calibrada: cada tier solo emite una decision cuando su confianza supera un umbral conformal, y en caso contrario escala al siguiente nivel.
- Generacion de motivaciones legales estructuradas en sueco mediante el Tier 2 (Gemma-4-31B-it con LoRA).
- Evaluacion como juez de recompensa en entrenamiento RLVR/GRPO (`CascadeRLJudge` en `rl_judge.py`).
- Capacidad de analisis contrafactual documentada como metrica "WhatIf" (95,5 % en el Tier 1 flagship, 93,0 % en el Tier 1 compacto, 91,0 % en el Tier 2).
- Seleccion selectiva con cobertura controlada: Sel@90% del 99,23 % en el Tier 1 flagship, esto es, precision del 99,23 % cuando se exige un 90 % de cobertura.
- Soporte de tool calling, agentes, vision, audio y modo razonamiento (etiquetas think): no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al sueco segun el campo `language: sv`.

## Casos de uso
- Revision automatizada de expedientes publicos: el Tier 0 filtra los casos rutinarios (entre el 35,2 % y el 50,7 % del trafico) en menos de 10 ms, y los casos ambiguos se escalan a los niveles superiores; el sistema resulta adecuado porque mantiene la latencia media en 96,1 ms con una precision automatizada del 97,28 %.
- Auditoria de calidad de decisiones ya tomadas: el modelo clasifica si una resolucion cumple los criterios documentados y marca las que requieren revision humana, usando la abstencion conformal como senal explicita de incertidumbre.
- Gestion de apelaciones complejas: el Tier 2 (`ting-gemma4-31b-v1`) procesa los casos derivados de instancias de apelacion y produce motivaciones legales estructuradas en sueco para revision por un funcionario.
- Control de derivacion a revision manual: con la metrica Sel@90% (99,23 % en el Tier 1 flagship) el operador puede fijar una cobertura objetivo (por ejemplo, 90 %) y derivar solo el porcentaje restante a humanos, ajustando los umbrales en `cascade_config.json`.
- Entrenamiento RLVR para modelos de la familia Hemma: `CascadeRLJudge` actua como verificador con compuerta conformal durante el entrenamiento GRPO, reduciendo el coste de evaluacion al usar el Tier 0 como filtro previo.
- Despliegue en entornos con un solo GPU de consumo: la configuracion alternativa Tier 1 (`ting-qwen35-4b-v1`, LoRA de 82 MB sobre Qwen3.5-4B) ofrece un 96,58 % de precision de cascada con un 97,88 % de cobertura, apta para infraestructura limitada.
- Analisis de sensibilidad de politicas publicas mediante evaluacion contrafactual ("WhatIf"): permite estimar como cambiaria la decision si se modificara un criterio del expediente, con un 95,5 % de acierto en el Tier 1 flagship.

## Benchmarks y rendimiento

Resultados publicados en SwedishDecisionBench v1 (SDB) para los modelos integrados en la cascada y comparadores de la misma tabla:

| Rango | Modelo | SDB | Precision (%) | Macro-F1 (%) | ECE | Sel@90% | WhatIf (%) |
|:---:|---|---:|---:|---:|---:|---:|---:|
| #1 | `ting-nemotron35-8b-v1` (Tier 1 flagship) | 96,31 | 96,96 | 90,57 | 0,0088 | 99,23 | 95,5 |
| #2 | `ting-qwen35-4b-v1` (Tier 1 compacto) | 94,30 | 95,16 | 85,66 | 0,0104 | 98,60 | 93,0 |
| #3 | `ting-gemma4-31b-v1` (Tier 2) | 93,21 | 93,55 | 85,88 | 0,0174 | 97,29 | 91,0 |
| #4 | `kev_myndighet_4b_v1` | 92,52 | 93,46 | 85,63 | 0,0297 | 96,90 | 87,5 |
| #5 | `kev_27b` | 83,58 | 81,21 | 74,86 | 0,0247 | 85,02 | 85,5 |
| #6 | `NVIDIA-Nemotron-3.5-Decision-8B` (0-shot) | 81,14 | 78,13 | 73,74 | 0,0338 | 82,01 | 81,5 |
| #7 | `openjev_27b` | 80,53 | 78,25 | 72,35 | 0,0568 | 81,62 | 82,0 |
| #8 | `ting-saga-0.4b-v1` (Tier 0) | 78,50 | 79,41 | 57,52 | 0,0225 | 83,47 | — |
| #9 | `typesafe_jev_latest` | 77,68 | 74,63 | 66,09 | 0,0370 | 77,70 | 83,5 |
| #10 | `sven_myndighet_06b_v1` | 76,64 | 77,98 | 63,26 | 0,1160 | 82,42 | 69,5 |

Rendimiento agregado de la cascada de tres niveles segun la model card:

| Configuracion | Precision automatizada | Cobertura | Latencia modelada |
|---|---:|---:|---:|
| Cascada con Tier 1 flagship (`ting-nemotron35-8b-v1`) | 97,28 % | 98,08 % | 96,1 ms |
| Cascada con Tier 1 compacto (`ting-qwen35-4b-v1`) | 96,58 % | 97,88 % | No disponible |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otras tareas genericas; todas las metricas anteriores pertenecen al benchmark sueco propio SwedishDecisionBench v1.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia por tamano de componente: el Tier 0 (0,4B) cabe en CPU o GPU integrada; el Tier 1 compacto (Qwen3.5-4B con LoRA de 82 MB) requiere aproximadamente 8-9 GB en FP16 o 4-5 GB en cuantizacion de 4 bits; el Tier 1 flagship (8,49B bidireccional) alrededor de 17 GB en BF16; el Tier 2 (Gemma-4-31B-it con LoRA) por encima de 60 GB en BF16. Estas cifras son estimaciones derivadas del numero de parametros, no datos confirmados en la model card.
- GPU recomendadas: no disponible. Implicitamente, el Tier 2 presupone una GPU de datacenter (A100 80 GB, H100 o similar); el Tier 1 flagship encaja en una RTX 4090 (24 GB) en BF16; el Tier 1 compacto en GPU de consumo con 8-12 GB.
- Cabe en consumer GPU: si, con la configuracion Tier 1 compacto (`ting-qwen35-4b-v1`), que la model card describe como "ideal for edge / single-consumer-GPU deployment". El Tier 0 cabe practicamente en cualquier hardware.
- Opciones de despliegue: el repositorio se etiqueta con `transformers` y `endpoints_compatible`, por lo que es desplegable via Hugging Face Inference Endpoints y bibliotecas compatibles. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: Tier 0 por debajo de 10 ms; cascada completa con Tier 1 flagship en 96,1 ms de latencia modelada. No se publica throughput (tokens/s o peticiones/s).

## Comparativa con modelos similares

| Modelo | Rol en la cascada / categoria | Parametros | Contexto | SDB | ECE | Licencia | Disponibilidad |
|---|---|---|---|---:|---:|---|---|
| `naiss-se/ting-cascade-v1` | Marco de cascada calibrada de 3 niveles | 0,4B + (4B/8,49B) + 31B | No disponible | 97,28 % de precision automatica al 98,08 % de cobertura | No disponible a nivel de cascada | Apache-2.0 (repositorio); componentes con licencias propias | Hugging Face |
| `naiss-se/ting-nemotron35-8b-v1` | Modelo standalone bidireccional | 8,49B | No disponible | 96,31 | 0,0088 | OpenMDW-1.1 (deriva de NVIDIA Nemotron-3.5-Decision-8B) | Hugging Face |
| `naiss-se/ting-qwen35-4b-v1` | Modelo standalone compacto (LoRA) | 4B base + LoRA de 82 MB | No disponible | 94,30 | 0,0104 | Apache-2.0 | Hugging Face |
| `NVIDIA-Nemotron-3.5-Decision-8B` (0-shot) | Modelo base sin post-entrenamiento | 8,49B | No disponible | 81,14 | 0,0338 | OpenMDW-1.1 | Hugging Face |
| `kev_myndighet_4b_v1` | Comparador de 4B | 4B | No disponible | 92,52 | 0,0297 | No disponible | No disponible |
| `kev_27b` / `openjev_27b` | Comparadores de ~27B | ~27B | No disponible | 83,58 / 80,53 | 0,0247 / 0,0568 | No disponible | No disponible |

La comparativa muestra que el post-entrenamiento especifico en sueco aporta entre 13 y 15 puntos de SDB sobre el modelo base y que la calibracion (ECE 0,0088 frente a 0,0338 del base) es el factor diferencial, mas que el tamano del modelo.

## Limitaciones y advertencias
- El repositorio `ting-cascade-v1` no contiene pesos: es un paquete de configuracion, codigo y artefactos de evaluacion. El despliegue exige descargar y servir los modelos de cada tier por separado.
- Cobertura linguistica restringida al sueco (`sv`); no hay evidencia de rendimiento en otros idiomas.
- Las metricas (SDB, Sel@90%, WhatIf) pertenecen a un benchmark propio del autor, SwedishDecisionBench v1, no a benchmarks independientes; las cifras proceden de la model card y no se ha verificado de forma externa el cero de descargas y likes del repositorio.
- El sistema esta orientado a dominios del sector publico sueco; el comportamiento fuera de esa distribucion (expedientes de otro pais, otro tipo de documento) no esta documentado.
- Riesgo de alucinacion en el Tier 2, que es un modelo generativo (Gemma-4-31B-it con LoRA) encargado de redactar motivaciones legales en sueco; la salida generativa debe revisarse antes de su uso decisional.
- Posible sesgo de los datos de calibracion, procedentes de fuentes CC0/PSI suecas, que puede no representar la distribucion real de casos de todos los organismos.
- La licencia del repositorio es Apache-2.0, pero el uso comercial de los componentes debe verificarse individualmente: Nemotron-3.5-Decision-8B esta bajo OpenMDW-1.1 y el Tier 2 usa Gemma-4-31B-it, con su propia licencia de Gemma.
- Los umbrales conformales de `cascade_config.json` asumen un nivel de cobertura concreto; cambiar de dominio o de distribucion invalida la garantia conformal y obliga a recalibrar.
- La latencia de 96,1 ms es una latencia "modelada", no medida en un despliegue real; el throughput real y el coste en produccion no se documentan.
- La model card citada en la fuente aparece truncada en la seccion de datos de entrenamiento, por lo que no se puede confirmar la lista completa de datasets ni el volumen de tokens empleado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/naiss-se/ting-cascade-v1
- Tier 0 (embeddings): https://huggingface.co/naiss-se/ting-saga-0.4b-v1
- Embeddings base del Tier 0: https://huggingface.co/naiss-se/sv-embed-saga-v2
- Tier 1 flagship: https://huggingface.co/naiss-se/ting-nemotron35-8b-v1
- Tier 1 compacto: https://huggingface.co/naiss-se/ting-qwen35-4b-v1
- Tier 2: https://huggingface.co/naiss-se/ting-gemma4-31b-v1
- Dataset de benchmark: https://huggingface.co/datasets/naiss-se/swedish-decision-bench-v1
- LLM de la pila Hemma: https://huggingface.co/naiss-se/hemma-qwen4-35b-a3b-v0.9, https://huggingface.co/naiss-se/hemma-gemma-4-12b-v0.7, https://huggingface.co/naiss-se/hemma-prelude-9b-v0.4
- Modelo base del Tier 1: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Paper tecnico (PDF): `./paper/paper.pdf` y `./paper/ting_decision_cascade.pdf` dentro del repositorio
- Leaderboard completo: `./sdb_v1_full_leaderboard.md` dentro del repositorio
- Enlaces web adicionales (blog, demo, repositorio de codigo independiente): no disponible
