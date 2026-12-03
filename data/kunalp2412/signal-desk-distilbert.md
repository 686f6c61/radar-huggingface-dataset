# KunalP2412/signal-desk-distilbert

## Resumen

Signal Desk DistilBERT es un modelo de clasificación de texto obtenido mediante ajuste fino de `distilbert-base-uncased` sobre títulos y resúmenes de artículos de arXiv. Lo desarrolla KunalP2412 como proyecto de fin de curso (Epoch Zero NLP capstone) y su tarea es asignar cada publicación a una de cinco categorías: Robotics, Software Engineering, Mathematics, Computer Vision y Computation and Language.

El modelo parte de la arquitectura DistilBERT, una destilación de BERT-base con 6 capas y 66,9 millones de parámetros, lo que lo sitúa en el rango liguero de los clasificadores ligeros: puede ejecutarse en CPU con latencias de milisegundos y no requiere GPU dedicada. El contexto máximo heredado de DistilBERT es de 512 tokens, suficiente para la mayoría de títulos y resúmenes de arXiv, que rara vez superan ese límite.

Su relevancia práctica es acotada pero clara: sirve como componente de enrutamiento o etiquetado automático en pipelines de literatura científica, con un Macro-F1 de 0,9507 en el conjunto de test de 2023 y 0,9311 en un conjunto desplazado de 2025, lo que sugiere una degradación moderada pero no catastrófica ante el cambio de distribución temporal. Es un modelo pequeño, de licencia Apache 2.0, con cero descargas y cero likes en el momento de la consulta, por lo que debe tratarse como un artefacto experimental sin validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilación de BERT-base, 6 capas) |
| Parametros totales | 66.957.317 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de DistilBERT) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en fp32; admite cuantización dinámica a int8 vía PyTorch, no documentada por el autor) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder Transformer de 6 capas con 66,9 millones de parámetros, resultado de destilar BERT-base y ajustado posteriormente para clasificación de secuencias. La cabeza de clasificación proyecta el vector del token `[CLS]` a 5 clases. El autor no detalla hiperparámetros de ajuste fino (tasa de aprendizaje, épocas, batch size, optimizador), por lo que esa información se considera no disponible.

El conjunto de entrenamiento lo componen aproximadamente 3.000 resúmenes de arXiv de 2023, con etiquetas derivadas de la categoría primaria de cada artículo. No se menciona el uso de RLHF, DPO ni aumentación de datos. La única innovación destacable es la evaluación sobre un conjunto desplazado temporalmente a 2025, que mide la robustez ante deriva de distribución, un aspecto poco habitual en clasificadores de este tamaño.

## Capacidades

- Clasificación de texto en 5 clases cerradas: Robotics, Software Engineering, Mathematics, Computer Vision y Computation and Language.
- Entrada compuesta por título y resumen de un artículo científico; el modelo espera texto en inglés.
- Salida de logits por clase, apta para umbrales de confianza y enrutamiento condicional.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión, audio ni generación de texto libre.
- Multilingüismo limitado al inglés; no se ha evaluado su comportamiento en castellano ni en otros idiomas.

## Casos de uso

- Enrutamiento automático de manuscritos en un portal de preprints: el modelo asigna cada envío a uno de los cinco comités editoriales según el título y el resumen, con un Macro-F1 de 0,95 que reduce la revisión manual a los casos de baja confianza.
- Etiquetado de bibliotecas científicas internas: permite clasificar lotes de resúmenes descargados de arXiv para construir índices temáticos, ejecutándose en CPU a un coste despreciable.
- Filtrado de alertas en un boletín de literatura: un script diario consulta la API de arXiv, pasa cada resumen por el modelo y solo notifica los artículos de las categorías suscritas por cada usuario.
- Componente de pre-filtrado en un sistema RAG científico: antes de recuperar documentos completos, el clasificador descarta los resúmenes fuera del ámbito de interés, reduciendo el número de llamadas a modelos generativos mayores.
- Monitorización de tendencias por área: agregando las predicciones sobre un corpus mensual se obtienen series temporales de volumen por categoría, útiles para informes de financiación o vigilancia tecnológica.
- Anotación asistida en proyectos de revisión sistemática: el modelo propone una etiqueta inicial que el revisor humano confirma o corrige, acelerando el cribado de cientos de referencias.
- Clasificación de consultas en un asistente de soporte a la investigación: distingue si una pregunta del usuario pertenece a robótica, software, matemáticas, visión o PLN para derivarla al experto adecuado.

## Benchmarks y rendimiento

| Conjunto | Macro-F1 |
|---|---|
| Test (2023) | 0,9507 |
| Shifted (2025) | 0,9311 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otras tareas estándar, ya que el modelo no está diseñado para ellas. Tampoco se ofrecen métricas por clase, precisión, recall ni matrices de confusión.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (66,9 M de parámetros, unos 268 MB de pesos); en int8 dinámico, en torno a 70-100 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo no aprovecha GPUs de gama alta y su cuello de botella es el preprocesado, no el cálculo.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3050, RTX 4090) y funciona en CPU sin problemas.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification`, `optimum` con ONNX Runtime, TorchScript, o exportación a GGUF para llama.cpp si se convierte manualmente (no documentada por el autor). No se recomienda vLLM ni TGI, orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, se espera del orden de milisegundos por muestra en CPU moderna y de decenas de miles de muestras por segundo en GPU por lotes, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Signal Desk DistilBERT | 66,9 M | 512 | Clasificación arXiv en 5 clases | Apache 2.0 | Hugging Face, 0 descargas |
| distilbert-base-uncased | 66,9 M | 512 | Modelo base sin ajuste | Apache 2.0 | Hugging Face, ampliamente usado |
| bert-base-uncased | 110 M | 512 | Modelo base sin ajuste | Apache 2.0 | Hugging Face, ampliamente usado |
| SciBERT | 110 M | 512 | Dominio científico, ajustable | Apache 2.0 | Hugging Face, ampliamente usado |

No se dispone de datos de rendimiento de clasificadores comparables sobre el mismo conjunto de evaluación, por lo que la comparación cuantitativa de Macro-F1 con alternativas se considera no disponible.

## Limitaciones y advertencias

- Entrenado con solo unas 3.000 muestras de 2023; el conjunto de evaluación desplazado a 2025 muestra una caída de 0,0196 en Macro-F1, indicio de deriva de distribución que puede agravarse con el tiempo.
- Las cinco clases son una taxonomía reducida que no cubre la totalidad de arXiv; artículos de física, biología, economía o estadística quedarán forzados a una de las cinco categorías.
- No se han publicado métricas por clase; es posible que clases minoritarias tengan un rendimiento muy inferior al Macro-F1 global.
- Solo procesa inglés; su uso con textos en castellano no está validado.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificación errónea con alta confianza en resúmenes ambiguos o multidisciplinares.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; con cero descargas y cero likes, no hay validación independiente.
- El repositorio no incluye tokenizador propio ni instrucciones de uso; se debe cargar el tokenizador de `distilbert-base-uncased`.
- No se documentan sesgos demográficos, geográficos ni de género en el corpus de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KunalP2412/signal-desk-distilbert
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- API de arXiv: https://arxiv.org/help/api
