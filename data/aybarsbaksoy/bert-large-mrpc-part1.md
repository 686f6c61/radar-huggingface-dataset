# aybarsbaksoy/bert-large-mrpc-part1

## Resumen

bert-large-mrpc-part1 es un modelo de clasificación de texto obtenido mediante fine-tuning de google-bert/bert-large-uncased sobre la tarea MRPC (Microsoft Research Paraphrase Corpus) del benchmark GLUE. Lo desarrolla el usuario aybarsbaksoy y resuelve un problema acotado: determinar si un par de frases en inglés son paráfrasis entre sí (etiqueta 1) o no lo son (etiqueta 0). Se publica como un checkpoint de clasificación de secuencias estándar con 335.143.938 parámetros y pesos en safetensors.

El modelo emplea la arquitectura BERT-large (transformer encoder bidireccional) con una cabeza de clasificación lineal sobre el token [CLS]. El entrenamiento se realizó durante cuatro épocas con un presupuesto fijo, seleccionando el checkpoint de la época 3 por precisión de validación, con learning rate 2e-5, batch size 32 y longitud máxima combinada de 128 tokens. El resultado es un artefacto de tamaño reducido (1,3 GB en el repositorio) pensado para experimentación y reproducción de un ejercicio académico, no para despliegues de producción a gran escala.

Su relevancia es limitada y muy específica: sirve como referencia reproducible de un fine-tuning sobre MRPC, como base para comparativas de clasificación de pares de frases y como ejemplo de pipeline completo (reproduce.py, prepare_pairs.py, finetune.py) publicado junto a los pesos. No es un modelo generativo ni un LLM: no produce texto libre, solo una etiqueta binaria por par de frases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-large (transformer encoder bidireccional) con cabeza de clasificación de secuencias (BertForSequenceClassification) |
| Parametros totales | 335.143.938 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens de longitud combinada máxima durante el entrenamiento; el límite arquitectónico de BERT-large es 512 tokens, aunque no se ha validado más allá de 128 |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas; al ser un encoder de 335M es viable cuantizar a int8/fp16 con herramientas estándar, pero no hay artefactos oficiales) |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de google-bert/bert-large-uncased, un encoder transformer de 24 capas, 16 cabezas de atención y dimensión oculta 1024, preentrenado con objetivos de masked language modeling y next sentence prediction. Sobre esa base se añade una cabeza de clasificación lineal que mapea la representación del token [CLS] a dos logits (not_paraphrase / paraphrase). El fine-tuning se hizo sobre el split MRPC de GLUE, con pares de frases extraídas de noticias en inglés.

La configuración de entrenamiento publicada es: learning rate 2e-5, batch size 32, longitud máxima combinada de 128 tokens, dropout de la cabeza clasificadora de 0,1, optimizador AdamW con weight decay 0,01, recorte de gradiente por norma 1 y scheduler lineal con 10% de warmup. Se ejecutaron cuatro épocas y se seleccionó el checkpoint de la semilla 42 con mejor precisión de validación (época 3). No se menciona RLHF, DPO ni técnicas de decodificación especulativa; es un fine-tuning supervisado clásico. El repositorio incluye scripts de reproducción (reproduce.py, prepare_pairs.py, finetune.py) que fijan la versión del modelo base y los splits de MRPC.

## Capacidades

- Clasificación binaria de pares de frases en inglés: determina si dos oraciones son paráfrasis (1) o no (0).
- Salida de logits por clase y etiqueta predicha mediante argmax; no genera texto.
- Funciona como extractor de representaciones contextuales de frases (embeddings del token [CLS] o pooled output) para tareas posteriores.
- No soporta tool calling ni function calling: no es un modelo instruccional.
- No soporta razonamiento multi-paso ni modo de pensamiento (thinking mode).
- No tiene capacidades de visión, audio ni generación de código.
- Capacidad multilingüe nula más allá del inglés: el modelo base es uncased en inglés y el fine-tuning es exclusivamente sobre MRPC en inglés.

## Casos de uso

- Detección de duplicados y near-duplicates en corpus de noticias: el modelo compara titulares o frases y marca como paráfrasis aquellos con el mismo contenido semántico, útil para deduplicar feeds antes de indexar.
- Evaluación de calidad de resúmenes o traducciones: comparar una frase generada con su referencia para medir si preserva el significado, como complemento a métricas tipo ROUGE.
- Agrupación semántica de preguntas frecuentes: clasificar pares de preguntas de un FAQ para fusionar las que son equivalentes y reducir redundancia en bases de conocimiento.
- Filtrado de pares de entrenamiento en pipelines de data cleaning: descartar ejemplos casi idénticos en datasets de pares de frases antes de usarlos para entrenar modelos de similitud.
- Reproducción y docencia: el repositorio incluye scripts y configuración fija, lo que permite reproducir el experimento en un curso de fine-tuning de transformers y comparar resultados con otras semillas.
- Baseline en investigación sobre paráfrasis: punto de partida barato (335M parámetros, 1,3 GB) para comparar contra modelos mayores o enfoques de similitud semántica en tareas de pares de frases.
- Verificación de reformulaciones en edición: comprobar si una frase reescrita por un humano o por un sistema mantiene el significado de la original en contextos de contenido editorial.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluación con BF16 en NVIDIA A100; la inferencia en CPU float32 puede diferir numéricamente):

| Split | Ejemplos | Accuracy | Cross-entropy loss |
|---|---:|---:|---:|
| Validación | 408 | 86,7647% | 0,42318 |
| Test | 1.725 | 82,9565% | 0,49124 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,3-1,5 GB para pesos más activaciones de un batch pequeño con longitud 128.
- VRAM estimada en fp16/bf16: aproximadamente 0,7-0,9 GB; en int8, en torno a 0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp32; el autor reporta evaluación en NVIDIA A100, pero el modelo es sobredimensionado para ese hardware.
- Cabe en GPU de consumo: sí, en GTX 1650, RTX 3050, RTX 4060 y superiores; también en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers (PyTorch), Text Embeddings Inference (el tag text-embeddings-inference está presente), endpoints compatibles de Hugging Face; no hay artefactos GGUF ni soporte declarado para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Accuracy MRPC (test) | Licencia |
|---|---:|---|---|---:|---|
| aybarsbaksoy/bert-large-mrpc-part1 | 335M | 128 (entrenamiento) | Clasificación de paráfrasis | 82,96% | apache-2.0 |
| google-bert/bert-large-uncased | 335M | 512 | Modelo base, sin fine-tuning para MRPC | no disponible | apache-2.0 |
| google-bert/bert-base-uncased | 110M | 512 | Modelo base, sin fine-tuning para MRPC | no disponible | apache-2.0 |
| RoBERTa-base (fine-tuned en MRPC, referencia GLUE) | 125M | 512 | Clasificación de paráfrasis | no disponible en esta ficha | MIT |

La comparación con alternativas fine-tuned en MRPC no puede completarse con datos verificados en la información disponible; los valores de referencia de GLUE para otros modelos no se han incluido para no inventar cifras.

## Limitaciones y advertencias

- Dominio restringido: entrenado solo con pares de frases de noticias en inglés (MRPC); el rendimiento en otros dominios, registros o longitudes no está verificado.
- Sesgos: hereda los sesgos del corpus de noticias estadounidenses de MRPC y del preentrenamiento de bert-large-uncased; no se han realizado evaluaciones de sesgo.
- Riesgo de alucinación: no aplica en el sentido generativo, pero una predicción de paráfrasis no valida la veracidad factual de las frases; el propio autor lo advierte.
- Truncación: con longitud máxima combinada de 128 tokens, los pares largos pierden información relevante y las predicciones pueden degradarse.
- Idioma: solo inglés; no se ha validado en castellano ni en otros idiomas.
- Licencia apache-2.0: permite uso comercial, pero el uso del dataset MRPC sigue sujeto a los términos de MRPC, que el autor recuerda explícitamente.
- Reproducibilidad numérica: la evaluación se hizo en BF16 sobre A100; la inferencia en CPU float32 puede dar resultados ligeramente distintos.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; es un artefacto académico sin validación comunitaria ni mantenimiento conocido.
- El repositorio incluye código de una "Part 2" del ejercicio que no corresponde al modelo publicado; conviene no confundir los scripts de entrenamiento con el checkpoint disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aybarsbaksoy/bert-large-mrpc-part1
- Modelo base: https://huggingface.co/google-bert/bert-large-uncased
- Dataset GLUE MRPC: https://huggingface.co/datasets/nyu-mll/glue
- Paper de BERT: https://arxiv.org/abs/1810.04805
- Paper de GLUE: https://arxiv.org/abs/1804.07461
