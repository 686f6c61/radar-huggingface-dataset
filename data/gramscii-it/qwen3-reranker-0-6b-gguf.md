# Gramscii-IT/Qwen3-Reranker-0.6B-GGUF

## Resumen

Qwen3-Reranker-0.6B-GGUF es una conversion a formato GGUF del modelo Qwen3-Reranker-0.6B desarrollado por el equipo Qwen de Alibaba Cloud, publicada por el usuario Gramscii-IT. Se trata de un reranker especializado en ranking de texto: recibe una consulta y una lista de documentos y asigna a cada documento una puntuacion de relevancia entre 0 y 1, lo que permite reordenar resultados de un sistema de recuperacion (RAG, busqueda semantica, etc.).

El modelo base cuenta con 595.778.560 parametros, lo que lo situa en la categoria de rerankers ligeros. Esta version concreta esta pensada para su uso con `llama-server --reranking --pooling rank` de llama.cpp, y su principal diferencia respecto a la conversion estandar es la reescritura de la plantilla de chat de reranking: en lugar de incorporar la instruccion por defecto de forma fija, la plantilla expone solo `{query}` y `{document}`, de modo que la instruccion viaja dentro de la propia consulta. Esto permite personalizar la instruccion por tarea, tal como recomienda la model card original de Qwen3.

La relevancia practica de esta ficha es doble: por un lado, ofrece una alternativa de bajo coste computacional para la etapa de reranking en pipelines de recuperacion de informacion; por otro, su formato GGUF permite ejecutarlo en entornos con llama.cpp sin necesidad de infraestructura GPU dedicada. La licencia Apache-2.0 facilita su adopcion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-Reranker-0.6B; transformer, detalles no especificados en la informacion disponible) |
| Parametros totales | 595.778.560 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16 (unica variante publicada en este repositorio) |
| Idiomas soportados | no disponible (la model card recomienda escribir la instruccion en ingles independientemente del idioma de la consulta y los documentos) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base en la informacion proporcionada. El modelo pertenece a la familia Qwen3 y esta especializado en la tarea de reranking: dado un par consulta-documento, el modelo genera una respuesta binaria ("yes" o "no") cuya probabilidad de "yes" se utiliza como puntuacion de relevancia. La plantilla de chat incluye etiquetas think vacias antes de la respuesta del asistente, lo que sugiere que el modelo base fue entrenado con un formato de razonamiento que aqui se neutraliza.

La innovacion tecnica de esta publicacion concreta no reside en los pesos (que son identicos a los originales, convertidos con `convert_hf_to_gguf.py`), sino en la modificacion de la plantilla de reranking mediante `gguf_new_metadata.py`. La plantilla convertida por defecto incorpora la instruccion por defecto y solo expone `{query}` y `{document}`, impidiendo al llamante definir la instruccion por tarea. En esta version, la instruccion se incluye dentro de la consulta, lo que permite adaptar el criterio de relevancia a cada caso de uso sin reentrenar ni modificar los pesos.

## Capacidades

- Ranking de texto: asigna una puntuacion de relevancia (`relevance_score`, probabilidad de "yes" entre 0 y 1) a cada par consulta-documento.
- Personalizacion de la instruccion de ranking: al viajar la instruccion dentro de la consulta, permite definir criterios de relevancia especificos por tarea (por ejemplo, "recupera pasajes que respondan a la consulta" o "recupera documentos que citen la misma entidad").
- Soporte multilingue: la model card recomienda escribir la instruccion en ingles aunque la consulta y los documentos esten en otro idioma; no se especifica la lista de idiomas soportados.
- Integracion con llama.cpp: compatible con `llama-server --reranking --pooling rank`, lo que permite desplegarlo como endpoint HTTP de reranking.
- Formato conversacional: la plantilla utiliza el formato de chat de Qwen (`<|im_start|>` / `<|im_end|>`).
- No se mencionan capacidades de generacion de texto libre, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso; el modelo esta especializado exclusivamente en ranking.

## Casos de uso

- Reranking en pipelines RAG: tras una primera etapa de recuperacion por embeddings, el modelo reordena los fragmentos candidatos segun su relevancia respecto a la consulta del usuario, mejorando la precision del contexto que se entrega al modelo generador. Su tamano reducido permite aplicarlo a decenas de documentos por consulta con coste bajo.
- Busqueda semantica en bases documentales: en un buscador interno, se usa como segunda etapa para reordenar los resultados recuperados por un indice vectorial, con instrucciones adaptadas al dominio (por ejemplo, documentos legales o tecnicos).
- Filtrado de contexto en agentes: antes de inyectar memoria o resultados de herramientas en el prompt de un agente, el reranker descarta los fragmentos con baja puntuacion, reduciendo el consumo de tokens y el ruido en el contexto.
- Atencion al cliente con base de conocimiento: dado un ticket o pregunta, se reordenan los articulos de ayuda candidatos para seleccionar los mas pertinentes antes de que un modelo generativo redacte la respuesta.
- Deduplicacion y seleccion de evidencia: con una instruccion adecuada, el modelo puede puntuar documentos que respondan a un criterio concreto (por ejemplo, que contengan una cifra o una fecha), util para tareas de extraccion y verificacion.
- Despliegue en entornos sin GPU: al estar en formato GGUF f16, puede ejecutarse con llama.cpp en CPU, lo que lo hace adecuado para prototipos, entornos de desarrollo o servicios con presupuesto limitado.
- Evaluacion de calidad de recuperacion: en tareas de benchmarking de sistemas de busqueda, se usa para generar puntuaciones de relevancia automaticas y comparar configuraciones del pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 595,8 millones de parametros en f16, los pesos ocupan aproximadamente 1,2 GB (tamano del repositorio). La VRAM adicional depende del contexto y del numero de documentos procesados por lote.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre puede alojar los pesos; no se especifican modelos concretos en la informacion disponible.
- Cabe en GPU de consumo: si, en tarjetas consumer con 4 GB o mas de VRAM (por ejemplo, gama GTX/RTX de entrada); tambien puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp mediante `llama-server --reranking --pooling rank`, que es el metodo para el que fue preparado este GGUF. No se mencionan otras opciones (vLLM, TGI, Ollama) en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-Reranker-0.6B-GGUF (este) | 595,8 M | no disponible | GGUF | Apache-2.0 | Conversion comunitaria con instruccion en la consulta; pensado para llama.cpp |
| Qwen3-Reranker-0.6B (original) | 595,8 M | no disponible | safetensors | Apache-2.0 | Modelo base de Alibaba Cloud; instruccion configurable por tarea segun su model card |
| Otros rerankers de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de comparacion en la informacion proporcionada |

## Limitaciones y advertencias

- Es un modelo especializado exclusivamente en ranking; no debe usarse para generacion de texto, codigo ni tareas conversacionales generales.
- La puntuacion de relevancia es la probabilidad de "yes" del modelo; no se han publicado datos de calibracion ni de rendimiento en benchmarks, por lo que su calidad relativa frente a otros rerankers no esta cuantificada.
- La model card advierte de que la instruccion debe escribirse en ingles aunque la consulta y los documentos esten en otro idioma; ignorar esta recomendacion puede degradar la calidad del ranking.
- La lista de idiomas soportados no esta disponible; el comportamiento multilingue no esta documentado.
- La longitud de contexto no esta disponible; no se recomienda asumir ventanas largas sin verificacion previa.
- Riesgo de sesgo y alucinacion: no documentado en la informacion disponible; como modelo de ranking, el riesgo de alucinacion se manifiesta como puntuaciones de relevancia erroneas mas que como texto inventado.
- Solo se publica la cuantizacion f16; no hay variantes cuantizadas de menor precision (Q8, Q4, etc.) en este repositorio, lo que limita el ahorro de memoria.
- Es una publicacion comunitaria (246 descargas, 0 likes en el momento de la consulta); conviene validar la plantilla modificada antes de usarla en produccion.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar los terminos del modelo base y citar el trabajo original del equipo Qwen.

## Enlaces

- Repositorio Hugging Face de este modelo: https://huggingface.co/Gramscii-IT/Qwen3-Reranker-0.6B-GGUF
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
- llama.cpp (repositorio del runtime): no disponible en la informacion proporcionada
- Paper o blog del equipo Qwen: no disponible en la informacion proporcionada
- Demos: no disponibles en la informacion proporcionada
