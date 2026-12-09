# loom-fun/RecursiveSI-flint-v1.1-int4-loom

## Resumen

RecursiveSI-flint-v1.1-int4-loom es un paquete de despliegue, no un modelo entrenado desde cero. Se trata de una distribucion del checkpoint de safetensors RecursiveSI/flint-v1.1-int4 empaquetada en formato Loom (programas `.loom` y una tarjeta `model.json`) para su ejecucion sobre GPUs AMD mediante el runtime hrx-loom. Lo publica el usuario loom-fun y esta pensado especificamente para la AMD Radeon AI PRO R9700 (arquitectura gfx1201, 32 GB), aunque los ficheros del paquete son identicos en cualquier GPU.

El modelo subyacente es un checkpoint ya cuantizado a int4 de la familia flint v1.1 de RecursiveSI. La model card del paquete no documenta la arquitectura interna del checkpoint original (parametros, capas, atencion), pero si revela que se trata de un modelo de mezcla de expertos (MoE), ya que el calculo de roofline para 4 flujos asume que las cuatro peticiones enrutan a los mismos expertos. El contexto nativo es de 262.144 tokens.

Su relevancia es de infraestructura: demuestra que el ecosistema Loom sirve este checkpoint con mejoras medibles frente a llama.cpp ROCm en la misma maquina, con un 70 % mas de velocidad de decodificacion en prompt corto y hasta un 98 % mas de prefill en documentos de 16k tokens, manteniendo correccion verificada contra la referencia de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer con mezcla de expertos (MoE), segun la model card; detalles de capas y atencion no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo es MoE, pero no se publica el numero de expertos ni los activos) |
| Longitud de contexto | 262.144 tokens nativos; 36.864 tokens por peticion en la R9700 con `--memory_bytes=34000000000` |
| Tipos de cuantizacion | int4 (checkpoint base ya cuantizado); el paquete sirve ese unico formato |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`model-00000.safetensors`), empaquetado como programa Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

La model card no describe el entrenamiento del checkpoint original: no se indica numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Lo unico deducible es que flint-v1.1-int4 es un modelo MoE cuantizado a int4 y que el paquete Loom no modifica los pesos ("unmodified safetensors checkpoint"). El trabajo de loom-fun consiste en generar kernels especificos para gfx1201 mediante el flujo loom-skills y en servir el checkpoint con un preset de memoria y slabs de asignacion (`--state_slab_bytes=4mib`, `--weight_slab_bytes=64mib`).

La innovacion tecnica destacable esta en el runtime: espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`), presupuesto de memoria acotado por GPU, y verificacion de correccion en tres puertas. La puerta `kernel_tests` valida 51 kernels generados contra implementaciones de referencia (51/51 correctos); la puerta `golden` compara tokens greedy y top-5 log-probs contra llama.cpp sobre el mismo GGUF en prompts cortos y documentos de 1k a 32k tokens; la puerta `compare` verifica la salida greedy token a token, con divergencias solo en empates cercanos.

## Capacidades

- Generacion de texto conversacional via API compatible con OpenAI (`/v1/chat/completions`).
- Tool calling estilo OpenAI: acepta `tools` y devuelve `tool_calls`.
- Razonamiento con modo thinking siempre activo (etiquetas think); no hay control de esfuerzo de razonamiento.
- Muestreo configurable: `temperature`, `top_p`, `top_k`, `seed`.
- Contexto largo: hasta 36.864 tokens por peticion en la R9700, con contexto nativo de 262.144.
- Concurrencia de 4 peticiones simultaneas y salida maxima de 4.096 tokens por preset.
- Sin soporte de imagen, audio, decodificacion especulativa ni MTP head.

## Casos de uso

- Asistente conversacional de contexto largo: con 36.864 tokens por peticion en la R9700 se pueden procesar documentos extensos o historiales multi-turno sin truncar, algo util para analisis de contratos o informes.
- Agentes con herramientas: el soporte de `tools`/`tool_calls` permite integrar el modelo en orquestadores de agentes que consultan APIs externas, bases de datos o servicios internos.
- Razonamiento multi-paso en servidor: el thinking siempre activo encaja en tareas de planificacion o descomposicion de problemas donde no se necesita desactivar la cadena de razonamiento.
- Procesamiento por lotes de documentos de hasta 16k-32k tokens: el prefill medido (6.298-6.946 tok/s en documentos de 8k-16k) lo hace adecuado para pipelines de resumen o extraccion sobre corpus grandes.
- Despliegue en hardware AMD de escritorio o workstation: es una de las pocas vias documentadas para servir este checkpoint en una Radeon AI PRO R9700 con runtime ROCm, sin depender de CUDA.
- Servicio interno con 4 usuarios concurrentes: la concurrencia de 4 flujos con 424,4 tok/s agregados de decodificacion cubre equipos pequenos o entornos de evaluacion.
- Referencia de rendimiento para ingenieria de inferencia: util para comparar el coste de distintos runtimes sobre el mismo GGUF y la misma maquina.

## Benchmarks y rendimiento

Rendimiento medido el 2026-12-03 en Intel Core i9-14900KF, AMD Radeon AI PRO R9700 (gfx1201, 32 GB, 2,35 GHz, 613 GB/s, 214 TFLOP/s), Ubuntu 26.04, hrx-loom 0.2.0, frente a llama.cpp ROCm b1396 con el mismo GGUF y los mismos prompts.

| Metrica | llama.cpp | Loom | Margen | Roofline | % roofline |
|---|---|---|---|---|---|
| Decode tok/s, prompt corto | 98,1 | 167,2 | +70 % | 370,2 | 45 % |
| Decode tok/s, contexto 2k | 93,4 | 152,8 | +64 % | 350,2 | 44 % |
| Decode tok/s, contexto 32k | 83,4 | 111,7 | +34 % | 234,8 | 48 % |
| Prefill tok/s, documento 1k | 3.379,2 | 5.062,6 | +50 % | 44.426,3 | 11 % |
| Prefill tok/s, documento 2k | 3.553,7 | 6.923,0 | +95 % | 43.327,7 | 16 % |
| Prefill tok/s, documento 8k | 3.596,6 | 6.946,6 | +93 % | 38.029,4 | 18 % |
| Prefill tok/s, documento 16k | 3.175,4 | 6.298,1 | +98 % | 32.698,0 | 19 % |
| Prefill tok/s, documento 32k | 2.679,5 | 4.479,1 | +67 % | 25.537,8 | 18 % |
| 4 flujos, decode agregado tok/s | 289,9 | 424,4 | +46 % | 1.402,4 | 30 % |
| Decodificacion especulativa, tokens aceptados | n/a | n/a | n/a | n/a | n/a |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: el preset de la R9700 reserva 34.000.000.000 bytes (34 GB) como presupuesto de servicio; el checkpoint int4 debe caber en ese margen, aunque el tamano exacto de los pesos no se publica.
- GPU objetivo: AMD Radeon AI PRO R9700 (gfx1201, 32 GB). La model card no documenta otros dispositivos validados.
- GPU de consumo: no hay datos sobre ejecucion en GPUs consumer; el paquete esta atado a gfx1201 y al runtime hrx-loom.
- Despliegue: `pipx install "hrx-loom[hf]==0.2.0"`, `loom-fetch` para materializar el paquete y `loom-serve` para servir la API OpenAI en el puerto 8080.
- Memoria auxiliar: slabs de 4 MiB para estado y 64 MiB para pesos.
- Latencia y throughput: 167,2 tok/s de decode en prompt corto, 111,7 tok/s a 32k de contexto y 424,4 tok/s agregados con 4 flujos (con espera activa).
- Alternativa de despliegue: llama.cpp ROCm b1396 con el mismo GGUF, que rinde entre un 34 % y un 98 % menos segun la metrica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RecursiveSI-flint-v1.1-int4-loom | no disponible (MoE int4) | 262.144 nativo; 36.864 por peticion en R9700 | 167,2 tok/s decode; 6.946,6 tok/s prefill 8k en R9700 | MIT | Hugging Face, runtime Loom |
| RecursiveSI/flint-v1.1-int4 (checkpoint base) | no disponible | no disponible | no disponible | MIT | Hugging Face |
| Mismo GGUF en llama.cpp ROCm b1396 | el mismo | 35.024 en la configuracion medida | 98,1 tok/s decode; 3.596,6 tok/s prefill 8k | MIT | llama.cpp |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos, composicion del dataset ni evaluaciones de seguridad del checkpoint original.
- Riesgo de alucinacion no evaluado: no hay benchmarks de veracidad ni de calidad publicados.
- Idiomas soportados no disponibles; no se puede garantizar un rendimiento correcto en castellano sin evaluacion previa.
- El contexto por peticion en la R9700 queda limitado a 36.864 tokens por el presupuesto de memoria, muy por debajo de los 262.144 nativos.
- Salida maxima de 4.096 tokens por preset, insuficiente para generaciones largas sin ajuste.
- Sin decodificacion especulativa ni MTP head, por lo que no se puede acelerar la decodificacion por esa via.
- Paquete atado a gfx1201 y a hrx-loom 0.2.0; no hay garantia de funcionamiento en otras GPUs AMD o en CUDA.
- Licencia MIT permite uso comercial, pero conviene verificar la licencia y las condiciones del checkpoint base RecursiveSI/flint-v1.1-int4 antes de desplegar en produccion.
- Los margenes de rendimiento se midieron con una o dos sesiones y sin barrido de tuning; la varianza de la misma ejecucion es de +-3 %.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-fun/RecursiveSI-flint-v1.1-int4-loom
- Checkpoint base: https://huggingface.co/RecursiveSI/flint-v1.1-int4
- Repositorio del runtime Loom: https://github.com/ROCm/hrx-system
- Flujo de trabajo loom-skills: https://github.com/loom-fun/loom-skills
- Sitio del ecosistema Loom: https://loom-fun.github.io/loom-dev/
