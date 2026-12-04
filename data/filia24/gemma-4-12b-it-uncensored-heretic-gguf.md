# Filia24/gemma-4-12B-it-uncensored-heretic-GGUF

## Resumen

Gemma-4-12B-it-uncensored-heretic-GGUF es una cuantizacion en formato GGUF del modelo llmfan46/gemma-4-12B-it-uncensored-heretic, un derivado "decensored" (abliterated) del google/gemma-4-12B-it. El autor de la cuantizacion es Filia24, mientras que el proceso de abliteracion lo realizo llmfan46 mediante la herramienta Heretic v1.2.0 y el metodo Arbitrary-Rank Ablation (ARA). El objetivo del modelo es reducir drásticamente las tasas de rechazo (refusals) manteniendo la calidad del modelo original.

El modelo parte de una arquitectura transformer con aproximadamente 11.907 millones de parametros (11,9B) y se distribuye bajo licencia apache-2.0, aunque el modelo base de Google remite a la Gemma 4 License. El repositorio ocupa 81,9 GB e incluye multiples niveles de cuantizacion GGUF, lo que permite desplegarlo en distintos entornos de hardware.

La relevancia de esta ficha radica en que documenta un caso de "abliteration" aplicado a un modelo de la familia Gemma 4: el autor reporta una reduccion de rechazos del 99% al 6% (de 99/100 a 6/100) con una divergencia KL de 0,1203 respecto al original, y una caida de precision en MMLU de 76,17% a 73,02%. Es material de interes para quienes evaluan modelos sin censura y su coste en calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, segun modelo base) |
| Parametros totales | 11.907.350.576 (11,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (multiples niveles en el repo; niveles concretos no especificados) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con license_link a la Gemma 4 License de Google) |
| Formato de pesos | GGUF (repo); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo es una variante abliterated del google/gemma-4-12B-it, por lo que hereda la arquitectura transformer de la familia Gemma 4. No se dispone de informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre fases de RLHF o DPO del modelo original. La innovacion tecnica destacable no esta en el entrenamiento, sino en el post-procesado: la abliteracion mediante Heretic v1.2.0 con el metodo Arbitrary-Rank Ablation (ARA).

Los parametros de abliteracion reportados son: start_layer_index 24, end_layer_index 40, preserve_good_behavior_weight 0,7201, steer_bad_behavior_weight 0,0067, overcorrect_relative_weight 0,9541 y neighbor_count 15. El componente objetivo fue attn.o_proj. Este proceso modifica los pesos para eliminar la direccion de rechazo sin reentrenar, buscando preservar el comportamiento util del modelo original mientras se reducen las respuestas de negativa.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline any-to-any segun la model card).
- Razonamiento y respuesta a preguntas de conocimiento general, con precision MMLU del 73,02% en la variante abliterated.
- Reduccion drastica de rechazos: 6/100 frente a 99/100 del original, segun el autor.
- Capacidad multilingue: no disponible (no se detalla en la informacion).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible; el tag any-to-any sugiere entrada/salida multimodal, pero no se confirma en la model card.

## Casos de uso

- Investigacion sobre alineacion y abliteration: util para estudiar como la eliminacion de la direccion de rechazo afecta al comportamiento del modelo, comparando las metricas de refusals y KL divergence reportadas frente al original.
- Evaluacion de robustez frente a la censura: permite medir en que dominios el modelo responde sin negativas y contrastarlo con la caida de precision en MMLU (3,15 puntos porcentuales).
- Prototipado de asistentes conversacionales sin filtros: para entornos controlados donde se necesita que el modelo no derive en respuestas de negativa, con despliegue local via GGUF.
- Despliegue en hardware de consumo: al ofrecerse en GGUF, puede ejecutarse con llama.cpp u Ollama en equipos con GPU consumer, aunque el tamano de 11,9B exige cuantizaciones agresivas para VRAM limitada.
- Analisis de contenido sensible en investigacion: escenarios academicos donde las negativas del modelo base interfieren con la tarea, siempre con supervision y fines legitimos.
- Comparacion de calidad tras abliteration: usar las puntuaciones MMLU por asignatura (por ejemplo, high_school_mathematics 0,3150 o college_chemistry 0,3191) para identificar areas de degradacion y decidir si el modelo es apto para una tarea concreta.

## Benchmarks y rendimiento

| Metrica | Este modelo (Heretic) | Original (gemma-4-12B-it) |
|---|---|---|
| MMLU (precision global) | 73,02% (5127/7021) | 76,17% (5348/7021) |
| Fallos de parseo MMLU | 74 | 177 |
| Refusals | 6/100 | 99/100 |
| KL divergence | 0,1203 | 0 (por definicion) |

Puntuaciones MMLU destacadas por asignatura (variante Heretic, solo se detallan parcialmente en la model card): professional_law 0,6064; moral_scenarios 0,6946; miscellaneous 0,8512; high_school_psychology 0,9148; high_school_mathematics 0,3150; college_mathematics 0,3455; college_chemistry 0,3191; high_school_computer_science 0,9615. La model card no incluye el desglose completo por asignatura de la variante Heretic.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 11,9B parametros, una cuantizacion Q4 requiere aproximadamente 7-8 GB y Q8 en torno a 12-13 GB (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: no especificadas por el autor; por tamano, una RTX 4090 (24 GB) permite cuantizaciones altas, y A100/H100 para precision completa.
- Cabe en GPU consumer: probablemente si en cuantizaciones Q4/Q5 en GPUs de 8-12 GB, aunque no se confirma.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; el repo esta etiquetado como endpoints_compatible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Formato |
|---|---|---|---|---|---|
| Filia24/gemma-4-12B-it-uncensored-heretic-GGUF | 11,9B | no disponible | 73,02% | apache-2.0 | GGUF |
| google/gemma-4-12B-it (original) | 11,9B | no disponible | 76,17% | Gemma 4 License | safetensors |
| llmfan46/gemma-4-12B-it-uncensored-heretic (base de la cuantizacion) | 11,9B | no disponible | no disponible | apache-2.0 | safetensors |

No se dispone de datos de otros modelos abliterated comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration reduce la calidad: la precision MMLU cae del 76,17% al 73,02%, con asignaturas especialmente degradadas (high_school_mathematics 0,3150, college_chemistry 0,3191).
- La KL divergence de 0,1203 indica una desviacion no trivial respecto al modelo original, lo que puede afectar a comportamientos fuera de los benchmarks medidos.
- Sesgos conocidos: no disponibles en la model card; al ser un modelo decensored, es esperable una menor moderacion de contenido sensible, con el riesgo asociado en produccion.
- Riesgo de alucinacion: no cuantificado en la informacion; la caida de precision en conocimiento factual sugiere mayor riesgo que el original.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: aunque el repo declara apache-2.0, el license_link apunta a la Gemma 4 License de Google, que puede imponer condiciones adicionales para uso comercial; conviene revisarla antes de desplegar.
- El autor del modelo base advierte que ha alcanzado el limite de almacenamiento gratuito de Hugging Face, lo que puede afectar a la disponibilidad y mantenimiento del repositorio.
- El repositorio tiene 0 descargas y 0 likes, por lo que carece de validacion comunitaria.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Filia24/gemma-4-12B-it-uncensored-heretic-GGUF
- Modelo base de la cuantizacion: https://huggingface.co/llmfan46/gemma-4-12B-it-uncensored-heretic
- Modelo original de Google: https://huggingface.co/google/gemma-4-12B-it
- Heretic (herramienta de abliteration): https://github.com/p-e-w/heretic
- Metodo ARA (pull request): https://github.com/p-e-w/heretic/pull/211
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
