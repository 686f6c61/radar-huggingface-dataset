# lxkees/Qwen4-35B-A3B-W4A16-langfix-nl

## Resumen

Qwen4-35B-A3B-W4A16-langfix-nl es un fine-tune en neerlandes del checkpoint cuantizado W4A16 de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales con 3.000 millones activos por token. Lo publica el usuario lxkees sobre la base cuantizada de ultimaterex (AutoRound W4A16), y su objetivo es corregir la fuga de caracteres de otros alfabetos (chino, cirilico, arabe) y de palabras en ingles dentro de respuestas en neerlandes, un problema documentado en el modelo original.

El ajuste se realizo con varias rondas de LoRA sobre los expertos compartidos y el `lm_head`, fusionadas despues en los pesos. Segun la model card, reduce las respuestas con texto roto o alfabetos extranjeros de 68 a 7 sobre 180 respuestas, y baja las palabras filtradas por cada 1.000 palabras de 22,4 a 1,49, manteniendo el comportamiento de agente y razonamiento del modelo base. Es relevante para quienes despliegan Qwen4 en neerlandes en produccion con una sola GPU de 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atencion y DeltaNet, expertos enrutados en INT4 y expertos compartidos en BF16 |
| Parametros totales | 35.000 millones (35B), segun el nombre del modelo |
| Parametros activos | 3.000 millones (3B), segun el nombre del modelo |
| Longitud de contexto | no disponible (la model card indica que es la misma que el modelo base, sin cifra) |
| Tipos de cuantizacion | W4A16 INT4 en expertos enrutados, atencion y DeltaNet; FP8 en la tabla n-gram (PLE); BF16 en expertos compartidos; KV cache NVFP4 en la evaluacion |
| Idiomas soportados | nl, en, de, fr, es, it |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (4 shards `model-0000x-of-00004.safetensors`), compressed-tensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, una arquitectura MoE con expertos enrutados y expertos compartidos, atencion estandar combinada con capas DeltaNet, una tabla n-gram en FP8 (PLE) y una capa MTP (multi-token prediction). El checkpoint de ultimaterex aplica cuantizacion AutoRound W4A16 (pesos INT4, activaciones FP16) para reducir el peso a un tamano que cabe en una GPU de 24 GB. Este fine-tune modifica unicamente el `lm_head` (fusionando la LoRA Multilingual-Fix de LPFchan, rango 37) y los MLP de los expertos compartidos (`mlp.shared_expert.{gate,up,down}_proj`, todas las capas, rango 64); el resto de pesos queda igual.

El entrenamiento consistio en varias rondas de LoRA sobre una Intel Arc Pro B60 de 24 GB, con datos sinteticos: autodestilacion con filtro de tokens que penaliza alfabetos extranjeros y palabras funcionales en ingles fuera de bloques de codigo; correcciones reescritas por Gemma 4 12B y filtradas por un juez; prompts sinteticos de asistente de codigo para forzar el seguimiento del idioma de la pregunta; trayectorias de agente de 40 tareas de programacion sinteticas (Java, C, C++, Python); y anclas de divergencia KL frente al modelo original para evitar regresiones en uso de herramientas y trazas de razonamiento. Los datos de entrenamiento no se publican.

## Capacidades

- Generacion de texto en neerlandes, ingles, aleman, frances, espanol e italiano, con calidad mejorada en neerlandes.
- Razonamiento y modo de pensamiento (etiquetas think), con un conjunto duro de razonamiento de 142/144 frente a 143/144 del original.
- Generacion de codigo y tareas de agente multiarchivo: 10,0 de media en una tarea de agente Python con tests ocultos (15 ejecuciones) frente a 9,7 del original.
- Uso de herramientas (tool calling) y trayectorias de agente de varios pasos, preservados mediante anclas KL.
- Seguimiento del idioma de la pregunta aunque el contexto del proyecto este en otro idioma.
- Reduccion de fuga de alfabetos extranjeros y de palabras en ingles en respuestas no inglesas.
- Compatibilidad declarada con vLLM (tags `vllm` y `compressed-tensors`).

## Casos de uso

- Atencion al cliente en neerlandes: respuestas limpias sin caracteres chinos ni cirilicos, con una tasa de errores duros de 6,75 por 1.000 palabras frente a 10,14 del original, adecuado para produccion en Paises Bajos y Belgica.
- Asistente de programacion en neerlandes: el modelo responde en el idioma de la pregunta aunque el contexto del proyecto este en ingles (44/48 frente a 40/48 en preguntas en neerlandes con contexto en ingles), util en equipos bilingues.
- Agentes de codigo multiarchivo: soporta tool calling y trayectorias de varios pasos con 10,0/13 en tests ocultos, apto para pipelines que resuelven tareas sobre repositorios reales como provectus/kafka-ui.
- Despliegue en una sola GPU de 24 GB: la cuantizacion W4A16 permite servir un MoE de 35B en una Intel Arc Pro B60 o una RTX 4090, con vLLM como servidor declarado.
- Generacion de documentacion tecnica en neerlandes: reduce palabras en ingles innecesarias de 188 a 36 en la revision ciega, lo que mejora la legibilidad de manuales y guias.
- Traduccion y localizacion multilingue (de, fr, es, it): mejora en aleman (7-1-0 en revision ciega) y ausencia de caracteres extranjeros, util para contenido en varios idiomas europeos.
- Evaluacion de calidad linguistica: el checkpoint sirve como referencia para medir fuga de idioma con langleak-bench 0.4.1.

## Benchmarks y rendimiento

Calidad en neerlandes (30 preguntas tecnicas, errores marcados por un juez LLM):

| Metrica | Original | Este modelo |
|---|---|---|
| Errores duros por 1.000 palabras ↓ | 10,14 | 6,75 |
| Ingles innecesario por 1.000 palabras ↓ | 3,49 | 0,52 |
| Palabras inventadas por 1.000 palabras ↓ | 2,06 | 1,76 |
| Respuestas sin ningun error | 3 | 7 |

Revision ciega de 60 respuestas en neerlandes (gana este modelo / gana original / empate):

| Aspecto | Este modelo | Original | Empate |
|---|---|---|---|
| Global | 48 | 12 | 0 |
| Idioma neerlandes | 39 | 6 | 15 |
| Contenido tecnico | 19 | 24 | 17 |

Errores marcados por tipo (maximo 12 por respuesta):

| Tipo | Original | Este modelo |
|---|---|---|
| Ingles innecesario ↓ | 188 | 36 |
| Ortografia ↓ | 94 | 76 |
| Frases incomprensibles ↓ | 49 | 34 |
| Gramatica ↓ | 95 | 104 |
| Palabras inventadas ↓ | 47 | 45 |
| Calcos ↓ | 27 | 41 |
| Total ↓ | 506 | 340 |

Seguimiento de idioma:

| Prueba | Original | Este modelo |
|---|---|---|
| Pregunta en ingles, contexto en neerlandes (de 48) | 33 | 31 |
| Prompts de practica (de 24) | 14 | 17 |
| Pregunta en neerlandes, contexto en ingles (de 48) | 40 | 44 |

Fuga de idioma extranjero (langleak-bench 0.4.1, 15 idiomas, 180 respuestas, sin filtro de logits):

| Metrica | Original | Este modelo |
|---|---|---|
| Respuestas con alfabeto extranjero o texto roto ↓ | 68 | 7 |
| Mas palabras extranjeras ↓ | 104 | 26 |
| Palabras filtradas por 1.000 palabras ↓ | 22,4 | 1,49 |

Agente y razonamiento:

| Prueba | Original | Este modelo |
|---|---|---|
| Tarea de agente Python multiarchivo, tests ocultos (media de 13) | 9,7 (3 ejecuciones) | 10,0 (15 ejecuciones) |
| Tareas de agente en neerlandes no vistas en entrenamiento (de 126) | 118 | 126 |
| Conjunto duro de razonamiento (de 144) | 143 | 142 |

Otros idiomas (revision ciega, 40 pares, 8 por idioma; este modelo - original - empate):

| Idioma | Global | Solo idioma |
|---|---|---|
| Aleman | 7-1-0 | 5-1-2 |
| Frances | 5-3-0 | 4-4-0 |
| Italiano | 5-3-0 | 6-1-1 |
| Espanol | 3-5-0 | 3-3-2 |
| Ingles | 2-6-0 | 0-0-8 |

## Requisitos de hardware

- VRAM estimada: el checkpoint esta pensado para una sola GPU de 24 GB (el autor entreno en una Intel Arc Pro B60 de 24 GB); el repo ocupa 42,3 GB en disco, pero la cuantizacion W4A16 reduce la huella de pesos en inferencia.
- GPU recomendadas: Intel Arc Pro B60 (24 GB), NVIDIA RTX 4090 (24 GB); para mayor margen, A100 o H100.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB como la RTX 4090, segun el diseno del checkpoint base.
- Opciones de despliegue: vLLM (declarado en tags y usado en la evaluacion con MTP 1 y KV cache NVFP4); el formato compressed-tensors es especifico de vLLM, por lo que llama.cpp u Ollama no estan confirmados.
- Latencia y throughput: no disponibles; la model card indica que velocidad y memoria son iguales que el modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| lxkees/Qwen4-35B-A3B-W4A16-langfix-nl | 35B totales, 3B activos | no disponible | apache-2.0 | Fine-tune en neerlandes, W4A16 |
| ultimaterex/Qwen4-35B-A3B-W4A16-AutoRound | 35B totales, 3B activos | no disponible | apache-2.0 | Base cuantizada sin ajuste de idioma |
| Qwen/Qwen4-35B-A3B | 35B totales, 3B activos | no disponible | apache-2.0 | Modelo original en BF16 |

## Limitaciones y advertencias

- Las respuestas en ingles son mas debiles en contenido que el original (2-6-0 en revision ciega), aunque sin caracteres extranjeros; el muestreo es pequeno.
- La gramatica (104 frente a 95) y los calcos (41 frente a 27) empeoran ligeramente respecto al original.
- La evaluacion se hizo con un juez LLM (Claude) y muestras pequenas (30-60 respuestas), por lo que los resultados tienen incertidumbre.
- El seguimiento de idioma en prompts de practica mejora (17/24) pero en preguntas en ingles con contexto en neerlandes baja ligeramente (31/48 frente a 33/48).
- Los datos de entrenamiento no se publican; todo el texto es sintetico o generado por modelos Apache-2.0, sin datos personales.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y la LoRA de LPFchan tienen sus propias condiciones que conviene revisar.
- El checkpoint solo funciona con el formato compressed-tensors de vLLM; otros motores de inferencia pueden requerir conversion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el conjunto duro de razonamiento baja de 143 a 142 sobre 144.

## Enlaces

- Hugging Face: https://huggingface.co/lxkees/Qwen4-35B-A3B-W4A16-langfix-nl
- Modelo base cuantizado: https://huggingface.co/ultimaterex/Qwen4-35B-A3B-W4A16-AutoRound
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA multilingue fusionada: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Issue de fuga de idioma: https://github.com/QwenLM/Qwen4/issues/15
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
