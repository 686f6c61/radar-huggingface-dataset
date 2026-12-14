# martaherce/clasificador-muchocine

## Resumen

El clasificador Muchocine es un modelo de clasificación de texto en español obtenido mediante ajuste fino (fine-tuning) del modelo preentrenado Electricidad, un transformer de tipo ELECTRA desarrollado por mrm8488 para español. Lo publica la usuaria martaherce en Hugging Face como parte de la práctica 6 de la asignatura de Aprendizaje Automático del Máster en Procesamiento del Lenguaje y Aplicaciones de la Inteligencia Artificial a la Lingüística de la Universidad de La Rioja. Su propósito es predecir la valoración de una película (de 0 a 4 estrellas) a partir del resumen textual de una reseña cinematográfica.

El modelo resuelve una tarea concreta de análisis de sentimiento ordinal aplicado a críticas de cine, un dominio con vocabulario y estructuras específicas. Se entrena sobre el dataset rubrix/frases_muchocine, que contiene 69 732 ejemplos de reseñas en español, y distingue cinco categorías representadas con etiquetas numéricas del 0 al 4.

Es relevante como ejemplo de adaptación de un modelo base en español a una tarea de clasificación concreta con un dataset de dominio, aunque su rendimiento medido (44,59 % de accuracy) y los indicios de sobreajuste lo sitúan como un modelo de carácter académico y experimental, no apto para producción sin trabajo adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo ELECTRA (discriminador) |
| Parametros totales | 109 854 725 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es (español) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | mrm8488/electricidad-base-discriminator |
| Tarea | Clasificación de texto (5 clases, etiquetas 0-4) |
| Dataset de entrenamiento | rubrix/frases_muchocine (69 732 ejemplos) |
| Tamaño del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo se basa en Electricidad, un discriminador ELECTRA para español. ELECTRA emplea un esquema de preentrenamiento con detección de tokens reemplazados (replaced token detection), en el que un generador sustituye tokens y un discriminador aprende a identificar cuáles han sido reemplazados, lo que resulta más eficiente que el enmascaramiento clásico de BERT. Sobre esta base se añade una cabeza de clasificación de cinco clases para predecir la valoración de la reseña.

El ajuste fino se realizó en Google Colab con una GPU Tesla T4 durante 3 épocas, con tasa de aprendizaje 5e-05, tamaño de lote 64, optimizador AdamW Torch Fused y planificador lineal, en un tiempo total de 40 minutos y 31 segundos. La entrada es la columna `review_summary` y la variable objetivo es `star_rating`, renombrada como `label`. La partición del dataset se modificó con `GroupShuffleSplit` para evitar que un mismo resumen apareciera en entrenamiento y test, corrigiendo una fuga de datos que afectaba a 3 676 resúmenes distintos compartidos entre ambos conjuntos. El resultado final fue 55 170 ejemplos de entrenamiento (79,1 %) y 14 562 de test (20,9 %). No se documenta el uso de RLHF ni de DPO.

## Capacidades

- Clasificación de texto en español en cinco categorías ordinales (0 a 4) a partir de resúmenes de reseñas cinematográficas.
- Análisis de sentimiento orientado a la valoración de películas.
- Procesamiento de texto en español de dominio cinematográfico.
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- No dispone de modo de pensamiento (thinking), visión, audio ni generación de texto libre.
- Capacidad multilingüe limitada al español.

## Casos de uso

- Clasificación automática de reseñas de cine: el modelo asigna una etiqueta de 0 a 4 a resúmenes de críticas, útil para agregar valoraciones en plataformas de reseñas en español.
- Análisis de sentimiento en corpus cinematográficos: permite procesar lotes de reseñas para estudios de opinión sobre películas, aunque con las cautelas derivadas de su accuracy.
- Etiquetado asistido de datos: puede usarse como preetiquetador en flujos de anotación humana, revisando posteriormente las predicciones por su tasa de error.
- Investigación académica en PLN en español: sirve como referencia para experimentos de clasificación con datasets de dominio y para comparar estrategias de partición y regularización.
- Prototipado de pipelines de clasificación con Transformers: su tamaño (≈110 M de parámetros) y formato safetensors facilitan su integración en entornos de experimentación con la librería transformers.
- Docencia y demostraciones: adecuado para ilustrar el ajuste fino de un modelo ELECTRA en español, la detección de fugas de datos y el análisis de sobreajuste.
- Filtrado de reseñas por valoración en herramientas internas: puede emplearse para priorizar o agrupar reseñas por estrellas en un panel de análisis, siempre con supervisión humana.

## Benchmarks y rendimiento

Resultados del entrenamiento publicados en la model card:

| Epoca | Paso | Training loss | Validation loss | Accuracy |
|---:|---:|---:|---:|---:|
| 1 | 863 | 0,5404 | 3,7263 | 0,4120 |
| 2 | 1726 | 0,0071 | 4,7405 | 0,4254 |
| 3 | 2589 | 0,0005 | 4,6222 | 0,4459 |

La accuracy final es del 44,59 %. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,45 GB solo para pesos, con overhead adicional de activaciones y tokenización; cómodo en cualquier GPU consumer.
- VRAM estimada en fp16: aproximadamente 0,22 GB para pesos, más overhead.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento se realizó en una Tesla T4.
- Cabe en GPU consumer: sí, en tarjetas como GTX 1650, RTX 3050, RTX 4090 y similares.
- Opciones de despliegue: transformers con pipeline de text-classification, endpoints compatibles del Hub, vLLM o TGI para servir el modelo; llama.cpp y Ollama no son la vía habitual para un modelo ELECTRA de clasificación.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| martaherce/clasificador-muchocine | 109,9 M | no disponible | Clasificación 5 clases (es) | no disponible | Hugging Face |
| mrm8488/electricidad-base-discriminator | ≈110 M | no disponible | Modelo base ELECTRA (es) | no disponible | Hugging Face |
| BETO (dccuchile/bert-base-spanish-wwm-cased) | ≈110 M | 512 tokens (BERT base) | Modelo base BERT (es) | no disponible | Hugging Face |

La comparación se limita a modelos base de tamaño similar, ya que no se dispone de datos de rendimiento de clasificadores equivalentes sobre el mismo dataset.

## Limitaciones y advertencias

- Accuracy final del 44,59 %, insuficiente para uso en producción sin mejoras.
- Indicios claros de sobreajuste: la pérdida de entrenamiento cae a 0,0005 mientras la de validación se mantiene en torno a 4,6.
- No se ha evaluado el rendimiento en dominios distintos al de reseñas cinematográficas en español.
- No se documenta la distribución de etiquetas ni métricas adicionales como F1, precisión o recall por clase.
- El conjunto de test no es independiente del utilizado durante la evaluación del entrenamiento, según reconoce la propia model card.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas sistemáticas por desbalanceo o sobreajuste.
- Modelo de finalidad académica y experimental, sin garantías de robustez ni mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/martaherce/clasificador-muchocine
- Modelo base Electricidad: https://huggingface.co/mrm8488/electricidad-base-discriminator
- Dataset rubrix/frases_muchocine: https://huggingface.co/datasets/rubrix/frases_muchocine
