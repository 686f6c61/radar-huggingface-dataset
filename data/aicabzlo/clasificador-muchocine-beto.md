# aicabzlo/clasificador-muchocine-beto

## Resumen

clasificador-muchocine-beto es un modelo de clasificación de texto en castellano obtenido mediante fine-tuning de dccuchile/bert-base-spanish-wwm-cased, el BERT base entrenado con whole word masking sobre corpus en español por el equipo de DCC UChile. Lo publica el usuario aicabzlo en Hugging Face y su nombre sugiere que está orientado a clasificar reseñas o contenidos de la plataforma Muchocine. El problema que resuelve es, por tanto, la clasificación de texto en español (probablemente análisis de sentimiento o categorización de reseñas cinematográficas), una tarea acotada donde un encoder BERT fine-tuneado sigue siendo competitivo frente a modelos generativos de mayor tamaño.

Arquitectura transformer encoder BERT base con 109.854.725 parámetros, vocabulario cased en español y ventana de contexto de 512 tokens, la longitud estándar de BERT. El autor reporta una accuracy de 0,9993 y una pérdida de validación de 0,0027 tras 3 épocas de entrenamiento, cifras que deben interpretarse con cautela porque no se especifica el dataset de evaluación ni su tamaño.

Su relevancia es limitada y muy específica: se trata de un modelo pequeño (0,4 GB en el repositorio), desplegable en CPU o en GPU de consumo, útil como clasificador de bajo coste para textos cortos en español. No es un modelo generativo ni un modelo de propósito general, y su model card está generada automáticamente y carece de documentación sobre datos, etiquetas e intención de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (base, cased, whole word masking) |
| Parametros totales | 109.854.725 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (estándar de BERT base; no confirmado explícitamente en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización posible vía herramientas externas como ONNX Runtime o bitsandbytes, no documentada por el autor) |
| Idiomas soportados | español (heredado del modelo base); no declarado explícitamente en la model card |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | dccuchile/bert-base-spanish-wwm-cased |
| Pipeline | text-classification |
| Tamaño del repositorio | 0,4 GB |
| Librería | transformers |

## Arquitectura y entrenamiento

El modelo es un BERT base estándar: 12 capas de encoder, atención multi-cabeza, embeddings de posición aprendidos y tokenizador WordPiece con vocabulario cased en español. El modelo base, BETO de dccuchile, fue entrenado con whole word masking sobre un corpus en español de gran tamaño; este fine-tuning añade una cabeza de clasificación sobre la representación del token [CLS]. No hay innovaciones arquitectónicas propias: se trata de un fine-tuning convencional.

El entrenamiento se realizó durante 3 épocas con learning rate 5e-5, batch size 64, semilla 42, optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-8, y scheduler lineal. Se ejecutaron 1.962 pasos en total (654 por época). La model card no especifica el dataset de entrenamiento ("None dataset"), la composición de las etiquetas, el número de clases ni si hubo validación cruzada. La pérdida de entrenamiento descendió de 0,4501 a 0,0120 y la accuracy de validación subió de 0,9935 a 0,9993 entre la primera y la tercera época. No se documenta ningún proceso de RLHF, DPO ni ajuste por preferencias, algo esperable en un encoder de clasificación.

## Capacidades

- Clasificación de texto en español: salida de etiquetas con distribución de probabilidad sobre las clases aprendidas, orientada presumiblemente a reseñas cinematográficas.
- Análisis de sentimiento o categorización de reseñas: el nombre del modelo apunta a este uso, aunque las clases concretas no se documentan.
- Procesamiento de textos de hasta 512 tokens, adecuado para reseñas, titulares y párrafos cortos.
- Inferencia en CPU viable por el tamaño reducido del modelo (109,8 M de parámetros).
- Compatibilidad con text-embeddings-inference y endpoints compatibles, según los tags del Hub.
- No soporta generación de texto, tool calling, razonamiento multi-paso, visión ni audio.
- Capacidades multilingües limitadas al español; no se declaran otros idiomas.

## Casos de uso

- Análisis de sentimiento de reseñas de cine: clasificar críticas de usuarios como positivas o negativas usando la cabeza de clasificación entrenada, con textos de hasta 512 tokens que cubren la mayoría de reseñas.
- Moderación de comentarios en plataformas de contenido audiovisual: filtrar o etiquetar comentarios por categoría (spoiler, ofensivo, crítico) si las clases del modelo lo permiten, dado su bajo coste de inferencia.
- Enrutamiento de tickets de soporte en español: clasificar consultas entrantes por temática en un pipeline de atención al cliente, aprovechando la velocidad de un encoder pequeño.
- Etiquetado automático de corpus para investigación: preanotar grandes volúmenes de texto en español antes de una revisión humana, reduciendo el coste de anotación manual.
- Clasificación de reseñas de productos en general: aunque el modelo se llame "muchocine", un BERT fine-tuneado en español puede adaptarse con reentrenamiento a otros dominios de reseñas.
- Servicio de inferencia de baja latencia en CPU: desplegar en contenedores sin GPU para clasificación en tiempo real de textos cortos, con un modelo de 0,4 GB.
- Filtrado previo en pipelines de datos: descartar o priorizar documentos por clase antes de pasarlos a un modelo generativo más caro.

## Benchmarks y rendimiento

La model card declara resultados de validación, pero el model-index oficial no contiene entradas (`results: []`). Los datos disponibles son los del entrenamiento:

| Metrica | Epoca 1 | Epoca 2 | Epoca 3 |
|---|---|---|---|
| Training loss | 0,4501 | 0,0452 | 0,0120 |
| Validation loss | 0,0264 | 0,0037 | 0,0027 |
| Accuracy | 0,9935 | 0,9989 | 0,9993 |

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, HumanEval, etc.) en la información disponible, ni comparaciones con otros modelos. La accuracy de 0,9993 corresponde a un conjunto de evaluación no descrito, por lo que no es directamente comparable con resultados publicados de otros clasificadores.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,45 GB de pesos más activaciones; en fp16, aproximadamente 0,22 GB.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en GPUs integradas o en CPU.
- GPU recomendadas para producción de alto throughput: T4, L4, A10G; A100 o H100 solo si se necesita procesar lotes muy grandes.
- Despliegue: transformers con pipeline de text-classification, text-embeddings-inference, ONNX Runtime, o exportación a TorchScript para reducir latencia.
- Latencia orientativa: del orden de milisegundos por muestra en GPU y decenas de milisegundos en CPU para textos de longitud media; no se han publicado mediciones oficiales de throughput.
- El tamaño del repositorio (0,4 GB) permite cargarlo en memoria en entornos con recursos muy limitados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clasificador-muchocine-beto | 109,8 M | 512 tokens | Clasificación de texto en español | no disponible | Hugging Face |
| dccuchile/bert-base-spanish-wwm-cased (BETO) | 109,8 M | 512 tokens | Modelo base enmascarado en español | no disponible en la información disponible | Hugging Face |
| PlanTL-GOB-ES/roberta-base-bne | 125 M aprox. | 512 tokens | Modelo base en español (RoBERTa) | no disponible en la información disponible | Hugging Face |
| finiteautomata/beto-sentiment-analysis | 109,8 M aprox. | 512 tokens | Análisis de sentimiento en español | no disponible en la información disponible | Hugging Face |

La comparación directa de rendimiento no es posible porque no hay benchmarks publicados para este modelo ni resultados comparables en la información disponible. Frente a los modelos base, la diferencia es que este incluye una cabeza de clasificación ya entrenada; frente a beto-sentiment-analysis, la diferencia estaría en el dominio y las clases, que este modelo no documenta.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta el dataset, las clases, la intención de uso ni las limitaciones; es un riesgo importante para producción.
- La accuracy de 0,9993 es sospechosamente alta y no se acompaña de descripción del conjunto de evaluación; puede reflejar un dataset pequeño, poco diverso o con fuga de datos entre entrenamiento y validación.
- No se declara la licencia, por lo que el uso comercial queda en una situación jurídica incierta hasta confirmarla con el autor.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas fuera de la distribución de entrenamiento, especialmente en dominios distintos al cinematográfico.
- Sesgos heredados del corpus de BETO (texto web en español) y del dataset de fine-tuning, no evaluados por el autor.
- Contexto limitado a 512 tokens: textos más largos requieren truncamiento o segmentación.
- Sin soporte declarado de otros idiomas distintos del español.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni validación externa.
- Fechas de creación y actualización en 2026, lo que sugiere un repositorio reciente y sin historial de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aicabzlo/clasificador-muchocine-beto
- Modelo base BETO: https://huggingface.co/dccuchile/bert-base-spanish-wwm-cased
- Repositorio de BETO en GitHub: https://github.com/dccuchile/beto
- Documentación de transformers para text-classification: https://huggingface.co/docs/transformers/tasks/sequence_classification
