# Lidor-Mashiach/NLI-DkNN-DeBERTa-xlarge-SNLI

## Resumen

NLI-DkNN-DeBERTa-xlarge-SNLI es un modelo de clasificación de texto especializado en inferencia de lenguaje natural (NLI) en inglés, desarrollado por Lidor-Mashiach como parte del estudio *Opening the Black Box: Localizing Semantic Inconsistency in NLI Models with Deep k-Nearest Neighbors*. Se trata de un ajuste fino de `microsoft/deberta-xlarge` (758,8 millones de parámetros) sobre el corpus SNLI de Stanford, con el que clasifica pares premisa-hipótesis en tres etiquetas: implicación (entailment), neutral y contradicción.

El modelo no busca ser un asistente generalista, sino un artefacto de investigación reproducible: es una de las 21 celdas (modelo × corpus) publicadas para permitir la reproducción y extensión de las mediciones del estudio sobre robustez frente a paráfrasis y localización interna de fallos semánticos mediante Deep k-Nearest Neighbors. Su relevancia radica en que acompaña a un repositorio de código y a un conjunto de modelos con semillas controladas, lo que facilita la replicación de experimentos de interpretabilidad.

Con 93,12 % de exactitud en el split de test de SNLI y 93,74 % en validación, el modelo se sitúa en el rango esperado para DeBERTa-xlarge ajustado en SNLI, pero el propio autor advierte de que no está validado para uso en producción y de que la precisión en corpus NLI no demuestra comprensión robusta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-xlarge con atención desacoplada y mecanismo de posición mejorado) |
| Parámetros totales | 758.856.707 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (max_seq_len usado en entrenamiento; no se especifica límite arquitectónico) |
| Tipos de cuantización | no disponible (pesos almacenados en float32; compatible con cuantización estándar de transformers, pero no documentada por el autor) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT (hereda la del modelo base; el corpus SNLI es CC BY-SA 4.0) |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/deberta-xlarge`, un transformer encoder de 750 millones de parámetros descrito en He, Liu, Gao y Chen (2021), que introduce atención desacoplada (disentangled attention) y embeddings de posición relativos mejorados. Sobre esa base se añade una cabeza de clasificación de secuencias para tres clases (0 = entailment, 1 = neutral, 2 = contradiction) y se ajusta sobre el corpus `stanfordnlp/snli`.

El ajuste fino se realizó con `transformers` 5.14.1 y una configuración obtenida mediante búsqueda Optuna que maximizaba la exactitud de validación sobre un subconjunto muestreado de los splits de entrenamiento y validación, seguida de una ejecución final sobre el split completo de entrenamiento. Los hiperparámetros documentados son: 2 épocas, batch size 8, acumulación de gradientes de 4 pasos, learning rate 6,886e-06, weight decay 0,01, warmup ratio 0,1274, `label_smoothing_factor` 0, `adam_beta2` 0,999, `adam_epsilon` 1e-08, `max_grad_norm` 1, `max_seq_len` 128, `fp16` en modo auto y `amp` en fp32. La semilla utilizada es 2134331396, la última de las cinco semillas del estudio. No se documenta el número total de tokens de entrenamiento ni si hubo etapas de RLHF o DPO (no aplicables a una tarea de clasificación supervisada).

## Capacidades

- Clasificación de pares premisa-hipótesis en tres clases: entailment, neutral y contradiction.
- Inferencia de lenguaje natural (NLI) en inglés sobre textos cortos (hasta 128 tokens por par).
- Evaluación de robustez frente a paráfrasis: el modelo forma parte de un estudio que mide cómo cambia la predicción cuando una paráfrasis que preserva el significado invierte la etiqueta.
- Soporte de interpretabilidad mediante Deep k-Nearest Neighbors: el estudio asociado analiza qué capas y representaciones internas contribuyen a los fallos semánticos.
- Integración estándar con la librería `transformers` (`AutoTokenizer`, `AutoModelForSequenceClassification`).
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, visión, audio ni modo de pensamiento (thinking mode). No es un modelo generativo.

## Casos de uso

- Reproducción de experimentos de interpretabilidad: el modelo permite replicar las mediciones del estudio *Opening the Black Box* sobre una de las celdas (modelo × corpus) publicadas, usando el repositorio de GitHub asociado y la semilla 2134331396 para verificar los resultados reportados.
- Evaluación de robustez frente a paráfrasis: se puede utilizar como sujeto de pruebas para medir cuántas veces una paráfrasis semánticamente equivalente invierte la etiqueta NLI, y comparar el comportamiento con el de las otras cuatro semillas del estudio.
- Análisis con Deep k-Nearest Neighbors: al ser un modelo de una celda concreta del estudio, sirve para inspeccionar las representaciones internas y localizar en qué capa se produce la inconsistencia semántica cuando el modelo falla.
- Línea base para ajustes finos en NLI: investigadores que quieran comparar nuevas técnicas de entrenamiento o regularización en SNLI pueden usar este checkpoint como referencia con exactitud conocida (93,12 % en test).
- Docencia y formación en PLN: el modelo y su model card documentan de forma explícita hiperparámetros, semilla y procedencia de datos, lo que lo hace útil como ejemplo reproducible de un pipeline de ajuste fino supervisado con `transformers`.
- Filtrado de pares en conjuntos de datos: en un contexto de investigación, puede emplearse para etiquetar automáticamente pares premisa-hipótesis en inglés y auditar la consistencia de anotaciones, siempre con revisión humana y sin asumir robustez fuera de SNLI.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados por un tercero):

| Split | Origen | Ejemplos | Exactitud |
|---|---|---:|---:|
| Validación | conjunto de desarrollo | 9.842 | 93,74 % |
| Test | conjunto de test | 9.824 | 93,12 % |

El `model-index` de la model card declara únicamente la métrica de exactitud en test de SNLI con valor 0,9312 (`verified: false`). No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.), que además no son aplicables a un modelo de clasificación NLI.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 3,0 GB solo para pesos (758,8 M de parámetros × 4 bytes), más activaciones; el tamaño del repositorio en el Hub es de 3,0 GB.
- En float16 o bfloat16: aproximadamente 1,5 GB de pesos, más overhead de activaciones y tokenizador.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 en inferencia por lotes pequeños; A100, H100, L4 o RTX 4090 ofrecen margen sobrado. En consumer GPU cabe en RTX 3060 (12 GB), RTX 4070, RTX 4090 y similares; en GPUs de 4-6 GB puede requerir batch size 1 o cuantización.
- Despliegue: compatible con `transformers` (referencia), y en principio con `vLLM` únicamente si se adapta a clasificación (no es un modelo generativo, por lo que no es su caso de uso típico), `TGI` para tareas de clasificación y `ONNX Runtime` tras exportación. No se documenta soporte de `llama.cpp` ni `Ollama`, que están orientados a modelos generativos GGUF.
- Latencia y throughput: no disponibles en la información proporcionada. Al tratarse de un encoder de 750 M de parámetros con secuencias de hasta 128 tokens, la latencia esperada es de milisegundos por par en GPU moderna, pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Exactitud SNLI test | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| NLI-DkNN-DeBERTa-xlarge-SNLI (este) | 758,8 M | 128 tokens (entrenamiento) | 93,12 % | MIT | Hugging Face, 0 descargas, 1 like |
| `microsoft/deberta-xlarge` (base, sin ajuste NLI) | ~750 M | 512 tokens (arquitectura) | no aplica (no entrenado en NLI) | MIT | Hugging Face |
| `microsoft/deberta-v3-large` ajustado en MNLI/SNLI (referencias habituales de la comunidad) | ~435 M | 512 tokens | no disponible en la información proporcionada | MIT | Hugging Face |
| `roberta-large` ajustado en MNLI (referencia clásica) | ~355 M | 512 tokens | no disponible en la información proporcionada | MIT | Hugging Face |

Nota: los valores de exactitud de los modelos alternativos no se han extraído de la información proporcionada; se indica "no disponible" para no inventar cifras. La comparación relevante es que este checkpoint es un ajuste fino de un solo corpus (SNLI) y una sola semilla, mientras que los modelos de referencia de la comunidad suelen entrenarse en MNLI y evaluarse en múltiples conjuntos.

## Limitaciones y advertencias

- Solo inglés: el modelo no ha sido entrenado ni validado en otros idiomas.
- Entrenado únicamente en SNLI: no ha visto MNLI, ANLI ni otros corpus NLI, por lo que su generalización fuera de la distribución de SNLI no está garantizada.
- Artefactos de anotación: el propio autor advierte de que los corpus NLI contienen sesgos de anotación y de que una exactitud alta en SNLI no demuestra comprensión semántica robusta.
- Una sola semilla: este checkpoint corresponde a la semilla 2134331396; las conclusiones del estudio se basan en las cinco semillas, por lo que no debe extrapolarse el comportamiento de una semilla al conjunto.
- No validado para producción: la model card indica explícitamente que el modelo no está validado para uso en producción.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de predicciones erróneas sistemáticas en pares ambiguos o con presuposiciones.
- Restricciones de licencia: el modelo es MIT, pero el corpus de entrenamiento SNLI es CC BY-SA 4.0, lo que puede imponer obligaciones de atribución y compartir-al-igual sobre datos derivados si se redistribuyen.
- Longitud limitada: el ajuste se realizó con `max_seq_len` de 128 tokens, por lo que pares más largos se truncan y pueden degradar la precisión.
- Precisión de almacenamiento en float32: el repositorio ocupa 3,0 GB, lo que es relevante para despliegues con restricciones de memoria.
- No es un modelo generativo: no admite instrucciones en lenguaje natural, tool calling ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lidor-Mashiach/NLI-DkNN-DeBERTa-xlarge-SNLI
- Modelo base: https://huggingface.co/microsoft/deberta-xlarge
- Dataset SNLI: https://huggingface.co/datasets/stanfordnlp/snli
- Repositorio de código del estudio: https://github.com/Lidor-Mashiach/Opening-the-Black-Box-NLI
- Perfil del autor en Hugging Face: https://huggingface.co/Lidor-Mashiach
- Colección de todos los modelos del estudio: https://huggingface.co/collections/Lidor-Mashiach/opening-the-black-box-nli-models-6b2994274c9941072a5c4273
- Paper: *Opening the Black Box: Localizing Semantic Inconsistency in NLI Models with Deep k-Nearest Neighbors* (conferencia o revista y enlace de publicación: pendientes de actualizar según la model card)
- Cita BibTeX disponible en la model card (Mashiach y Richter, 2026)
