# DatarrX/burmese-xlm-roberta-base

## Resumen

burmese-xlm-roberta-base es un modelo de lenguaje enmascarado (MLM) para birmano (myanmar) desarrollado por DatarrX. Se trata de un ajuste fino por preentrenamiento continuado del modelo multilingüe FacebookAI/xlm-roberta-base sobre texto birmano extraído del corpus DatarrX/burmese-only-wiki. El objetivo es mejorar la representación del birmano para tareas de NLP posteriores (clasificación, NER, análisis morfológico, etc.) en un idioma con recursos limitados.

El modelo conserva la arquitectura transformer encoder de XLM-RoBERTa base, con 278.295.186 parámetros y una ventana de contexto de 512 tokens, propia de la familia RoBERTa. No es un modelo generativo: está diseñado como extractor de representaciones y para tareas de relleno de máscaras (masked language modeling).

Es relevante porque el birmano es un idioma de bajos recursos y el preentrenamiento continuado sobre un corpus específico del idioma puede mejorar el rendimiento en tareas downstream frente al modelo base multilingüe, con una licencia MIT permisiva y un tamaño manejable (1,1 GB en safetensors) que permite su despliegue en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) |
| Parametros totales | 278.295.186 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de XLM-RoBERTa base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | birmano (my) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | FacebookAI/xlm-roberta-base |
| Objetivo de entrenamiento | Masked language modeling (15% de tokens enmascarados) |
| Pasos de entrenamiento | 5000 |
| Batch size efectivo | 64 |
| Learning rate | 0,0001 |
| Tiempo de entrenamiento | 198,94 minutos |
| Mejor validation loss | 1,3603 |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de tipo RoBERTa con 12 capas, dimensión oculta de 768 y 12 cabezas de atención (arquitectura de XLM-RoBERTa base), adaptado al birmano mediante preentrenamiento continuado. El entrenamiento se realizó con el objetivo de masked language modeling enmascarando el 15% de los tokens, sobre el corpus DatarrX/burmese-only-wiki, un dataset de texto birmano derivado de Wikipedia.

La configuración reportada incluye 5000 pasos, un batch size efectivo de 64, learning rate de 0,0001 y un tiempo total de entrenamiento de 198,94 minutos. La pérdida de validación descendió desde 1,8176 en el paso 500 hasta 1,3603 en el paso 4500, con un ligero repunte a 1,3961 en el paso 5000, lo que sugiere que el modelo alcanzó su mejor punto de validación en torno al paso 4500. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal; se trata de un ajuste fino estándar de MLM.

## Capacidades

- Relleno de máscaras (masked language modeling) en birmano.
- Generación de representaciones contextuales del birmano para tareas downstream (clasificación de texto, NER, análisis de sentimiento, etiquetado de secuencias).
- Extracción de embeddings de frases y documentos en birmano.
- Base para ajuste fino supervisado en tareas específicas del idioma.
- No soporta tool calling ni function calling (no es un modelo instruido ni generativo).
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada: aunque el modelo base es multilingüe, el preentrenamiento continuado se centra en birmano y puede degradar el rendimiento en otros idiomas.
- No dispone de modo de razonamiento (thinking mode), visión ni audio.

## Casos de uso

- Clasificación de textos birmanos: ajuste fino sobre las representaciones del modelo para categorizar noticias, documentos o contenido de redes sociales en birmano, aprovechando el preentrenamiento específico del idioma.
- Reconocimiento de entidades nombradas (NER) en birmano: el modelo sirve como encoder base para etiquetado de secuencias, útil en extracción de información de documentos birmanos.
- Análisis de sentimiento en reseñas y comentarios en birmano: ajuste fino con un clasificador sobre el embedding del token CLS para monitorización de opiniones.
- Búsqueda semántica y recuperación de documentos en birmano: generación de embeddings de frases para sistemas de búsqueda o RAG sobre corpus birmanos.
- Filtrado y moderación de contenido en birmano: clasificación de textos para detectar contenido tóxico o spam en plataformas que operan en la región.
- Análisis morfológico y preprocesamiento lingüístico: uso del modelo para tareas de etiquetado gramatical y normalización de texto birmano en pipelines de NLP.
- Punto de partida para investigación en idiomas de bajos recursos: base para experimentos de preentrenamiento continuado y evaluación de técnicas de adaptación al birmano.

## Benchmarks y rendimiento

Los únicos datos de evaluación publicados corresponden a la pérdida de validación, perplejidad y precisión del MLM durante el entrenamiento:

| Paso | Val loss | Val perplexity | Val accuracy |
|---|---|---|---|
| 500 | 1,8176 | 6,157 | 0,5999 |
| 1000 | 1,6568 | 5,243 | 0,6334 |
| 1500 | 1,5983 | 4,945 | 0,6385 |
| 2000 | 1,5150 | 4,549 | 0,6607 |
| 2500 | 1,4976 | 4,471 | 0,6569 |
| 3000 | 1,4367 | 4,207 | 0,6735 |
| 3500 | 1,3744 | 3,953 | 0,6803 |
| 4000 | 1,3956 | 4,037 | 0,6737 |
| 4500 | 1,3603 | 3,897 | 0,6885 |
| 5000 | 1,3961 | 4,040 | 0,6850 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, XNLI, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en FP32 (tamaño del repo en safetensors); en FP16 unos 0,6 GB; en cuantización de 8 bits unos 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; RTX 3060, RTX 4060, T4, A10G o superiores funcionan sin problema.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650, RTX 3050, RTX 4090, etc.).
- También puede ejecutarse en CPU para inferencia por lotes pequeños, con latencia mayor.
- Opciones de despliegue: Hugging Face Transformers, Text Embeddings Inference (TEI), ONNX Runtime, TorchScript; no es compatible con vLLM ni llama.cpp al no ser un modelo generativo causal.
- Latencia y throughput estimados: no disponibles; al ser un encoder de 278M de parámetros, la inferencia es rápida (del orden de milisegundos por secuencia corta en GPU moderna), pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| DatarrX/burmese-xlm-roberta-base | 278M | 512 | birmano | MIT | MLM encoder ajustado a birmano |
| FacebookAI/xlm-roberta-base | 278M | 512 | 100 idiomas | MIT | MLM encoder multilingüe |
| bert-base-multilingual-cased | 178M | 512 | 104 idiomas | Apache 2.0 | MLM encoder multilingüe |
| DatarrX/burmese-only-wiki (corpus) | no aplica | no aplica | birmano | no disponible | Corpus de entrenamiento |

La comparativa se limita a modelos de la misma familia y tamaño, ya que no se dispone de otros modelos específicos para birmano en la información proporcionada. No hay datos de rendimiento comparativo en tareas downstream.

## Limitaciones y advertencias

- Modelo de tipo encoder MLM: no genera texto libre ni sigue instrucciones; no debe usarse como chatbot ni para generación.
- Ventana de contexto limitada a 512 tokens, insuficiente para documentos largos sin truncado o segmentación.
- Entrenado únicamente sobre texto birmano de Wikipedia; puede tener sesgos de dominio y de estilo enciclopédico, con cobertura limitada de registros coloquiales o dialectales.
- Riesgo de alucinación no aplica en el sentido generativo, pero el modelo puede producir predicciones de máscaras incorrectas o sesgadas según el corpus.
- El preentrenamiento continuado sobre un solo idioma puede degradar el rendimiento en otros idiomas respecto al modelo base multilingüe.
- Sin datos publicados sobre sesgos demográficos, de género o políticos; se recomienda evaluación específica antes de uso en producción.
- Licencia MIT: permite uso comercial, modificación y redistribución, con la obligación de incluir el aviso de copyright y la licencia.
- El modelo fue creado en diciembre de 2026 según los metadatos; verificar la vigencia y el mantenimiento del repositorio antes de adoptarlo en producción.
- No se han publicado métricas en tareas downstream (XNLI, NER, POS), por lo que su ventaja frente al modelo base no está cuantificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DatarrX/burmese-xlm-roberta-base
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Corpus de entrenamiento: https://huggingface.co/datasets/DatarrX/burmese-only-wiki
- Paper de XLM-RoBERTa: https://arxiv.org/abs/1911.02116
