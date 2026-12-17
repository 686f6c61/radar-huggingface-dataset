# mradermacher/Lento-1.0-GGUF

## Resumen

Lento-1.0 es un modelo de visión-lenguaje (VLM) orientado a robótica y agentes de uso de robot (*robot-use-agent*), desarrollado por RLinf y cuantizado a GGUF por mradermacher. Resuelve el problema de dotar a sistemas robóticos y de IA encarnada (*embodied AI*) de un modelo capaz de interpretar observaciones visuales y generar acciones o instrucciones de alto nivel, integrable en pipelines de inferencia locales gracias al formato GGUF.

El modelo base cuenta con 27.320.697.856 parámetros (aproximadamente 27,3 mil millones) según los metadatos del Hub, y se distribuye bajo licencia Apache 2.0. La model card lo etiqueta con los identificadores `rlinf`, `rpent` y `ruainfer`, y referencia el preprint arXiv:2612.18627, lo que sugiere un entrenamiento vinculado a un framework de aprendizaje por refuerzo para agentes robóticos. Su relevancia actual radica en que permite ejecutar un VLM de gran tamaño en hardware de consumo mediante cuantización GGUF, algo poco habitual en modelos de robótica de esta escala.

La información pública disponible es limitada: la model card del repositorio cuantizado no detalla arquitectura interna, datos de entrenamiento ni benchmarks, por lo que varios apartados de esta ficha indican explícitamente "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (VLM; detalles internos no publicados en la informacion disponible) |
| Parametros totales | 27.320.697.856 (~27,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; proyector multimodal mmproj en Q8_0 y f16 |
| Idiomas soportados | ingles (segun metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en formato original no especificado |
| Pipeline | robotics |

## Arquitectura y entrenamiento

No se dispone de informacion publicada sobre la arquitectura interna del modelo en la informacion proporcionada. Los metadatos lo identifican como un VLM (*vision-language model*) con soporte multimodal, evidenciado por la presencia de ficheros `mmproj` (proyector multimodal) en las cuantizaciones GGUF. El modelo base es RLinf/Lento-1.0, y las etiquetas `rlinf`, `rpent` y `ruainfer` junto con la referencia arXiv:2612.18627 apuntan a un entrenamiento dentro de un framework de aprendizaje por refuerzo orientado a agentes roboticos, aunque no se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO.

La innovacion destacable de este repositorio concreto no es arquitectonica sino de distribucion: mradermacher ha generado cuantizaciones estaticas GGUF del modelo base, incluyendo el proyector multimodal en dos precisiones (Q8_0 y f16), lo que permite desplegar un VLM de ~27,3 B en entornos con llama.cpp y hardware modesto. No se indican cuantizaciones con imatrix/weighted disponibles en el momento de la publicacion.

## Capacidades

- Procesamiento multimodal: el modelo combina entrada visual y textual (VLM), segun los ficheros `mmproj` y las etiquetas `vlm`.
- Agentes roboticos: disenado para *robot-use-agent* y IA encarnada, es decir, interpretar observaciones del entorno y generar acciones o planes de accion.
- Generacion de texto conversacional: el pipeline y los tags incluyen `conversational`.
- Integracion en pipelines de inferencia locales mediante GGUF (llama.cpp y derivados).
- Capacidades de razonamiento multi-paso y tool calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara ingles; no disponible para otros idiomas.
- Modo de razonamiento explicito (*thinking mode*), audio u otras capacidades especiales: no disponible.

## Casos de uso

- Control de robots manipuladores en laboratorio: el modelo recibe imagenes de camaras y una instruccion en lenguaje natural, y genera la secuencia de acciones o el plan de alto nivel que un controlador de bajo nivel ejecuta. Es adecuado por su naturaleza de VLM orientado a agentes roboticos y porque la cuantizacion GGUF permite ejecutarlo en el propio robot o en una estacion local.
- Prototipado de agentes encarnados en simulacion: integrado en entornos como simuladores de robotica para evaluar politicas de uso de herramientas y acciones antes de pasar a hardware real, aprovechando el formato GGUF para iterar rapido en estaciones de trabajo.
- Asistencia a operarios en tareas de inspeccion: el modelo analiza imagenes de una linea de produccion o de un entorno industrial y responde preguntas sobre el estado de los objetos, generando avisos o instrucciones paso a paso.
- Investigacion en aprendizaje por refuerzo para agentes: al estar vinculado a `rlinf` y `rpent`, puede servir como politica o modelo de referencia en experimentos de RL para agentes que interactuan con entornos visuales.
- Despliegue en edge con recursos limitados: las cuantizaciones Q4_K_S (16,0 GB) y Q4_K_M (17,1 GB), marcadas como "fast, recommended" por el cuantizador, permiten ejecutar el modelo en GPUs de consumo de 24 GB o en configuraciones con offload a CPU, algo inviable con los pesos en precision completa.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece un rango amplio de cuantizaciones (de Q2_K a Q8_0) que permite medir el impacto de la cuantizacion en tareas de percepcion y control roboticos antes de fijar una configuracion de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache ni overhead):
  - Q2_K: ~11,4 GB
  - Q3_K_S: ~12,4 GB; Q3_K_M: ~13,8 GB; Q3_K_L: ~15,1 GB
  - IQ4_XS: ~15,8 GB; Q4_K_S: ~16,0 GB; Q4_K_M: ~17,1 GB
  - Q5_K_S: ~19,1 GB; Q5_K_M: ~19,8 GB
  - Q6_K: ~22,6 GB
  - Q8_0: ~29,2 GB
  - Proyector multimodal adicional: 0,7 GB (mmproj-Q8_0) o 1,0 GB (mmproj-f16)
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano de pesos, Q4_K_M (~17,1 GB mas proyector) encaja en GPUs de 24 GB como RTX 3090 o RTX 4090; Q8_0 (~29,2 GB) requiere GPUs de 40 GB o superiores (A100 40 GB, A100 80 GB, H100) o reparto entre varias GPUs.
- Cabe en GPU de consumo: si, en cuantizaciones Q4 y menores dentro de GPUs de 24 GB; las cuantizaciones Q5 y superiores requieren GPUs profesionales o configuraciones multi-GPU.
- Opciones de despliegue: llama.cpp y derivados compatibles con GGUF (Ollama, LM Studio, llama-cpp-python); el modelo base usa la libreria `transformers`. No se documenta soporte especifico para vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la informacion proporcionada, por lo que no es posible establecer una comparativa rigurosa. Como referencia estructural, el modelo comparte categoria (VLM de ~27 B en GGUF) con otros VLM de tamano similar, pero no se han encontrado en la informacion disponible datos verificables de parametros, contexto, rendimiento ni licencia de esos modelos para incluirlos en una tabla.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Lento-1.0 (GGUF) | ~27,3 B | no disponible | Apache 2.0 | GGUF en Hugging Face; base RLinf/Lento-1.0 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se han publicado evaluaciones; al ser un VLM orientado a percepcion y accion, los errores de interpretacion visual pueden traducirse en acciones incorrectas en entornos roboticos, por lo que se recomienda supervision y validacion en produccion.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada y solo se declara soporte de ingles; el uso en castellano no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, conviene revisar la licencia del modelo base RLinf/Lento-1.0 y las condiciones de los datos de entrenamiento, no detalladas.
- Caveats para produccion: las cuantizaciones de baja precision (Q2_K, Q3_K) pueden degradar la calidad de percepcion visual; el cuantizador marca Q3_K_M como "lower quality" y recomienda Q4_K_S y Q4_K_M como opciones rapidas. No hay cuantizaciones imatrix/weighted disponibles, lo que puede afectar la calidad frente a cuantizaciones ponderadas. El repositorio ocupa 192,6 GB en total por incluir todas las variantes.
- El pipeline declarado es `robotics`, no `text-generation` ni `image-text-to-text`; la integracion con frameworks genericos de chat puede requerir adaptaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Lento-1.0-GGUF
- Modelo base: https://huggingface.co/RLinf/Lento-1.0
- Pagina de resumen y descargas del cuantizador: https://hf.tst.eu/model#Lento-1.0-GGUF
- Preprint referenciado en los tags: arXiv:2612.18627
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
