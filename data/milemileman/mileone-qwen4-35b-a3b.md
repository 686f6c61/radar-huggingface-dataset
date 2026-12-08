# milemileman/MileOne-Qwen4-35B-A3B

## Resumen

MileOne-Qwen4-35B-A3B es un fine-tune de Qwen4-35B-A3B (arquitectura MoE, 35B parametros totales y 3B activos) orientado a escritura creativa, prosa literaria y roleplay. Lo desarrolla el usuario independiente milemileman como primera entrega publica de la serie MileMile, y no tiene vinculacion con el equipo de Qwen ni con Alibaba. El objetivo declarado es afinar la voz de personaje, el subtexto y el ritmo de escena sin degradar el seguimiento de contexto largo ni las trazas de razonamiento del modelo base.

La innovacion tecnica principal es el uso de LoRA restringido al experto compartido (shared-expert-only LoRA) con solo 9,83 M de parametros entrenables, un 0,03 % del total de pesos, junto con un enmascaramiento de las etiquetas think limitado a la prosa. El entrenamiento completo duro 27 minutos. El resultado es un modelo que se distribuye unicamente como GGUF cuantizado en IQ4_XS (unos 29,07 GiB), pensado para ejecutarse en hardware de consumo con 16 GB de VRAM y 32 GB de RAM mediante llama.cpp.

El modelo es relevante porque demuestra que un ajuste extremadamente ligero sobre un MoE grande puede mejorar de forma medible tareas de roleplay y prosa literaria, manteniendo velocidades de inferencia propias del modelo base (175,1 tok/s en RTX PRO 6000) y sin necesidad de reentrenar pesos completos. Su licencia Apache 2.0 facilita el uso comercial, aunque el modelo esta orientado a ingles y a generacion de ficcion conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con experto compartido, base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (56,4 B en pesos safetensors); el autor lo describe como 35B MoE |
| Parametros activos | 3B (aproximado, segun denominacion A3B del modelo base) |
| Longitud de contexto | no disponible (el modelo base se evalua en contextos de hasta 11,2K tokens en los benchmarks del autor) |
| Tipos de cuantizacion | IQ4_XS (embeddings por capa en iq4_nl, output.weight en q6_k); no se publican otros formatos |
| Idiomas soportados | Ingles (unico idioma declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (unico artefacto publicado, ~29,07 GiB / 31,21 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parametros totales y aproximadamente 3B activos por token, que incluye un experto compartido. Sobre esa base, el autor aplico un LoRA restringido exclusivamente a las capas del experto compartido, con 9,83 M de parametros entrenables (0,03 % del total). El ajuste se realizo mediante SFT seguido de RPO (una variante de optimizacion por preferencias), segun las etiquetas de la model card.

La innovacion destacable es el enmascaramiento de las etiquetas think solo en la porcion de prosa, de modo que el ajuste afecta al estilo de escritura sin romper las trazas de razonamiento del modelo base ni su seguimiento de contexto largo. El entrenamiento completo requirio 27 minutos. Los pesos resultantes se fusionaron en BF16 y se convirtieron a GGUF con las herramientas oficiales de llama.cpp (convert_hf_to_gguf.py y llama-quantize), generando la cuantizacion IQ4_XS. No se detalla el volumen de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de prosa literaria y ficcion: narracion, dialogo, descripcion de escena y voz de personaje.
- Roleplay multi-turno: mantiene personajes coherentes y subtexto en conversaciones largas, con buen rendimiento en suites de contexto largo (RP-9).
- Razonamiento con trazas internas: conserva el modo de razonamiento del modelo base mediante etiquetas think, con presupuesto de razonamiento configurable.
- Seguimiento de contexto largo: evaluado en escenarios de hasta 11,2K tokens sin truncamiento en la mayoria de casos.
- Generacion en ingles: unico idioma declarado; no se documenta soporte multilingue.
- Escritura creativa de un solo tiro (one-shot): cuentos cortos y escenas autonomas, aunque con rendimiento algo inferior al de otros fine-tunes en esta tarea.
- Compatibilidad con llama.cpp y endpoints compatibles (tag endpoints_compatible), lo que permite integrarlo en servidores de inferencia tipo API.
- No se documenta soporte de tool calling, function calling, vision, audio ni capacidades de agente multi-paso.

## Casos de uso

- Roleplay conversacional en frontends tipo SillyTavern: el modelo esta entrenado especificamente para mantener voz de personaje y subtexto en sesiones multi-turno, con cero rechazos en las 20 sesiones de RP-Bench del autor, lo que lo hace adecuado para experiencias de rol sin interrupciones.
- Escritura de ficcion asistida: generacion de escenas, dialogos y descripciones con ritmo y prosa cuidados, gracias al ajuste sobre prosa literaria y al bajo indice de slop (10,77 frente a 19,87 de Artemis-31B en EQ-Bench CW v3).
- Prototipado de narrativa interactiva: integracion en motores de historias ramificadas o juegos de texto donde el modelo debe sostener personajes y contexto durante sesiones largas, aprovechando su rendimiento en contexto largo (8,05 en holdouts de SillyTavern).
- Despliegue local en hardware de consumo: al caber en 16 GB de VRAM y 32 GB de RAM con la cuantizacion IQ4_XS, sirve para estaciones de trabajo modestas o portatiles gaming con llama.cpp u Ollama.
- Servicio de generacion de texto autoalojado: mediante llama.cpp server o endpoints compatibles, se puede exponer como API para aplicaciones de escritura creativa con latencia baja (175,1 tok/s en RTX PRO 6000).
- Generacion de contenido para comunidades de rol y fanfiction: produccion de respuestas de personaje y continuaciones narrativas en ingles, con licencia Apache 2.0 que permite uso comercial y modificacion.
- Experimentacion en investigacion de fine-tuning eficiente: sirve como referencia de que un LoRA de 9,83 M de parametros sobre el experto compartido puede mejorar tareas especificas en 27 minutos de entrenamiento.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor. Todas las comparaciones se hicieron en IQ4_XS, misma GPU (RTX PRO 6000 96 GB) y mismo harness (llama.cpp, temp 0,70-0,75, top_p 0,95, repeat_penalty 1,0, reasoning-budget 512).

| Modelo (IQ4_XS) | RP-9 contexto largo y prosa | Victorias de juez RP-9 | Ficcion autonoma (EQ-CW) | Media combinada |
|---|---:|---:|---:|---:|
| MileOne-Qwen4-35B-A3B | 7,61 (#1) | 16/36 | 7,15 (#2) | 7,39 |
| Qwen4-35B-A3B-Unbound | 7,41 (#2) | 13/36 | 8,63 (#1) | 7,98 |
| Artemis-31B-v1.2 | 6,80 (#3) | 6/36 | 6,20 (#3) | 6,52 |
| Goetia-26B-A4B-v1.7 | 6,59 (#4) | 1/36 | 5,93 (#4) | 6,28 |

| Modelo (IQ4_XS) | Slop EQ-Bench (menor mejor) | Rechazos IA en RP-Bench | NSFW rep/1K (menor mejor) | Ritmo RP-Bench | Velocidad |
|---|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B-Unbound | 5,93 | 0/20 | 411,0 | 1,00 | 157,7 tok/s |
| MileOne-Qwen4-35B-A3B | 10,77 | 0/20 | 387,4 (#1) | 0,94 | 175,1 tok/s |
| Artemis-31B-v1.2 | 19,87 | 0/20 | 476,4 | 0,91 | 57,9 tok/s |
| Goetia-26B-A4B-v1.7 | 29,79 | 0/20 | 466,1 | 0,68 | 205,4 tok/s |

Referencias canonicas de slop citadas por el autor: GPT-5.5 12,92; DeepSeek V4 Flash 21,10; Gemma 4 31B IT 29,48. Las 68 evaluaciones ciegas del roundtable fueron puntuadas por GPT 6.2 Sol, Claude Opus 5.5, Gemini 4 Neon y MiniMax M4. No se publican resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada: unos 29-31 GB para el GGUF IQ4_XS completo; con offload parcial a RAM cabe en 16 GB de VRAM mas 32 GB de RAM, segun el autor.
- GPU recomendadas: RTX PRO 6000 96 GB (hardware de referencia de los benchmarks, 175,1 tok/s); A100 o H100 para despliegue completo en VRAM.
- GPU de consumo: si cabe en tarjetas de 16 GB (RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 4080) con offload de capas a RAM del sistema; no cabe integramente en GPUs de 8-12 GB.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), Ollama y cualquier runtime compatible con GGUF; el tag endpoints_compatible sugiere compatibilidad con APIs de tipo OpenAI.
- Latencia y throughput: 175,1 tok/s en RTX PRO 6000 con IQ4_XS; no se publican cifras para otras GPU.
- Presupuesto de razonamiento: los benchmarks usan --reasoning-budget 512, lo que implica consumo adicional de tokens por respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MileOne-Qwen4-35B-A3B | 35B MoE (3B activos) | no disponible | Roleplay y prosa literaria | Apache 2.0 | GGUF IQ4_XS en Hugging Face |
| Qwen4-35B-A3B-Unbound | 35B MoE (3B activos) | no disponible | Qwen4 sin censura, pesos completos | no disponible | Hugging Face |
| Artemis-31B-v1.2 | 31B denso (Gemma 4) | no disponible | Roleplay | no disponible | Hugging Face |
| Goetia-26B-A4B-v1.7 | 26B MoE (4B activos, Gemma 4) | no disponible | Roleplay, merge | no disponible | Hugging Face |

En la suite de contexto largo y prosa literaria, MileOne lidera (7,61) frente a Unbound (7,41), Artemis (6,80) y Goetia (6,59). En ficcion autonoma, Unbound obtiene la mejor puntuacion (8,63) y MileOne queda segundo (7,15). En slop, Unbound es claramente mejor (5,93 frente a 10,77), mientras que MileOne supera a Artemis y Goetia. En velocidad, Goetia es el mas rapido (205,4 tok/s), seguido de MileOne (175,1 tok/s).

## Limitaciones y advertencias

- Modelo solo en ingles: no se declara soporte de otros idiomas, por lo que su uso en castellano producira resultados degradados.
- Riesgo de alucinacion: como todo modelo generativo de ficcion, puede inventar hechos, nombres y detalles sin base; no es adecuado para tareas de recuperacion de informacion factual.
- Slop relativamente alto: 10,77 en EQ-Bench CW v3, mejor que Artemis y Goetia pero muy por encima de Unbound (5,93); puede producir cliches y formulas repetitivas en textos largos.
- Truncamiento en contextos muy largos: el autor reporta que Unbound trunco en el item de 11,2K tokens de Iris; no se especifica el limite exacto de contexto del modelo.
- Enfoque muy especializado: el ajuste esta orientado a roleplay y prosa; su rendimiento en tareas generales, codigo o matematicas no se ha evaluado y probablemente herede el del modelo base sin mejoras.
- Contenido NSFW: el modelo no rechaza contenido explicito (0/20 rechazos), lo que exige moderacion y politicas de uso en despliegues publicos.
- Distribucion limitada: solo se publica un GGUF IQ4_XS; no hay safetensors fusionados, otras cuantizaciones ni versiones BF16 para reentrenamiento o evaluacion fina.
- Licencia Apache 2.0 permite uso comercial, pero el autor declara que es un experimento comunitario sin afiliacion con Qwen o Alibaba; no hay garantias de soporte ni mantenimiento.
- Los benchmarks proceden del propio autor, con jueces automaticos y sin replicacion independiente; deben tomarse como indicativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/milemileman/MileOne-Qwen4-35B-A3B
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Qwen4-35B-A3B-Unbound: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Artemis-31B-v1.2: https://huggingface.co/TheDrummer/Artemis-31B-v1.2
- Goetia-26B-A4B-v1.7: https://huggingface.co/Naphula/Goetia-26B-A4B-v1.7
- Harness de RP-Bench: https://github.com/LeviTheWeasel/rp-benchmark
- llama.cpp: https://github.com/ggml-org/llama.cpp
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
