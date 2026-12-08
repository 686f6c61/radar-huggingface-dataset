# joel023/xlmr-large-sarcasmo-bs8

## Resumen

xlmr-large-sarcasmo-bs8 es un modelo de clasificación de texto en español especializado en detectar sarcasmo. Lo desarrolla el usuario joel023 y parte de FacebookAI/xlm-roberta-large, un transformer encoder de tipo XLM-RoBERTa con 559.892.482 parámetros. El modelo resuelve una tarea binaria: asignar a un texto la etiqueta SARCASMO o NO_SARCASMO. Es relevante porque el sarcasmo es una de las tareas de análisis de sentimiento más difíciles para los sistemas automáticos, y los recursos publicados en español para esta tarea son escasos.

El ajuste fino se realizó sobre un conjunto local de 12.145 frases de entrenamiento y 3.037 de validación, equilibrado al 50 % entre las dos clases y compuesto mayoritariamente por titulares de prensa. Con una longitud máxima de 128 tokens y 9 épocas ejecutadas, el modelo alcanza un F1 macro de 0,9269 en validación. Se distribuye con licencia Apache 2.0 y pesos en formato safetensors, integrable directamente con la librería transformers.

Su utilidad práctica se limita al ámbito hispanohablante y a textos cortos: es un clasificador de una sola pasada, no un modelo generativo, y no dispone de ventana de contexto larga ni de capacidades de razonamiento. Aun así, ofrece un punto de partida reproducible para moderación de comentarios, análisis de opinión y filtrado de reseñas irónicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder XLM-RoBERTa (XLM-R large) |
| Parametros totales | 559.892.482 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima de entrenamiento, con padding); el modelo base admite hasta 512 |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; admite cuantización posterior con herramientas estándar, no documentada por el autor) |
| Idiomas soportados | es (español) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tarea | Clasificación de texto binaria (SARCASMO / NO_SARCASMO) |
| Modelo base | FacebookAI/xlm-roberta-large |
| Tamaño del repositorio | 2,3 GB |
| Descargas | 39 |
| Likes | 0 |
| Fecha de creación | 2026-11-22 |
| Fecha de actualización | 2026-11-23 |

## Arquitectura y entrenamiento

La arquitectura es la de XLM-RoBERTa large: un transformer encoder con 24 capas, atención multi-cabeza y embeddings multilingües, sobre el que se añade una cabeza de clasificación para dos etiquetas. El modelo parte de los pesos preentrenados de FacebookAI/xlm-roberta-large y se ajusta de forma supervisada para la tarea binaria de sarcasmo. No se documenta ningún proceso de RLHF, DPO ni decodificación especulativa; es un ajuste fino clásico de clasificación.

El entrenamiento usó un dataset local no publicado en el Hub, con 12.145 frases de entrenamiento y 3.037 de validación, repartidas 50/50 entre sarcasmo y no sarcasmo y compuestas en su mayoría por titulares de prensa. Los hiperparámetros fueron batch size 8, learning rate 1e-5, un máximo de 10 épocas con early stopping (paciencia 2 sobre el F1 de validación) y longitud máxima de 128 tokens con padding. Se ejecutaron 9 épocas y la mejor fue la 7. La pérdida de validación repunta a partir de la época 2 mientras el F1 sigue subiendo, un patrón de sobreconfianza que el autor justifica para seleccionar el checkpoint por F1 y no por pérdida.

## Capacidades

- Clasificación binaria de sarcasmo en español: devuelve SARCASMO o NO_SARCASMO con su puntuación de confianza.
- Análisis de sentimiento orientado a ironía sobre textos cortos, principalmente titulares y frases de una o dos líneas.
- Integración directa con el pipeline de text-classification de transformers.
- Procesamiento por lotes (batch) de múltiples frases en una sola pasada.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada: aunque el modelo base es multilingüe, el ajuste fino se realizó solo con datos en español y la model card declara únicamente el idioma es.

## Casos de uso

- Moderación de comentarios en foros y redes: clasificar respuestas potencialmente irónicas o burlonas para derivarlas a revisión humana, aprovechando la salida de probabilidad del clasificador.
- Análisis de opinión en prensa digital: etiquetar titulares y entradillas de medios para detectar tono sarcástico y separarlo del sentimiento literal en estudios de medios.
- Filtrado de reseñas de producto: identificar reseñas irónicas (por ejemplo, valoraciones positivas con contenido burlón) antes de agregarlas en métricas de satisfacción.
- Enriquecimiento de datasets de PLN: preetiquetar corpus en español con la etiqueta de sarcasmo para acelerar el etiquetado humano posterior.
- Sistemas de atención al cliente: marcar mensajes de usuarios con tono sarcástico para enrutarlos a agentes con protocolos específicos de gestión de frustración.
- Investigación en detección de ironía: servir como línea base reproducible (F1 0,9269 en validación) para comparar nuevos enfoques sobre el mismo tipo de datos.
- Preprocesado en pipelines de análisis de sentimiento: usar la etiqueta de sarcasmo como característica adicional que module la polaridad calculada por otro modelo.

## Benchmarks y rendimiento

Resultados publicados por el autor en el conjunto de validación (mejor época, la 7):

| Metrica | Valor |
|---|---|
| F1 macro | 0,9269 |
| F1 ponderado | 0,9269 |
| Accuracy (epoca 7) | 0,9269 |

Evolución por época según la model card:

| Epoca | Perdida entrenamiento | Perdida validacion | Accuracy | F1 |
|---|---|---|---|---|
| 1 | 0,5266 | 0,3214 | 0,8828 | 0,8827 |
| 2 | 0,3856 | 0,3015 | 0,8963 | 0,8959 |
| 3 | 0,2836 | 0,4122 | 0,9190 | 0,9190 |
| 4 | 0,1871 | 0,4568 | 0,9177 | 0,9177 |
| 5 | 0,1095 | 0,5667 | 0,9243 | 0,9243 |
| 6 | 0,0713 | 0,6011 | 0,9253 | 0,9252 |
| 7 | 0,0435 | 0,5931 | 0,9269 | 0,9269 |
| 8 | 0,0222 | 0,7903 | 0,9233 | 0,9232 |
| 9 | 0,0156 | 0,7442 | 0,9269 | 0,9269 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos externos en la información disponible. Las cifras anteriores proceden únicamente del conjunto de validación interno del autor.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 2,2-2,5 GB para los pesos (559,9 M de parámetros a 4 bytes) más el overhead de activaciones, aproximadamente 3 GB en total.
- En fp16 o bf16: alrededor de 1,1-1,3 GB de pesos, con un total práctico de 1,5-2 GB.
- Cabe en cualquier GPU consumer con 4 GB o más de VRAM: GTX 1650, RTX 3050, RTX 3060, RTX 4060, RTX 4090, así como en GPUs de datacenter (A100, H100) aunque estas están sobredimensionadas para la tarea.
- También es viable en CPU para volúmenes moderados de inferencia por lotes, dado el tamaño reducido del modelo.
- Opciones de despliegue: transformers (pipeline de text-classification), Text Generation Inference no aplica (no es generativo), ONNX Runtime, TorchScript y exportación a GGUF para llama.cpp no documentada por el autor.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| joel023/xlmr-large-sarcasmo-bs8 | 559,9 M | 128 tokens (entrenamiento) | Clasificación de sarcasmo en español | Apache 2.0 | Hugging Face, 39 descargas |
| FacebookAI/xlm-roberta-large | 559,9 M | 512 tokens | Modelo base multilingüe (MLM) | MIT | Hugging Face, ampliamente usado |
| BETO (dccuchile/bert-base-spanish-wwm-cased) | 110 M | 512 tokens | Modelo base en español | Apache 2.0 | Hugging Face, muy usado |
| Modelos de análisis de sentimiento en español (p. ej. finetunes de BETO) | 110 M | 512 tokens | Sentimiento (positivo/negativo/neutro) | variable | Hugging Face |

No se dispone de comparaciones de rendimiento publicadas frente a otros detectores de sarcasmo en español en la información proporcionada. La comparación con BETO es relevante por tamaño (un quinto de parámetros) y por ser la alternativa habitual para clasificación en español; la comparación con el modelo base XLM-R large sirve para contextualizar el ajuste fino. Las alternativas específicas de detección de sarcasmo en español no están documentadas en la información disponible.

## Limitaciones y advertencias

- Sesgo de dominio: el entrenamiento se hizo casi exclusivamente con titulares de prensa, por lo que el modelo puede apoyarse en el tema o en el medio de la noticia más que en la ironía real.
- Riesgo de degradación en sarcasmo conversacional, jerga regional y textos largos, tal y como advierte el propio autor.
- Ventana de entrenamiento de 128 tokens: los textos más largos se truncan y pierden contexto, lo que puede alterar la predicción.
- Sobreajuste probable: la pérdida de validación sube desde la época 2 y el modelo se vuelve muy seguro; los pocos errores pesan cada vez más, lo que puede traducirse en confianza excesiva en predicciones erróneas.
- Dataset de entrenamiento y validación no publicados, lo que impide reproducir exactamente las métricas ni auditar la composición de los datos.
- Solo se declara soporte para español; no hay evaluación de robustez en otras variantes dialectales.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base XLM-RoBERTa tiene licencia MIT y el dataset de ajuste no está publicado, por lo que la trazabilidad de los datos de entrenamiento es limitada.
- No es un modelo generativo: no puede explicar sus decisiones ni generar texto; solo devuelve etiquetas y puntuaciones.
- Sin resultados en benchmarks estándar ni validación externa independiente; las cifras de F1 proceden únicamente del conjunto de validación del autor.
- Descargas y likes muy bajos (39 y 0), lo que indica poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/joel023/xlmr-large-sarcasmo-bs8
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
- Documentación de transformers (pipeline de text-classification): https://huggingface.co/docs/transformers/main_classes/pipelines#transformers.TextClassificationPipeline
