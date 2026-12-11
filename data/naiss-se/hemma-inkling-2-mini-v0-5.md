# naiss-se/hemma-inkling-2-mini-v0.5

## Resumen

`naiss-se/hemma-inkling-2-mini-v0.5` es un modelo de razonamiento en sueco post-entrenado por NAISS (National Academic Infrastructure for Supercomputing in Sweden) y Renaissance Labs sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Se trata de un Mixture-of-Experts (MoE) con 26.388 millones de parametros totales, cuantizado en NVFP4/MXFP8, especializado en tareas en lengua sueca mediante GRPO directo on-policy.

El modelo parte de los expertos MoE del modelo base sin modificar (mantiene la cuantizacion NVFP4/MXFP8 original) y fusiona 162 proyecciones de atencion entrenadas con GRPO (`q_proj`, `k_proj`, `v_proj`, `o_proj`). El resultado es un checkpoint que puede servirse directamente con vLLM a alto rendimiento, con un drafter especulativo nativo DSpark de 7 tokens.

Es relevante porque demuestra un flujo de post-entrenamiento con RL verificable (RLVR) sobre un modelo MoE cuantizado, preservando la eficiencia de la cuantizacion original y anadiendo capacidades especificas de sueco (comprension lectora, gramatica, klarspråk, RAG con citacion, tool calling). La licencia Apache 2.0 y el soporte de vLLM lo hacen adecuado para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, expertos cuantizados NVFP4/MXFP8 |
| Parametros totales | 26.388.646.440 (~26,4 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (segun configuracion de servicio vLLM recomendada) |
| Tipos de cuantizacion | NVFP4 / MXFP8 (expertos MoE), 8-bit (modelopt) |
| Idiomas soportados | sueco (sv), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (incluye `mtp.safetensors` con drafter DSpark) |

## Arquitectura y entrenamiento

El modelo es un Mixture-of-Experts transformer heredado de `thinkingmachines/Inkling-2-Mini`. Los expertos MoE conservan la cuantizacion original NVFP4/MXFP8 (configurada en `hf_quant_config.json`), mientras que las 162 proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) fueron entrenadas con GRPO directo on-policy durante 400 pasos. El entrenamiento utiliza el dataset `naiss-se/svenska-rl` (licencias CC0/Apache 2.0), que incluye entornos de agencia sueca, klarspråk, RAG con fundamento, uso de herramientas y gramatica, todos verificados programaticamente.

La innovacion principal es el uso de RLVR (RL con recompensas verificables) combinado con un juez calibrado llamado Ting (`CascadeRLJudge`), que otorga una bonificacion de calidad linguistica en sueco condicionada a la superacion de verificadores deterministas. Ademas, el modelo incluye un drafter especulativo nativo DSpark de 7 tokens (`mtp.safetensors`) que permite decodificacion especulativa, aumentando el throughput en un 25,5% en flujo unico. Los datos de post-entrenamiento excluyen libros con copyright, sentencias judiciales suecas, decisiones de la JO y todos los conjuntos de evaluacion EuroEval/MTEB.

## Capacidades

- Generacion de texto y razonamiento en sueco e ingles, con modo de razonamiento separado (etiquetas think gestionadas por `--reasoning-parser inkling`).
- Comprension lectora y respuesta a preguntas (multi-wiki-qa-sv, F1 74,22).
- Traduccion EN→SV (flores-en-sv chrF3++ 66,30; wmt24pp-en-sv chrF3++ 57,30).
- Analisis de sentimiento en sueco (swerec MCC 75,35).
- Reconocimiento de entidades nombradas en sueco (suc3 Micro-F1 64,36).
- Gramatica y aceptabilidad en sueco (scala-sv MCC 61,76).
- Resumen en sueco (swedn chrF3++ 36,47).
- Tool calling / function calling (multi-bfcl-sv, accuracy 21,70; soporte nativo con `--enable-auto-tool-choice` y `--tool-call-parser inkling`).
- RAG con citacion y abstencion (ragtruth-sv, tasa de alucinacion 1,25%).
- Razonamiento logico tipo zebra puzzles (zebra-puzzles-easy-sv, 95,58).
- Capacidad de seguir instrucciones y estilo klarspråk (sueco claro administrativo).
- Conocimiento cerrado limitado en hechos suecos (swedish-facts MCC 21,93).

## Casos de uso

- Atencion al cliente en sueco: el modelo gestiona conversaciones multi-turno con contexto de hasta 16.384 tokens y un modo de razonamiento separado que permite auditar el razonamiento sin exponerlo al usuario final, gracias al parser `inkling`.
- Generacion de codigo y pipelines CI/CD: soporta tool calling nativo en vLLM, lo que permite integrarlo en flujos de agentes que invocan funciones externas (builds, tests, despliegues) con el parser `inkling`.
- Traduccion EN→SV en produccion: con chrF3++ de 66,30 en flores-en-sv y 57,30 en wmt24pp-en-sv, es adecuado para localizacion de documentacion tecnica y contenido administrativo.
- RAG con citacion y abstencion: la tasa de alucinacion del 1,25% en ragtruth-sv y el entrenamiento con contextos de `swedish-dynaword` lo hacen apto para asistentes documentales que deben citar fuentes y abstenerse cuando no hay evidencia.
- Redaccion administrativa con klarspråk: el entrenamiento con verificadores de klarspråk y agencia sueca permite generar textos claros para administraciones publicas, con 3/3 en Instruction Following & Klarspråk en sv-eval quick.
- Analisis de sentimiento y NER en sueco: para monitorizacion de opinion publica o extraccion de entidades en corpus suecos (swerec MCC 75,35; suc3 F1 64,36).
- Resumen de documentos suecos: util para condensar informes o actas con chrF3++ de 36,47 en swedn.
- Razonamiento logico y puzzles: con 95,58 en zebra-puzzles-easy-sv, sirve para tareas de planificacion y resolucion de restricciones en agentes.

## Benchmarks y rendimiento

Resultados de EuroEval Swedish (zero-shot reasoning suite, con `--reasoning-parser inkling`):

| Tarea sueca | Metrica | Puntuacion |
|---|---|---|
| skolprov (HP sueco) | MCC / Accuracy | 86,03 (89,37% acc) |
| zebra-puzzles-easy-sv | Cell-wise / Puzzle | 95,58 (94,75% puzzle) |
| winogrande-sv | MCC / Accuracy | 69,13 (84,26% acc) |
| swerec (sentimiento) | MCC | 75,35 |
| multi-wiki-qa-sv | F1 | 74,22 |
| flores-en-sv (EN→SV) | chrF3++ | 66,30 |
| wmt24pp-en-sv (EN→SV) | chrF3++ | 57,30 |
| suc3 (NER) | Micro-F1 | 64,36 |
| scala-sv (gramatica) | MCC / Macro-F1 | 61,76 (80,73 F1) |
| swedn (resumen) | chrF3++ | 36,47 |
| swedish-facts | MCC | 21,93 |
| multi-bfcl-sv (tool calling) | Accuracy | 21,70 |
| ragtruth-sv (alucinacion ↓) | Hallucination % | 1,25% |
| valeu-sv | European Values | 4,10 |
| contamination-canary-sv | Collection Success | 100,00 |

Resultados de `sv-eval quick` (30 sondas suecas × 10 pilares de capacidad, 33,9 s en 1× H200):

| Metrica | Valor |
|---|---|
| Media macro global | 25/30 (83,3%) |
| Con `--reasoning-parser inkling` | 25/30 (83,3%) |
| Sin parser | 23/30 (76,7%) |
| Gramatica y aceptabilidad | 3/3 (100%) |
| Comprension lectora y NLI | 3/3 (100%) |
| Clinico y medico sueco | 3/3 (100%) |
| Instruction Following y klarspråk | 3/3 (100%, desde 0/3) |
| Seguridad y calibracion sueca | 3/3 (100%) |

Rendimiento de servicio en 1× NVIDIA H200 (benchmark de generacion en sueco):

| Modo | Throughput un flujo | Agregado concurrencia 8 | Uso recomendado |
|---|---|---|---|
| vLLM estandar | 156,9 tok/s | 795,6 tok/s (99,4/flujo) | Batching de alta concurrencia |
| DSpark 7 tokens especulativo | 196,9 tok/s (+25,5%) | 722,9 tok/s (90,4/flujo) | Interactivo y agentico un flujo |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 20,2 GB en safetensors con cuantizacion NVFP4/MXFP8; se requiere al menos una GPU con ~24 GB para cargar los pesos, y mas para el KV cache segun la longitud de contexto.
- GPU recomendadas: NVIDIA H200 (benchmark de referencia con 196,9 tok/s en un flujo y 795,6 tok/s agregados a 8 flujos); A100 y H100 como alternativas de centro de datos.
- Cabe en GPU consumer: no confirmado en la informacion disponible; la cuantizacion NVFP4/MXFP8 requiere soporte de hardware Blackwell o equivalente, por lo que las RTX 4090 (Ada) no son compatibles de forma nativa con NVFP4.
- Opciones de despliegue: vLLM es el recomendado (con `--trust-remote-code`, `--reasoning-parser inkling`, `--enable-auto-tool-choice`, `--tool-call-parser inkling`, `--max-model-len 16384` y, opcionalmente, `--speculative-config` con metodo `dspark` y 7 tokens). No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 156,9 tok/s un flujo en vLLM estandar; 196,9 tok/s con DSpark especulativo; 795,6 tok/s agregados a 8 flujos concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `naiss-se/hemma-inkling-2-mini-v0.5` | ~26,4 mil M (MoE) | 16.384 | Apache 2.0 | Hugging Face (171 descargas) | Post-entrenado en sueco con GRPO; NVFP4/MXFP8 |
| `thinkingmachines/Inkling-2-Mini` (base) | ~26,4 mil M (MoE) | no disponible | Apache 2.0 | Hugging Face | Modelo base sin post-entrenamiento en sueco |
| Alternativas suecas de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Conocimiento cerrado limitado en hechos suecos: MCC de 21,93 en swedish-facts, lo que indica un rendimiento bajo en preguntas factuales sin contexto.
- Tool calling con margen de mejora: accuracy de 21,70 en multi-bfcl-sv, insuficiente para produccion critica sin validacion adicional.
- Sesgos conocidos: no documentados en la informacion disponible; el modelo se entrena con datos publicos suecos (CC0/PSI) y excluye libros con copyright, sentencias judiciales y decisiones de la JO.
- Riesgo de alucinacion: bajo en tareas con contexto (1,25% en ragtruth-sv), pero elevado en conocimiento cerrado (swedish-facts 21,93).
- Limitaciones de idioma: soporte declarado solo para sueco e ingles; no se garantiza rendimiento en otras lenguas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base `thinkingmachines/Inkling-2-Mini` debe verificarse por separado; los datos de post-entrenamiento son CC0/Apache 2.0.
- Requisito de hardware: la cuantizacion NVFP4/MXFP8 exige GPUs con soporte nativo (Blackwell o equivalente), lo que limita el despliegue en hardware consumer.
- Requisito de parser: sin `--reasoning-parser inkling` en vLLM, el rendimiento cae de 25/30 a 23/30 en sv-eval quick y el contenido de razonamiento se mezcla con la respuesta.
- Fecha de creacion del modelo: 2026-12-07, lo que puede implicar que el ecosistema de herramientas aun no este maduro para esta variante.

## Enlaces

- Hugging Face: https://huggingface.co/naiss-se/hemma-inkling-2-mini-v0.5
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de RL: https://huggingface.co/datasets/naiss-se/svenska-rl
- Dataset de contextos RAG: https://huggingface.co/datasets/danish-foundation-models/swedish-dynaword
- Leaderboard en vivo: https://learn.renaissancelabs.eu/leaderboard/
- Tracker de entrenamiento: https://learn.renaissancelabs.eu/runs/inkling-2-mini-sv-hemma-v0.5-s3c-sota/
