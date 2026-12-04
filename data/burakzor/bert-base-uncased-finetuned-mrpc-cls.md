# burakzor/bert-base-uncased-finetuned-mrpc-cls

## Resumen

bert-base-uncased-finetuned-mrpc-cls es un ajuste fino de BERT-base sobre la tarea MRPC (Microsoft Research Paraphrase Corpus) del benchmark GLUE, orientado a la deteccion de parafrasis como clasificacion binaria de pares de frases. Lo publica el usuario burakzor en Hugging Face y emplea la cabeza `BertForSequenceClassification`, que proyecta la representacion del token [CLS] mediante una capa lineal hasta dos etiquetas: 0 = not_equivalent y 1 = equivalent.

El modelo parte de google-bert/bert-base-uncased, un transformer encoder de 12 capas y 109.483.778 parametros, y se ha entrenado durante 5 epocas con una longitud maxima de secuencia de 128 tokens y un learning rate de 3.810e-05 seleccionado mediante Optuna sobre el conjunto de validacion. El resultado reportado por el autor es una precision de validacion de 0.8676 y de test de 0.8522.

Su relevancia es acotada: se trata de un artefacto de fine-tuning con cero descargas y cero likes en el momento de la consulta, sin licencia declarada ni idiomas especificados, por lo que debe evaluarse como una implementacion de referencia para clasificacion de pares de frases en ingles y no como un modelo de proposito general. No incorpora generacion de texto, tool calling ni capacidades de agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base), 12 capas, cabeza de clasificacion lineal sobre [CLS] |
| Parametros totales | 109.483.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de entrenamiento y tokenizacion recomendada); limite arquitectonico de BERT-base: 512 tokens |
| Tipos de cuantizacion | No disponible (el repo solo publica safetensors en fp32) |
| Idiomas soportados | No disponible (el modelo base es uncased en ingles; el autor no declara idiomas) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder bidireccional tipo BERT-base: 12 capas, dimension oculta de 768, 12 cabezas de atencion y vocabulario WordPiece de 30.522 tokens en su version uncased. Sobre la salida del token [CLS] se aplica un dropout de 0.361 y una capa lineal de 768 a 2 dimensiones. El par de frases se introduce como una unica secuencia separada por el token [SEP], con segment embeddings para distinguir ambas oraciones.

El entrenamiento se realizo sobre el split MRPC de nyu-mll/glue con AdamW (weight decay 0.01), schedule lineal con 10% de warm-up, batch size de 32, 5 epocas y max_length de 128. Los hiperparametros se seleccionaron con Optuna sobre el conjunto de validacion. No se documenta el numero total de tokens de entrenamiento, la composicion del dataset mas alla de MRPC, ni si hubo tecnicas adicionales como DPO o RLHF (no aplicables en un encoder de clasificacion). La metrica reportada es accuracy.

## Capacidades

- Clasificacion binaria de pares de frases: determina si dos oraciones son equivalentes en significado (parafrasis) o no.
- Deteccion de parafrasis en ingles sobre textos de hasta 128 tokens.
- Extraccion de representaciones contextuales del token [CLS] utilizable como embedding de par de frases.
- No soporta generacion de texto, razonamiento multi-paso ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni planificacion.
- Capacidades multilingues: no declaradas; el modelo base es uncased en ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Deduplicacion de preguntas frecuentes: dado un par de preguntas de un corpus de soporte, el modelo clasifica si son equivalentes para fusionar entradas redundantes; encaja por su entrenamiento especifico en MRPC y su bajo coste de inferencia (109M parametros).
- Deteccion de duplicados en ingesta de noticias: comparar titulares o resumenes de dos fuentes para marcar cobertura solapada, con umbral sobre la probabilidad de la etiqueta 1.
- Filtrado de reformulaciones en pipelines de anotacion: preetiquetar pares de frases como equivalentes o no equivalentes antes de la revision humana, reduciendo el coste de anotacion.
- Evaluacion de calidad de traduccion o resumen: comparar la salida del sistema con una referencia para detectar si preserva el significado, usando el modelo como clasificador de similitud semantica aproximada.
- Deteccion de near-duplicates en busqueda interna: puntuar pares documento-consulta para descartar resultados redundantes en un motor de busqueda corporativo.
- Control de calidad en generacion de contenido: verificar que dos variantes de un mismo mensaje comercial mantienen el mismo significado antes de publicarlas.

En todos los casos el uso esta limitado a pares de frases en ingles y a secuencias de hasta 128 tokens, por lo que no es adecuado para documentos largos sin truncado previo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validation accuracy (MRPC) | 0.8676 |
| Test accuracy (MRPC) | 0.8522 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con modelos similares por parte del autor.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0.44 GB solo para pesos (109,5M parametros x 4 bytes), mas activaciones y overhead del runtime; en la practica cabe en cualquier GPU consumer con 2 GB o mas.
- En fp16: aproximadamente 0.22 GB de pesos; la cuantizacion a int8 reduciria a unos 0.11 GB, aunque no se publican pesos cuantizados.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, GTX 1660) es suficiente; tambien funciona en CPU para lotes pequenos.
- Cabe holgadamente en GPU consumer y en entornos sin GPU.
- Opciones de despliegue: transformers con PyTorch, ONNX Runtime, TorchScript, vLLM (soporte de encoders limitado), TGI y llama.cpp no son la via natural para un encoder de clasificacion; la opcion mas directa es un endpoint de inferencia con transformers o un servicio tipo FastAPI.
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano y arquitectura se espera un throughput alto en GPU y aceptable en CPU para lotes pequenos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| burakzor/bert-base-uncased-finetuned-mrpc-cls | 109,5M | 128 tokens (entrenamiento) | Clasificacion de pares MRPC | No disponible | Hugging Face, 0 descargas |
| google-bert/bert-base-uncased | 110M | 512 tokens | Modelo base preentrenado | Apache 2.0 | Hugging Face, ampliamente usado |
| textattack/bert-base-uncased-MRPC | ~110M | 128 tokens | Clasificacion MRPC | Apache 2.0 | Hugging Face, con descargas y evaluacion publica |
| roberta-base (fine-tune MRPC) | ~125M | 512 tokens | Clasificacion MRPC | MIT | Hugging Face, multiples variantes |

La comparativa se limita a caracteristicas estructurales: no se dispone de resultados de benchmarks de este modelo frente a las alternativas mas alla de la accuracy reportada por el autor, por lo que no es posible establecer una comparacion de rendimiento fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al derivar de BERT-base uncased hereda los sesgos de su corpus de preentrenamiento (principalmente ingles y de fuentes web).
- Riesgo de alucinacion: no aplica en sentido generativo, pero el clasificador puede producir falsos positivos y falsos negativos en pares ambiguos o con negacion.
- Limitacion de contexto: max_length de 128 tokens; pares mas largos se truncan y pierden informacion.
- Limitacion de idioma: no se declaran idiomas soportados; el modelo base es uncased en ingles, por lo que el rendimiento en castellano no esta garantizado.
- Licencia: no disponible, lo que impide confirmar si el uso comercial esta permitido; conviene verificar la licencia del modelo base (Apache 2.0 en google-bert/bert-base-uncased) antes de desplegar.
- Cero descargas y cero likes: no hay evidencia de uso en produccion ni validacion independiente de las metricas reportadas.
- Las metricas de accuracy se reportan sin intervalos de confianza ni detalles del split de test, lo que limita su interpretabilidad.
- No se publican pesos cuantizados ni scripts de inferencia; el despliegue requiere construir el pipeline manualmente con transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/burakzor/bert-base-uncased-finetuned-mrpc-cls
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE MRPC: https://huggingface.co/datasets/nyu-mll/glue
- Paper de BERT: https://arxiv.org/abs/1810.04805
- Paper de GLUE: https://arxiv.org/abs/1804.07461
