# mt628754/qwen3.5-0.8b-ja-next-title-writer

## Resumen

qwen3.5-0.8b-ja-next-title-writer es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3.5-0.8B desarrollado por el usuario mt628754. Se trata de un modelo especializado en una tarea muy concreta dentro de pipelines de generacion aumentada por recuperacion (RAG): dado un par formado por una pregunta y los documentos obtenidos en una primera busqueda, el modelo debe escribir el titulo del siguiente articulo que conviene consultar, o bien responder "なし" (ninguno) si no es necesario ampliar la busqueda. Esta funcion corresponde al razonamiento multi-hop en recuperacion, donde la respuesta requiere encadenar varias consultas.

El modelo parte de la arquitectura Qwen3.5, un transformer multimodal de tipo image-text-to-text con 873.438.784 parametros (aproximadamente 0,87 mil millones), y se ha entrenado mediante LoRA (r=16, alpha=32) durante 2 epocas con una tasa de aprendizaje de 2e-04 y una longitud maxima de entrada de 4096 tokens. Los pesos LoRA se han fusionado en los pesos originales, por lo que el repositorio contiene el modelo completo listo para cargar sin necesidad de aplicar adaptadores.

Su relevancia es acotada pero clara: demuestra como un modelo pequeno (sub-1B) puede especializarse en una subtarea de agente RAG en japones, reduciendo el coste de inferencia frente a modelos mayores. El modelo se distribuye bajo licencia Apache-2.0 y esta pensado exclusivamente para japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen3.5 |
| Parametros totales | 873.438.784 (~0,87B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (longitud maxima de entrada en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3.5-0.8B, un transformer multimodal capaz de procesar entradas de imagen y texto (pipeline image-text-to-text). Sobre esta base se aplico un ajuste fino supervisado mediante LoRA con rango 16 y alpha 32, entrenado durante 2 epocas con tasa de aprendizaje 2e-04 y secuencias de hasta 4096 tokens. Posteriormente, los pesos del adaptador se sumaron a los pesos originales, de modo que el repositorio contiene el modelo fusionado completo.

Los datos de entrenamiento combinan varias fuentes en japones: cl-nagoya/auto-wiki-qa (CC BY-SA 4.0), JEMHopQA (CC BY-SA 4.0), TyDi QA en su tarea primaria para japones (Apache-2.0) y un conjunto de fragmentos de Wikipedia en japones (CC BY-SA 4.0). Todos los conjuntos fueron filtrados y reformateados para la tarea de generacion del siguiente titulo a consultar. No se documenta el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO; la model card solo describe el ajuste LoRA supervisado.

## Capacidades

- Generacion de texto en japones orientada a una tarea especifica: emitir el titulo del siguiente articulo a consultar en un pipeline RAG multi-hop, o "なし" si no se requiere otra consulta.
- Razonamiento multi-hop sobre contexto recuperado: lee la pregunta y los documentos de la primera busqueda para decidir la siguiente consulta.
- Procesamiento de entradas multimodales (image-text-to-text) heredado de la arquitectura base Qwen3.5, aunque el ajuste se centra en texto.
- Manejo de contexto de hasta 4096 tokens, suficiente para pregunta mas varios fragmentos de documentacion.
- Capacidad conversacional basica (tag conversational en el repositorio).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso general: no disponible; el modelo esta especializado en un unico paso de decision de consulta.
- Capacidades multilingues: limitadas al japones segun la model card.
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Agente RAG multi-hop en japones: el modelo actua como planificador de la siguiente consulta dentro de un pipeline de recuperacion iterativa, recibiendo la pregunta y los documentos ya recuperados y devolviendo el titulo del siguiente articulo a buscar. Es adecuado por su entrenamiento especifico en esta tarea y su bajo coste de inferencia.
- Enrutamiento de busquedas en bases de conocimiento tipo Wikipedia: dado un conjunto de fragmentos, decide si la evidencia es suficiente o si conviene consultar otro articulo, reduciendo consultas innecesarias.
- Sistemas de pregunta-respuesta documental: se integra como modulo intermedio entre el recuperador y el generador final de respuesta, mejorando la cobertura de evidencia en preguntas que requieren varias fuentes.
- Automatizacion de investigacion interna: sobre corpus documentales japoneses, el modelo sugiere el siguiente documento a revisar a partir de los ya leidos, acelerando la exploracion manual.
- Construccion de pipelines de evaluacion RAG: sirve como componente reproducible para medir la calidad de la planificacion de consultas en experimentos academicos o de ingenieria.
- Despliegue en entornos con recursos limitados: al tener menos de mil millones de parametros, puede ejecutarse en GPU de consumo o incluso CPU para tareas de baja latencia, lo que lo hace apto para prototipos y servicios con presupuesto ajustado.
- Filtrado de consultas redundantes: al devolver "なし" cuando no se necesita mas informacion, evita bucles de recuperacion costosos en agentes autonomos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 873 millones de parametros, en precision de 16 bits el modelo ocupa aproximadamente 1,7 GB de pesos, y en cuantizacion de 8 bits alrededor de 0,9 GB (estimacion a partir del tamano del repositorio de 1,8 GB).
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, es viable en GPU de consumo como RTX 3060, RTX 4060 o superiores; tambien en A100 o H100 para despliegues por lotes.
- Cabe en GPU de consumo: si, dado el tamano inferior a mil millones de parametros.
- Opciones de despliegue: la model card muestra carga con transformers mediante AutoModelForImageTextToText y AutoTokenizer con device_map="auto". No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| qwen3.5-0.8b-ja-next-title-writer | ~0,87B | 4096 | ja | Apache-2.0 | Especializado en siguiente titulo RAG multi-hop |
| Qwen/Qwen3.5-0.8B (base) | ~0,87B | no disponible | multilingue | Apache-2.0 | Modelo general multimodal sin especializacion |
| Modelos RAG multi-hop genericos | no disponible | no disponible | no disponible | no disponible | No se dispone de comparativas publicadas |

No se dispone de datos de rendimiento comparativo con alternativas especializadas en la misma tarea dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: solo realiza la tarea de proponer el siguiente titulo a consultar o responder "なし"; no es un modelo generalista.
- Idioma limitado al japones; su uso en castellano u otros idiomas no esta soportado ni evaluado.
- Riesgo de alucinacion: puede generar titulos de articulos inexistentes o incorrectos, especialmente si el contexto recuperado es ambiguo o incompleto.
- Ventana de contexto de 4096 tokens: entradas mas largas deben truncarse o dividirse, lo que puede degradar la decision.
- Entrenado con solo 2 epocas y LoRA de rango 16, lo que puede limitar la robustez ante dominios distintos a Wikipedia o a los conjuntos de entrenamiento.
- Licencia Apache-2.0 para el modelo, pero los datos de entrenamiento incluyen conjuntos con licencias CC BY-SA 4.0 (auto-wiki-qa, JEMHopQA, fragmentos de Wikipedia), cuyas condiciones de atribucion y comparticion deben respetarse; el autor indica que no redistribuye los datasets.
- Sin datos publicados de benchmarks, evaluacion de sesgos ni pruebas de produccion; se recomienda validacion propia antes de desplegar.
- Popularidad muy baja (6 descargas, 0 likes en el momento de la consulta), lo que reduce la evidencia de uso en comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mt628754/qwen3.5-0.8b-ja-next-title-writer
- Modelo base Qwen/Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset cl-nagoya/auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Dataset TyDi QA: https://huggingface.co/datasets/google-research-datasets/tydiqa
- Dataset de fragmentos de Wikipedia en japones: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- JEMHopQA (repositorio): https://github.com/aiishii/JEMHopQA
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
