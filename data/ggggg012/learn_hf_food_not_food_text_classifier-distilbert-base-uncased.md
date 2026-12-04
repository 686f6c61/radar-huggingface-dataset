# ggggg012/learn_hf_food_not_food_text_classifier-distilbert-base-uncased

## Resumen

`learn_hf_food_not_food_text_classifier-distilbert-base-uncased` es un modelo de clasificación de texto binaria obtenido mediante fine-tuning de DistilBERT-base-uncased, publicado por el usuario ggggg012 en Hugging Face. Por el nombre del repositorio, el clasificador está pensado para distinguir textos que describen comida ("food") de los que no ("not food"), aunque la model card no documenta explícitamente el dataset ni las etiquetas utilizadas.

El modelo es un artefacto pequeño y ligero: 66.955.010 parámetros totales (aproximadamente 67 millones), un tamaño de repositorio de 0,3 GB y pesos en formato safetensors. Se distribuye con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales, y es compatible con la librería transformers y con Text Embeddings Inference para su despliegue como endpoint.

Su relevancia práctica es la de un clasificador de dominio muy acotado y de bajo coste computacional. No es un modelo generativo ni un asistente conversacional: es una cabeza de clasificación sobre un encoder, útil como componente en pipelines de filtrado, moderación o enrutado. La model card está generada automáticamente por el Trainer y carece de secciones sustantivas (descripción, datos de entrenamiento, usos previstos y limitaciones aparecen como "More information needed").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT), 6 capas, fine-tuning para clasificación de texto |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT-base admite hasta 512 tokens de entrada) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original; admite cuantización posterior vía herramientas estándar) |
| Idiomas soportados | no disponible (modelo base entrenado principalmente en inglés, no confirmado por el autor) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-uncased`, un encoder transformer de 6 capas y aproximadamente 66 millones de parámetros destilado de BERT-base. Sobre esa base se ha añadido una cabeza de clasificación y se ha realizado un fine-tuning supervisado con la librería transformers (versión 5.22.1) y PyTorch 2.14.1. No hay innovaciones arquitectónicas propias: es un ajuste estándar de clasificación.

Los hiperparámetros documentados son: learning rate 1e-4, batch size de entrenamiento y evaluación de 32, semilla 42, optimizador AdamW (variante fused, betas 0,9/0,999, epsilon 1e-8), scheduler lineal y 10 épocas. El número total de pasos de entrenamiento fue de 70 (7 pasos por época), lo que implica un dataset de entrenamiento muy reducido (del orden de 224 ejemplos con batch 32). No se especifica el número de tokens, la composición del dataset, ni si hubo RLHF o DPO (no aplicable en un clasificador). La evaluación reporta una pérdida de validación de 0,0005 y una accuracy de 1,0.

## Capacidades

- Clasificación de texto binaria (etiqueta "food" frente a "not food", según el nombre del repositorio).
- Inferencia de baja latencia sobre secuencias cortas, adecuada para alto throughput.
- Integración nativa con la pipeline `text-classification` de transformers.
- Compatibilidad con Text Embeddings Inference y endpoints compatibles para despliegue como servicio.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües no confirmadas; el modelo base es uncased en inglés.
- No dispone de modo thinking ni de capacidades de audio.

## Casos de uso

- Filtrado de reseñas gastronómicas: clasificar automáticamente reseñas de restaurantes o productos alimentarios para enrutarlas a módulos de análisis de sentimiento específicos de comida.
- Moderación de contenido en foros de cocina: detectar publicaciones que tratan sobre alimentación y separarlas de las que no, reduciendo el ruido antes de un análisis más costoso.
- Enrutado en asistentes culinarios: decidir si una consulta del usuario es de ámbito alimentario antes de invocar un modelo generativo mayor, ahorrando coste de inferencia.
- Etiquetado de datasets: pre-anotar grandes volúmenes de texto para construir corpus de dominio alimentario, con revisión humana posterior.
- Preprocesado en buscadores verticales: clasificar documentos o snippets para indexarlos en un buscador especializado en recetas y gastronomía.
- Detección de spam o contenido no relacionado: en un portal de recetas, descartar mensajes que no versan sobre comida antes de publicarlos.

## Benchmarks y rendimiento

La model card declara los siguientes resultados en el conjunto de evaluación. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, y el model-index no contiene resultados.

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 0,0005 |
| Accuracy (evaluacion) | 1,0 |

El historial de entrenamiento muestra una accuracy de 1,0 desde la primera época, con pérdida de validación descendiendo de 0,0731 a 0,0005. Este resultado debe interpretarse con cautela: un dataset de evaluación muy pequeño o con clases trivialmente separables puede producir accuracy perfecta sin que el modelo generalice.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (unos 268 MB de pesos), y aproximadamente 70-130 MB en cuantización int8.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) e incluso CPU es suficiente; no requiere A100 ni H100.
- Cabe holgadamente en cualquier GPU consumer, incluidas integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers con pipeline `text-classification`, Text Embeddings Inference (TEI), endpoints de Hugging Face, ONNX Runtime y cuantización vía Optimum.
- Latencia y throughput: no disponibles de forma oficial; por el tamaño del modelo se espera un throughput alto (miles de peticiones por segundo en GPU, cientos en CPU), pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este modelo (DistilBERT fine-tuned) | 66,9 M | hasta 512 tokens (base) | Apache 2.0 | Clasificador binario específico, sin benchmarks estándar |
| distilbert-base-uncased | 66,9 M | 512 tokens | Apache 2.0 | Modelo base sin fine-tuning; requiere cabeza de clasificación |
| bert-base-uncased | 110 M | 512 tokens | Apache 2.0 | Mayor capacidad, mayor coste; fine-tuning equivalente posible |
| RoBERTa-base | 125 M | 512 tokens | MIT | Alternativa de encoder para clasificación, mayor precisión potencial |

No se dispone de comparaciones de rendimiento publicadas frente a estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de DistilBERT-base-uncased hereda los sesgos del corpus inglés de preentrenamiento.
- Riesgo de alucinación: no aplica como modelo generativo, pero puede producir falsos positivos y falsos negativos en la clasificación.
- La accuracy de 1,0 en evaluación es sospechosa y sugiere un conjunto de validación muy pequeño o poco representativo; no debe tomarse como garantía de generalización.
- El dataset de entrenamiento no está documentado ("unknown dataset"), lo que impide evaluar su cobertura, balance de clases y calidad.
- Limitaciones de contexto: como encoder DistilBERT, la entrada máxima es de 512 tokens; textos más largos deben truncarse o dividirse.
- Limitaciones de idioma: no se confirma soporte multilingüe; el modelo base es uncased en inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Para producción: al ser un artefacto de aprendizaje (nombre "learn_hf"), conviene validarlo con un conjunto de prueba propio antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ggggg012/learn_hf_food_not_food_text_classifier-distilbert-base-uncased
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Documentación de DistilBERT (paper): https://arxiv.org/abs/1910.01108
- Documentación de transformers: https://huggingface.co/docs/transformers
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
