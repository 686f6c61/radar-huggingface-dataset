# MalakSeliim/distilbert-squad2-qa

## Resumen

DistilBERT SQuAD2 es un modelo de respuesta a preguntas extractivas (question answering) publicado por el usuario MalakSeliim en Hugging Face. Se trata de un fine-tuning de DistilBERT, la variante destilada de BERT desarrollada por Hugging Face, sobre el conjunto de datos SQuAD 2.0, que incluye preguntas sin respuesta en el contexto. El modelo recibe un par contexto-pregunta y devuelve el fragmento de texto (span) que responde a la pregunta, o indica que la respuesta no está presente.

El modelo cuenta con 66.364.418 parámetros y un tamaño de repositorio de 0,3 GB, lo que lo sitúa en la categoría de modelos ligeros aptos para inferencia en CPU y GPU de consumo. Sin embargo, la model card publicada por el autor está generada automáticamente y no contiene información sustantiva: no se especifican datos de entrenamiento, hiperparámetros, métricas de evaluación, licencia ni idiomas soportados. Esto limita seriamente la trazabilidad y la confianza que un equipo de producción puede depositar en el modelo.

La relevancia de este modelo es, por tanto, la de un artefacto de referencia para tareas de QA extractivo con un coste computacional bajo, pero con un nivel de documentación insuficiente para uso profesional sin una evaluación propia previa. El identificador del modelo sugiere un fine-tuning sobre SQuAD 2.0, pero no hay verificación independiente de los resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilación de BERT) |
| Parametros totales | 66.364.418 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT base admite hasta 512 tokens, no confirmado por el autor) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion a int8 posible vía herramientas externas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es DistilBERT, un transformer encoder de 6 capas obtenido mediante destilación de conocimiento de BERT-base (12 capas). DistilBERT reduce el número de parámetros aproximadamente un 40 % respecto a BERT-base y conserva alrededor del 97 % de su rendimiento en tareas de comprensión del lenguaje, según el paper original (Sanh et al., 2019). La cabeza de question answering es una capa lineal que predice las posiciones de inicio y fin del span de respuesta sobre la secuencia de tokens de entrada.

No se dispone de información sobre el procedimiento de fine-tuning: ni el número de épocas, ni la tasa de aprendizaje, ni la composición exacta del dataset, ni si se aplicó alguna técnica de regularización o validación cruzada. El nombre del modelo sugiere entrenamiento sobre SQuAD 2.0, que contiene aproximadamente 150.000 preguntas, de las cuales unas 50.000 no tienen respuesta en el contexto. Tampoco hay evidencia de evaluación sobre el conjunto de validación ni de comparación con el checkpoint oficial `distilbert-base-uncased-distilled-squad`. La model card no documenta ninguna innovación técnica adicional.

## Capacidades

- Respuesta a preguntas extractivas: dado un contexto y una pregunta, devuelve el fragmento del contexto que responde a la pregunta.
- Manejo de preguntas sin respuesta: si el fine-tuning se realizó efectivamente sobre SQuAD 2.0, el modelo puede predecir la clase "sin respuesta" (no verificable sin evaluación).
- Procesamiento de textos de hasta 512 tokens (límite arquitectónico de DistilBERT, no confirmado por el autor).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agente.
- No dispone de modo thinking ni de capacidades de visión o audio.
- Capacidades multilingües: no disponibles; el vocabulario de DistilBERT base es uncased en inglés, por lo que se espera un rendimiento muy limitado fuera del inglés.

## Casos de uso

- Extracción de respuestas en bases documentales: indexar documentos internos y usar el modelo para localizar el fragmento exacto que responde a una consulta del usuario, con bajo coste de inferencia en CPU.
- Asistencia en atención al cliente sobre FAQs: dado un artículo de ayuda como contexto, extraer la frase concreta que responde a la duda del cliente, reduciendo la necesidad de un modelo generativo.
- Enriquecimiento de pipelines de búsqueda: combinar un motor de recuperación (BM25 o embeddings) con este modelo como etapa de lectura (reader) en un sistema de question answering extractivo.
- Anonimización y revisión documental: localizar menciones concretas en contratos o informes para su revisión manual, usando el span devuelto como señal.
- Evaluación comparativa de checkpoints: servir como baseline ligero de QA extractivo contra el que medir fine-tunings propios sobre dominios específicos.
- Prototipado educativo: ejemplo de bajo coste para demostrar el flujo completo de un sistema de QA extractivo con transformers, sin requerir GPU.
- Moderación de contenido basada en reglas: extraer fragmentos relevantes de textos largos para su posterior clasificación por un modelo especializado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de exact match (EM) ni F1 sobre SQuAD 2.0 ni sobre ningún otro conjunto de evaluación, y no hay evidencia de validación independiente del checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (66 M de parámetros, ~265 MB de pesos) y en torno a 0,5 GB con overhead de activaciones para secuencias de 512 tokens.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en GTX 1050, RTX 3060, T4, A10, A100 e H100 sin problema.
- Cabe holgadamente en GPU de consumo e incluso en CPU: la inferencia en CPU es viable para cargas moderadas (decenas de peticiones por segundo en hardware moderno, estimación orientativa no verificada).
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, Hugging Face Inference Endpoints (tag `endpoints_compatible`), Text Generation Inference no aplica (no es generativo), vLLM no aplica; llama.cpp y Ollama no soportan arquitecturas encoder de QA de forma nativa.
- Latencia y throughput: no disponibles; no hay mediciones publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MalakSeliim/distilbert-squad2-qa | 66,4 M | no disponible | QA extractivo | no disponible | Hugging Face |
| distilbert-base-uncased-distilled-squad (Hugging Face) | 66,4 M | 512 tokens | QA extractivo | Apache 2.0 | Hugging Face |
| bert-base-uncased fine-tuned en SQuAD 2.0 | ~110 M | 512 tokens | QA extractivo | Apache 2.0 | Hugging Face |
| roberta-base fine-tuned en SQuAD 2.0 | ~125 M | 512 tokens | QA extractivo | MIT | Hugging Face |

La comparación se basa en características arquitectónicas y de licencia; no hay datos de rendimiento del modelo evaluado que permitan una comparación cuantitativa con las alternativas.

## Limitaciones y advertencias

- Model card generada automáticamente: no documenta datos de entrenamiento, hiperparámetros, métricas ni procedencia del checkpoint, lo que impide auditar su calidad.
- Licencia no disponible: no se puede confirmar el uso comercial permitido; en producción esto constituye un riesgo legal directo.
- Idiomas no especificados: el vocabulario de DistilBERT base es uncased en inglés, por lo que el rendimiento en castellano u otros idiomas será previsiblemente bajo.
- Riesgo de alucinación de span: como todo modelo extractivo, puede devolver un fragmento del contexto que no responde realmente a la pregunta, especialmente si el fine-tuning no cubrió adecuadamente la clase "sin respuesta".
- Sesgos: heredados de los corpus de preentrenamiento de DistilBERT (principalmente texto web en inglés) y del dataset de fine-tuning, sin documentación al respecto.
- Sin evaluación publicada: no hay evidencia de que supere al checkpoint oficial de Hugging Face para SQuAD, por lo que no se recomienda su uso en producción sin una evaluación propia sobre el dominio objetivo.
- Contexto limitado a 512 tokens (límite arquitectónico), lo que restringe su uso en documentos largos sin una etapa previa de recuperación.
- Repositorio con 0 descargas y 0 likes: sin validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MalakSeliim/distilbert-squad2-qa
- Paper de DistilBERT (Sanh et al., 2019): https://arxiv.org/abs/1910.09700
- Dataset SQuAD 2.0: https://rajpurkar.github.io/SQuAD-explorer/
- Checkpoint oficial de referencia: https://huggingface.co/distilbert-base-uncased-distilled-squad
- Documentación de transformers para question answering: https://huggingface.co/docs/transformers/tasks/question_answering
