# Janmesh8/lakeshore-ticket-sorter

## Resumen

Lakeshore Ticket Sorter es un modelo de clasificación de texto obtenido mediante fine-tuning de DistilBERT-base-uncased, publicado por el usuario Janmesh8 en Hugging Face. Su propósito declarado es sugerir una cola de atención (facturación, avería de bicicleta, estación o cuenta) para que el personal de soporte de un servicio de bicicletas compartidas revise los tickets entrantes. Se trata, por tanto, de un clasificador de cuatro clases orientado a un dominio muy específico y no de un modelo generativo de propósito general.

El modelo parte de DistilBERT, la variante destilada de BERT que reduce el tamaño y el coste de inferencia manteniendo una parte importante de las capacidades del original. Con 66.956.548 parámetros y un repositorio de 0,3 GB en formato safetensors, es lo bastante pequeño como para ejecutarse en CPU o en GPUs de consumo muy modestas, lo que lo hace atractivo para prototipos de enrutamiento de tickets en entornos con recursos limitados.

La relevancia de esta ficha es acotada: se trata de un experimento con datos sintéticos (320 tickets generados) y un conjunto de evaluación independiente de solo 40 mensajes. El autor reconoce explícitamente que el texto de entrenamiento fue inventado y que los resultados deben validarse con tickets reales antes de cualquier uso operativo. Debe evaluarse, por tanto, como una prueba de concepto reproducible más que como un componente listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilación de BERT) |
| Parámetros totales | 66.956.548 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base DistilBERT admite 512 tokens) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; admite cuantización posterior a int8 mediante herramientas estándar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de DistilBERT-base-uncased: un transformer encoder de 6 capas con 66 millones de parámetros, destilado a partir de BERT-base y entrenado originalmente sin distinción de mayúsculas y minúsculas. Sobre esta base, el autor ha aplicado un fine-tuning de clasificación con una cabeza de cuatro etiquetas (billing, bike_fault, station, account). No se documentan detalles del procedimiento de ajuste fino, como la tasa de aprendizaje, el número de épocas o la función de pérdida empleada.

El dato más relevante del entrenamiento es el volumen y la naturaleza de los datos: 320 tickets de bicicletas compartidas generados sintéticamente, con 40 mensajes independientes reservados para la evaluación final. El autor advierte de que los patrones del texto se repiten y de que algunos mensajes son ambiguos, y que los tickets mixtos reciben una única etiqueta. No se menciona el uso de RLHF, DPO ni ninguna innovación técnica adicional más allá del fine-tuning supervisado estándar sobre el modelo destilado.

## Capacidades

- Clasificación de texto en cuatro categorías predefinidas: facturación (billing), avería de bicicleta (bike_fault), estación (station) y cuenta (account).
- Enrutamiento de tickets de soporte hacia una cola de revisión humana; el modelo sugiere la cola, no decide de forma autónoma.
- Inferencia ligera: al tratarse de un encoder de 66 millones de parámetros, la clasificación es rápida y de bajo coste computacional.
- Funciona sobre texto en inglés sin distinción de mayúsculas, heredado del modelo base uncased.
- No dispone de generación de texto, razonamiento multi-paso, tool calling, capacidades de agente, visión ni audio.
- No se documentan capacidades multilingües; el modelo base es monolingüe en inglés.

## Casos de uso

- Triaje de tickets en un servicio de bicicletas compartidas: el modelo recibe el texto del ticket y devuelve una de las cuatro colas, lo que permite al personal priorizar facturación frente a averías mecánicas y reducir el tiempo de primera respuesta.
- Prototipo de enrutamiento en mesas de ayuda: sirve como línea base rápida para comparar contra reglas heurísticas o clasificadores TF-IDF antes de invertir en un modelo mayor.
- Etiquetado asistido para anotación humana: las predicciones del modelo pueden precargarse en una herramienta de anotación para que los revisores corrijan, acelerando la creación de un conjunto de datos real etiquetado.
- Clasificación por lotes en entornos con pocos recursos: al caber en CPU, puede procesar volcados históricos de tickets en un servidor sin GPU para análisis de tendencias por categoría.
- Filtrado previo en pipelines de atención al cliente: descartar o redirigir automáticamente mensajes claramente clasificables y escalar solo los ambiguos a un modelo mayor o a un humano.
- Docencia y experimentación con fine-tuning: por su tamaño reducido, el repositorio sirve como ejemplo reproducible de ajuste de DistilBERT para clasificación de dominios específicos, incluida la evaluación con conjuntos pequeños.

## Benchmarks y rendimiento

Los únicos datos disponibles proceden de la model card del autor y se refieren a su propio conjunto sintético, no a benchmarks estándar como MMLU o GLUE.

| Método | Validación (media) | Exactitud en test | F1 macro en test |
|---|---:|---:|---:|
| Mayoría (baseline) | 0,287 | 0,292 | 0,113 |
| TF-IDF | 0,858 | 0,842 | 0,845 |
| Modelo completo (fine-tuning) | 0,901 | 0,871 | 0,870 |

El fine-tuning supera al baseline de mayoría en más de 55 puntos de exactitud y mejora ligeramente al clasificador TF-IDF (0,871 frente a 0,842 en exactitud, 0,870 frente a 0,845 en F1 macro). La ventaja sobre TF-IDF es modesta, lo que sugiere que la tarea es relativamente sencilla y que un modelo tan pequeño apenas aporta beneficio frente a métodos clásicos en este conjunto sintético. No se han publicado resultados en benchmarks estándar.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 270 MB solo para los pesos (67 millones de parámetros × 4 bytes), más activaciones y overhead del runtime.
- En int8, los pesos ocupan alrededor de 67 MB, lo que permite ejecución holgada en CPU.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 2060, RTX 3060 o superiores; también funciona en CPU sin GPU dedicada.
- Opciones de despliegue: transformers con PyTorch, ONNX Runtime, TorchScript, o exportación a herramientas de serving ligeras; no se documentan integraciones específicas con vLLM, TGI o llama.cpp (este último no aplica a encoders de clasificación).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos por muestra en CPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Lakeshore Ticket Sorter | 66,9 M | no disponible (base: 512) | Clasificación de tickets (4 clases) | Apache 2.0 | Hugging Face |
| distilbert-base-uncased | 66,9 M | 512 | Modelo base general (encoder) | Apache 2.0 | Hugging Face |
| BERT-base-uncased | 110 M | 512 | Modelo base general (encoder) | Apache 2.0 | Hugging Face |
| TF-IDF + regresión logística | no aplica | no aplica | Clasificación de texto clásica | según implementación | scikit-learn |

La comparación más directa es con su modelo base sin ajustar y con un clasificador TF-IDF, que en los propios resultados del autor queda a menos de 3 puntos de exactitud. Frente a BERT-base, el modelo sacrifica capacidad representacional a cambio de un 40 % menos de parámetros y menor coste de inferencia. No se dispone de comparaciones con otros clasificadores de tickets publicados.

## Limitaciones y advertencias

- Entrenado exclusivamente con 320 tickets sintéticos generados; los patrones se repiten y no reflejan la distribución real de un servicio de atención al cliente.
- El conjunto de evaluación independiente tiene solo 40 mensajes, insuficiente para estimar el rendimiento con intervalos de confianza razonables.
- Los tickets mixtos (por ejemplo, una avería y un cargo incorrecto en el mismo mensaje) reciben una única etiqueta, lo que puede producir enrutamientos erróneos.
- El autor advierte explícitamente de que las puntuaciones deben validarse con tickets reales antes de cualquier uso operativo.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas con alta confianza en textos fuera de distribución.
- No se documentan sesgos conocidos ni evaluación de equidad; el modelo base uncased está entrenado principalmente en inglés.
- Licencia Apache 2.0, que permite uso comercial, pero la falta de validación con datos reales desaconseja su despliegue en producción sin un estudio previo.
- El repositorio tiene muy poca tracción (23 descargas, 0 likes) y no hay evidencia de mantenimiento o soporte por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Janmesh8/lakeshore-ticket-sorter
- Modelo base DistilBERT: https://huggingface.co/distilbert/distilbert-base-uncased
- Paper de DistilBERT (Sanh et al., 2019): https://arxiv.org/abs/1910.01108
- Paper de BERT (Devlin et al., 2018): https://arxiv.org/abs/1810.04805
