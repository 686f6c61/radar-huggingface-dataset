# Alejo11931/BETO-CoNLL2002-bs16

## Resumen

BETO-CoNLL2002-bs16 es un modelo de clasificación de tokens (token classification) basado en BETO, el modelo BERT en español preentrenado por el grupo DCC de la Universidad de Chile. El autor, Alejo11931, ha realizado un ajuste fino (fine-tuning) sobre el corpus CoNLL2002 para la tarea de reconocimiento de entidades nombradas (NER) en español, cubriendo las categorías de persona, organización, lugar y entidad miscelánea.

El modelo parte de `dccuchile/bert-base-spanish-wwm-uncased`, un transformer encoder de tipo BERT con enmascaramiento de palabras completas (whole word masking) y vocabulario uncased, y ha sido entrenado durante 10 épocas con un tamaño de batch de 16, una tasa de aprendizaje de 2e-5 y semilla 42, conservando el checkpoint con mejor F1 en validación. Con 109,3 millones de parámetros, es un modelo compacto orientado a la extracción de entidades en textos en español.

Su relevancia radica en que ofrece una línea base reproducible y ligera para NER en español, con métricas de prueba publicadas (F1 de 0,816) que permiten evaluar su idoneidad para tareas de extracción de información estructurada en pipelines de procesamiento de lenguaje natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) |
| Parametros totales | 109.267.209 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (BETO base: 512 tokens, no confirmado en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | español (es) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tarea | token-classification (NER) |
| Modelo base | dccuchile/bert-base-spanish-wwm-uncased |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura BERT base, un transformer encoder bidireccional con atención completa. El preentrenamiento subyacente de BETO utiliza whole word masking y un vocabulario uncased adaptado al español, lo que mejora la representación de palabras completas frente al enmascaramiento por subword convencional.

El ajuste fino se realizó sobre el corpus CoNLL2002 para NER en español con los siguientes hiperparámetros: batch de 16, 10 épocas, learning rate de 2e-5 y semilla 42, seleccionando el checkpoint con mayor F1 de validación. No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni sobre el uso de técnicas de regularización adicionales o decodificación especulativa.

## Capacidades

- Reconocimiento de entidades nombradas en español: persona (PER), organización (ORG), lugar (LOC) y entidad miscelánea (MISC).
- Clasificación de tokens a nivel de secuencia, adecuada para extracción de información estructurada.
- Procesamiento de texto en español exclusivamente.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo de pensamiento (thinking mode).
- No dispone de capacidades de visión, audio ni generación de texto libre.

## Casos de uso

- Extracción de entidades en documentos legales: el modelo puede identificar nombres de personas, organizaciones y lugares en contratos o sentencias, facilitando la indexación y búsqueda estructurada de entidades.
- Procesamiento de noticias y prensa: permite poblar bases de datos de entidades mencionadas en artículos periodísticos en español para análisis de tendencias o seguimiento de actores.
- Enriquecimiento de bases de datos CRM: extracción automática de nombres de empresas y localizaciones a partir de correos o formularios en español para normalizar registros.
- Anonimización de datos personales: detección de nombres de personas (PER) en textos clínicos o financieros para su posterior redacción o seudonimización.
- Análisis de redes sociales: identificación de organizaciones y lugares mencionados en publicaciones en español para estudios de opinión o monitorización de marca.
- Pipelines de extracción de información en investigación: como componente base para tareas downstream como relación de entidades o construcción de grafos de conocimiento, gracias a su formato compatible con la librería transformers.

## Benchmarks y rendimiento

Resultados de prueba publicados en la model card:

| Metrica | Valor |
|---|---|
| Precision | 0,798923 |
| Recall | 0,833942 |
| F1 | 0,816057 |
| Accuracy | 0,971657 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en precisión completa (fp32) para los 109,3 millones de parámetros, y menos de 0,5 GB en fp16 o int8.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también funciona en CPU para cargas moderadas.
- Cabe en GPU consumer sin problemas, incluidas GPUs de gama baja con 4 GB de VRAM.
- Opciones de despliegue: transformers (pipeline de token-classification), vLLM no aplica (no es un modelo generativo), ONNX Runtime, TorchScript; también es compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BETO-CoNLL2002-bs16 | 109,3 M | no disponible | NER español | no disponible | Hugging Face |
| dccuchile/bert-base-spanish-wwm-uncased | 109,3 M | 512 tokens | Preentrenamiento base | no disponible | Hugging Face |
| Modelos NER basados en BETO (p. ej. fine-tunes de CoNLL2002) | ~109 M | 512 tokens | NER español | variable | Hugging Face |

No se dispone de datos comparativos de rendimiento con alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al estar entrenado sobre CoNLL2002, puede heredar los sesgos del corpus periodístico original.
- Riesgo de alucinación: bajo en sentido generativo (no genera texto), pero puede producir falsos positivos o negativos en la detección de entidades.
- Limitaciones de contexto o idioma: el modelo está orientado exclusivamente al español; no se ha confirmado la longitud máxima de contexto en la ficha (BETO base suele limitarse a 512 tokens).
- Restricciones de licencia: la licencia no está disponible en la información proporcionada, por lo que se debe consultar antes de cualquier uso comercial.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad; se recomienda evaluar su robustez en el dominio concreto antes de desplegarlo. La fecha de creación indicada (2026-12-16) debe verificarse.

## Enlaces

- Hugging Face: https://huggingface.co/Alejo11931/BETO-CoNLL2002-bs16
- Modelo base: https://huggingface.co/dccuchile/bert-base-spanish-wwm-uncased
