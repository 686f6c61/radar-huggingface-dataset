# loom-fun-staging/Muse-Glimmer-1.5-30B-UD-Q4_K_XL-loom

## Resumen

Muse-Glimmer-1.5-30B-UD-Q4_K_XL-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF sin modificar `Muse-Glimmer-1.5-30B-UD-Q4_K_XL.gguf`, publicado por `unsloth` como `unsloth/Muse-Glimmer-1.5-30B-GGUF`. Lo mantiene la organizacion `loom-fun-staging` y esta orientado a ejecutar el modelo en GPUs integradas AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) mediante el runtime `loom-serve` del proyecto HRX/Loom.

El paquete no introduce cambios en los pesos: su valor anadido es un preset de inferencia optimizado para Strix Halo con decodificacion especulativa DFlash, un drafter companion (`dflash-Muse-Glimmer-1.5-30B-Q4_K_M.gguf`) y una politica de memoria fija (`--pool_backing=fixed`). La model card reporta mejoras de hasta +54 % en prefill y +46 % en decode frente a llama.cpp ROCm con el mismo GGUF y el mismo equipo.

Es relevante porque documenta una via practica para servir un modelo de 30B en cuantizacion Q4_K_XL sobre hardware AMD de consumo (APU con memoria unificada), un escenario historicamente peor cubierto que el de NVIDIA. El modelo base es un LLM de 30 000 millones de parametros en cuantizacion de 4 bits, con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer; no se detalla en la informacion proporcionada) |
| Parametros totales | 30B (segun el nombre del checkpoint; cifra exacta no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 65 536 tokens (deducido de `-c 65536` en los argumentos de llama.cpp de la model card; no se declara de forma explicita) |
| Tipos de cuantizacion | Q4_K_XL (Unsloth Dynamic, UD); el drafter DFlash se distribuye en Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programa Loom (`.loom` + `model.json`); el repo pesa 0.0 GB segun Hugging Face |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base ni su proceso de entrenamiento: no se indica si es un transformer denso o MoE, ni el numero de tokens de entrenamiento, composicion del dataset o si hubo RLHF/DPO. Lo unico verificable es que el checkpoint se distribuye en cuantizacion Unsloth Dynamic Q4_K_XL y que el paquete Loom anade un drafter de decodificacion especulativa DFlash (`dflash-Muse-Glimmer-1.5-30B-Q4_K_M.gguf`).

La innovacion tecnica destacable del paquete es de inferencia, no de modelo: `loom-serve` ejecuta con espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`), pool de memoria fijo y una compuerta de drafting que decide dinamicamente cuando activar la decodificacion especulativa. En las mediciones del autor, la tasa de aceptacion de tokens redactados por el drafter fue del 40 % en un flujo y del 48 % en cuatro flujos concurrentes, con profundidad de drafting 7 (frente a `--spec-draft-n-max 15` en llama.cpp).

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Control de esfuerzo de razonamiento mediante el parametro `reasoning_effort` (el ejemplo de la model card usa `low`).
- Decodificacion especulativa con drafter DFlash integrado, con compuerta automatica para activarla o desactivarla segun carga.
- Servicio concurrente: la model card reporta mediciones con 4 flujos en paralelo.
- Ventana de contexto larga: se miden prefill y decode con prompts de hasta 32 000 tokens y se configura con `-c 65536`.
- Soporte de tool calling, function calling, agentes y capacidades multimodales: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente conversacional local sobre APU AMD: el paquete se despliega con `lemonade pull` o `loom-serve` en un Ryzen AI Max+ 395 y sirve un endpoint compatible con OpenAI, adecuado para prototipos de chat privado sin GPU dedicada.
- Procesamiento de documentos largos en local: con prefill de 591,8 tok/s a 32k tokens y contexto configurable de 65 536, es viable resumir o extraer informacion de contratos, informes o expedientes sin salir del equipo.
- Atencion por lotes con varias peticiones simultaneas: los 87,1 tok/s agregados con 4 flujos permiten servir a un pequeno equipo interno en un unico nodo Strix Halo.
- Evaluacion de modelos de 30B en cuantizacion 4 bits: el paquete fija un preset reproducible, util para comparar calidad y rendimiento de Muse-Glimmer-1.5-30B frente a otras cuantizaciones del mismo checkpoint.
- Inferencia de baja latencia en entornos con limite de 85 W: las mediciones se tomaron a ese limite de potencia, lo que sirve de referencia para despliegues en equipos compactos o con restriccion termica.
- Integracion en pipelines de I+D con AMD DevLab: los benchmarks se ejecutan en runners de DevLab Dispatch, de modo que el paquete encaja como baseline reproducible en pruebas de CI de rendimiento para el stack ROCm/HRX.

## Benchmarks y rendimiento

La model card publica mediciones de rendimiento de inferencia (no de calidad tipo MMLU o HumanEval) en AMD Ryzen AI Max+ 395 "Strix Halo" a 85 W, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1414` con el mismo GGUF:

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 44,0 | +44 % | 76 % |
| Decode tok/s, contexto 2k | 41,6 | +20 % | 67 % |
| Decode tok/s, contexto 32k | 42,2 | +46 % | 75 % |
| Prefill tok/s, documento 1k | 578,1 | +49 % | 67 % |
| Prefill tok/s, documento 2k | 600,3 | +52 % | 70 % |
| Prefill tok/s, documento 8k | 615,7 | +53 % | 74 % |
| Prefill tok/s, documento 16k | 613,8 | +54 % | 75 % |
| Prefill tok/s, documento 32k | 591,8 | +54 % | 74 % |
| 4 flujos, decode agregado tok/s | 87,1 | +93 % | 58 % |
| Drafting especulativo, tokens aceptados | 40 % | n/a | n/a |

Notas metodologicas relevantes: los valores son medianas de 3 sesiones; Loom se cronometra desde el cliente y llama.cpp desde su servidor; ambos motores usan DFlash como drafter en las filas de un flujo; el roofline se calcula con 228 GB/s y 44 TFLOP/s sostenidos a 85 W. En decode con contexto 2k, llama.cpp solo obtuvo resultados validos en 2 de los 4 prompts estandar (en los otros dos el modelo copiaba el documento). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: no disponible de forma explicita. Un GGUF de 30B en Q4_K_XL ocupa del orden de 16-18 GB, pero la cifra no figura en la informacion proporcionada; en Strix Halo la memoria es unificada y compartida con la CPU.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con 228 GB/s de ancho de banda y 44 TFLOP/s sostenidos a 85 W segun el roofline del autor.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete, que apunta al runtime AMD Loom/ROCm.
- Cabe en GPU de consumo: si, en APUs Strix Halo con memoria unificada suficiente; no hay datos para GPUs de consumo NVIDIA con este paquete.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` y `loom-fetch`), Lemonade (`lemonade pull loom-fun-staging/Muse-Glimmer-1.5-30B-UD-Q4_K_XL-loom`) y llama.cpp ROCm como alternativa de referencia.
- Latencia y throughput: 44,0 tok/s en decode con prompt corto, 41,6 tok/s a 2k de contexto, 42,2 tok/s a 32k, 578-616 tok/s de prefill entre 1k y 32k, y 87,1 tok/s agregados con 4 flujos, todo medido en Strix Halo a 85 W.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Strix Halo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-UD-Q4_K_XL-loom | 30B (Q4_K_XL) | 65 536 (configurado) | 44,0 tok/s decode, 578-616 tok/s prefill (Loom) | MIT | Paquete Loom en Hugging Face |
| Muse-Glimmer-1.5-30B-GGUF (unsloth) | 30B (Q4_K_XL) | no disponible | Referencia base; con llama.cpp ROCm rinde hasta un 54 % menos en prefill | MIT (segun este paquete) | Hugging Face |
| llama.cpp ROCm `llamacpp-rocm/b1414` sirviendo el mismo GGUF | 30B (Q4_K_XL) | 65 536 via `-c` | Baseline de la comparativa | MIT (del modelo) | Build publica de llama.cpp |

No se dispone de datos para comparar con otros modelos de 30B (por ejemplo de otras familias) en este hardware; no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la informacion no documenta evaluaciones de sesgo del modelo base.
- Riesgo de alucinacion: no cuantificado en la informacion disponible. Como LLM generativo de 30B en cuantizacion de 4 bits, cabe esperar degradacion respecto a precision completa, pero no hay mediciones que lo respalden.
- Limitaciones de contexto o idioma: la lista de idiomas no esta disponible; el contexto maximo no se declara de forma explicita y solo se infiere de los argumentos de llama.cpp (`-c 65536`).
- En decode con contexto 2k, el modelo copio el documento en 2 de los 4 prompts estandar segun la propia model card; es un comportamiento a vigilar en tareas de resumen o extraccion.
- Restricciones de licencia: MIT, permisiva para uso comercial; no obstante, la licencia del modelo base no se detalla de forma independiente en la informacion proporcionada.
- El paquete esta orientado exclusivamente a AMD Strix Halo con `loom-serve`; no es portable a CUDA sin usar el GGUF original con otro runtime.
- Las mediciones provienen de runners de AMD DevLab que varian entre sesiones y de una unica fecha (2026-12-22); el margen de ruido declarado es de +-3 %.
- El paquete es un staging (`loom-fun-staging`) con 90 descargas y 0 likes; el repo figura con 0.0 GB, por lo que la disponibilidad y estabilidad del artefacto no estan garantizadas.
- El rendimiento declarado depende de ajustes no triviales (`completion_spin_ns=4294967295`, `--pool_backing=fixed`); sin ellos las cifras pueden diferir.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-fun-staging/Muse-Glimmer-1.5-30B-UD-Q4_K_XL-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Runtime HRX/Loom: https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade Server: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmarks (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/51002744787/job/157459613686
- Medicion de aceptacion del drafter: https://github.com/loom-fun/loom-skills/actions/runs/51002744787/job/157459613838
