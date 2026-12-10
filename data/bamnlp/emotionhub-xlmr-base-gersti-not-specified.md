# bamnlp/emotionhub-xlmr-base-gersti-not-specified

## Resumen

GerSti (not-specified) es un clasificador de emociones en alemán desarrollado por BamNLP (Universidad de Bamberg) dentro del proyecto emotionanalysis.de. Se trata de un fine-tuning de FacebookAI/xlm-roberta-base sobre el corpus GerSti, un conjunto de titulares de noticias alemanas anotados con estímulos emocionales (Doan Dang, Oberländer y Klinger, KONVENS 2021). El modelo resuelve una tarea de clasificación multi-etiqueta: para cada texto devuelve una probabilidad independiente por cada una de ocho categorías emocionales (anger, disgust, fear, joy, sadness, surprise, shame_guilt y none).

Con 278 millones de parámetros y pesos en float16, es un modelo compacto orientado a inferencia económica en CPU o GPU de gama baja. Su relevancia actual reside en que forma parte de una familia unificada de clasificadores emocionales (EmotionHub) que comparten formato de datos, etiquetas y umbrales calibrados, lo que facilita la comparación entre corpus y dominios. La variante "not-specified" indica que no se ha fijado una configuración concreta de estímulo (quién siente la emoción), a diferencia de otras variantes del mismo corpus.

La licencia CC BY 4.0 permite uso comercial con atribución, y el modelo se distribuye en formato safetensors compatible con transformers y con text-embeddings-inference. El rendimiento publicado es modesto (macro-F1 de 0,490 en validación), coherente con la dificultad de la detección de emociones en titulares cortos y con la ambigüedad inherente de la anotación multi-etiqueta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificación multi-etiqueta |
| Parametros totales | 278.049.800 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (máximo de XLM-RoBERTa base); el ejemplo de uso trunca a 256 |
| Tipos de cuantizacion | no disponible (pesos publicados en float16) |
| Idiomas soportados | de (alemán) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Etiquetas | anger, disgust, fear, joy, sadness, surprise, shame_guilt, none |
| Umbrales calibrados | anger 0.50, disgust 0.50, fear 0.60, joy 0.60, sadness 0.70, surprise 0.55, shame_guilt 0.50, none 0.25 |
| Tamano del repo | 0.6 GB |
| Modelo base | FacebookAI/xlm-roberta-base |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo de XLM-RoBERTa base, un transformer encoder de 12 capas y 278 millones de parámetros con tokenizador SentencePiece. Sobre la representación del token de clasificación se aplica una cabeza lineal con ocho salidas y activación sigmoide, lo que convierte la tarea en clasificación multi-etiqueta independiente en lugar de softmax mutuamente excluyente. Los pesos se publican en float16.

El entrenamiento se realizó sobre el corpus GerSti (Doan Dang, Oberländer y Klinger, 2021), formado por titulares de noticias alemanas anotados con estímulos emocionales y convertido al formato unificado de emotionanalysis.de. La model card indica una semilla concreta (seed 13) y un macro-F1 de validación de 0,490. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de ajuste adicionales como RLHF o DPO (no procede en un encoder de clasificación). Los umbrales por etiqueta están calibrados y se distribuyen en el fichero `card.json` del repositorio.

## Capacidades

- Clasificación multi-etiqueta de emociones en textos alemanes: devuelve una probabilidad sigmoide independiente por cada una de las ocho etiquetas.
- Predicción con umbrales calibrados por etiqueta, con fallback a la emoción más probable si ninguna supera su umbral.
- Procesamiento de textos cortos y medios (titulares, frases, párrafos breves) hasta 512 tokens.
- Detección de ausencia de emoción mediante la etiqueta `none`, con umbral bajo (0.25) para favorecer su activación.
- Integración con la librería transformers y con text-embeddings-inference (endpoints compatibles).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking: es un clasificador, no un modelo generativo.
- Capacidad multilingüe limitada: aunque XLM-RoBERTa es multilingüe por preentrenamiento, el fine-tuning y la evaluación se restringen al alemán.

## Casos de uso

- Moderación de comentarios en plataformas germanoparlantes: el modelo etiqueta cada mensaje con emociones como anger o disgust, lo que permite priorizar revisiones humanas en función de la intensidad emocional detectada.
- Análisis de sentimiento a nivel de noticia: aplicado a titulares de medios alemanes, permite clasificar el tono emocional de un feed y construir series temporales de carga emocional por sección o medio.
- Monitorización de reputación de marca: procesar menciones y reseñas en alemán para detectar picos de shame_guilt o sadness asociados a incidentes, con umbrales calibrados que reducen falsos positivos.
- Investigación en psicolingüística y ciencias sociales: el formato unificado de emotionanalysis.de y la semilla fija facilitan la reproducibilidad en estudios que comparan corpus y dominios.
- Enrutamiento de tickets de soporte: clasificar el correo entrante por emoción predominante (fear, anger, joy) para dirigirlo al equipo o al protocolo adecuado, dado el bajo coste de inferencia del modelo.
- Filtrado previo en pipelines de anotación: usar las probabilidades como señal de pre-etiquetado para anotadores humanos, revisando solo los casos cercanos a los umbrales.
- Análisis de encuestas abiertas: agregar la distribución emocional de respuestas de texto libre en alemán para complementar métricas de satisfacción numéricas.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Macro-F1 (validación) | 0.490 | GerSti (not-specified), seed 13 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni comparaciones numéricas con modelos similares. El único dato de rendimiento es el macro-F1 de validación indicado en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: en torno a 0,6 GB de pesos, más overhead de activaciones; viable con menos de 2 GB en la mayoría de configuraciones.
- En CPU: inferencia práctica para lotes pequeños; el modelo es adecuado para despliegues sin GPU.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB (RTX 3050, RTX 4060, GTX 1660) es suficiente; A100 o H100 no aportan ventaja significativa para este tamaño.
- Cabe holgadamente en GPU consumer, incluidas integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference (endpoints compatibles según los tags), ONNX Runtime y cuantización a int8 mediante las herramientas habituales de transformers.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en lotes, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Tarea | Licencia |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-gersti-not-specified | 278 M | 512 | de | Clasificación multi-etiqueta de emociones | CC BY 4.0 |
| Otras variantes de EmotionHub (misma familia BamNLP) | 278 M (base XLM-R) | 512 | de | Clasificación multi-etiqueta de emociones | CC BY 4.0 |
| FacebookAI/xlm-roberta-base (modelo base) | 278 M | 512 | 100 idiomas | Masked LM (no clasificador) | MIT |

No se dispone en la información proporcionada de resultados comparativos de rendimiento frente a alternativas de la misma categoría. La comparación con otras variantes de EmotionHub se limita a la coincidencia de arquitectura y formato; no se aportan métricas cruzadas.

## Limitaciones y advertencias

- Rendimiento moderado: macro-F1 de 0,490 en validación indica una capacidad discriminativa limitada, especialmente en emociones poco frecuentes o ambiguas.
- Entrenado exclusivamente con titulares de noticias alemanas (GerSti); puede degradarse en otros dominios (redes sociales, conversación coloquial, textos técnicos).
- La variante "not-specified" no fija el sujeto de la emoción, lo que puede generar ambigüedad en textos con múltiples participantes.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de falsos positivos y negativos por la calibración de umbrales; los umbrales están ajustados a un conjunto concreto y pueden no transferirse a otros dominios.
- Sesgos potenciales derivados del corpus de noticias: sobrerrepresentación de ciertos temas y estilos periodísticos, y posible sesgo de anotación.
- Limitación de idioma: aunque el modelo base es multilingüe, el fine-tuning es solo en alemán; no se garantiza un comportamiento correcto en otros idiomas.
- Licencia CC BY 4.0: permite uso comercial con atribución; es obligatorio citar los papers de los corpus de entrenamiento según indica la model card.
- El uso en producción requiere gestionar el truncamiento a 256 tokens del ejemplo (o 512 como máximo del encoder) y aplicar los umbrales de `card.json` para reproducir el comportamiento esperado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-gersti-not-specified
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Paper del corpus GerSti: https://aclanthology.org/2021.konvens-1.7/
- Datos en formato unificado: https://www.emotionanalysis.de/datasets/#gersti@not-specified
- Proyecto emotionanalysis.de: https://www.emotionanalysis.de/
