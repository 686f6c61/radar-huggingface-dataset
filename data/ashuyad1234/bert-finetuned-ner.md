# ashuyad1234/bert-finetuned-ner

## Resumen

bert-finetuned-ner es un modelo de clasificación de tokens (token classification) obtenido mediante fine-tuning de google-bert/bert-base-cased sobre un conjunto de datos de reconocimiento de entidades nombradas (NER) que el autor no especifica en la model card. Lo publica el usuario ashuyad1234 en Hugging Face y está pensado para tareas de etiquetado a nivel de token, como la extracción de nombres de personas, organizaciones, localizaciones y otras entidades en texto.

Se trata de un BERT base en su variante cased (sensible a mayúsculas y minúsculas), con 107.726.601 parámetros totales y un repositorio de 1,3 GB que incluye pesos en safetensors y el tokenizer. No es un modelo generativo ni un modelo de razonamiento: es un encoder bidireccional que produce una etiqueta por cada token de entrada, por lo que su uso típico es el pipeline `token-classification` de transformers.

Su relevancia es la de un modelo de referencia ligero y económico para NER en inglés: con una licencia Apache 2.0 permisiva, cabe en cualquier GPU consumer y sirve como línea base o componente de extracción de información en pipelines de NLP. La model card está generada automáticamente por el Trainer y no documenta el dataset, los idiomas ni los usos previstos, lo que limita la confianza en su generalización más allá del conjunto de evaluación empleado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (bidireccional, tipo base) |
| Parametros totales | 107.726.601 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; arquitectura BERT base con límite típico de 512 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; admite cuantización estándar de transformers, no documentada por el autor) |
| Idiomas soportados | no disponible (el modelo base bert-base-cased está entrenado principalmente en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder BERT en variante base cased, es decir, sin decoder y con atención bidireccional completa. Sobre esta base se añade una cabeza de clasificación de tokens que asigna una etiqueta BIO (o similar) a cada token. El modelo se ha generado con la librería transformers (versión 5.22.1 según la model card) y PyTorch 2.14.1+cu130, con tokenizers 0.23.3 y datasets 4.8.5.

El entrenamiento consistió en un fine-tuning supervisado de 3 épocas con learning rate 2e-05, batch size de 8 (tanto en entrenamiento como en evaluación), semilla 42, optimizador AdamW (variante fused, betas 0,9/0,999, epsilon 1e-08) y scheduler lineal. Se completaron 5.268 pasos. La model card no indica el número de tokens de entrenamiento, la composición del dataset ni si hubo técnicas de alineación como RLHF o DPO; tampoco documenta innovaciones técnicas adicionales. No hay evidencia de decodificación especulativa ni de atención lineal, ya que no aplican a este tipo de encoder.

## Capacidades

- Clasificación de tokens para reconocimiento de entidades nombradas: asigna una etiqueta a cada token de la secuencia de entrada.
- Extracción de entidades en texto (personas, organizaciones, localizaciones u otras categorías, según el dataset de fine-tuning no documentado).
- Pipeline `token-classification` de transformers, con integración directa en Inference Endpoints (tag `endpoints_compatible`).
- Procesamiento de secuencias de hasta el límite de BERT base (típicamente 512 tokens), aunque el autor no lo declara.
- No soporta generación de texto, razonamiento multi-paso, tool calling ni function calling.
- No dispone de modo thinking, visión, audio ni capacidades multimodales.
- Capacidades multilingües no documentadas; el modelo base es predominantemente inglés.

## Casos de uso

- Extracción de entidades en documentos: dado un texto, el modelo devuelve las entidades etiquetadas token a token, útil para poblar bases de datos a partir de contratos, informes o artículos.
- Anonimización y seudonimización de datos personales: detectar nombres de personas y organizaciones en textos antes de almacenarlos o compartirlos, como paso previo a la sustitución por placeholders.
- Enriquecimiento de motores de búsqueda internos: indexar entidades detectadas como metadatos para mejorar la recuperación y el filtrado facetado.
- Procesamiento de correos y tickets de soporte: extraer nombres de clientes, empresas y ubicaciones para el enrutamiento automático y la priorización.
- Construcción de grafos de conocimiento: alimentar pipelines de relación entidad-entidad a partir de noticias o publicaciones, usando las entidades detectadas como nodos.
- Línea base para evaluación de NER: servir como referencia rápida y económica (107,7 M de parámetros, licencia Apache 2.0) frente a modelos mayores en experimentos académicos o pruebas de concepto.
- Preetiquetado en anotación humana: generar etiquetas automáticas que los anotadores revisan, reduciendo el coste de creación de datasets NER propios.

## Benchmarks y rendimiento

La model card declara resultados en el conjunto de evaluación (dataset no especificado) tras 3 épocas. El model-index oficial no contiene entradas (`results: []`), por lo que los únicos datos disponibles son los de la tabla de entrenamiento.

| Metrica | Epoca 1 | Epoca 2 | Epoca 3 (final) |
|---|---|---|---|
| Validation loss | 0,0664 | 0,0639 | 0,0584 |
| Precision | 0,8982 | 0,9277 | 0,9364 |
| Recall | 0,9295 | 0,9461 | 0,9515 |
| F1 | 0,9136 | 0,9368 | 0,9439 |
| Accuracy | 0,9808 | 0,9854 | 0,9866 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, CoNLL-2003, etc.) en la información disponible, ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB solo para pesos (107,7 M de parámetros × 4 bytes), más activaciones y overhead del runtime; en la práctica, menos de 2 GB.
- VRAM estimada en fp16/bf16: alrededor de 0,25 GB para pesos; el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090, A100, H100). Para lotes grandes, una RTX 4090 o A100 ofrece mayor throughput.
- Cabe en GPU consumer: sí, en todas las GPU modernas con 4 GB o más; también puede ejecutarse en CPU para volúmenes moderados.
- Opciones de despliegue: pipeline de transformers, Text Generation Inference no aplica (no es generativo), vLLM no aplica, llama.cpp/Ollama no soportan este modelo de clasificación de forma nativa, Hugging Face Inference Endpoints (tag `endpoints_compatible`), ONNX Runtime y TorchScript para optimización.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un encoder base, la latencia por secuencia de 512 tokens en GPU moderna es del orden de milisegundos, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ashuyad1234/bert-finetuned-ner | 107,7 M | no disponible (típico 512) | NER (token classification) | Apache 2.0 | Hugging Face |
| google-bert/bert-base-cased | 108 M | 512 | Modelo base (encoder) | Apache 2.0 | Hugging Face |
| dslim/bert-base-NER | ~108 M | 512 | NER (CoNLL-2003) | MIT | Hugging Face |
| Jean-Baptiste/roberta-large-ner-english | ~355 M | 512 | NER (CoNLL-2003) | MIT | Hugging Face |

La comparación de rendimiento con alternativas no está disponible: el autor no publica resultados en un benchmark estándar como CoNLL-2003, por lo que no es posible contrastar su F1 de 0,9439 (en un dataset no identificado) con los de dslim/bert-base-NER o roberta-large-ner-english.

## Limitaciones y advertencias

- Dataset de entrenamiento y evaluación no documentado: se desconoce qué categorías de entidades cubre y en qué dominio, lo que impide garantizar su comportamiento fuera de la distribución de entrenamiento.
- Idiomas no declarados: el modelo base es predominantemente inglés; su uso en castellano u otros idiomas no está validado.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y negativos en la detección de entidades, especialmente en textos con dominios o jergas alejadas del corpus de entrenamiento.
- Sesgos: al heredar el preentrenamiento de bert-base-cased, puede reproducir sesgos de género, nacionalidad o profesión presentes en los corpus web utilizados por Google; el autor no documenta análisis de sesgo.
- Límite de contexto: BERT base no maneja secuencias superiores a 512 tokens sin truncado o segmentación previa.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar el aviso de licencia y verificar las condiciones del modelo base.
- Model card autogenerada: no hay información sobre usos previstos, limitaciones ni evaluación fuera de muestra; el F1 declarado corresponde a un conjunto de validación no identificado y no debe interpretarse como rendimiento en producción.
- Solo 50 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni reportes independientes de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ashuyad1234/bert-finetuned-ner
- Modelo base: https://huggingface.co/google-bert/bert-base-cased
- Paper de BERT (Devlin et al., 2018): https://arxiv.org/abs/1810.04805
- Documentación del pipeline token-classification de transformers: https://huggingface.co/docs/transformers/main/en/tasks/token_classification
