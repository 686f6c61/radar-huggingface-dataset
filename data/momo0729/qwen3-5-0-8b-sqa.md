# momo0729/qwen3.5-0.8b-sqa

## Resumen

qwen3.5-0.8b-sqa es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3.5-0.8B desarrollado por el usuario momo0729. Se trata de un modelo especializado en una tarea muy concreta dentro de pipelines de generacion aumentada por recuperacion (RAG): dado un fragmento de pregunta de un solo salto y tres documentos candidatos de un mismo articulo, el modelo devuelve en formato JSON una respuesta corta y el chunk_id que sirve como evidencia. No esta pensado para generar respuestas finales al usuario, sino para producir el siguiente termino de busqueda en un pipeline de recuperacion multi-salto.

El modelo conserva exactamente la arquitectura, configuracion, tokenizador y chat template del modelo base Qwen3.5-0.8B; unicamente se han modificado los pesos de las capas lineales de la parte textual mediante un ajuste LoRA+ que posteriormente se ha fusionado con los pesos originales aplicando un factor de mezcla de 1.0. Con 873 millones de parametros y un tamano de repositorio de 1.8 GB, es un modelo ligero orientado a despliegues con requisitos de computo modestos.

Su relevancia radica en la especializacion: en lugar de competir como modelo generalista, resuelve una subtarea critica de los sistemas RAG japoneses (la reformulacion o extraccion de evidencia para la siguiente consulta) con un modelo de menos de mil millones de parametros, lo que permite ejecutarlo en hardware de consumo y reducir costes frente a usar un modelo grande para esta fase intermedia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5, pesos del modelo base) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base admite cuantizacion estandar, pero no se documenta en esta ficha) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B (revision 2fc06364715b967f1860aea9cf38778875588b17) y mantiene intactas la estructura, la configuracion, el tokenizador y el chat template del modelo base. El ajuste se realizo con LoRA+ sobre las capas lineales de la parte textual y posteriormente se fusiono con los pesos originales mediante la formula: nuevo peso = original + W x (ajustado - original), con W = 1.0. Esto implica una integracion completa del delta de entrenamiento, sin que quede un adaptador separado.

Los datos de entrenamiento combinan varias fuentes japonesas reformateadas para la tarea: cl-nagoya/auto-wiki-qa (CC BY-SA 4.0), TyDi QA en japones (Apache-2.0), JEMHopQA de RIKEN (CC BY-SA 4.0), JSQuAD/JGLUE (CC BY-SA 4.0), JaQuAD (CC BY-SA 3.0) y un conjunto de chunks distribuidos derivado de Wikipedia en japones (CC BY-SA 4.0). Para auto-wiki-qa, JSQuAD y JaQuAD se anadieron parrafos del mismo articulo como distractores; para auto-wiki-qa se combinaron pares de preguntas en preguntas de dos saltos y se uso la parte del primer salto con la entidad puente como respuesta; para JEMHopQA se convirtieron tripletas de derivacion en preguntas de plantilla sobre relaciones. Tambien se incluyeron ejemplos sin respuesta en los documentos (respuesta vacia) para que el modelo aprenda a abstenerse. No se documenta el numero total de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Extraccion de evidencia en RAG: dado un fragmento de pregunta de un solo salto y tres documentos candidatos, devuelve una respuesta corta y el chunk_id correspondiente en formato JSON.
- Generacion de terminos de busqueda para el siguiente salto en pipelines de recuperacion multi-hop.
- Abstenerse cuando la respuesta no esta en los documentos proporcionados (devuelve respuesta vacia).
- Manejo de distractores: entrenado con parrafos del mismo articulo que no contienen la respuesta.
- Capacidades multilingues: limitadas al japones segun la model card.
- No esta disenado para generar respuestas finales al usuario ni para conversacion general.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado como capacidad general; su funcion es una subtarea concreta dentro de un pipeline externo.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Reformulacion de consultas en RAG multi-salto: el modelo recibe la primera parte de una pregunta compleja y tres fragmentos candidatos, y devuelve la respuesta intermedia junto al chunk_id que la respalda; ese resultado se usa como siguiente termino de busqueda. Es adecuado porque el entrenamiento se hizo exactamente con preguntas de dos saltos y distractores del mismo articulo.
- Recuperacion sobre Wikipedia en japones: integrado en un pipeline que segmenta articulos en chunks, el modelo selecciona la evidencia correcta entre candidatos del mismo articulo, reduciendo falsos positivos en la fase de recuperacion.
- Sistemas de preguntas y respuestas documentales en japones: para dominios donde la respuesta debe citarse con su fragmento de origen, el modelo devuelve el chunk_id en JSON, lo que facilita la trazabilidad.
- Filtrado de evidencia antes de la generacion final: en lugar de pasar todos los documentos recuperados al modelo generador, se usa este modelo para descartar chunks irrelevantes y reducir el contexto de entrada.
- Deteccion de preguntas sin respuesta: al estar entrenado con ejemplos de respuesta vacia, puede usarse como clasificador de abstenibilidad en la fase de recuperacion, evitando que el pipeline avance con evidencia inexistente.
- Despliegue de bajo coste en entornos con hardware limitado: con 873 millones de parametros y 1.8 GB de pesos, puede ejecutarse en GPUs de consumo para tareas de extraccion de evidencia de alto volumen.
- Prototipado rapido de pipelines RAG japoneses: sirve como componente intermedio sustituible mientras se evalua la arquitectura de recuperacion, gracias a su licencia Apache-2.0 y su integracion directa con el ecosistema de transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa por tamano, con 873 millones de parametros los pesos en fp16 ocupan aproximadamente 1,7 GB, y en cuantizaciones de 8 bits o 4 bits se reduce a menos de 1 GB, aunque no se documentan cuantizaciones probadas para este ajuste.
- GPU recomendadas: no disponible. Por tamano, el modelo es apto para GPUs de consumo con suficiente memoria para el contexto utilizado.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de los pesos, aunque no se documenta en la model card.
- Opciones de despliegue: no disponible en la informacion proporcionada; al conservar la estructura del modelo base, es compatible con el ecosistema transformers, aunque no se confirman integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, se compara con su modelo base:

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| qwen3.5-0.8b-sqa | 873.438.784 | no disponible | Apache-2.0 | Ajuste especializado en extraccion de evidencia para RAG en japones |
| Qwen/Qwen3.5-0.8B | no disponible | no disponible | Apache-2.0 | Modelo base generalista |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta disenado exclusivamente para una subtarea de RAG; no debe usarse para generar respuestas finales al usuario ni para conversacion general.
- El idioma de entrenamiento y de la model card es unicamente el japones; el rendimiento en otros idiomas no esta documentado.
- Al derivar de Qwen3.5-0.8B, puede heredar sesgos presentes en los datos del modelo base y en los conjuntos de entrenamiento utilizados (Wikipedia, TyDi QA, JEMHopQA, JGLUE, JaQuAD).
- Riesgo de alucinacion: aunque se entreno con ejemplos de respuesta vacia, no se documentan metricas de precision ni de tasa de abstenccion correcta.
- Los datos de entrenamiento incluyen conjuntos con licencias CC BY-SA (auto-wiki-qa, JEMHopQA, JSQuAD, JaQuAD) y Apache-2.0 (TyDi QA); aunque el modelo se distribuye como Apache-2.0, conviene revisar las obligaciones de atribucion de las fuentes si se redistribuye.
- No se documenta la longitud de contexto soportada ni el comportamiento con contextos largos.
- El modelo tiene un numero de descargas muy bajo (25) y ninguna valoracion (0 likes), por lo que no cuenta con validacion comunitaria amplia.
- No se han publicado benchmarks, por lo que no es posible comparar su rendimiento de forma objetiva con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/momo0729/qwen3.5-0.8b-sqa
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Dataset TyDi QA: https://huggingface.co/datasets/google-research-datasets/tydiqa
- JEMHopQA (RIKEN): https://github.com/aiishii/JEMHopQA
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
