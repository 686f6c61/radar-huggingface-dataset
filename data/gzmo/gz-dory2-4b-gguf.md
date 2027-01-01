# gzmo/GZ-Dory2-4B-GGUF

## Resumen

GZ-Dory2-4B-GGUF es una cuantizacion GGUF del modelo NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, publicada por el usuario gzmo bajo el nombre interno Dory2.0-4B-Wave14DAPO-RecQ8-IOQ5. El modelo base es un transformer recurrente con arquitectura nGPT ("looped transformer") de aproximadamente 4.116 millones de parametros totales, afinado mediante DAPO (on-policy RL con recompensa verificable, RLVR) sin fase previa de SFT, segun declara el autor.

La variante Wave14DAPO se distribuye en un unico GGUF de 3,66 GiB con receta de cuantizacion RecQ8-IOQ5 y soporta decodificacion especulativa recurrente sin pesos adicionales: las capas L=1 del mismo fichero actuan como draft para generar a profundidad de bucle L=4. Es relevante ahora porque permite ejecutar un modelo de 4.116 millones de parametros en GPU de consumo y en entornos edge, con un consumo energetico medido de unos 907,4 J por intento en AIME 24/25 y 1795,4 J en LiveCodeBench segun datos del autor.

El repositorio tiene 3262 descargas y el modelo esta etiquetado solo para ingles. El autor declara un 91,07% de precision combinada en un benchmark propio (ext-bench, n=2140) en modo L=4 con especulacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente con loop ("looped transformer", nGPT) |
| Parametros totales | 4.116.202.816 (4,116 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (las opciones de servicio del autor usan -c 4096 y -c 8192) |
| Tipos de cuantizacion | GGUF RecQ8-IOQ5 (unica receta en este repo, 3,66 GiB) |
| Idiomas soportados | Ingles (en) |
| Licencia | nvidia-open-model-license (categoria "other" en el Hub) |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer recurrente del tipo looped nGPT: 52 bloques, de los cuales 24 son recurrentes, con un bucle por defecto de 4 iteraciones (`dory2.num_loops=4`, `max_loops=4` segun la cabecera GGUF). El autor describe una afinacion por DAPO puro on-policy con RLVR, sin SFT off-policy, argumentando que las arquitecturas nGPT recurrentes degradan bajo SFT off-policy (cita -0,56 pp en GSM8K). La decodificacion especulativa se implementa en `llama.cpp-dory2` (commit `cd7b4c9`), usando L=1 de los mismos pesos como borrador para L=4: sin pesos extra, 100% sin perdida, aunque si se reserva una KV cache de borrador L=1 aparte de la KV cache objetivo `last_loop` (aproximadamente 2 veces la KV de un bucle frente a 1 vez sin especulacion).

Las capacitaciones son de tipo RL (DAPO/RLVR) sobre tareas verificables de codigo y matematicas. El repositorio incluye una segunda receta, `Dory2.0-4B-Phase2Tier2OPD-RecQ8-IOQ5.gguf`, de destilacion on-policy en fase 2, orientada a eficiencia energetica y MATH-500, con los mismos 3,66 GiB. Los datos de entrenamiento concretos (numero de tokens, composicion exacta del dataset) no estan disponibles en la informacion proporcionada; el dataset citado `gzmo/sovereign-edge-nvml-telemetry` es una telemetria de consumo energetico NVML, no el corpus de entrenamiento.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag "conversational").
- Razonamiento matematico y resolucion de problemas en varios pasos (benchmarks GSM8K, MATH-500, AIME 24/25 declarados por el autor).
- Generacion y resolucion de codigo (HumanEval, MBPP, LiveCodeBench, BigCodeBench-Hard declarados).
- Tool calling y uso de funciones, inferido por los resultados en BFCL (370/400 en el benchmark propio del autor).
- Decodificacion especulativa recurrente L=1 -> L=4 sin pesos extra, integrada en `llama.cpp-dory2`.
- Razonamiento con profundidad de bucle ajustable (L=2 o L=4) mediante `dory2.num_loops` y modo de KV cache (`per_loop` o `last_loop`).
- Modo razonamiento controlable via `--reasoning-budget` y plantilla Jinja.
- Despliegue compatible con llama.cpp/llama-server y con endpoints inferidos por el tag `endpoints_compatible`.
- Ingles unicamente; no hay soporte multilingue declarado.
- No se describen capacidades de vision ni audio.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno en ingles servidas con llama-server y contexto configurado a 4096 o 8192 tokens, con `-np 4` para atender cuatro peticiones simultaneas. El modelo cabe en 3,66 GiB, lo que permite ejecutarlo en una sola GPU de gama media y deduce coste por peticion en un modelo pequeno.
- Generacion de codigo asistida en entornos de desarrollo: el modelo obtuvo 143/164 en HumanEval y 191/257 en MBPP segun el autor, y admite tool calling via BFCL (370/400), por lo que puede usarse en asistentes de IDE que invocan funciones locales.
- Razonamiento matematico en pipelines offline: para tareas de MATH-500 o problemas de nivel AIME, se ejecuta con L=4 y especulacion L=1 como borrador, con un consumo declarado de 907,4 J por intento en AIME 24/25 y hasta 1795,4 J en LiveCodeBench, util en lotes nocturnos con presupuesto de energia conocido.
- Despliegue en edge y equipos sin GPU de datacenter: el fichero GGUF de 3,66 GiB se sirve con llama.cpp con `-ngl 999` en GPU de consumo, o parcialmente en CPU si la VRAM es insuficiente, gracias a la cuantizacion RecQ8-IOQ5.
- Agentes en ingles con llamadas a herramientas: el tag de agente y los resultados de BFCL lo hacen util para asistentes con varias llamadas de funcion y razonamiento multi-paso, ajustando `--reasoning-budget 0` para desactivar razonamiento cuando se prioriza latencia.
- Evaluacion comparativa de arquitecturas recurrentes frente a transformers estandar: investigadores pueden cargarlo en llama.cpp y reproducir los resultados declarados (91,07% en ext-bench con L=4 y especulacion L=1) frente a los 89,02% con L=2, variable que permite medir el impacto de la profundidad de bucle.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (model-index de la model card), correspondientes a la variante Dory2.0-4B-Wave14DAPO-RecQ8-IOQ5 y no verificados.

| Benchmark | Resultado | Notas |
|---|---|---|
| ext-bench (HumanEval + MBPP + BFCL + GSM8K, n=2140) | 91,07% (1949/2140) | Precision combinada de 4 ejes, L=4 con self-spec L=1 |
| HumanEval | 143/164 | Aciertos brutos |
| MBPP | 191/257 | Aciertos brutos |
| BFCL | 370/400 | Aciertos brutos |
| GSM8K | 1245/1319 | Aciertos brutos |
| MATH-500 nivel 4-5 (n=262) | 49,24% (129) | Wave14DAPO |
| AIME 24/25 (n=60) | 21,67% (13) | Wave14DAPO, 907,4 J y 0,073 corr/kJ |
| LiveCodeBench v5/v6 (n=342) | 35,96% (123) | Wave14DAPO, 1795,4 J y 0,194 corr/kJ |
| BigCodeBench-Hard (n=148) | no disponible | Tabla truncada en la model card |

Para la variante hermana Phase2Tier2OPD (mismos 3,66 GiB) el autor declara: MATH-500 53,82% (141, +4,58 pp sobre Wave14), AIME 24/25 6,67% (4) y LiveCodeBench 34,80% (119). Comparativas internas: L=2 frente a L=4 en ext-bench 89,02% frente a 91,07% (McNemar p = 4,61e-5). Sobre sibling Wave3DELLA L=4: 1946/2140 = 90,93% en ext-bench y consumo de 276,99 J por intento en modo interactivo y 177,54 J en modo batch (-np 4).

## Requisitos de hardware

- VRAM para pesos: 3,66 GiB en la cuantizacion RecQ8-IOQ5 dispuesta en este repositorio; no hay otras cuantizaciones publicadas.
- VRAM adicional para KV cache: el autor recomienda `dory2.recurrent_kv_cache_mode=str:last_loop` para mantener una huella de un solo bucle. Con self-speculation L=1 se anade una KV cache de borrador aparte, aproximadamente 2 veces la KV de un bucle frente a 1 vez sin especulacion. El modo `per_loop` multiplica esa huella (se cita aproximadamente 3,5 veces con per_loop y borrador).
- GPU recomendadas: no vienen especificadas por el autor. Cualquier GPU con 6 GiB o mas de VRAM puede alojar los pesos y una KV de contexto corto.
- ¿Cabe en GPU de consumo? Si: el fichero de 3,66 GiB cabe en tarjetas de 6-8 GiB con contexto reducido; con `-c 4096` y KV `last_loop` se recomienda 8-12 GiB para dejar margen.
- Opciones de despliegue: `llama-server` (`llama.cpp-dory2`, commit `cd7b4c9`) con `-ngl 999 -fa on --no-context-shift --jinja`, `--override-kv dory2.recurrent_kv_cache_mode=str:last_loop`, `--spec-dory-draft-loops 1 --spec-draft-n-max 6`. Compatible con endpoints segun tag del Hub. No se declara soporte de vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles como tokens por segundo; el autor proporciona consumo energetico (276,99 J por intento interactivo -np 1, 177,54 J por intento en batch -np 4, ambos K=6 y last_loop, medidos sobre el sibling Wave3DELLA). El batch es 1,98 veces mas eficiente que L=4 base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GZ-Dory2-4B-GGUF (Wave14DAPO) | 4,116 mil millones | no disponible (servido a 4096/8192) | 91,07% ext-bench (n=2140); AIME 21,67%; LCB 35,96% | nvidia-open-model-license | Hugging Face, GGUF 3,66 GiB |
| GZ-Dory2-4B Phase2Tier2OPD (mismo autor) | 4,116 mil millones | no disponible | MATH-500 53,82%; AIME 6,67%; LCB 34,80% | nvidia-open-model-license | Hugging Face, GGUF 3,66 GiB |
| Dory2.0-4B-Wave3DELLA (hijo del mismo base) | 4,116 mil millones | no disponible | ext-bench 90,93% (1946/2140) | nvidia-open-model-license | citado en la model card; no se localiza URL directa |
| NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 (base) | 4,116 mil millones | no disponible | no disponible | nvidia-open-model-license | Hugging Face |

No hay comparativas publicadas frente a modelos de la misma categoria (p. ej. Llama o Qwen de ~4B) en la informacion proporcionada.

## Limitaciones y advertencias

- Resultados de benchmark no verificados por terceros y publicados solo para un conjunto propio (ext-bench), sin comparativas externas; la mayor parte de las cifras de energia corresponden al sibling Wave3DELLA, no a Wave14DAPO.
- El modelo esta etiquetado solo para ingles; no se garantiza calidad en castellano ni otros idiomas.
- La arquitectura recurrente nGPT es sensible al metodo de ajuste: el autor advierte de un deterioro de 0,56 pp en GSM8K bajo SFT off-policy, por lo que cambios posteriores al modelo requieren precauciones.
- Riesgo de alucinacion no cuantificado; en tareas verificables (AIME) la precision declarada cae al 21,67%, y a 6,67% en la variante Phase2.
- Requiere un fork especifico de llama.cpp (`llama.cpp-dory2`) y parametros propios (`dory2.*`) no presentes en llama.cpp mainline; no se declara compatibilidad con vLLM, TGI ni Ollama.
- La licencia nvidia-open-model-license impone sus propios terminos a la redistribucion y al uso comercial; conviene revisarla antes de integrar en producto.
- La longitud de contexto maxima no esta documentada; las opciones de servicio que proporciona el autor usan 4096 y 8192 tokens y el ejemplo de guia pasa con `--no-context-shift`.
- La cuantizacion RecQ8-IOQ5 es una receta propia del autor (mezcla de Q8 y Q5 en pesos recurrentes); no hay versiones FP16, Q4 ni Q2 para equipos con menos VRAM.
- El modelo esta sujeto a los sesgos del corpus en ingles de Nemotron y del entrenamiento RL con tareas verificables, no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/gzmo/GZ-Dory2-4B-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Lab homepage: https://www.gzmo.at
- Space de Pareto interactivo: https://huggingface.co/spaces/gzmo/sovereign-edge-pareto-showcase
- Selector de VRAM: https://gzmo.at/#foundry
- Ko-fi del autor: https://ko-fi.com/gzmo_ai
- Dataset de telemetria NVML: https://huggingface.co/datasets/gzmo/sovereign-edge-nvml-telemetry
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Thumbnail: https://huggingface.co/gzmo/GZ-Dory2-4B-GGUF/resolve/main/og-dory2.png
