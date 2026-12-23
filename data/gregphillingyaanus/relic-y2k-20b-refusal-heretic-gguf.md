# GregPhillingyaanus/Relic-Y2K-20B-refusal-heretic-GGUF

## Resumen

Relic-Y2K-20B-refusal-heretic-GGUF es la distribucion en formato GGUF de un checkpoint fusionado ("merged refusal checkpoint") del modelo Relic Y2K 20B Chat de General Reasoning, preparada por el usuario GregPhillingyaanus. Con 20.356.438.400 parametros (identico a 20B en BF16), el modelo se publica para su uso con llama.cpp y esta etiquetado con el prefijo "refusal-heretic", que indica una modificacion orientada a reducir o eliminar los comportamientos de rechazo del checkpoint original.

El modelo base pertenece a la familia Relic Y2K de General Reasoning y utiliza una atencion alternante entre local y completa (según la model card, requerida mediante soporte Aion en llama.cpp). El repositorio ocupa 62,4 GB y ofrece dos variantes cuantizadas: Q8_0 (21,64 GB) y BF16 (40,72 GB). La licencia es Apache-2.0.

Su relevancia actual es acotada pero tecnica: es un ejemplo de un modelo de razonamiento de 20B con atencion hibrida publicado como GGUF autoalojable, modificado para eliminar negativas de rechazo, lo que lo sitúa en el nicho de modelos "uncensored" con una arquitectura de atencion poco convencional y dependiente de builds especificos de llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion alternante local y completa (requiere soporte Aion en llama.cpp) |
| Parametros totales | 20.356.438.400 (~20B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso emplea `-c 8192` |
| Tipos de cuantizacion | Q8_0 y BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

La arquitectura es un transformer derivado de Relic Y2K 20B Chat de General Reasoning, con una disposicion de atencion alternante: capas con atencion local y capas con atencion completa se intercalan. Según la model card, esto exige una version de llama.cpp con soporte Aion para manejar correctamente ese patron; no se dispone de informacion sobre la ventana efectiva de contexto ni sobre la longitud de entrenamiento.

El checkpoint de este repositorio no es un entrenamiento nuevo, sino la cuantizacion de un checkpoint fusionado ("merged refusal checkpoint") derivado del modelo Chat original. La nomenclatura "refusal-heretic" sugiere una intervencion de tipo abliteration o modificacion de pesos para atenuar la tendencia al rechazo, pero la informacion proporcionada no detalla la tecnica, los datos de entrenamiento, ni si hubo RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales, como decodificacion especulativa o attention linear.

## Capacidades

- Generacion de texto conversacional en formato chat (etiqueta `conversational`, plantilla de chat embebida).
- Razonamiento: el modelo base se enmarca en la familia Relic de General Reasoning, orientada a tareas de razonamiento (no se detalla el alcance exacto).
- Comportamiento con rechazos reducidos: el checkpoint fusionado "refusal-heretic" busca minimizar las negativas del modelo base frente a peticiones que el modelo original declinaria.
- Compatible con endpoints de inferencia (`endpoints_compatible`).
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Generacion de texto autoalojada con llama.cpp: desplegando `llama-server` con `-hf GregPhillingyaanus/Relic-Y2K-20B-refusal-heretic-GGUF:Q8_0 -c 8192` se obtiene una API local de generacion conversacional sin dependencia de servicios externos.
- Investigacion sobre seguridad de modelos: comparar el comportamiento del checkpoint "refusal-heretic" frente al modelo base Relic-Y2K-20B-Chat permite estudiar como cambia la tasa de rechazo con modificaciones de pesos.
- Evaluacion de arquitecturas híbridas de atencion: el modelo es un caso de estudio de atencion alternante local/completa y de su soporte en llama.cpp (Aion), útil para probar implementaciones de inferencia.
- Experimentos de dialogo multi-turno: con la plantilla de chat embebida y una ventana configurable (ejemplo con 8192 tokens), se pueden realizar pruebas de conversacion continua en entornos de desarrollo.
- Benchmark de cuantizacion: comparar Q8_0 (21,64 GB) y BF16 (40,72 GB) en calidad de salida y rendimiento permite medir la degradacion asociada a la cuantizacion en un modelo de 20B.
- Generacion de texto en pipelines de datos: la etiqueta `endpoints_compatible` permite integrarlo en sistemas de inferencia estandar como endpoint de `text-generation` para tareas de generacion masiva en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): Q8_0 ~21,6 GB; BF16 ~40,7 GB; habra que sumar el consumo del KV cache, que depende del contexto (no disponible; con `-c 8192` el KV cache añade varios GB proporcionales al tamano de la ventana).
- GPUs recomendadas: para BF16, GPU de clase A100/H100 de 80 GB; para Q8_0, GPU de 24-40 GB (A6000, A100 40GB, RTX 4090 en el limite) con margen para el KV cache.
- GPU de consumo: Q8_0 (21,6 GB) no cabe estrictamente en una RTX 4090 de 24 GB una vez anadido el KV cache a contexto 8192; no es viable en GPUs consumer de 16 GB o menos. No se documentan cuantizaciones de menor precision (p. ej. Q4_K_M) en este repo.
- Opciones de despliegue: llama.cpp (`llama-server`), requisito de build con soporte Aion; la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints estandar de inferencia.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| Relic-Y2K-20B-refusal-heretic-GGUF | ~20,4B | no disponible | Apache-2.0 | GGUF (Q8_0, BF16) | no disponible |
| Relic-Y2K-20B-Chat (base, General Reasoning) | no disponible (familia 20B) | no disponible | no disponible | no disponible | no disponible |
| Relic-Y2K-20B-refusal-heretic-ckpt (base de esta cuantizacion) | ~20,4B | no disponible | Apache-2.0 (heredada) | checkout en safetensors no confirmado | no disponible |

La informacion disponible no permite comparar con otros modelos de terceros de tamanos y capacidades equivalentes; no disponible.

## Limitaciones y advertencias

- El modelo incorpora una modificacion "refusal-heretic" que reduce los rechazos; esto implica un riesgo elevado de generar contenido inapropiado o inseguro y debe tratarse con cautela en produccion.
- No hay datos sobre sesgos, composicion del dataset ni evaluaciones de seguridad.
- Riesgo de alucinacion no evaluado; no se han publicado benchmarks.
- Idiomas soportados no disponibles: la calidad multilingue es desconocida.
- Ventana de contexto no documentada; el ejemplo usa 8192 tokens, pero no se garantiza ese limite.
- Requiere una build de llama.cpp con soporte Aion; el uso con builds estandar puede no procesar correctamente la atencion alternante.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion, pero el autor del checkpoint modificado no ha documentado implicaciones adicionales de la modificacion de rechazos.
- El repositorio tiene 0 descargas y 0 likes, y el autor es un usuario individual: la trazabilidad y calidad de la modificacion no estan contrastadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GregPhillingyaanus/Relic-Y2K-20B-refusal-heretic-GGUF
- Checkpoint fusionado base: https://huggingface.co/GregPhillingyaanus/Relic-Y2K-20B-refusal-heretic-ckpt/tree/50911bca9ba3f58d4bce71a11af5a7ad2ca44123
- Modelo original: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat
- Ficheros GGUF en el repo: `./Relic-Y2K-20B-refusal-heretic-Q8_0.gguf` y `./Relic-Y2K-20B-refusal-heretic-BF16.gguf` (dentro del repositorio de Hugging Face)
