# burakzor/bert-base-uncased-finetuned-mrpc-cls

## Resumen

bert-base-uncased-finetuned-mrpc-cls es un modelo de clasificación de texto obtenido mediante fine-tuning de google-bert/bert-base-uncased sobre la tarea MRPC (Microsoft Research Paraphrase Corpus) del benchmark GLUE. Lo desarrolla el usuario de Hugging Face burakzor y su propósito concreto es la detección de paráfrasis: determinar si dos frases son equivalentes semánticamente o no. El modelo se publica como un checkpoint de `BertForSequenceClassification` con una cabeza lineal sobre la representación del token [CLS].

Se trata de un modelo encoder-only de la familia BERT, con 109.483.778 parámetros totales y un repositorio de 0,9 GB en formato safetensors. La longitud máxima de secuencia utilizada en el entrenamiento y recomendada para la tokenización es de 128 tokens, lo que limita su uso a pares de frases cortas. Los hiperparámetros se seleccionaron mediante búsqueda con Optuna sobre el conjunto de validación.

Su relevancia es acotada y práctica: sirve como componente ligero y rápido para tareas de deduplicación, agrupación de preguntas similares o filtrado de contenido casi idéntico, donde no se necesita un modelo generativo grande. No es un modelo de propósito general ni soporta generación de texto, tool calling ni razonamiento multi-paso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (BERT base) con cabeza de clasificación lineal sobre [CLS] |
| Parametros totales | 109.483.778 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima de secuencia usada en el fine-tuning) |
| Tipos de cuantizacion | no disponible (el repo publica safetensors en precisión original; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (el modelo base es mayoritariamente inglés, pero la model card no lo declara) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google-bert/bert-base-uncased, un transformer encoder-only con 12 capas, atención multi-cabeza bidireccional y tokenización WordPiece en minúsculas. Sobre la salida del token [CLS] se añade una cabeza lineal con dropout para clasificación binaria. El fine-tuning se realizó con `BertForSequenceClassification` sobre el split MRPC de GLUE, con los siguientes hiperparámetros: learning rate 3,393e-05, 4 épocas, longitud máxima de secuencia 128, dropout del clasificador 0,455, batch size 32, optimizador AdamW con weight decay 0,01, scheduler lineal y 10% de warm-up. La selección de hiperparámetros se hizo con Optuna sobre el conjunto de validación.

No se documenta en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset más allá de la referencia a nyu-mll/glue, ni si hubo etapas de RLHF o DPO (no aplicables en un encoder de clasificación). Tampoco se describen innovaciones técnicas adicionales como decodificación especulativa o atención lineal; el modelo es un fine-tuning estándar de BERT.

## Capacidades

- Clasificación binaria de pares de frases: etiqueta 0 = not_equivalent, 1 = equivalent.
- Detección de paráfrasis en inglés (dominio de MRPC).
- Inferencia rápida y ligera gracias a su tamaño de 109M de parámetros y contexto de 128 tokens.
- No soporta generación de texto.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües no declaradas; el modelo base es principalmente inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Deduplicación de preguntas en foros o bases de conocimiento: dado un par de preguntas, el modelo devuelve si son equivalentes, lo que permite agrupar consultas repetidas antes de asignarlas a un sistema de respuesta.
- Filtrado de contenido casi idéntico en pipelines de ingesta: comparar titulares o descripciones de artículos para evitar duplicados en un índice de búsqueda, aprovechando la ventana de 128 tokens suficiente para frases cortas.
- Agrupación de tickets de soporte: clasificar pares de incidencias como equivalentes para consolidar colas de atención y reducir el volumen de tickets redundantes.
- Detección de reformulaciones en moderación de contenido: identificar mensajes que repiten una misma afirmación con distintas palabras para aplicar políticas de forma consistente.
- Evaluación de paráfrasis en sistemas de aumento de datos: validar que las frases generadas por aumentación conservan el significado original antes de incorporarlas a un dataset de entrenamiento.
- Componente de ranking en búsqueda semántica ligera: puntuar pares consulta-documento cortos como señal auxiliar de relevancia en entornos con recursos limitados.
- Verificación de consistencia en bases de datos de preguntas frecuentes: comprobar que dos entradas de una FAQ no son equivalentes antes de publicarlas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validation accuracy (MRPC) | 0,8848 |
| Test accuracy (MRPC) | 0,8441 |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo está especializado en clasificación de pares de frases.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,5-1 GB en fp32 para los 109M de parámetros, más el overhead de activaciones con secuencias de 128 tokens; en fp16 aproximadamente la mitad.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona bien en T4, RTX 3060, RTX 4090, A100 y H100, aunque estas últimas están sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: transformers con PyTorch, ONNX Runtime, Text Embeddings Inference (TEI) para clasificación, o exportación a GGUF para llama.cpp aunque no se documenta oficialmente.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| burakzor/bert-base-uncased-finetuned-mrpc-cls | 109,5M | 128 tokens | Clasificación de paráfrasis (MRPC) | no disponible | Hugging Face |
| google-bert/bert-base-uncased | 110M | 512 tokens | Modelo base (MLM) | Apache 2.0 (modelo base) | Hugging Face |
| RoBERTa-base fine-tuned en MRPC | ~125M | 512 tokens | Clasificación de paráfrasis | MIT (modelo base) | Hugging Face |
| DeBERTa-v3-base fine-tuned en MRPC | ~184M | 512 tokens | Clasificación de paráfrasis | MIT (modelo base) | Hugging Face |

La comparativa se basa en las características conocidas de los modelos base; no se dispone de resultados de benchmarks de las alternativas en la información proporcionada para comparar accuracy de forma directa. El modelo de burakzor destaca por un contexto reducido (128 tokens) frente a los 512 típicos de los modelos base, lo que limita su uso a pares de frases cortas.

## Limitaciones y advertencias

- Contexto limitado a 128 tokens: pares de frases más largas se truncan, lo que puede degradar la clasificación.
- Entrenado exclusivamente en MRPC (inglés, dominio periodístico); el rendimiento fuera de ese dominio no está validado y puede caer significativamente.
- Licencia no disponible: no se puede confirmar el uso comercial sin contactar con el autor; el modelo base es Apache 2.0 pero el fine-tuning no declara licencia.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de clasificaciones erróneas en pares ambiguos o con negaciones.
- Sesgos heredados de BERT base y del corpus MRPC, que no están documentados en la model card.
- Sin datos sobre composición del dataset de entrenamiento ni evaluación de robustez; el test accuracy de 0,8441 indica margen de error apreciable en producción.
- No soporta otras tareas de clasificación sin reentrenamiento de la cabeza.
- Repositorio con pocas descargas (41) y sin mantenimiento documentado; no hay garantías de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/burakzor/bert-base-uncased-finetuned-mrpc-cls
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE (nyu-mll/glue): https://huggingface.co/datasets/nyu-mll/glue
- Paper de BERT: https://arxiv.org/abs/1810.04805
- Benchmark GLUE: https://gluebenchmark.com/
