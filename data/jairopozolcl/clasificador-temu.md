# JairoPozoLCL/clasificador-temu

## Resumen

clasificador-temu es un modelo de clasificación de texto en español obtenido mediante fine-tuning supervisado de dccuchile/bert-base-spanish-wwm-cased, el BERT base entrenado con whole word masking sobre corpus en español por el equipo de DCC UChile. Lo publica el usuario JairoPozoLCL en Hugging Face y su propósito declarado es la clasificación de texto, aunque la model card no especifica qué etiquetas predice ni sobre qué dominio (el nombre sugiere una posible relación con Temu, la plataforma de comercio electrónico, pero esto no está confirmado en la información disponible).

Se trata de un modelo pequeño: 109.853.187 parámetros en formato safetensors, con un repositorio de 0,4 GB, lo que corresponde a la arquitectura BERT base estándar (12 capas, 768 dimensiones ocultas, 12 cabezas de atención) más una cabeza de clasificación. El entrenamiento consistió en 3 épocas con un batch size de 8 y una tasa de aprendizaje de 5e-05, alcanzando una accuracy de 0,7 en el conjunto de evaluación.

Su relevancia es limitada: es un experimento de fine-tuning con documentación mínima, sin licencia declarada, sin idiomas especificados y sin resultados de benchmarks publicados. Resulta útil únicamente como ejemplo de pipeline de clasificación con BERT español o como punto de partida para tareas de clasificación muy específicas, pero no como modelo de producción sin una evaluación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), base model dccuchile/bert-base-spanish-wwm-cased |
| Parametros totales | 109.853.187 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el BERT base subyacente soporta 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; admite cuantizacion a int8 mediante herramientas estándar de transformers) |
| Idiomas soportados | no disponible (el modelo base es específico de español) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de tipo BERT con 12 capas, 768 dimensiones ocultas y 12 cabezas de atención, construido sobre dccuchile/bert-base-spanish-wwm-cased. Este modelo base fue entrenado por el equipo de DCC UChile con whole word masking sobre un corpus en español, y clasificador-temu añade una cabeza de clasificación de secuencias (sequence classification) sobre la representación del token [CLS].

El fine-tuning se realizó con el Trainer de Hugging Face durante 3 épocas, batch size de 8, learning rate de 5e-05, scheduler lineal, semilla 42 y el optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08. No se documenta el dataset de entrenamiento (la model card indica "None dataset"), ni el número de tokens, ni si hubo aumento de datos, validación cruzada o técnicas de regularización adicionales. Tampoco se especifica si el modelo base se congeló parcialmente o se ajustó por completo. Las versiones de framework utilizadas fueron Transformers 5.26.0, PyTorch 2.14.1+cu130, Datasets 5.2.0 y Tokenizers 0.23.3.

## Capacidades

- Clasificación de texto en español: el modelo recibe una secuencia de texto y devuelve una etiqueta de clase, aunque no se documenta el conjunto de etiquetas.
- Fine-tuning sobre BERT español con whole word masking, lo que le aporta una tokenización adecuada para el español (subpalabras completas en lugar de fragmentos arbitrarios).
- Capacidad de extraer representaciones contextuales del texto (embeddings) mediante el modelo base, útil para tareas de similitud o clustering.
- Compatible con text-embeddings-inference y endpoints compatibles de Hugging Face, según los tags del repositorio.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto libre: es un modelo discriminativo, no generativo.
- No tiene capacidades de visión, audio ni modo thinking.
- Capacidades multilingües no documentadas; el modelo base es monolingüe en español.

## Casos de uso

- Clasificación de reseñas o comentarios de usuarios en español: el modelo puede asignar una etiqueta a cada texto (por ejemplo, categoría de producto o sentimiento) siempre que se haya entrenado con las etiquetas adecuadas, aunque la model card no las especifica.
- Moderación de contenido en foros o marketplaces en español: con un fine-tuning adicional sobre datos propios, sirve como clasificador binario de contenido permitido o no permitido, aprovechando la tokenización específica para español.
- Enrutamiento de tickets de soporte: clasificar consultas entrantes en departamentos (pagos, envíos, devoluciones) mediante un clasificador ligero de 110 M de parámetros que puede ejecutarse en CPU.
- Etiquetado de datos a escala: usar el modelo como pre-etiquetador en un pipeline de anotación humana, reduciendo el coste de anotación en tareas de clasificación con clases predefinidas.
- Extracción de embeddings para búsqueda semántica: utilizar la salida del encoder (sin la cabeza de clasificación) para indexar documentos en español y recuperarlos por similitud vectorial.
- Prototipado rápido de clasificadores en español: servir como baseline en experimentos de NLP académicos o internos, dado su tamaño reducido y su compatibilidad con el ecosistema transformers.
- Filtrado de spam o duplicados en catálogos de productos: con un reentrenamiento sobre datos etiquetados del dominio, el modelo puede clasificar listados como válidos o sospechosos.

## Benchmarks y rendimiento

La model card declara los siguientes resultados en el conjunto de evaluación, sin especificar el tamaño ni la composición de dicho conjunto:

| Metrica | Valor |
|---|---|
| Loss (evaluación final) | 0,5420 |
| Accuracy (evaluación final) | 0,7 |

Evolución durante el entrenamiento:

| Epoca | Step | Validation loss | Accuracy |
|---|---|---|---|
| 1 | 5 | 0,7023 | 0,6 |
| 2 | 10 | 0,5881 | 0,8 |
| 3 | 15 | 0,5420 | 0,7 |

El model-index del repositorio no contiene resultados adicionales (lista vacía). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, GLUE, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB (110 M de parámetros × 4 bytes), más overhead de activaciones y tokenizador; en la práctica cabe en cualquier GPU con 1-2 GB libres.
- VRAM estimada en int8: alrededor de 0,12 GB de pesos, por lo que puede ejecutarse en CPU sin problemas.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU para inferencia por lotes pequeños. Para alto throughput, una T4, L4 o RTX 3060 en adelante es más que suficiente.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 2060, RTX 4090, etc.) y en entornos sin GPU.
- Opciones de despliegue: transformers (pipeline de text-classification), Text Embeddings Inference (TEI) según los tags del repositorio, ONNX Runtime para exportación, y endpoints compatibles de Hugging Face. No se documenta soporte nativo de vLLM o llama.cpp, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos por muestra en GPU y de decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clasificador-temu | 109,8 M | no disponible (base 512) | Clasificación de texto en español | no disponible | Hugging Face |
| dccuchile/bert-base-spanish-wwm-cased | 109,8 M | 512 tokens | Modelo base (MLM) en español | no disponible en la información | Hugging Face, ampliamente usado |
| PlanTL-GOB-ES/roberta-base-bne | ~125 M | 512 tokens | Modelo base en español (RoBERTa) | no disponible en la información | Hugging Face |
| finiteautomata/beto-sentiment-analysis | ~110 M | 512 tokens | Análisis de sentimiento en español | no disponible en la información | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparación se limita a parámetros, contexto y tarea, sin resultados de benchmarks.

## Limitaciones y advertencias

- Documentación mínima: la model card no especifica el dataset de entrenamiento, las etiquetas de clase, el dominio de aplicación ni el tamaño del conjunto de evaluación, lo que impide evaluar su validez fuera del contexto original.
- Accuracy de 0,7 sobre un conjunto de evaluación no descrito: sin conocer el número de clases ni el balance del dataset, este valor no es interpretable (0,7 puede ser trivial en un problema binario desbalanceado o aceptable en uno multiclase).
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; además, la licencia del modelo base (dccuchile/bert-base-spanish-wwm-cased) debe verificarse por separado antes de cualquier despliegue.
- Idiomas no declarados: aunque el modelo base es específico de español, no se documenta el comportamiento en otras lenguas ni en variantes dialectales.
- Riesgo de sesgos: el modelo base BERT español se entrenó con corpus web y puede heredar sesgos de género, origen o ideología; no se documenta ninguna mitigación.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de clasificaciones erróneas con alta confianza en entradas fuera de distribución.
- Sin soporte de contexto largo más allá de los 512 tokens del BERT base; textos más largos requieren truncado o segmentación.
- Sin garantías de producción: al no haber benchmarks estándar ni validación independiente, no se recomienda su uso directo en sistemas críticos sin una evaluación propia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/JairoPozoLCL/clasificador-temu
- Modelo base: https://huggingface.co/dccuchile/bert-base-spanish-wwm-cased
- Documentación de transformers para text-classification: https://huggingface.co/docs/transformers/tasks/sequence_classification
- Text Embeddings Inference: https://huggingface.co/docs/text-embeddings-inference
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
