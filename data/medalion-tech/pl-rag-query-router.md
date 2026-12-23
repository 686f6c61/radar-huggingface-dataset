# medalion-tech/pl-rag-query-router

## Resumen

`pl-rag-query-router` es un modelo de clasificación de texto en polaco desarrollado por medalion-tech, diseñado como una puerta de enrutamiento ligera para sistemas RAG conversacionales. Antes de lanzar una búsqueda o un LLM, el modelo decide en una sola pasada tres cosas: la ruta de recuperación (`NO_RETRIEVAL`, `EXACT_LOOKUP`, `SEMANTIC_RAG` o `NEEDS_CLARIFICATION`), si el usuario necesita reescribir su pregunta usando el contexto de la conversación (`needs_rewrite`) y la complejidad de la consulta (`SINGLE_STEP` o `MULTI_STEP`).

Se trata de un fine-tuning de tres cabezas sobre `jhu-clsp/mmBERT-small` (141 millones de parámetros, ventana de 512 tokens), un encoder multilingüe de la familia ModernBERT. Su aportación principal es la detección del sujeto elidido sin pronombres, un fenómeno muy frecuente en polaco ("A można brać w ciąży?"), que las reglas basadas en pronombres no capturan. En la práctica, permite evitar llamadas innecesarias al reescritor LLM cuando la conversación cambia de tema.

La relevancia actual radica en que ofrece una alternativa muy barata (un modelo ONNX de 144 MB que corre en CPU sin PyTorch en aproximadamente 23,6 ms por consulta con 4 hilos) a lanzar un LLM para decidir si hace falta recuperación, reescritura o aclaración, con métricas publicadas de macro-F1 de 0,976 en selección de ruta sobre un conjunto de test fuera de dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT / mmBERT) con tres cabezas de clasificación |
| Parametros totales | 141 millones (modelo base `jhu-clsp/mmBERT-small`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (510 de contenido con historia vacía; mínimo 128 tokens para la pregunta cuando hay historia) |
| Tipos de cuantizacion | ONNX W8A32 (144 MB) |
| Idiomas soportados | Polaco (pl) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (repo de 0,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-small`, un encoder de 141 millones de parámetros con ventana de 512 tokens, y añade tres cabezas de clasificación que predicen simultáneamente la ruta de recuperación, la necesidad de reescritura y la complejidad de la consulta. El autor indica que el repo incluye un archivo `predict.py` con reglas de coherencia sobre las salidas (por ejemplo, `NO_RETRIEVAL` y `NEEDS_CLARIFICATION` fuerzan `needs_rewrite = False` y `query_complexity = None`).

La model card menciona un conjunto de entrenamiento con dos dominios no presentes en el conjunto de test, y un conjunto de test de 1996 consultas. No se detalla en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos figuran como no disponibles. La innovación técnica destacable es el tratamiento explícito del sujeto elidido sin pronombres en polaco, que el modelo detecta con un 84,4% de acierto frente a las reglas basadas en pronombres, que no lo detectan en absoluto.

## Capacidades

- Clasificación de consultas en polaco en tres etiquetas simultáneas: ruta de recuperación, necesidad de reescritura y complejidad.
- Detección de sujeto elidido sin pronombres en preguntas conversacionales (fenómeno pro-drop del polaco).
- Distinción entre consultas que requieren búsqueda semántica, búsqueda exacta por identificador (artículos de ley, NIF, códigos ICD/PKD, firmas de expediente) o ninguna recuperación.
- Identificación de instrucciones editoriales sobre la respuesta anterior (resumir, traducir, formatear) que no deben pasar por el buscador.
- Detección de preguntas demasiado incompletas que requieren aclaración antes de consultar la base de conocimiento.
- Marcado de consultas comparativas o transversales como `MULTI_STEP`.
- Gestión de historia conversacional de hasta seis turnos en formato de pares `[rol, contenido]` o diccionarios OpenAI.
- Salida con campos de confianza (`confidence`, `margin`, `needs_review`) para la ruta seleccionada.
- Inferencia en CPU sin PyTorch mediante ONNX Runtime.

## Casos de uso

- Enrutamiento previo en asistentes RAG en polaco: el modelo actúa como puerta de entrada y decide si la consulta debe pasar por búsqueda semántica, búsqueda exacta o ninguna, evitando lanzar el retriever cuando no procede.
- Ahorro de llamadas al reescritor LLM: solo se invoca la reescritura de la pregunta cuando `needs_rewrite == True`, lo que reduce coste y latencia en conversaciones donde el usuario cambia de tema o está en el primer turno.
- Atención al cliente con base de conocimiento legal o fiscal: las consultas que citan artículos de ley o identificadores concretos se enrutan a `EXACT_LOOKUP` para búsqueda BM25 o SQL, mientras que las descriptivas van a búsqueda vectorial.
- Asistentes médicos o farmacéuticos conversacionales: el modelo detecta preguntas con sujeto elidido ("A można brać w ciąży?") y activa la reescritura con el contexto previo, algo que las reglas por pronombres no consiguen.
- Filtrado de instrucciones editoriales en cadenas de chat: instrucciones como "resume la respuesta anterior en dos puntos" se clasifican como `NO_RETRIEVAL` y no contaminan el pipeline de recuperación.
- Detección de consultas ambiguas antes de la búsqueda: preguntas como "¿cuál es el límite este año?" se marcan como `NEEDS_CLARIFICATION` para que el asistente pida aclaración en lugar de devolver resultados irrelevantes.
- Orquestación de agentes multi-paso: las consultas comparativas o transversales se etiquetan como `MULTI_STEP` para que el orquestador planifique varias recuperaciones.
- Despliegue en entornos con recursos limitados: al ejecutarse en CPU en aproximadamente 23,6 ms por consulta con 4 hilos, es viable como servicio de enrutamiento en infraestructura sin GPU.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 seleccion de ruta (test de 1996 consultas, dos dominios fuera de entrenamiento) | 0,976 |
| Macro-F1 seleccion de ruta con TF-IDF + regresion logistica (misma prueba) | 0,799 |
| F1 deteccion de necesidad de reescritura | 0,919 |
| Deteccion de sujeto elidido sin pronombres | 84,4% |
| Macro-F1 en test manual de preguntas incompletas y fronterizas (140 ejemplos) | 0,835 |
| Macro-F1 con TF-IDF en el mismo test manual | 0,480 |
| Latencia ONNX W8A32 en CPU (4 hilos, sin PyTorch) | ~23,6 ms por consulta |
| Tamano del modelo ONNX W8A32 | 144 MB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores son específicas de la tarea de enrutamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo ONNX W8A32, que corre en CPU; en GPU el modelo de 141 millones de parámetros ocupa del orden de cientos de MB en fp32 y menos en cuantización, aunque la model card no publica cifras de VRAM.
- GPU recomendadas: no disponibles en la información proporcionada; el caso de uso principal es CPU.
- Cabe en GPU de consumo: sí, por tamaño (141M de parámetros), aunque el autor no publica requisitos específicos.
- Opciones de despliegue: ONNX Runtime (documentado en la model card con `onnxruntime`, `tokenizers`, `numpy` y `huggingface_hub`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 23,6 ms por consulta en CPU con 4 hilos usando el ONNX W8A32 de 144 MB; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `medalion-tech/pl-rag-query-router` | 141M (mmBERT-small) | 512 tokens | Enrutamiento RAG en polaco (3 etiquetas) | Apache 2.0 | Hugging Face, ONNX |
| TF-IDF + regresion logistica (baseline del autor) | No aplica | No aplica | Enrutamiento RAG en polaco | No disponible | Baseline interno |
| `jhu-clsp/mmBERT-small` | 141M | 512 tokens | Encoder multilingue base | No disponible en la informacion | Hugging Face |

No se dispone de otros modelos comparables de enrutamiento RAG en polaco en la información proporcionada. El único punto de comparación publicado es el baseline TF-IDF del propio autor, con macro-F1 de 0,799 frente a 0,976 del modelo en selección de ruta.

## Limitaciones y advertencias

- Solo cubre polaco; no hay soporte multilingüe documentado más allá del modelo base multilingüe.
- Ventana de contexto limitada a 512 tokens, con historia conversacional restringida a seis turnos y truncado del centro de la pregunta si excede el presupuesto.
- Riesgo de alucinación en la clasificación: las salidas son etiquetas, pero pueden ser incorrectas en consultas ambiguas o fuera de dominio; la model card expone `confidence`, `margin` y `needs_review` para gestionar ese riesgo.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantía; conviene revisar las obligaciones de la licencia del modelo base `jhu-clsp/mmBERT-small`, no detalladas en la información disponible.
- Dependencia de reglas de coherencia en `predict.py`: parte del comportamiento se implementa fuera del modelo, por lo que cambios en ese archivo afectan a las salidas.
- Las métricas publicadas son del autor y no han sido verificadas de forma independiente; el conjunto de test de 1996 consultas y el test manual de 140 ejemplos no están descritos en detalle en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/medalion-tech/pl-rag-query-router
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Ejemplos visuales citados en la model card: https://huggingface.co/medalion-tech/pl-rag-query-router/resolve/main/assets/example_light.png y https://huggingface.co/medalion-tech/pl-rag-query-router/resolve/main/assets/example_dark.png
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
