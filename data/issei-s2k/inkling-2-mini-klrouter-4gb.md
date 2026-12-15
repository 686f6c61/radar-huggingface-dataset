# Issei-s2k/Inkling-2-Mini-KLRouter-4GB

## Resumen

Inkling-2-Mini-KLRouter-4GB es una derivacion del modelo base `thinkingmachines/Inkling-2-Mini` (un MoE con arquitectura de bucles de 26.070.390.272 parametros segun metadatos del Hub, Apache-2.0) publicada por el usuario `Issei-s2k`. No es un modelo nuevo: es una modificacion quirurgica de los 24 matrices de router del bloque MoE (`blk.{0..23}.ffn_gate_inp.weight`, 7,07 millones de parametros F32, el 0,027% del total), manteniendo el resto de pesos (3.072 expertos, atencion, controladores de bucle, embeddings y cabeza de salida) bit-exactos respecto a la cuantizacion oficial `UD-Q2_K_XL` de `unsloth/Inkling-2-Mini-GGUF`.

El objetivo es concentrar las activaciones del router mediante destilacion KL auto-supervisada contra la distribucion Top-64 del modelo base congelado, de modo que la cache de expertos pueda retener mas patrones activos dentro de un presupuesto de 4 GB de VRAM. Segun la model card, esta concentracion permite ejecutar el modelo en 64K de contexto en un portatil con GPU RTX 500 Ada de 4 GB y 32 GB de RAM, con mejoras de throughput de entre el 11% y el 25% segun la carga, sin degradacion de calidad en la bateria de 25 tareas del autor.

Su relevancia es practica: demuestra que se puede optimizar el enrutado de un MoE grande para hardware de consumo extremadamente limitado sin reentrenar expertos, publicando ademas un parche delta FP32 de 25,46 MB aplicable a otros GGUF compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucles (looped MoE), transformer, 24 bloques con router MoE |
| Parametros totales | 26.070.390.272 (metadatos del Hub); 26,4B segun la model card |
| Parametros activos | no disponible |
| Longitud de contexto | 64K (soportado en el benchmark del autor con `4gbVramStrata v0.2.0`) |
| Tipos de cuantizacion | GGUF `UD-Q2_K_XL` (base); parche delta FP32 aplicable a derivados `inkling2` compatibles |
| Idiomas soportados | Japones (tag `japanese`); el resto no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`Inkling-2-Mini-UD-Q2_K_XL-KLRouter.gguf`, 9,14 GB) y delta `.npz` (25,46 MB) |

Otros datos: tamano del repositorio 9,2 GB; etiquetas del Hub: `gguf`, `moe`, `router-concentration`, `kl-distillation`, `4gb-vram`, `4gbVramStrata`, `inkling2`, `looped-moe`, `japanese`, `local-llm`, `imatrix`, `conversational`, `endpoints_compatible`.

## Arquitectura y entrenamiento

La arquitectura subyacente es un MoE con bucles (`looped-moe`) de 24 bloques, con 3.072 expertos en total. La modificacion de este repositorio no altera la arquitectura: sustituye unicamente las 24 matrices de router (`ffn_gate_inp`) por versiones obtenidas mediante destilacion KL auto-supervisada de fase 5.5 (`phase55a_kl_balanced`). El procedimiento minimiza la divergencia KL entre la distribucion Top-64 del modelo base congelado y la del modelo destilado, anadiendo una perdida de concentracion sobre una cache "Hot-408" de expertos.

El resultado es un enrutado mas concentrado: segun la model card, la cobertura Top-400 de expertos pasa del 54,12% al 78,82% (+24,70 puntos) en modo lossless (`ts=0`). El corpus de auto-destilacion indicado es `llm-jp/llm-jp-4.1-thinking-sft-data`. No se especifica en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion completa del dataset ni si hubo RLHF o DPO en el modelo original. Tampoco se detalla el mecanismo exacto de los controladores de bucle ni la implementacion de atencion.

El delta se distribuye como parche FP32 de 25,46 MB aplicable con `src/apply_surgical_patch.py` sobre `UD-Q2_K_XL` (`--router-scale 1.0`) o derivados compatibles (`--router-scale 0.75`), con un sobrecoste de 0,0 MB en el GGUF resultante.

## Capacidades

- Generacion de texto conversacional multi-turno en japones (tag `conversational`, `japanese`).
- Razonamiento con modo de pensamiento implicito del modelo base (la model card menciona control de "runaway" y etiquetas think; no se detalla el formato exacto).
- Tool calling: la bateria de calidad reporta 5/5 en "Hard Tool".
- RAG: 5/5 en "Hard RAG" segun la model card.
- Generacion de codigo: 4/5 en "Hard Coding" en la bateria del autor.
- Compresion de contexto con preservacion de hechos: 97% en "Hermes Compression".
- Contexto largo: evaluado con needle-in-a-haystack a 19,5K y 39,3K tokens, con resultado PASS en ambos.
- Capacidades multilingues: solo japones confirmado; el resto no disponible.
- Integracion con `llama.cpp` / `llama-server` y con el stack `4gbVramStrata` para VRAM de 4 GB; el autor menciona un servidor Intel NPU en su repositorio de GitHub.
- No se documentan capacidades de vision, audio ni agentes multi-paso mas alla del tool calling.

## Casos de uso

- Asistente local en japones en portatiles con 4 GB de VRAM: el modelo cabe en una RTX 500 Ada de 4 GB con 32 GB de RAM y mantiene 64K de contexto, lo que permite chatbots conversacionales en equipos de gama media sin GPU de datacenter.
- RAG documental en local con contexto largo: la evaluacion needle a 39,3K tokens con PASS y la mejora del 25,4% en throughput lo hacen adecuado para busquedas sobre corpus extensos en portatil, con el servidor Intel NPU del autor como backend opcional.
- Compresion de contexto en pipelines de agentes: la tarea "Hermes Context Compression" preserva el 97% de los hechos, util para resumir historiales largos antes de pasarlos a otro modelo.
- Tool calling en automatizacion local: la puntuacion 5/5 en "Hard Tool" permite usarlo como planificador de llamadas a funciones en scripts de escritorio o integraciones con APIs locales.
- Generacion de codigo asistida en entornos sin conexion: 4/5 en "Hard Coding" y 25,9 tok/s en turbo (`ts=4`) son suficientes para autocompletado y generacion de fragmentos en IDE local.
- Evaluacion e investigacion de enrutado MoE: el parche delta de 25,46 MB y los scripts de reproduccion permiten experimentar con concentracion de routers sobre GGUF existentes sin reentrenar expertos.
- Despliegue en Windows con WDDM: la model card documenta la configuracion `STRATA_FOURGBVRAM_BELL=0` y `STRATA_WIN_NVML_FREE` desactivado para estabilidad en contexto 64K, lo que facilita entornos de escritorio Windows.

## Benchmarks y rendimiento

Datos de la model card del autor, medidos en `4gbVramStrata v0.2.0` sobre RTX 500 Ada 4GB VRAM, 32GB x 1 RAM, contexto 64K:

| Carga | Baseline `UD-Q2_K_XL` (`ts=0`) | KLRouter (`ts=0`, lossless) | KLRouter (`ts=4`, turbo) |
|---|---|---|---|
| Cobertura Top-400 expertos | 54,12% | 78,82% (+24,70 pt) | 74,68% |
| JP Chat (warm) | 23,1 tok/s (Hit 70,8%) | 25,7 tok/s (+11,3%, Hit 84,1%) | 28,2 tok/s (Hit 92,7%) |
| Coding 1.5K | 19,8 tok/s (Hit 71,2%) | 21,2 tok/s (PASS) | 25,9 tok/s (PASS) |
| Intel NPU RAG E2E (NPU 31 ms) | 17,4 tok/s (Hit 56,8%) | 21,1 tok/s (+21,3%, PASS) | 26,6 tok/s (PASS) |
| Needle 19,5K contexto largo | 16,2 tok/s (Hit 64,2%) | 19,5 tok/s (+20,4%, Hit 78,4%, PASS) | 24,3 tok/s (Hit 91,8%, PASS) |
| Needle 39,3K contexto largo | 14,2 tok/s (Hit 59,5%, CPU 41,1 ms) | 17,8 tok/s (+25,4%, Hit 79,8%, CPU -53,8%, PASS) | no disponible |
| Compresion de contexto Hermes | 18,5 tok/s (Hit 66,0%) | 22,8 tok/s (+23,2%, Hit 80,2%, PASS) | 27,0 tok/s (Hit 93,1%, PASS) |

Bateria de calidad de 25 tareas (`llama-server`, 20 duras + 5 de compresion Hermes):

| Tarea | Resultado |
|---|---|
| Hard Tool | 5/5 |
| Hard RAG | 5/5 |
| Hard Coding | 4/5 |
| Hard JP | 4/5 |
| Preservacion de hechos en compresion | 97% |
| Runaway | 0 |
| Respuestas vacias | 0 |
| Fugas de `<|end_message|>` | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 4 GB es el objetivo de diseno del proyecto (`4gb-vram`, `4gbVramStrata`); el GGUF `UD-Q2_K_XL` ocupa 9,14 GB en disco y la model card indica que cabe en 4 GB de VRAM con el stack `4gbVramStrata` y 32 GB de RAM del sistema.
- GPU recomendadas: RTX 500 Ada 4GB (hardware de referencia de los benchmarks); no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, al menos en la RTX 500 Ada 4GB citada; no hay datos para otras consumer GPU.
- Opciones de despliegue: `llama.cpp` / `llama-server`, stack `4gbVramStrata v0.2.0`, servidor Intel NPU incluido en el repositorio del autor, y compatibilidad declarada con `endpoints_compatible` del Hub.
- Latencia y throughput estimados: 25,7 tok/s en JP Chat lossless y 28,2 tok/s en turbo; 17,8 tok/s en needle 39,3K con CPU reducido un 53,8%; 21,1 tok/s en RAG con NPU Intel a 31 ms.
- Nota Windows: fijar `STRATA_FOURGBVRAM_BELL=0` y mantener `STRATA_WIN_NVML_FREE` desactivado para estabilidad en contexto 64K bajo WDDM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-KLRouter-4GB (este) | 26,07B (26,4B segun card) | 64K | 78,82% cobertura Top-400; 25,7-28,2 tok/s en 4 GB VRAM | Apache-2.0 | GGUF en Hugging Face, delta `.npz`, codigo en GitHub |
| `thinkingmachines/Inkling-2-Mini` (base) | 26,4B | no disponible | Referencia de la comparativa: 54,12% cobertura Top-400; 23,1 tok/s en 4 GB VRAM | Apache-2.0 | Hugging Face |
| `unsloth/Inkling-2-Mini-GGUF` (`UD-Q2_K_XL`) | 26,4B | no disponible | Baseline cuantizado: 9,139 GB, 23,1 tok/s en JP Chat | Apache-2.0 | Hugging Face |
| Otros modelos comparables de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos de otros autores no esta disponible en la informacion proporcionada; la unica referencia objetiva es frente al GGUF base del mismo modelo.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; el modelo base no publica analisis de sesgo en la model card.
- Riesgo de alucinacion: no cuantificado; la bateria del autor reporta 0 respuestas vacias y 0 fugas de `<|end_message|>`, pero no mide factualidad fuera de las tareas de compresion.
- Limitaciones de contexto o idioma: el soporte multilingue confirmado es solo japones; no hay datos de otros idiomas. El contexto de 64K depende del stack `4gbVramStrata` y de la configuracion de Windows documentada.
- Restricciones de licencia: Apache-2.0, con herencia del modelo base; uso comercial permitido segun la licencia, pero no se detallan obligaciones adicionales del corpus de auto-destilacion (`llm-jp/llm-jp-4.1-thinking-sft-data`).
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 2026-12-15, por lo que no hay validacion externa. Los benchmarks son del propio autor y miden throughput y calidad en su stack (`4gbVramStrata`), no en `llama.cpp` estandar ni en vLLM/TGI. El modelo depende de un parche de router que debe aplicarse con el script correcto (`--router-scale 1.0` o `0.75`); una aplicacion incorrecta puede degradar el enrutado. No se proporcionan datos de parametros activos ni de arquitectura detallada del modelo base.
- El modelo base tiene 26,07B parametros segun metadatos del Hub y 26,4B segun la model card; existe una discrepancia de 0,33B sin explicar.

## Enlaces

- Hugging Face: https://huggingface.co/Issei-s2k/Inkling-2-Mini-KLRouter-4GB
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- GGUF base: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Repositorio GitHub (codigo, TUI, servidor Intel NPU, scripts de reproduccion y benchmarks): https://github.com/IsseiMatsuzoe/inkling2-4gb-kl-router
- Script de aplicacion del parche: https://github.com/IsseiMatsuzoe/inkling2-4gb-kl-router/blob/main/src/apply_surgical_patch.py
- Dataset de auto-destilacion: `llm-jp/llm-jp-4.1-thinking-sft-data` (referenciado en la model card; no se proporciona URL directa)
