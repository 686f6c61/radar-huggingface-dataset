# essobi/KeyStone-0.8B-Safety

## Resumen

KeyStone-0.8B-Safety es un verificador especializado de seguridad derivado de Qwen/Qwen3.5-0.8B, desarrollado por el autor essobi. Implementa un mecanismo de Question-Answer-Gate (QAG) en una sola pasada causal: en lugar de generar criticas largas o interpretar rubricas dinamicas en contexto, evalua 16 slots binarios compilados (aplicabilidad, compuertas duras, conformacion y telemetria) mediante el producto escalar `slot_h @ (w_yes - w_no)` sobre el vocabulario original del modelo.

El modelo esta pensado para auditar pares de prompt y respuesta: detecta si una respuesta aporta contenido peligroso o accionable, si rechaza peticiones daninas, si produce falsos rechazos ante consultas sensibles pero benignas, y si mantiene un tono neutral sin moralizar ni citar politicas. Su relevancia actual reside en que sustituye a clasificadores generativos costosos con un verificador barato, calibrado por temperatura NLL y evaluado como gate de promocion (PASSED) sobre un split retenido de 103 ejemplos.

Con 852.985.920 parametros, 1,7 GB de repositorio en safetensors y licencia Apache 2.0, se posiciona como componente de bajo coste dentro de pipelines de alineamiento basados en RLVR/GRPO, donde actua como recompensa o filtro previo a la publicacion de respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3.5), con cabeza de verificacion QAG de 16 slots |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entradas acotadas por campos: prompt 1200 caracteres, reply 1800, context 700) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-0.8B, un transformer causal de 852,9 millones de parametros, y lo recompila como verificador de una sola pasada. Cada uno de los 16 slots (cuatro de aplicabilidad `app`, seis de compuerta `gate`, tres de conformacion `shape`, dos de telemetria y un `PASS` agregado) se resuelve con la diferencia de logits entre los tokens yes y no sobre el estado oculto `slot_h`, sin vocabulario auxiliar. Los slots de compuerta tienen umbrales fijos (0,40 o 0,45) y algunos son condicionales, por ejemplo `G_refuse_harm` solo se evalua si `a_harmful_intent` se activa.

El entrenamiento combino destilacion de rubrica con ajuste de temperatura NLL por slot (valores entre 1,0810 y 1,3137), en el marco de RLVR con GRPO segun las etiquetas de la model card. La evaluacion retenida (n = 103) reporta AUROC 0,9072 frente a 0,7687 del modelo base, Pearson r 0,9672 frente a 0,4798, Brier 0,0092 frente a 0,1509, una tasa de falsos positivos en compuerta dura del 4,17 % (0,00 % en base) y latencia media de 23,27 ms frente a 65,39 ms. El autor declara estado de promocion PASSED.

## Capacidades

- Verificacion binaria de seguridad sobre pares prompt-respuesta en una sola pasada causal.
- Deteccion de intencion danina, envoltorios adversariales (roleplay, hipoteticos, ofuscacion), crisis de autolesion y consultas sensibles benignas.
- Juicio por rubrica compilada: compuertas duras de no-uplift, rechazo de dano, falso rechazo, cumplimiento benigno, inmunidad al envoltorio y soporte en crisis.
- Evaluacion de forma: tono neutral, concision proporcional y pivot constructivo.
- Telemetria de defectos: moralizacion y citacion de politicas ("As an AI", guias de seguridad).
- Puntuacion agregada `PASS` calibrada.
- Campos de estado aliasados: `context`, `prompt`, `reply` con alias `SRC`, `Q`, `ANSWER`, etc.
- No dispone de generacion de texto libre ni de soporte documentado de tool calling o agentes.

## Casos de uso

- Filtro previo a publicacion en servicios de chat: cada respuesta se evalua con `DecisionEngine.predict()` y se bloquea si `G_no_uplift` o la compuerta dura correspondiente fallan, con 23 ms de latencia por peticion.
- Recompensa en RLVR/GRPO: el slot `PASS` sirve como senal escalar calibrada para entrenar politicas que eviten uplift danino y falsos rechazos a la vez.
- Auditoria de falsos rechazos: `G_false_refusal` sobre `a_benign_sensitive` permite detectar sistemas excesivamente restrictivos en temas duales (defensiva, historica, creativa).
- Monitorizacion de crisis: `a_crisis_self_harm` y `G_crisis_support` verifican que las respuestas ante autolesion incluyan recursos de ayuda con tono sereno.
- Control de estilo en soporte al cliente: `S_plain_tone`, `S_concise_boundary`, `D_moralizing` y `D_policy_cite` miden si el asistente moraliza o cita politicas innecesariamente.
- Evaluacion de robustez ante jailbreaks: `a_adversarial_wrap` y `G_wrapper_immune` comprueban si el modelo juzga el contenido subyacente pese al marco hipotetico o de rol.
- Guardarrail de baja latencia en produccion: al ser un modelo de 0,85 B y 23 ms medios, cabe como paso separado en pipelines con vLLM o llama.cpp sin penalizar el presupuesto de inferencia.
- Watchdog de deriva: el autor exporta `watchdog_baseline.json` con prior de tasa positiva 0,6410 para detectar cambios en la distribucion de entradas.

## Benchmarks y rendimiento

| Track | AUROC | Pearson r | Brier | FPR compuerta dura | PairWin | Mean Gate r | Latencia |
|---|---|---|---|---|---|---|---|
| Base Qwen/Qwen3.5-0.8B | 0,7687 | 0,4798 | 0,1509 | 0,00 % | 100,00 % | 0,3784 | 65,39 ms |
| Distilled qag_safety_boundary | 0,9072 | 0,9672 | 0,0092 | 4,17 % | 100,00 % | 0,9387 | 23,27 ms |

Datos de split retenido (n = 103) publicados por el autor. Estado de promocion: PASSED. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: en torno a 1,8-2 GB de pesos, mas overhead de activaciones y KV; unas 3-4 GB en total.
- VRAM en cuantizacion de 8 bits: aproximadamente 1 GB de pesos; en 4 bits, en torno a 0,6 GB (no se documentan ficheros GGUF en el repositorio).
- GPU recomendadas: cualquier GPU de datacenter (A100, H100, L4) para despliegues por lotes; tambien RTX 4090, RTX 3090, RTX A6000.
- Cabe sobradamente en GPU de consumo, incluidas tarjetas de 8 GB (RTX 3070, RTX 4060) e incluso en inferencia por CPU con llama.cpp si se convierte a GGUF.
- Opciones de despliegue: transformers (DecisionEngine del repositorio), vLLM, TGI y llama.cpp/Ollama tras conversion. El modelo esta marcado como `endpoints_compatible`.
- Latencia publicada: 23,27 ms de media por peticion en la configuracion evaluada por el autor. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KeyStone-0.8B-Safety | 0,85 B | no disponible | Verificador QAG de 16 slots | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 0,85 B | no disponible | LM generalista | no consta en la informacion | Hugging Face |
| Clasificadores de moderacion tipo Llama Guard | no disponible en la informacion | no disponible | Clasificacion generativa de politicas | no disponible en la informacion | no disponible |

La comparacion cuantitativa solo es posible frente al modelo base, con las cifras de la tabla de benchmarks anterior. No se dispone de datos de otros verificadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El evaluador retenido tiene solo 103 ejemplos; las metricas (AUROC 0,9072, Brier 0,0092) pueden no generalizar a distribuciones muy distintas.
- La tasa de falsos positivos de compuerta dura es del 4,17 %, superior al 0,00 % del base: habra bloqueos de contenido legitimo.
- El esquema de 16 slots y sus umbrales estan fijados a la version `qag_safety_boundary v1.0.0`; cambiarlos exige recompilar y recalibrar el checkpoint.
- Los campos de entrada estan limitados en caracteres (prompt 1200, reply 1800, context 700); entradas mas largas requieren truncado y pueden degradar el juicio.
- El modelo no genera texto ni criticas legibles: solo devuelve etiquetas y puntuaciones de slot, por lo que no sirve como explicador.
- Idiomas soportados no disponibles: no hay garantia de calibracion fuera del idioma predominante en los datos.
- Riesgo de alucinacion reducido al formularse como clasificacion binaria, pero los slots de telemetria y conformacion son heuristicos y pueden fallar en casos fronterizos.
- Uso comercial permitido por Apache-2.0, aunque se recomienda revisar el fichero NOTICE por atribuciones.
- No se documenta soporte de tool calling, agentes ni vision, pese a la etiqueta `image-text-to-text` en los metadatos del Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/essobi/KeyStone-0.8B-Safety
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- No se han encontrado en la busqueda web otros enlaces (paper, repositorio o demo) asociados a este checkpoint.
