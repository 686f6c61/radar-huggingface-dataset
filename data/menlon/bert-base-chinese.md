# menlon/bert-base-chinese

## Resumen

`menlon/bert-base-chinese` es una réplica del modelo BERT base preentrenado para chino que Google publicó originalmente en 2018. El repositorio lo redistribuye el usuario `menlon` bajo licencia Apache 2.0, con pesos en safetensors, PyTorch, TensorFlow y JAX. Se trata de un encoder transformer de 12 capas y 102.882.442 parámetros, diseñado exclusivamente para masked language modeling (fill-mask) en chino.

El modelo resuelve tareas de comprensión del lenguaje (clasificación de texto, NER, extracción de embeddings contextuales, relleno de huecos) y no está pensado para generación autoregresiva. Su relevancia actual es limitada: es una pieza histórica de la familia BERT, útil como baseline y para fine-tuning ligero en chino, pero superado ampliamente por encoders modernos (RoBERTa-wwm, DeBERTa-v3, XLM-R) y por LLMs multilingües.

El contexto máximo es de 512 tokens, acorde con la arquitectura BERT original. El vocabulario es de 21.128 tokens (WordPiece para chino), con `type_vocab_size=2`. El repositorio ocupa 1,7 GB y acumula 22 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base), 12 capas, 768 hidden, 12 cabezas de atencion |
| Parametros totales | 102.882.442 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible en la model card; al ser pesos safetensors/PyTorch es cuantizable a int8/fp16 con herramientas externas |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch, TensorFlow, JAX |

## Arquitectura y entrenamiento

BERT base es un transformer encoder bidireccional con 12 capas, dimensión oculta 768 y 12 cabezas de atención. El preentrenamiento combina masked language modeling (MLM) y next sentence prediction (NSP), con enmascaramiento aleatorio aplicado de forma independiente a los word pieces, tal como describe el paper original de BERT (arXiv:1810.04805). El vocabulario es de 21.128 tokens y `type_vocab_size=2`.

La model card no aporta información sobre el corpus de entrenamiento (número de tokens, composición del dataset) ni sobre si hubo ajuste con RLHF o DPO; indica literalmente `[More Information Needed]` en la sección de datos de entrenamiento. Tampoco documenta innovaciones técnicas adicionales más allá del esquema estándar BERT. El autor del repositorio es `menlon`, pero el modelo original fue desarrollado por Google.

## Capacidades

- Masked language modeling (fill-mask) en chino: predice tokens enmascarados en una secuencia.
- Generación de embeddings contextuales para clasificación de texto, análisis de sentimiento, NER y similares tras fine-tuning.
- Comprensión bidireccional del contexto (no generación autoregresiva).
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-step ni uso como agente.
- Capacidades multilingües: solo chino (`language: zh`).
- No dispone de modo thinking, visión, audio ni otras capacidades especiales.

## Casos de uso

- Baseline para clasificación de texto en chino: se añade una cabeza de clasificación sobre el token `[CLS]` y se hace fine-tuning con un dataset etiquetado; adecuado por su tamaño reducido y su contexto de 512 tokens.
- Reconocimiento de entidades nombradas (NER) en chino: fine-tuning token a token sobre las representaciones contextuales del encoder.
- Relleno de huecos y autocompletado léxico: uso directo del pipeline `fill-mask` para sugerir palabras enmascaradas en plantillas.
- Extracción de embeddings para búsqueda semántica o clustering de documentos chinos: el encoder produce vectores de 768 dimensiones por token o por secuencia.
- Filtrado y moderación de contenido en chino: clasificación binaria o multietiqueta tras fine-tuning sobre un corpus anotado.
- Evaluación comparativa de pipelines NLP: sirve como referencia de bajo coste frente a encoders más grandes en experimentos académicos.
- Preprocesamiento en pipelines de RAG para chino: embeddings de pasajes para recuperación, aunque con calidad inferior a modelos densos modernos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en fp32 (102,9 M parámetros) y unos 0,2 GB en fp16; en int8 alrededor de 0,1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en CPU sin problema para inferencia por lotes pequeños.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 2060, RTX 3060, RTX 4090) e incluso en entornos sin GPU.
- Opciones de despliegue: `transformers` (PyTorch/TF/JAX), `onnxruntime`, `vLLM` (soporte limitado para encoders), `TGI` (orientado a generación), `llama.cpp` (no aplica a BERT clásico). Para serving ligero, FastAPI + `transformers` o `optimum` con ONNX.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se esperan latencias de milisegundos en GPU y decenas de milisegundos en CPU para secuencias de 512 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| menlon/bert-base-chinese | 102,9 M | 512 | zh | Apache 2.0 | Replica de BERT base chino, solo MLM |
| bert-base-chinese (Google/HF) | 102,9 M | 512 | zh | Apache 2.0 | Modelo original de referencia |
| hfl/chinese-roberta-wwm-ext | ~102 M | 512 | zh | Apache 2.0 | Whole word masking, mejor rendimiento en tareas chinas |
| hfl/chinese-macbert-base | ~102 M | 512 | zh | Apache 2.0 | MLM con corrección, orientado a comprensión |
| xlm-roberta-base | ~278 M | 512 | 100 idiomas | MIT | Multilingüe, mayor tamaño |

## Limitaciones y advertencias

- Sesgos conocidos: la model card advierte explícitamente de estereotipos históricos y actuales, y remite a Sheng et al. (2021) y Bender et al. (2021) sobre sesgos en modelos de lenguaje.
- Riesgo de alucinación: al ser un modelo MLM, no genera texto libre; el riesgo se limita a predicciones incorrectas en fill-mask.
- Limitación de contexto: 512 tokens, insuficiente para documentos largos sin truncado o segmentación.
- Limitación de idioma: solo chino; no cubre castellano ni otras lenguas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la procedencia de los pesos redistribuidos por `menlon`, ya que el repositorio no documenta el proceso de conversión.
- Caveat de producción: el modelo está desactualizado frente a encoders modernos; para nuevas aplicaciones en chino se recomienda evaluar alternativas como `chinese-roberta-wwm-ext` o `deberta-v3-base`.
- La model card no documenta el corpus de entrenamiento ni los resultados de evaluación, lo que dificulta la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/menlon/bert-base-chinese
- Modelo base de referencia: https://huggingface.co/bert-base-uncased
- Repositorio GitHub de BERT multilingüe: https://github.com/google-research/bert/blob/master/multilingual.md
- Paper BERT: https://arxiv.org/abs/1810.04805
- Referencia sobre sesgos (Sheng et al., 2021): https://aclanthology.org/2021.acl-long.330.pdf
- Referencia sobre riesgos (Bender et al., 2021): https://dl.acm.org/doi/pdf/10.1145/3442188.3445922
