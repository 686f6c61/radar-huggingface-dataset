# ljupco/klm-1.6-plan5-v12.2

## Resumen

`klm-1.6-plan5` es un adaptador LoRA sobre el modelo base `MinimaLabs/KLM-1.6` (99 millones de parametros) desarrollado por el usuario `ljupco`. El proyecto va mas alla de la generacion de texto convencional: el modelo funciona dentro de una maquina virtual propia (`klm-vm`, escrita en Zig) que le permite ejecutar WASM, realizar computo en un sandbox y leer documentos con recuperacion (RAG) antes de responder. La version vigente en el repositorio es la `v15.3`, publicada el 26 de diciembre de 2026.

El objetivo declarado del proyecto es dotar a un modelo de 99M de capacidades de uso de herramientas, calibracion epistemica (abstencion cuando falta evidencia) y contexto largo (hasta 256K tokens) sin salir del rango de modelos pequenos. Emplea innovaciones como Gated DeltaNet, "engram" y decodificacion especulativa MTP-2/3, y declara cifras elevadas en tareas de lectura con evidencia y abstencion.

Su relevancia actual radica en que demuestra que un modelo por debajo de 100M puede ejecutarse en GPU de consumo (una RX 7900 XTX es la plataforma de referencia citada) y alcanzar cientos de tokens por segundo con decodificacion especulativa, lo que abre la puerta a despliegues locales de agentes con herramientas y RAG sin infraestructura de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptaciones Gated DeltaNet y "engram"; adaptador LoRA sobre `MinimaLabs/KLM-1.6`; runtime propio `klm-vm` (Zig) con sandbox WASM (wasm3) |
| Parametros totales | 99M (modelo base KLM-1.6) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 256K tokens (evaluado con NIAH a 8K, 32K, 64K, 128K y 256K; D-LSA con presupuesto 2048) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | LoRA (adaptador sobre el modelo base) y binarios del runtime `klm-vm`; tamano del repo 0.7 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre `MinimaLabs/KLM-1.6`, un modelo de 99M de parametros. Sobre la arquitectura base se incorporan mecanismos como Gated DeltaNet para atencion eficiente en contexto largo y "engram", ademas de un runtime propietario `klm-vm` escrito en Zig que actua como motor de inferencia y maquina virtual. Dentro de ese runtime el modelo puede ejecutar codigo WASM compilado con wasm3, lo que permite computo aritmetico y de instrucciones en sandbox.

El entrenamiento descrito en la model card emplea contrastes de pares "presente vs ausente" (autolabeling y SADL) para ensenar al modelo a abstenerse cuando falta evidencia, junto con datos de SQuAD 2.0. Tambien se menciona entrenamiento de edicion agentica con trazas SWE (`open-swe-traces`, `scale-swe`) y de llamadas a herramientas con BFCL v4. Se incorporan tecnicas de decodificacion especulativa: Copy-Span (`--self-spec --spec-k 3`) y MTP-2/3 (`--mtp`, opcional), ademas de D-LSA para atencion dispersa con presupuesto limitado. No se detallan en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Generacion de texto en ingles con modo de respuesta directa y modo de razonamiento en sandbox.
- Ejecucion y evaluacion de codigo WASM dentro de la maquina virtual del runtime (`klm-vm`), con compilacion aritmetica opcional.
- Uso de herramientas y llamadas a funciones, con control de irrelevancia (abstencion si la herramienta no aplica).
- Edicion agentica de codigo sobre trazas de ingenieria de software (SWE-edit).
- Lectura con evidencia (grounded reading) y abstencion cuando falta soporte documental; incluye RAG "en servidor" (`--repo-rag`) sobre directorios de repositorios.
- Contexto largo con evaluacion NIAH a 8K/32K/64K/128K y rendimiento declarado a 256K gracias a D-LSA.
- Calibracion epistemica: el modelo reporta incertidumbre y se abstiene en 200/200 casos de evidencia ausente segun la model card.
- Decodificacion especulativa nativa (Copy-Span y MTP-2/3) para acelerar la generacion en GPU.
- Algebra y razonamiento logico basico (ZebraLogic, GSM8K, v5_algebra).
- Solo ingles: no se declaran capacidades multilingues.

## Casos de uso

- Agentes locales de edicion de codigo: el modelo esta entrenado con trazas SWE y soporta BPB de edicion (0.3228) y decodificacion especulativa, por lo que puede integrarse en un flujo local que proponga ediciones sobre repositorios en una GPU de consumo.
- Asistentes RAG en repositorios documentales: `--repo-rag` con BM25 y `RepoMem` permite responder preguntas citando pasajes recuperados, con 43/50 aciertos en original y 48/50 en "missing" en el dev50 citado.
- Ejecucion segura de tareas de codigo generado: el sandbox WASM de `klm-vm` permite ejecutar aritmetica o logica producida por el modelo sin riesgo de salida al sistema, adecuado para entornos de demostracion y pruebas.
- Atencion al cliente con abstenccion: el modelo se abstiene cuando falta evidencia (200/200 en el split sellado), lo que reduce el riesgo de respuestas inventadas en dominios donde no hay documentacion.
- Automatizacion de consultas sobre contextos largos: con contexto de hasta 256K y NIAH al 100% en 128K, puede analizar contratos, logs o transcripciones extensas en una sola pasada.
- Tutor o evaluador de algebra y zurdos logicos: los resultados en v5_algebra (93.0%) y ZebraLogic (59.0%) son utilizables para ejercicios de comprobacion acotada, siempre con verificacion externa.
- Prototipos de agentes con function calling en entornos sin GPU potente: el modelo cabe en una GPU de gama alta de consumo y sirve para validar flujos de tool calling antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados en la model card (v15.3, GPU nativa Zig, greedy `--select-n 1` salvo indicacion):

| Suite | v14 | v15.1 | v15.2.1 | v15.3 |
|---|---:|---:|---:|---:|
| Reading dev50 (orig / chg / miss / all3) | - | - | ~0/50 | 50/50/50/50 (100%) |
| Sealed 200-family Reading | - | - | - | 91.0% / 88.5% / 100% / 84.5% |
| RepoMem E2E dev50 | - | - | - | 43/50 · 43/50 · 48/50 |
| SQuAD 2.0 dev200 (unans_abstain / F1) | - | - | ~0% / ~2% | 87.0% / 54.4% |
| v13_wasm_eval (model-only) | 96.7% | 91.7% | 86.7% | 93.3% (112/120) |
| v13_wasm_eval (C.4 ON) | - | - | 93.3% | 95.8% (115/120) |
| v14_think_wasm_eval (unseen ISA v8) | 73.3% | 58.3% | 76.7% | 75.0% (45/60) |
| v5_algebra_100 | 81.0% | 92.0% | 93.0% | 93.0% (93/100) |
| ZebraLogic-61 | 80.3% | 77.0% | 73.8% | 59.0% (36/61) |
| GSM8K-100 | 16.0% | 19.0% | 19.0% | 17.0% (17/100) |
| v12_chat_eval bogus math/WASM | 3.3% | 5.0% | 1.7% | 3.3% (2/60) |
| SelfProfile probes (15/20/50) | - | - | 15/15 · 20/20 · 0/50 | 15/15 · 20/20 · 0/50 |

Resultados adicionales citados:
- Edicion agentica (repo-disjoint dev 120): edit BPB 0.3228 (top-1 89.14%), tool BPB 0.3550 (top-1 88.42%), assistant BPB 0.4836 (top-1 82.32%).
- Decodificacion especulativa en RX 7900 XTX (20 prompts SWE-edit, 1.920 tokens, 0 discrepancias): 238.0 tok/s greedy, 380.2 tok/s (1.596x) con Copy-Span, 486.6 tok/s (2.044x) con Copy-Span + MTP.
- NIAH de 3 agujas a 8K/32K/64K/128K: 100% en las cuatro longitudes, en denso (NLL 0.016 a 128K) y disperso (D-LSA budget 2048).
- `klm-vm dlsa-bench` (1.93 GiB de VRAM a 256K): 128K de 18.3 a 178.0 tok/s (9.71x); 256K de 7.9 a 172.0 tok/s (21.74x).

## Requisitos de hardware

- VRAM estimada: no se publican cifras detalladas, pero el modelo es de 99M con adaptador LoRA; la ejecucion a 256K con D-LSA reporta 1.93 GiB de VRAM total en `klm-vm`.
- GPU recomendada: RX 7900 XTX (plataforma usada en los benchmarks de velocidad); deberia caber en cualquier GPU de consumo con 4-8 GB de VRAM, aunque no se confirman modelos concretos en la informacion disponible.
- Cabe en GPU de consumo: si, segun las cifras de VRAM citadas (1.93 GiB para contexto 256K con D-LSA).
- Opciones de despliegue: runtime propio `klm-vm` en Zig (`klm-vm serve`, `klm-vm dlsa-bench`); no se menciona soporte nativo de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Throughput: hasta 486.6 tok/s con decodificacion especulativa en RX 7900 XTX; latencia no publicada.

## Comparativa con modelos similares

No hay datos suficientes en la informacion proporcionada para comparar con modelos equivalentes de 100M con runtime sandbox y contexto largo; las alternativas mas cercanas (p. ej., modelos de 100-150M con tool use) no aparecen referenciadas. Se indica, por tanto, como no disponible.

| Modelo | Parametros | Contexto | Capacidades clave | Licencia |
|---|---|---|---|---|
| `klm-1.6-plan5` (v15.3) | 99M | 256K | WASM sandbox, RAG, abstenccion, especulativa | Apache 2.0 |
| `MinimaLabs/KLM-1.6` (base) | 99M | no disponible | Base sobre la que se aplica el LoRA | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles: no hay evidencia de capacidades multilingues; cualquier uso en castellano de Espana carece de validacion.
- Modelo de 99M: los resultados en tareas de razonamiento general son bajos (GSM8K-100 17%, ZebraLogic-61 59%, IFBench-300 18.3% loose/18.0% strict). El modelo esta especializado y no es un asistente general.
- Alto riesgo de alucinacion fuera de su dominio entrenado; la calibracion solo esta verificada en las suites publicadas (SelfProfile, SQuAD 2.0, pares presente/ausente), no de forma general.
- Dependenci­a de un runtime propietario `klm-vm` escrito en Zig y de la estructura de adaptador LoRA; no hay integracion documentada con servidores de inferencia estandar.
- La license Apache 2.0 debe comprobarse con la del modelo base `MinimaLabs/KLM-1.6`, cuyo estado no figura en la informacion disponible.
- Repositorio con 0 descargas y 3 likes: poca validacion comunitaria; los benchmarks son autopublicados por el autor.
- Etiquetas think y modos de razonamiento en sandbox requieren configuracion especifica del runtime; su comportamiento puede degradar en dominios no entrenados (IFBench bajo).
- Resultados de decodificacion especulativa dependen del hardware y de las opciones activadas (`--mtp`, `--self-spec`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ljupco/klm-1.6-plan5-v12.2
- Mirror del proyecto en Hugging Face: https://huggingface.co/ljupco/klm-1.6-plan5
- Repositorio GitHub: https://github.com/ljubomirj/klm-1.6-plan5
- Modelo base: MinimaLabs/KLM-1.6 (no se aporta URL directa)
- Paper, blog y demos: no disponible
