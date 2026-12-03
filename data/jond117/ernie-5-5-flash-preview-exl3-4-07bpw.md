# jond117/ERNIE-5.5-Flash-Preview-exl3-4.07bpw

## Resumen

ERNIE-5.5-Flash-Preview-exl3-4.07bpw es una cuantizacion EXL3 de 4,07 bits por peso del modelo baidu/ERNIE-5.5-Flash-Preview, publicada por el usuario jond117. Se trata de un transformer de tipo Mixture of Experts (MoE) con 72.326.948.829 parametros totales en safetensors, pensado para inferencia de texto conversacional y agentica en ingles y chino. La cuantizacion reduce el peso del modelo principal a unos 135 GB e incorpora ademas un drafter especulativo DSpark de 3 capas (`mtp.safetensors`, 10,3 GB) que acelera la decodificacion mediante prediccion multi-token.

El modelo base, desarrollado por Baidu, esta orientado a tareas de agente, razonamiento con modo thinking y tool calling nativo, con una longitud de contexto nativa de hasta 1.048.576 tokens. Esta version cuantizada mantiene esa ventana y anade el soporte de decodificacion especulativa, lo que la hace relevante para despliegues en servidores con varias GPU de 48 GB (por ejemplo, 4x A6000 o 4x L40S) donde un checkpoint en FP8 o MXFP4 no cabria con comodidad.

La ficha se centra en la version cuantizada EXL3, pero muchos datos del modelo base (entrenamiento, benchmarks, capacidades) no estan documentados en la informacion disponible y se indican como tales. La licencia es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), clase `Ernie5_5MoeForCausalLM` en ExLlamaV3 |
| Parametros totales | 72.326.948.829 (safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens nativos; cache Q8 de 524.288 tokens en 4x 48 GB |
| Tipos de cuantizacion | EXL3 4,07 bpw efectivos (receta `mul1`, `-b 4.05 -hq -hb 6 -mb 4`); drafter a 4 bpw en expertos enrutados, 5 bpw en `feature_projection`, 6 bpw en atencion/latent/shared experts |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (21 shards para el modelo principal + `mtp.safetensors` para el drafter) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Baidu con atencion estandar y enrutamiento de expertos; la model card de la cuantizacion no detalla el numero de expertos, la dimension oculta ni la proporcion de parametros activos por token, por lo que esos datos figuran como no disponibles. La innovacion principal que documenta esta ficha es la incorporacion del drafter DSpark de 3 capas, un modulo de prediccion multi-token (MTP) que se carga como componente separado (`component="mtp"`) y permite decodificacion especulativa en ExLlamaV3. El drafter se cuantiza con una receta mixta: 4 bpw en los expertos enrutados, 5 bpw en `feature_projection` y 6 bpw en atencion, capa latente y expertos compartidos.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si el modelo base recibio RLHF, DPO u otras fases de alineamiento. La cuantizacion EXL3 emplea la receta `mul1` con `-hq` (high quality) y bits diferenciados por tipo de capa (`-hb 6` para capas de alta sensibilidad, `-mb 4` para el resto). El resultado son 21 shards de safetensors de aproximadamente 135 GB en total, mas el drafter de 10,3 GB, con un tamano de repositorio de unos 145 GB (155,2 GB reportados por Hugging Face incluyendo metadatos y ficheros auxiliares).

## Capacidades

- Generacion de texto conversacional y de razonamiento con modo thinking, delimitado por etiquetas think (`<ernie:think>` ... `</ernie:think>`).
- Tool calling nativo mediante `<ernie:tool_call>`, integrable en pipelines de agentes.
- Razonamiento multi-paso y flujos agenticos, segun las etiquetas `agent` y `mtp` de la model card.
- Decodificacion especulativa con el drafter DSpark, que acelera la generacion sin cambiar la distribucion objetivo.
- Capacidades multilingues limitadas a ingles y chino.
- Modalidad exclusivamente texto: no hay soporte de vision ni audio documentado.
- Contexto muy largo: hasta 1.048.576 tokens nativos, con cache Q8 de 524.288 tokens que cabe en 4 GPU de 48 GB junto al drafter.

## Casos de uso

- Atencion al cliente automatizada en ingles y chino: el modelo puede mantener conversaciones multi-turno con contexto de cientos de miles de tokens, lo que permite adjuntar historiales completos o bases de conocimiento extensas sin truncar.
- Agentes de codigo y automatizacion de tareas: el tool calling nativo via `<ernie:tool_call>` permite orquestar llamadas a APIs, ejecutar comandos y encadenar pasos en pipelines de CI/CD o entornos de desarrollo.
- Analisis de documentos largos: con 1.048.576 tokens de contexto nativo se pueden procesar informes, expedientes o repositorios completos en una sola pasada, util para resumen y extraccion de entidades.
- Despliegue en servidores multi-GPU de 48 GB: la cuantizacion EXL3 de 4,07 bpw permite servir el modelo en 4x A6000 o 4x L40S con cache Q8 de 524.288 tokens, un escenario inviable con el checkpoint FP8/MXFP4 original.
- Razonamiento asistido con modo thinking: tareas de planificacion, matematicas o diagnostico donde conviene que el modelo exponga su cadena de razonamiento mediante etiquetas think antes de la respuesta final.
- Generacion acelerada en produccion: el drafter DSpark reduce la latencia por token mediante decodificacion especulativa, adecuado para asistentes interactivos con requisitos de tiempo real.
- Investigacion sobre cuantizacion y decodificacion especulativa: el repositorio incluye metricas de perplejidad comparadas con el baseline FP8/MXFP4, util para estudiar el impacto de EXL3 a 4,07 bpw.

## Benchmarks y rendimiento

La model card solo publica perplejidad sobre 2.560 tokens de `illustrious_client.txt`, no benchmarks estandar (MMLU, HumanEval, GSM8K, etc.):

| Variante | Perplejidad |
|---|---:|
| Baseline nativo FP8 / MXFP4 (`baidu/ERNIE-5.5-Flash-Preview`) | 1,4020 |
| EXL3 4,07 bpw (Layer-Split) | 1,4502 |
| EXL3 4,07 bpw (TP4) | 1,4508 |

La degradacion de perplejidad respecto al baseline es de aproximadamente 0,048 puntos (un 3,4 % relativo), practicamente identica entre el modo Layer-Split y TP4. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 135 GB para el modelo principal mas 10,3 GB del drafter, es decir, aproximadamente 145 GB de pesos; con cache Q8 de 524.288 tokens el conjunto encaja en 4 GPU de 48 GB (192 GB).
- GPU recomendadas: 4x A6000 (48 GB), 4x L40S (48 GB) o 4x RTX 6000 Ada (48 GB); el ejemplo de TabbyAPI usa `gpu_split: [41, 41, 40, 41]` para el modelo y `[5, 5, 0, 5]` para el drafter.
- No cabe en GPU de consumo individual (RTX 4090 de 24 GB, RTX 3090 de 24 GB); requeriria al menos 6-7 GPU de 24 GB en layer-split, con rendimiento muy degradado.
- Opciones de despliegue: ExLlamaV3 (requiere el PR turboderp-org/exllamav3#646), TabbyAPI con `draft_mode: mtp`, y backend tensor-parallel nativo o layer-split.
- Latencia y throughput: no disponibles en la informacion proporcionada; el drafter DSpark esta disenado para reducir la latencia por token, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview-exl3-4.07bpw (esta ficha) | 72,3 B (MoE) | 1.048.576 | EXL3 4,07 bpw + drafter DSpark | Apache 2.0 | Hugging Face (jond117) |
| baidu/ERNIE-5.5-Flash-Preview (base) | 72,3 B (MoE) | 1.048.576 | FP8 / MXFP4 | Apache 2.0 | Hugging Face (baidu) |
| Otras cuantizaciones EXL3 del mismo base | 72,3 B (MoE) | 1.048.576 | EXL3 a otros bpw | Apache 2.0 | no disponible en la informacion |

No se dispone de datos de benchmarks comparativos con modelos de otros fabricantes (Qwen, DeepSeek, Llama, etc.) en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a variantes de cuantizacion del mismo checkpoint.

## Limitaciones y advertencias

- Solo soporta ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- Modalidad exclusivamente texto: no hay vision, audio ni otras entradas multimodales.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan tasas de error ni evaluaciones de fidelidad.
- La cuantizacion a 4,07 bpw introduce una degradacion medible de perplejidad (de 1,4020 a 1,4502-1,4508), pequena pero no nula; en tareas sensibles conviene validar contra el modelo base.
- Requiere ExLlamaV3 con el PR #646, que anade `Ernie5_5MoeForCausalLM` y `Ernie5_5MTPModel`; sin ese parche el modelo no carga.
- El drafter DSpark necesita un reparto de GPU especifico (`draft_gpu_split`) y anade complejidad operativa al despliegue.
- No se documentan sesgos conocidos del modelo base ni restricciones adicionales de uso comercial mas alla de la licencia Apache 2.0.
- El repositorio tiene un tamano de 155,2 GB, lo que exige almacenamiento considerable y descargas largas.
- No se publican benchmarks estandar ni evaluaciones de seguridad, por lo que la idoneidad para produccion debe validarse con pruebas propias.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/jond117/ERNIE-5.5-Flash-Preview-exl3-4.07bpw
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- PR de soporte en ExLlamaV3: https://github.com/turboderp-org/exllamav3/pull/646
