# ExclusiveMovies/bert-base-arabic-camelbert-da-sentiment

## Resumen

CAMeLBERT-DA SA es un modelo de análisis de sentimiento (sentiment analysis) para árabe dialectal, obtenido mediante fine-tuning del modelo preentrenado CAMeLBERT Dialectal Arabic (DA) sobre los conjuntos de datos ASTD, ArSAS y SemEval. Lo desarrolla el laboratorio CAMeL (Computational Approaches to Modeling Language) de la Universidad de Nueva York de Abu Dabi, y la ficha aquí listada corresponde a una réplica alojada bajo el usuario ExclusiveMovies.

El modelo resuelve una tarea concreta de clasificación de texto: determinar la polaridad (positiva o negativa) de enunciados en árabe dialectal, una variante lingüística con escasa cobertura en los modelos de propósito general. Se basa en una arquitectura BERT base (transformer encoder bidireccional) con 109.081.344 parámetros y una ventana de contexto típica de 512 tokens, y se distribuye bajo licencia Apache 2.0.

Su relevancia radica en que el árabe dialectal presenta una gran variabilidad regional y una morfología compleja que degrada el rendimiento de los modelos entrenados solo con árabe estándar moderno (MSA). El paper asociado (Inoue et al., 2021) demuestra que la proximidad de la variante del corpus de preentrenamiento al dominio de fine-tuning importa más que el tamaño del corpus, lo que justifica un modelo especializado como este para tareas de opinión en redes sociales y reseñas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder bidireccional) |
| Parametros totales | 109.081.344 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (valor habitual de BERT base: 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (variante dialectal, `ar`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch, TensorFlow |

## Arquitectura y entrenamiento

El modelo parte de CAMeLBERT-DA, un BERT base preentrenado sobre corpus de árabe dialectal, y se somete a fine-tuning supervisado para clasificación de sentimiento. La arquitectura es un transformer encoder estándar de BERT base: 12 capas, dimensión oculta de 768 y 12 cabezas de atención, con una cabeza de clasificación añadida sobre el token `[CLS]` para la tarea de polaridad.

El fine-tuning se realizó sobre la unión de tres conjuntos de datos anotados: ASTD (Arabic Sentiment Tweets Dataset), ArSAS (Arabic Sentiment Analysis corpus) y SemEval (tarea de análisis de sentimiento en árabe). El procedimiento y los hiperparámetros se documentan en el paper "The Interplay of Variant, Size, and Task Type in Arabic Pre-trained Language Models" (Inoue et al., 2021), y el código de fine-tuning está disponible en el repositorio de CAMeL-Lab. No se dispone de información sobre el número exacto de tokens de entrenamiento ni sobre el uso de técnicas de RLHF o DPO, que no aplican a un modelo discriminativo de clasificación.

## Capacidades

- Clasificación de sentimiento binaria (positiva/negativa) en texto en árabe dialectal.
- Procesamiento de enunciados cortos típicos de redes sociales y reseñas (tweets, comentarios).
- Integración directa con el componente de análisis de sentimiento de CAMeL Tools.
- Uso mediante la pipeline `text-classification` de la librería `transformers` (requiere `transformers>=3.5.0`).
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni generación de texto libre.
- No dispone de capacidades multimodales (visión, audio) ni de modo de razonamiento explícito.

## Casos de uso

- Monitorización de redes sociales en árabe dialectal: el modelo clasifica tweets y comentarios en tiempo real para detectar polaridad de opinión sobre marcas o eventos, aprovechando que está entrenado específicamente sobre corpus dialectales como ASTD.
- Análisis de reseñas de productos en plataformas regionales: se integra en un pipeline de `transformers` para etiquetar automáticamente reseñas en árabe dialectal como positivas o negativas y agregar métricas de satisfacción.
- Atención al cliente automatizada: como componente de enrutamiento, permite detectar clientes insatisfechos en conversaciones en árabe dialectal y escalar a agentes humanos cuando la polaridad es negativa.
- Moderación de comunidades y foros: clasificación de mensajes para priorizar revisiones humanas según el tono detectado, con bajo coste de inferencia al ser un modelo de 109 millones de parámetros.
- Investigación en procesamiento de lengua árabe: punto de referencia (baseline) para experimentos de análisis de sentimiento dialectal, con código de fine-tuning y paper reproducible.
- Enriquecimiento de datasets anotados: etiquetado preliminar de grandes volúmenes de texto árabe dialectal para acelerar la anotación humana posterior.
- Integración en CAMeL Tools: uso directo del componente `SentimentAnalyzer` para aplicaciones de NLP en árabe que ya utilicen el ecosistema CAMeL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de evaluación (accuracy, F1) sobre ASTD, ArSAS o SemEval, ni comparativas numéricas con otros modelos. El paper asociado (Inoue et al., 2021) reporta resultados de los modelos CAMeLBERT en cinco tareas y doce datasets, pero no se dispone de las cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 0,44 GB solo para pesos (109 M parámetros × 4 bytes), más overhead de activaciones; en la práctica, menos de 1,5 GB para lotes pequeños.
- VRAM estimada en fp16: aproximadamente 0,22 GB para pesos, con un total habitual inferior a 1 GB.
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1060, RTX 3060, RTX 4090 y GPUs integradas con suficiente memoria; también es viable en CPU para inferencia por lotes.
- Opciones de despliegue: `transformers` (PyTorch/TensorFlow), CAMeL Tools, y exportación a ONNX; no se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera inferencia de milisegundos por frase en GPU y decenas de milisegundos en CPU.
- Tamaño del repositorio en el Hub: 1,3 GB (incluye pesos en varios formatos: safetensors, PyTorch y TensorFlow).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CAMeLBERT-DA SA (este) | 109 M | no disponible (512 habitual en BERT base) | Sentimiento binario en arabe dialectal | Apache 2.0 | Hugging Face (replica ExclusiveMovies) y CAMeL-Lab |
| CAMeLBERT-MSA SA | 109 M (BERT base) | no disponible | Sentimiento en arabe estandar moderno | Apache 2.0 | Hugging Face (CAMeL-Lab) |
| CAMeLBERT-CA SA | 109 M (BERT base) | no disponible | Sentimiento en arabe clasico | Apache 2.0 | Hugging Face (CAMeL-Lab) |
| MARBERT (sentiment fine-tuned) | ~163 M | no disponible | Sentimiento en arabe dialectal | Apache 2.0 | Hugging Face |

La comparativa se basa en los modelos de la familia CAMeLBERT descritos en el paper de Inoue et al. (2021), que evalúa variantes MSA, dialectal y clásica, y en MARBERT como alternativa preentrenada en dialectos árabes. No se dispone de cifras de rendimiento comparativas en la información proporcionada, por lo que la elección entre ellos debe validarse empíricamente sobre el dominio objetivo.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al entrenarse sobre corpus de redes sociales, puede reflejar sesgos de dominio y de las anotaciones de ASTD, ArSAS y SemEval.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea en textos ambiguos, irónicos o con sarcasmo, habituales en redes sociales.
- Limitaciones de contexto e idioma: el modelo está especializado en árabe dialectal; su rendimiento en árabe estándar moderno o árabe clásico puede degradarse. La longitud de contexto no se especifica en la información disponible, aunque BERT base suele limitarse a 512 tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no impone restricciones de uso adicionales.
- Caveats para producción: la réplica aquí listada (ExclusiveMovies) tiene 0 descargas y 0 likes, por lo que conviene verificar la integridad de los pesos frente al repositorio original de CAMeL-Lab (`CAMeL-Lab/bert-base-arabic-camelbert-da-sentiment`). Se requiere `transformers>=3.5.0` para la descarga automática. El modelo solo devuelve polaridad binaria; no proporciona intensidad ni emociones específicas.
- No dispone de benchmarks publicados en la información disponible, por lo que no se recomienda desplegarlo en producción sin una evaluación previa sobre el dominio concreto.

## Enlaces

- Hugging Face (réplica): https://huggingface.co/ExclusiveMovies/bert-base-arabic-camelbert-da-sentiment
- Hugging Face (modelo base CAMeLBERT-DA): https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-da/
- Hugging Face (modelo original CAMeLBERT-DA SA): https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-da-sentiment
- Paper: https://arxiv.org/abs/2103.06678
- Repositorio de código CAMeLBERT: https://github.com/CAMeL-Lab/CAMeLBERT
- CAMeL Tools: https://github.com/CAMeL-Lab/camel_tools
- Dataset ASTD: https://aclanthology.org/D15-1299.pdf
- Dataset ArSAS: http://lrec-conf.org/workshops/lrec2018/W30/pdf/22_W30.pdf
- Dataset SemEval: https://aclanthology.org/S17-2088.pdf
