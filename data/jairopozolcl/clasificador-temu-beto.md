# JairoPozoLCL/clasificador-temu-beto

## Resumen

El clasificador de sentimiento para reseñas de Temu en español es un modelo de clasificación de texto basado en BETO (BERT en español), desarrollado por Jairo Pozo como parte de una práctica académica de procesamiento de lenguaje natural. El modelo parte de `dccuchile/bert-base-spanish-wwm-cased` y se ha ajustado finamente para asignar una de tres etiquetas de sentimiento (negativa, neutra o positiva) a reseñas de la aplicación móvil de Temu recogidas de la Apple App Store.

La relevancia de esta ficha no reside en su rendimiento, sino en su valor como ejemplo didáctico de transfer learning con Transformers y como caso de estudio de los riesgos de entrenar con conjuntos de datos extremadamente reducidos. El modelo cuenta con 109.853.187 parámetros (BERT base) y un repositorio de 0,4 GB en formato safetensors.

Conviene subrayar desde el principio que el entrenamiento se realizó con solo 50 reseñas, con un fuerte desequilibrio entre clases y sin ejemplos neutros en el conjunto de evaluación. Por tanto, debe interpretarse como una demostración educativa, no como una herramienta lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base, BETO) |
| Parametros totales | 109.853.187 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de BETO) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; cuantización posible vía herramientas externas) |
| Idiomas soportados | español (es) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder Transformer de tipo BERT base con vocabulario y tokenizador adaptados al español (BETO, `bert-base-spanish-wwm-cased`), con 109,8 millones de parámetros. Sobre la cabeza preentrenada se añade una capa de clasificación de tres etiquetas (NEGATIVA, NEUTRA, POSITIVA). El ajuste fino se realizó con la librería Hugging Face Transformers, con 3 épocas, batch size de 8 tanto en entrenamiento como en evaluación, evaluación al final de cada época, semilla aleatoria 42 y una división 80/20 entre entrenamiento y evaluación. El entrenamiento se ejecutó en Google Colab y el tiempo registrado fue de aproximadamente 7,79 segundos.

Los datos de entrenamiento consisten en 50 reseñas de la app de Temu recogidas de la Apple App Store, con títulos, cuerpos de reseña y puntuaciones en estrellas. Los títulos y cuerpos se concatenaron en un único campo de texto. Las puntuaciones se mapearon a sentimiento: 1-2 estrellas a NEGATIVA (23 ejemplos), 3 estrellas a NEUTRA (2 ejemplos) y 4-5 estrellas a POSITIVA (25 ejemplos). No se documenta ningún proceso de RLHF, DPO ni aumento de datos; tampoco se mencionan innovaciones técnicas adicionales más allá del ajuste fino estándar.

## Capacidades

- Clasificación de sentimiento en español en tres clases: NEGATIVA (0), NEUTRA (1) y POSITIVA (2).
- Procesamiento de texto de reseñas de aplicaciones móviles, incluyendo título y cuerpo concatenados.
- Inferencia mediante el pipeline `text-classification` de Transformers, devolviendo etiqueta y puntuación de confianza.
- Compatible con Text Embeddings Inference y endpoints compatibles según las etiquetas del repositorio.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe limitada exclusivamente al español.
- No es un modelo generativo: no produce texto libre, solo etiquetas de clasificación.

## Casos de uso

- Análisis exploratorio de opiniones sobre la app de Temu: permite agrupar rápidamente reseñas en positivas y negativas para obtener una primera panorámica, siempre con validación humana dado el reducido conjunto de entrenamiento.
- Demostración educativa de transfer learning: sirve para ilustrar en clase o talleres cómo ajustar BETO para clasificación de texto con muy pocos ejemplos y pocos segundos de cómputo.
- Prototipado rápido de pipelines de clasificación: útil para validar la integración técnica con Transformers, Text Embeddings Inference o endpoints antes de invertir en un dataset mayor.
- Filtrado preliminar de reseñas en español en un flujo de moderación: puede actuar como primer filtro para separar reseñas claramente negativas de las positivas, con revisión manual posterior.
- Pruebas de infraestructura de despliegue: al ser un modelo pequeño (0,4 GB), permite validar configuraciones de serving, latencia y contenedores sin coste elevado.
- Generación de etiquetas auxiliares en un corpus mayor: puede usarse como etiquetador débil para preanotar reseñas que luego se revisen y corrijan manualmente, aunque con cautela por su baja generalización.
- Ejercicio de auditoría de sesgos y desequilibrio de clases: el modelo es un caso práctico para estudiar cómo el desequilibrio (23 negativas, 2 neutras, 25 positivas) afecta a la evaluación y a la fiabilidad de las métricas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card menciona una evaluación sobre 10 reseñas (5 negativas y 5 positivas, sin neutras), pero no se proporcionan cifras concretas de accuracy, F1 ni matriz de confusión en el extracto disponible, por lo que no es posible presentar una tabla de resultados verificables.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en fp32 para los 109,8 millones de parámetros, más el overhead del runtime; en fp16 o int8 puede reducirse por debajo de 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo está sobredimensionado para estas últimas.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3050, RTX 4060 y superiores.
- También puede ejecutarse en CPU con latencias aceptables para clasificación de texto corto.
- Opciones de despliegue: pipeline de Transformers, Text Embeddings Inference (etiqueta presente en el repo), endpoints compatibles, ONNX Runtime y llama.cpp no aplica (no es un modelo generativo GGUF). vLLM y TGI no están orientados a este tipo de clasificador, aunque TGI podría adaptarse.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el entrenamiento de 3 épocas sobre 50 ejemplos tardó 7,79 segundos en Google Colab, lo que sugiere una inferencia del orden de milisegundos por muestra en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clasificador-temu-beto (este) | 109,8 M | 512 | Clasificación de sentimiento en español (3 clases) | MIT | Hugging Face |
| dccuchile/bert-base-spanish-wwm-cased | 109,8 M | 512 | Modelo base BETO (preentrenamiento enmascarado) | MIT | Hugging Face |
| finiteautomata/beto-sentiment-analysis | ~110 M | 512 | Análisis de sentimiento en español (positivo/negativo/neutro) | MIT | Hugging Face |
| pysentimiento/robertuito-sentiment-analysis | ~125 M | 512 | Análisis de sentimiento en español (tuits) | MIT | Hugging Face |

Los modelos comparables de la categoría (BETO y RoBERTuito ajustados para sentimiento) se entrenaron con decenas o cientos de miles de ejemplos, mientras que este clasificador solo usó 50 reseñas. En parámetros y contexto son equivalentes, pero la diferencia en volumen de entrenamiento implica una capacidad de generalización muy inferior en este modelo.

## Limitaciones y advertencias

- Entrenado con solo 50 reseñas, lo que limita gravemente su capacidad de generalización a textos nuevos.
- Fuerte desequilibrio de clases: 23 negativas, 2 neutras y 25 positivas.
- Los dos únicos ejemplos neutros se incluyeron en entrenamiento, por lo que el conjunto de evaluación no contiene ninguna muestra neutra y la métrica reportada no demuestra que el modelo identifique correctamente las tres clases.
- Dificultades previsibles con ironía, sarcasmo, expresiones ambiguas y reseñas que mezclan opiniones positivas y negativas.
- Riesgo elevado de alucinación de etiquetas: al ser un clasificador, el término se traduce en asignaciones erróneas con alta confianza.
- Uso fuera de alcance: no debe emplearse para decisiones de negocio o financieras, para evaluar la calidad de productos individuales de Temu, para otros idiomas distintos del español ni como sustituto del análisis humano.
- Licencia MIT heredada del modelo base, sujeta a verificación según la propia model card; permite uso comercial, pero la fiabilidad del modelo no lo recomienda.
- Recomendación explícita del autor: interpretar las predicciones con cautela y considerar el modelo solo para fines educativos y experimentales.
- Para producción sería necesario un dataset mucho mayor y equilibrado, así como una evaluación con ejemplos neutros y métricas por clase.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JairoPozoLCL/clasificador-temu-beto
- Modelo base BETO: https://huggingface.co/dccuchile/bert-base-spanish-wwm-cased
- Repositorio BETO en GitHub: https://github.com/dccuchile/beto
- Paper de BETO (Cañete et al., 2020): https://arxiv.org/abs/2005.07626
- Documentación de Transformers para text-classification: https://huggingface.co/docs/transformers/tasks/sequence_classification
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
