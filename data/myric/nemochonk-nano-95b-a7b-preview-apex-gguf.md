# Myric/NemoChonk-Nano-95B-A7B-Preview-APEX-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) desarrollado por Mistral AI en colaboracion con la NVIDIA Nemotron Coalition, dentro de la familia que el autor denomina Mistral 5 Nano. El modelo cuenta con 98.492.739.727 parametros totales y 7.000 millones de parametros activos por token (de ahi el sufijo A7B), lo que permite un coste de inferencia propio de un modelo de 7B con la capacidad de representacion de uno de ~95B. Emplea 512 expertos enrutados distribuidos en 44 capas, con un banco de expertos de aproximadamente 51.500 millones de parametros entrenado nativamente en formato MXFP4.

Esta ficha corresponde a la version cuantizada en GGUF publicada por el usuario Myric bajo el esquema APEX a 4,9 bits por peso (49 GB repartidos en tres shards), generada con llama.cpp en el commit `28c8a81`, que incorpora la arquitectura `nemochonk` fusionada. La relevancia practica de esta publicacion es doble: por un lado, permite ejecutar un modelo MoE de casi 100.000 millones de parametros en hardware de gama alta de consumo o en estaciones unificadas como la NVIDIA GB10; por otro, preserva de forma literal los bancos de expertos MXFP4 originales en lugar de recuantizarlos, lo que reduce la perdida de calidad respecto al modelo base.

El modelo esta orientado a generacion de texto, razonamiento con niveles de esfuerzo configurables (`low`, `high`, `max`), uso de herramientas y tareas agenticas de programacion. La cuantizacion incluye dos matrices de importancia (imatrix) publicadas junto a los pesos, una ponderada hacia codigo y otra de prosa general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con arquitectura `nemochonk` en llama.cpp; incluye cabecera MTP y encoder de vision en el modelo base (no cuantizado en este repo) |
| Parametros totales | 98.492.739.727 (~98,5 B) |
| Parametros activos | ~7 B (sufijo A7B); el banco de expertos enrutados suma ~51,5 B en 512 expertos y 44 capas |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF APEX 4,9 bpw estructural (atencion Q6_K, expertos compartidos Q8_0, embeddings/salida Q6_K, cabecera MTP Q4_K, normas y sesgos en F32, bancos de expertos nativos MXFP4 copiados sin recuantizar) |
| Idiomas soportados | No disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (categoria `other`) |
| Formato de pesos | GGUF (3 shards, 49 GB) mas dos ficheros imatrix GGUF de 542 MB cada uno y un fichero `.recipe` de asignacion por tensor |

## Arquitectura y entrenamiento

El modelo es un transformer Mixture-of-Experts con 512 expertos enrutados repartidos en 44 capas, un bloque de expertos compartidos tipo shortcut MoE, un router con sesgos, un indexer DSA y una cabecera MTP (multi-token prediction) para decodificacion especulativa. El banco de expertos fue entrenado nativamente en MXFP4 (con el proceso de entrenamiento en MXFP8 y posterior conversion a MXFP4, segun indica la model card), por lo que no existe una version en bf16 de los expertos en el modelo base. La cuantizacion APEX aprovecha esta circunstancia copiando literalmente los 58 bancos de expertos nativos MXFP4 y cuantizando unicamente el resto del apilamiento denso y de atencion.

Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La model card si menciona que el modelo se entreno con optimizadores Muon y AdamW. La cuantizacion se genero con llama.cpp en el commit `28c8a81`, leyendo el formato `params.json` de Mistral mediante `--mistral-format` (requiere `mistral-common` en el entorno de conversion). Se calcularon dos matrices de importancia: `laguna_calib_codeweighted` (ponderada hacia codigo, usada para la cuantizacion publicada) y `calibration_datav3` (prosa general, incluida para comparacion). El proceso verificado transforma 59,9 GB en bf16 pass-through en 49 GB cuantizados, con 1075 tensores totales: 58 bancos de expertos MXFP4 nativos y 542 tensores cuantizados o preservados.

## Capacidades

- Generacion de texto conversacional y razonamiento en varios niveles de esfuerzo (`low`, `high`, `max`) configurables mediante la plantilla de chat, con `high` como valor por defecto.
- Programacion y reparacion de codigo en contextos agenticos: la evaluacion publicada cubre algoritmos generales, reparacion de bases de codigo existentes, tareas de nivel frontier y reparacion multiarchivo.
- Uso de herramientas (tool calling) mediante bucle de agente real con operaciones de shell, lectura, escritura y edicion de ficheros.
- Razonamiento multi-paso y ejecucion de tareas largas: la suite de 42 tareas se completo con 88.917 tokens de salida (unas 2.117 por tarea) en 56 minutos de reloj.
- Decodificacion especulativa mediante cabecera MTP (el drafter GGUF no esta incluido en este repositorio y debe construirse aparte).
- Capacidades multimodales en el modelo base: el `params.json` define un `vision_encoder`, pero los pesos de vision no se cuantizaron en esta publicacion, que es solo texto entrada/salida.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agente de programacion autonomo en local: el modelo puede ejecutar bucles de tool calling con bash, lectura, escritura y edicion sobre un repositorio real, como demuestra la suite de 42 tareas con 42/42 aprobadas. Es adecuado porque combina razonamiento de nivel frontier con un coste de inferencia de 7B activos.
- Reparacion de bases de codigo existentes: los resultados de 5/5 tareas de hard-repair (59/59 tests) y 3/3 de reparacion multiarchivo (27/27 tests) indican que el modelo localiza y corrige fallos en proyectos ya existentes, no solo genera codigo desde cero.
- Despliegue en estacion de trabajo con memoria unificada: con 49 GB de pesos en GGUF cabe en una NVIDIA GB10 de 122 GB unificados, permitiendo servir el modelo con `llama-server` sin GPU de datacenter.
- Asistente de codigo con requisitos de soberania de datos: al ejecutarse integramente en local con llama.cpp, evita enviar codigo propietario a APIs externas, algo relevante para equipos con restricciones de confidencialidad.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio incluye dos imatrix, un fichero `.recipe` con la asignacion por tensor y un dataset de benchmarks (`apex-quant-benchmarks`), lo que permite reproducir y comparar esquemas de cuantizacion sobre la misma arquitectura.
- Servicio de inferencia con niveles de razonamiento ajustables: la plantilla de chat expone `low`, `high` y `max`, de modo que un mismo despliegue puede atender consultas rapidas con esfuerzo bajo y tareas complejas con esfuerzo maximo.
- Generacion de codigo en pipelines automatizados: el modelo es compatible con endpoints (`endpoints_compatible`) y con la API de llama.cpp, por lo que puede integrarse como paso de generacion o revision en flujos de CI.

## Benchmarks y rendimiento

Suite agentica de programacion de 42 tareas, ejecutada con pytest en ejecuciones nuevas, mediante un bucle real de uso de herramientas (bash/read/write/edit), sobre una NVIDIA GB10 (122 GB unificados) con llama.cpp en el commit `28c8a81`:

| Suite | Tareas | Aprobadas |
|---|---:|---:|
| Algoritmos generales | 25 | 25/25 |
| Hard-repair (base de codigo existente) | 5 | 5/5 (59/59 tests) |
| Frontier (nivel hard-coder) | 9 | 9/9 (142/142 tests) |
| Reparacion multiarchivo (tier4a) | 3 | 3/3 (27/27 tests) |
| **Total** | **42** | **42/42 (100,0 % de puntuacion media, 0 vacios)** |

La ejecucion se realizo al primer intento, sin reintentos, con 88.917 tokens de salida (aproximadamente 2.117 por tarea) y 56 minutos de tiempo total.

Perplejidad en wikitext-2 raw (chunks exactos, 577@512, con `llama-perplexity`):

| Version | PPL wikitext-2 |
|---|---|
| bf16 pass-through | 6,8535 ± 0,0445 |
| APEX 4,9 bpw estructural | 6,8800 ± 0,0448 (+0,0265, ~0,4 sigma, dentro del ruido) |

Rendimiento con `llama-bench` en modo solo (8 hilos): pp512 de 1.008 ± 12 y tg128 de 39,4 ± 0,02 tokens por segundo.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 49 GB para los pesos GGUF APEX 4,9 bpw, mas el espacio de cache KV y overhead del runtime; el repositorio completo ocupa 53,1 GB.
- GPU recomendadas: NVIDIA GB10 (122 GB unificados) es el hardware sobre el que se publicaron las mediciones; el modelo tambien cabe en A100 80 GB, H100 80 GB o H200 en configuracion de una sola GPU.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en tarjetas de 32 GB en una sola unidad; seria necesario repartir los shards entre varias GPU o usar memoria del sistema con `llama.cpp` (descarga parcial de capas, con la penalizacion de velocidad correspondiente).
- Opciones de despliegue: `llama-server` y `llama-cli` de llama.cpp en el commit `28c8a81` o posterior (la arquitectura `nemochonk` se fusiono en ese commit); el autor indica compatibilidad con endpoints. No se mencionan otras opciones como vLLM, TGI u Ollama para esta cuantizacion concreta.
- Comando de referencia: `llama-server -m NemoChonk-Nano-95B-A7B-Preview-APEX-4.9bpw.gguf -ngl 99 --jinja`.
- Muestreo recomendado por la model card: `temperature 1.0`, `top_p 1.0`, `min_p 0.005`.
- Latencia y throughput medidos: 39,4 tokens por segundo en generacion (tg128) y 1.008 tokens por segundo en prefill (pp512) con 8 hilos en GB10.

## Comparativa con modelos similares

No se dispone de datos comparativos de otros modelos en la informacion proporcionada. Los unicos puntos de comparacion disponibles son internos al propio repositorio: el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` en bf16 pass-through (59,9 GB, PPL 6,8535 en wikitext-2) frente a esta cuantizacion APEX 4,9 bpw (49 GB, PPL 6,8800).

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (base) | 98,5 B totales / 7 B activos | no disponible | mistral-5-ecosystem-open-weight-license | bf16 pass-through con expertos MXFP4 |
| NemoChonk-Nano-95B-A7B-Preview APEX 4,9 bpw (esta ficha) | 98,5 B totales / 7 B activos | no disponible | mistral-5-ecosystem-open-weight-license | GGUF en 3 shards (49 GB) |

## Limitaciones y advertencias

- La cuantizacion no es una conversion desde bf16 real: el fichero bf16 del repositorio es un pass-through cuyos tensores de expertos son los pesos MXFP4 entrenados. La imatrix se calculo a partir de activaciones obtenidas por la ruta de dequantizacion en memoria de la propia arquitectura.
- Solo se ha verificado el modo texto entrada/salida. Los pesos de vision definidos en `params.json` (`vision_encoder`) no se cuantizaron, por lo que no hay soporte multimodal en esta publicacion.
- El drafter GGUF para decodificacion especulativa MTP no esta incluido; debe construirse a partir de la arquitectura fusionada.
- La asignacion APEX es estructural: la sensibilidad por tensor medida con `transformers` queda pendiente porque no existe una clase `transformers` para la arquitectura `nemochonk`.
- Requiere llama.cpp en el commit `28c8a81` o posterior; versiones anteriores no reconocen la arquitectura.
- La licencia `mistral-5-ecosystem-open-weight-license` es de categoria `other`; las condiciones exactas de uso comercial deben consultarse en el enlace de licencia del modelo base antes de desplegarlo en produccion.
- No se dispone de informacion sobre idiomas soportados, sesgos conocidos, tasas de alucinacion ni longitud de contexto, por lo que estos aspectos deben validarse antes de un uso en produccion.
- Los benchmarks publicados son internos del autor de la cuantizacion (suite propia de 42 tareas agenticas y perplejidad en wikitext-2), no evaluaciones estandarizadas de terceros.
- El rendimiento medido (39,4 tokens por segundo) corresponde a una GB10 con 8 hilos; en configuraciones con descarga de capas a RAM el throughput sera sustancialmente menor.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/Myric/NemoChonk-Nano-95B-A7B-Preview-APEX-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Commit de llama.cpp con la arquitectura `nemochonk`: https://github.com/ggml-org/llama.cpp/commit/28c8a81
- Dataset de benchmarks de cuantizacion APEX: https://huggingface.co/datasets/Myric/apex-quant-benchmarks
