# HaiderOye/my-document-qa

## Resumen

`my-document-qa` es un modelo de question answering extractivo publicado por el usuario HaiderOye en Hugging Face, obtenido mediante fine-tuning de `deepset/roberta-base-squad2`. La tarea que resuelve es la localizacion de la respuesta a una pregunta dentro de un fragmento de texto (span extraction), devolviendo la posicion de inicio y fin del fragmento que contiene la respuesta en lugar de generar texto nuevo.

Arquitectura RoBERTa-base (encoder transformer) con 124.056.578 parametros, pesos en formato safetensors y un tamano de repositorio de 0,5 GB. El autor indica un entrenamiento sobre 12.000 ejemplos de SQuAD, sin ejemplos propios adicionales, con una mejora reportada en SQuAD en ingles de 64,0 a 66,2 de exact match y de 82,1 a 83,5 de F1.

Es relevante como ejemplo de ajuste ligero de un modelo extractivo para pipelines de document QA, aunque su adopcion es practicamente nula (0 descargas y 0 likes en el momento de la consulta) y no dispone de documentacion detallada sobre datos, hiperparametros ni evaluacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa-base (encoder transformer, question answering extractivo) |
| Parametros totales | 124.056.578 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (RoBERTa-base admite hasta 512 tokens de entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (el autor evalua en ingles) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `deepset/roberta-base-squad2`, un encoder RoBERTa-base ajustado para SQuAD 2.0, y se reentrena para la misma tarea de question answering extractivo. La cabeza de salida predice las posiciones de inicio y fin de la respuesta sobre la secuencia de entrada, por lo que el modelo no genera texto libre y depende de que la respuesta este literalmente presente en el contexto proporcionado.

Segun la model card, el entrenamiento se realizo con 12.000 ejemplos de SQuAD (muestra de SQuAD: 12.000; ejemplos propios antes de repetir: 0). No se documentan hiperparametros, numero de epocas, tasa de aprendizaje, composicion exacta del dataset ni si se aplico algun esquema de regularizacion o validacion cruzada. Los unicos resultados reportados son los del autor: antes del entrenamiento, exact match 64,0 y F1 82,1 en SQuAD en ingles; despues, exact match 66,2 y F1 83,5.

## Capacidades

- Question answering extractivo: devuelve el span de texto que responde a una pregunta dada un contexto.
- Manejo de preguntas sin respuesta en el contexto (herencia de SQuAD 2.0 del modelo base), con umbral de confianza ajustable.
- Procesamiento en ingles, segun la evaluacion reportada por el autor.
- No soporta generacion de texto libre, resumen ni traduccion.
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de modo de razonamiento explicito ni capacidades multimodales (vision o audio).

## Casos de uso

- Extraccion de respuestas en buscadores documentales: dado un fragmento recuperado por un sistema RAG, el modelo localiza el span exacto que responde a la consulta del usuario, lo que permite mostrar citas literales y reducir el riesgo de alucinacion frente a un modelo generativo.
- Atencion al cliente sobre base de conocimiento: el modelo puede resolver preguntas frecuentes localizando la frase relevante en articulos de ayuda, con la ventaja de que la respuesta es trazable al documento fuente.
- Procesamiento de formularios y contratos: extraccion de campos concretos (fechas, importes, nombres) cuando la respuesta aparece literalmente en el texto, integrable en pipelines de extraccion de informacion.
- Validacion de respuestas en sistemas QA de bajo coste: al ser un modelo de 124 millones de parametros, puede desplegarse en CPU o en GPU consumer para verificar si un documento contiene la informacion solicitada antes de invocar un modelo mayor.
- Etiquetado de datos para entrenamiento: uso como anotador automatico de spans de respuesta en corpus propios, con revision humana posterior.
- Busqueda semantica con resaltado de respuestas: combinado con un retriever (por ejemplo, BM25 o un bi-encoder), el modelo permite construir una interfaz de busqueda que resalta el fragmento exacto que responde a cada consulta.

## Benchmarks y rendimiento

| Benchmark | Antes del entrenamiento | Despues del entrenamiento |
|---|---|---|
| SQuAD (ingles), exact match | 64,0 | 66,2 |
| SQuAD (ingles), F1 | 82,1 | 83,5 |

Los datos proceden exclusivamente de la model card del autor. No se han publicado resultados de benchmarks adicionales ni evaluaciones independientes en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: alrededor de 0,5 GB para los pesos, mas el overhead de activaciones y del tokenizador; en la practica, menos de 1 GB en fp16 y menos de 0,5 GB en int8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU consumer y tambien en CPU, con latencias de decenas de milisegundos por consulta en CPU moderna para contextos de hasta 512 tokens.
- Opciones de despliegue: `transformers` con pipeline `question-answering`, servidores de inferencia compatibles con la API de Hugging Face (el modelo esta marcado como `endpoints_compatible`), ONNX Runtime y exportaciones a TensorRT o quantizacion dinamica para reducir latencia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HaiderOye/my-document-qa | 124 M | hasta 512 tokens (RoBERTa-base) | QA extractivo | CC-BY-4.0 | Hugging Face, 0 descargas |
| deepset/roberta-base-squad2 | 124 M | hasta 512 tokens | QA extractivo | CC-BY-4.0 | Hugging Face, ampliamente usado |
| deepset/deberta-v3-base-squad2 | ~184 M | hasta 512 tokens | QA extractivo | MIT | Hugging Face |
| distilbert-base-cased-distilled-squad | 66 M | hasta 512 tokens | QA extractivo | Apache-2.0 | Hugging Face |

El modelo es esencialmente una variante de `deepset/roberta-base-squad2` con una mejora marginal reportada por el autor (F1 de 82,1 a 83,5). Para uso en produccion, el modelo base original cuenta con mucha mas validacion comunitaria, mientras que `deberta-v3-base-squad2` suele ofrecer mejor rendimiento en SQuAD a cambio de un mayor coste computacional.

## Limitaciones y advertencias

- Solo responde preguntas cuya respuesta aparezca literalmente en el contexto; no puede sintetizar ni parafrasear informacion.
- Ventana de contexto limitada a 512 tokens, lo que obliga a fragmentar documentos largos antes de la inferencia.
- El autor solo reporta evaluacion en ingles; el comportamiento en castellano u otros idiomas no esta documentado.
- Los resultados de mejora (exact match de 64,0 a 66,2, F1 de 82,1 a 83,5) proceden unicamente del autor y no han sido verificados de forma independiente.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe evidencia de uso en produccion ni de robustez frente a distribuciones de datos distintas de SQuAD.
- No se documentan hiperparametros de entrenamiento, composicion del dataset ni proceso de validacion, lo que dificulta la reproducibilidad.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero el modelo base `deepset/roberta-base-squad2` tambien es CC-BY-4.0, por lo que deben respetarse las condiciones de atribucion de ambos.
- Riesgo de alucinacion bajo en terminos de generacion (no genera texto), pero puede devolver spans incorrectos o poco relevantes si el contexto es ambiguo o la pregunta no esta cubierta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HaiderOye/my-document-qa
- Modelo base: https://huggingface.co/deepset/roberta-base-squad2
- Documentacion de la tarea question answering en Hugging Face: https://huggingface.co/tasks/question-answering
