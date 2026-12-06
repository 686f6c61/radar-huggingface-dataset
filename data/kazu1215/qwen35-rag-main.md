# kazu1215/qwen35-rag-main

## Resumen

qwen35-rag-main es un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.5-0.8B, integrado posteriormente en los pesos del modelo original. Lo desarrolla el usuario kazu1215 en el contexto del proyecto final del curso de LLM del laboratorio Matsuo (Universidad de Tokio), centrado en recuperacion aumentada de generacion (RAG). El modelo resuelve la tarea de responder preguntas en japones a partir de documentos de contexto recuperados, es decir, un escenario tipico de question answering sobre corpus documentales.

El modelo parte de una arquitectura Qwen3.5 de 0,8 mil millones de parametros (852.985.920 parametros totales segun los pesos en safetensors) y se ha especializado con datos de JSQuAD y JEMHopQA, ambos corpus de comprension lectora y QA multi-salto en japones. El resultado es un modelo pequeno, orientado a inferencia economica, que prioriza el anclaje a la evidencia documental frente a la generacion libre.

Su relevancia practica reside en que demuestra un flujo completo de especializacion de un modelo compacto para RAG con datos abiertos y licencia compatible (CC BY-SA 4.0), lo que facilita su reproduccion y su uso en entornos con restricciones de recursos. No obstante, la informacion publicada sobre el modelo es muy limitada: no hay model card detallada, ni resultados de benchmarks, ni especificaciones de contexto o cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, segun tag `qwen3_5`) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo solo con safetensors) |
| Idiomas soportados | no disponible en la model card; los datos de entrenamiento son en japones |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3.5-0.8B, un transformer decoder-only de pequeno tamano. El autor aplico LoRA sobre el modelo base y fusiono los adaptadores en los pesos finales, de modo que el repositorio contiene un unico conjunto de pesos safetensors sin adaptadores separados. No se detalla la configuracion del entrenamiento (rango de LoRA, tasa de aprendizaje, numero de pasos, tokens vistos ni si hubo etapas de alineacion adicionales como RLHF o DPO).

Los datos de entrenamiento son JSQuAD, obtenido a traves de JGLUE, y JEMHopQA (corpus_ver1.2 de aiishii/JEMHopQA), ambos con licencia CC BY-SA 4.0. El autor indica que los ejemplos se construyeron de forma mecanica: para cada pregunta de esos conjuntos se recuperaron documentos con el mismo sistema de busqueda que se usa en produccion y se seleccionaron como contexto aquellos documentos que contenian la cadena de respuesta. Este procedimiento ensena al modelo a responder condicionado a evidencia recuperada, pero tambien puede introducir un sesgo hacia contextos que contienen literalmente la respuesta, lo que conviene tener en cuenta al desplegarlo con recuperadores distintos.

## Capacidades

- Generacion de texto y respuesta a preguntas en japones condicionada a contexto documental (RAG).
- Comprension lectora sobre pasajes: extraccion y formulacion de respuestas a partir de evidencia incluida en el prompt.
- QA multi-salto, gracias a la inclusion de JEMHopQA en el entrenamiento.
- Capacidades heredadas del modelo base Qwen3.5-0.8B en la medida en que el ajuste no las haya degradado; no se documenta cuales se conservan.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas; el entrenamiento especifico es en japones.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Question answering sobre documentacion interna en japones: el modelo recibe el pasaje recuperado y la pregunta, y devuelve una respuesta anclada a ese pasaje; su entrenamiento con contextos recuperados por un buscador real lo hace adecuado para este flujo.
- Busqueda semantica con respuesta extractiva: integrado tras un recuperador (por ejemplo, BM25 o embeddings) para transformar los fragmentos recuperados en una respuesta concisa, reduciendo la carga de un modelo mayor.
- Asistente de soporte en japones con base de conocimiento: al ser un modelo de 0,8B, permite desplegar el servicio con coste de GPU bajo y latencia reducida en comparacion con modelos de mayor tamano.
- Extraccion de respuestas en pipelines de procesamiento documental: por ejemplo, responder preguntas sobre contratos, manuales o normativa a partir de fragmentos indexados.
- Prototipado y evaluacion de sistemas RAG: sirve como componente de referencia para medir la calidad del recuperador, ya que el modelo esta entrenado para ceñirse a la evidencia proporcionada.
- Educacion e investigacion: reproduccion del flujo LoRA + RAG con datos abiertos (JSQuAD, JEMHopQA) para experimentos docentes o academicos.
- Filtrado y verificacion de respuestas: usar el modelo para comprobar si un pasaje dado contiene la respuesta a una pregunta, como paso previo a la generacion con un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 1,7 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 2-3 GB.
- VRAM estimada en cuantizacion de 8 bits: en torno a 0,9-1,2 GB; en 4 bits: en torno a 0,5-0,8 GB (estimaciones a partir del numero de parametros, no verificadas para este modelo).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090) es suficiente; en entornos de servidor, A100 o H100 no son necesarias y estarian sobredimensionadas.
- Cabe en GPU consumer: si, con amplio margen, incluidas GPUs de gama de entrada y en CPU con llama.cpp u Ollama.
- Opciones de despliegue: transformers, vLLM, TGI, llama.cpp y Ollama, siempre que exista soporte para la arquitectura Qwen3.5 en la version correspondiente; no se documenta compatibilidad verificada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| kazu1215/qwen35-rag-main | 0,85B | no disponible | CC BY-SA 4.0 | Ajuste LoRA para RAG en japones sobre Qwen3.5-0.8B |
| Qwen/Qwen3.5-0.8B | 0,8B | no disponible | no disponible en esta ficha | Modelo base sin especializar; capacidades generales |
| Modelos QA japoneses de tamano similar | no disponible | no disponible | no disponible | No se dispone de datos verificados para comparar |

No se dispone de informacion suficiente para comparar rendimiento con alternativas de la misma categoria; la comparativa se limita a parametros y licencia.

## Limitaciones y advertencias

- Modelo muy pequeno (0,85B): su capacidad de razonamiento y de conocimiento general es limitada en comparacion con modelos de mayor tamano.
- Entrenado con contextos que contienen literalmente la respuesta; puede degradarse si el recuperador devuelve fragmentos sin la respuesta o con ruido.
- Riesgo de alucinacion cuando la evidencia del contexto es insuficiente; no se documenta ningun mecanismo de absteccion.
- Idiomas: el ajuste esta orientado al japones; el comportamiento en castellano no esta evaluado ni documentado.
- Sesgos: no documentados, pero pueden heredarse del modelo base y de los corpus JSQuAD y JEMHopQA.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia, lo que puede ser incompatible con productos propietarios.
- Ausencia de model card detallada: no hay informacion sobre contexto maximo, cuantizaciones validadas, ni evaluacion de calidad; no se recomienda su uso en produccion sin una evaluacion propia.
- El repositorio tiene 84 descargas y ningun like, y no hay evidencia de mantenimiento o soporte por parte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/kazu1215/qwen35-rag-main
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset JEMHopQA: https://huggingface.co/datasets/aiishii/JEMHopQA
- JGLUE (incluye JSQuAD): https://github.com/yahoojapan/JGLUE
