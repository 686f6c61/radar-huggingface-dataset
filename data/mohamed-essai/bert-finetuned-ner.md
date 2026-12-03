# mohamed-essai/bert-finetuned-ner

## Resumen

bert-finetuned-ner es un modelo de reconocimiento de entidades nombradas (NER) obtenido mediante fine-tuning de google-bert/bert-base-cased, publicado por el usuario mohamed-essai en Hugging Face. Se trata de un modelo encoder-only de tipo BERT, con 107.726.601 parámetros totales, especializado en la tarea de token classification (etiquetado de secuencias) a través de la librería transformers. Su relevancia radica en que parte de un checkpoint base ampliamente probado y lo adapta a la extracción de entidades, una tarea fundamental en pipelines de procesamiento de lenguaje natural para extracción de información estructurada.

El modelo declara métricas de evaluación notables en su model card: precision de 0,9359, recall de 0,9512, F1 de 0,9435 y accuracy de 0,9864, con una pérdida de validación de 0,0614 tras tres épocas de entrenamiento. No obstante, la model card no especifica el dataset de entrenamiento ni el conjunto de etiquetas utilizado, lo que limita la reproducibilidad y la evaluación independiente.

Se distribuye bajo licencia Apache 2.0, lo que permite uso comercial, y está disponible en formato safetensors con compatibilidad con endpoints de inferencia. Su tamaño (2,6 GB en el repositorio) y su arquitectura BERT base lo hacen desplegable en hardware modesto, aunque su adopción actual es muy reducida (58 descargas y 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder-only) |
| Parametros totales | 107.726.601 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (BERT base tipicamente 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura BERT base (bidirectional encoder representations from transformers), un transformer encoder-only con 12 capas, 768 dimensiones ocultas y 12 cabezas de atención, del que resultan los 107,7 millones de parámetros reportados. Sobre el checkpoint google-bert/bert-base-cased se añade una cabeza de token classification para la tarea de NER. El entrenamiento se realizó con el Trainer de transformers, con un learning rate de 2e-05, batch size de 8, semilla 42, optimizador AdamW con betas (0,9, 0,999) y epsilon 1e-08, scheduler lineal y 3 épocas completas (5.268 pasos totales, 1.756 por época).

La model card no detalla la composición del dataset de entrenamiento (aparece como "unknown dataset"), ni el esquema de etiquetas BIO/BILUO empleado, ni si hubo técnicas de regularización adicionales o aumentación de datos. Tampoco se documenta el número de tokens de entrenamiento ni la procedencia de los datos. Las versiones de framework declaradas son Transformers 5.22.1, PyTorch 2.14.1+cu130, Datasets 4.8.5 y Tokenizers 0.23.3.

## Capacidades

- Reconocimiento de entidades nombradas (NER) sobre texto en formato token classification.
- Etiquetado de secuencias a nivel de token, adecuado para extraer personas, organizaciones, localizaciones y otras categorías definidas en el esquema de entrenamiento (no documentado).
- Inferencia mediante pipeline `token-classification` de transformers.
- Compatibilidad con endpoints de inferencia de Hugging Face (tag endpoints_compatible).
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües no documentadas; el modelo base es cased, lo que preserva información de mayúsculas útil en NER.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Extracción de entidades en documentos legales: el modelo puede procesar contratos y resoluciones para identificar nombres de personas, organizaciones y ubicaciones, aprovechando la preservación de mayúsculas del checkpoint cased.
- Enriquecimiento de bases de datos CRM: integrado en un pipeline de ingesta, permite etiquetar menciones de empresas y contactos en correos y notas para poblar registros estructurados.
- Anonimización de datos personales: combinado con una capa de post-procesado, detecta nombres y localizaciones en textos para su enmascaramiento previo a compartir datasets.
- Análisis de noticias y medios: extracción de entidades en titulares y cuerpos de artículo para construir grafos de conocimiento o sistemas de seguimiento de menciones.
- Procesamiento de currículums: identificación de nombres de candidatos, empresas empleadoras y ubicaciones para sistemas de selección de personal.
- Moderación y análisis de contenido en foros: detección de menciones a organizaciones o personas en grandes volúmenes de texto, con despliegue en CPU por el tamaño reducido del modelo.
- Preprocesado para pipelines de RAG: etiquetado de entidades en documentos antes de la indexación para mejorar la recuperación filtrada por entidad.

## Benchmarks y rendimiento

Los únicos datos disponibles son las métricas de evaluación declaradas por el autor en la model card, sin especificar el conjunto de evaluación:

| Metrica | Valor |
|---|---|
| Loss (validacion) | 0,0614 |
| Precision | 0,9359 |
| Recall | 0,9512 |
| F1 | 0,9435 |
| Accuracy | 0,9864 |

Evolución por época según la model card:

| Epoca | Paso | Validation loss | Precision | Recall | F1 | Accuracy |
|---|---|---|---|---|---|---|
| 1.0 | 1756 | 0,0700 | 0,9008 | 0,9307 | 0,9155 | 0,9809 |
| 2.0 | 3512 | 0,0699 | 0,9244 | 0,9429 | 0,9336 | 0,9845 |
| 3.0 | 5268 | 0,0614 | 0,9359 | 0,9512 | 0,9435 | 0,9864 |

El model-index oficial no contiene resultados adicionales. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, CoNLL-2003) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB para los pesos (107,7 M parámetros × 4 bytes), más overhead de activaciones y tokenizador; en la práctica, menos de 1 GB.
- VRAM estimada en fp16: aproximadamente 0,22 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona correctamente en GTX 1650, RTX 3060, RTX 4090, A100 y H100, aunque el modelo está sobredimensionado para estas últimas.
- Cabe holgadamente en GPU de consumo e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: pipeline de transformers, vLLM (soporte limitado para encoder-only), TGI, ONNX Runtime y TorchScript; llama.cpp y Ollama no son adecuados para este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mohamed-essai/bert-finetuned-ner | 107,7 M | no disponible | NER | apache-2.0 | Hugging Face |
| dbmdz/bert-large-cased-finetuned-conll03-english | ~335 M | 512 tokens | NER (CoNLL-2003) | MIT | Hugging Face |
| dslim/bert-base-NER | ~108 M | 512 tokens | NER (CoNLL-2003) | MIT | Hugging Face |
| Jean-Baptiste/roberta-large-ner-english | ~355 M | 512 tokens | NER | MIT | Hugging Face |

La comparación con alternativas consolidadas es limitada porque este modelo no documenta su dataset ni su esquema de etiquetas, mientras que las alternativas citadas se entrenan sobre CoNLL-2003 con métricas públicas comparables. No se dispone de datos de rendimiento cruzado para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- La model card indica explícitamente "unknown dataset": se desconoce la composición, el dominio y el esquema de etiquetas del entrenamiento, lo que impide garantizar el comportamiento en dominios no vistos.
- Las métricas declaradas (F1 0,9435) no son verificables de forma independiente ni comparables con benchmarks estándar al no publicarse el conjunto de evaluación.
- Riesgo de alucinación y de etiquetado incorrecto en entidades ambiguas, especialmente en textos con dominios alejados del corpus de entrenamiento.
- Sesgos potenciales heredados de bert-base-cased y del dataset no documentado; no se han publicado análisis de sesgo.
- Idiomas soportados no documentados; el uso en castellano no está garantizado.
- Longitud de contexto no confirmada en la model card (BERT base admite hasta 512 tokens, pero no se especifica en la documentación).
- Aunque la licencia Apache 2.0 permite uso comercial, la ausencia de documentación sobre el dataset de entrenamiento puede plantear dudas sobre la procedencia de los datos y su conformidad regulatoria.
- Advertencia de producción: al ser un modelo con 58 descargas y sin validación externa, se recomienda evaluarlo sobre un conjunto propio antes de desplegarlo.
- El repositorio ocupa 2,6 GB, lo que sugiere la presencia de checkpoints intermedios además de los pesos finales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mohamed-essai/bert-finetuned-ner
- Modelo base: https://huggingface.co/google-bert/bert-base-cased
- Documentación del pipeline token-classification: https://huggingface.co/docs/transformers/tasks/token_classification
- Documentación de BERT en transformers: https://huggingface.co/docs/transformers/model_doc/bert
- Paper original de BERT: https://arxiv.org/abs/1810.04805
