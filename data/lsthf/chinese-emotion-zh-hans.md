# Lsthf/Chinese-Emotion-zh-Hans

## Resumen

Chinese-Emotion-zh-Hans es un clasificador de texto de etiqueta única para ocho emociones y tonos conversacionales en chino simplificado, desarrollado por el usuario Lsthf. El modelo parte del checkpoint XLM-RoBERTa-large-XNLI de joeddav y se ha ajustado mediante LoRA sobre las proyecciones query y value de las 24 capas, además de una nueva cabeza de clasificación de ocho clases. El objetivo es resolver el etiquetado automático de emociones en diálogos en chino, una tarea relevante para análisis de conversaciones, moderación de contenido y sistemas de atención al cliente.

El modelo se entrenó sobre una versión convertida a chino simplificado (mediante OpenCC tw2sp) del dataset Chinese-MEDD (Chinese Multi-Emotion Dialogue Dataset), con particiones estratificadas de 3.321 ejemplos de entrenamiento, 415 de validación y 416 de test. Con 559.898.632 parámetros y un tamaño de repositorio de 2,3 GB, es un modelo grande de clasificación basado en XLM-RoBERTa-large, con una longitud máxima de secuencia de 512 tokens durante el entrenamiento. Su relevancia actual radica en que ofrece un clasificador de emociones en chino simplificado con métricas publicadas en un split de test reservado, aunque con un alcance de distribución limitado al dataset de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa-large (transformer encoder) con cabeza de clasificación de 8 clases y adaptadores LoRA fusionados |
| Parametros totales | 559.898.632 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh), en particular chino simplificado |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo se basa en XLM-RoBERTa-large-XNLI (checkpoint de joeddav), un encoder transformer multilingüe de tipo RoBERTa en su variante large. Sobre ese checkpoint se inicializó una nueva capa de salida de ocho clases y se optimizaron tanto la cabeza de clasificación completa como adaptadores LoRA (rango 8, alpha 16, dropout 0,05) en las proyecciones query y value de las 24 capas. No se reutilizaron los pesos del clasificador Chinese-Emotion original. El entrenamiento usó el dataset Chinese-MEDD convertido con OpenCC tw2sp, conservando las etiquetas originales, y tras filtrar duplicados y conflictos de etiquetas las particiones estratificadas quedaron en 3.321 ejemplos de entrenamiento, 415 de validación y 416 de test, con semilla 42.

La optimización empleó AdamW con weight decay 0,01, tasas de aprendizaje de 0,0003 para los adaptadores y 0,00015 para la cabeza, warmup del 8% con decaimiento lineal, batch size 16, precisión mixta BF16, límite de norma de gradiente 1 y longitud máxima de 512. La selección del mejor checkpoint se hizo por macro-F1 de validación, eligiendo la época 8 (macro-F1 0,8879) con paciencia 3 sobre un máximo de 10 épocas. Los adaptadores LoRA se fusionaron en los pesos exportados. No se menciona entrenamiento con RLHF ni DPO, al tratarse de una tarea de clasificación supervisada.

## Capacidades

- Clasificación de texto de etiqueta única en chino simplificado, con ocho clases: Neutral, Concern, Happiness, Anger, Sadness, Questioning, Surprise y Disgust.
- Detección de emociones y tonos conversacionales en diálogos.
- Inferencia mediante la librería transformers con el pipeline `text-classification`.
- Compatibilidad con text-embeddings-inference y endpoints compatibles según las etiquetas del Hub.
- Truncado automático a 512 tokens (`truncation=True`, `max_length=512`).
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No dispone de capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Moderación de contenido en plataformas de chat en chino: el modelo puede etiquetar cada mensaje con una de las ocho emociones para priorizar revisiones de mensajes con Anger o Disgust, aprovechando su entrenamiento específico en diálogos.
- Análisis de satisfacción en atención al cliente: clasificar conversaciones en chino simplificado para detectar Happiness, Sadness o Concern y agregar métricas de sentimiento por sesión o por agente.
- Enrutamiento inteligente de tickets: usar la etiqueta Questioning o Concern para dirigir consultas a departamentos especializados antes de que un humano las revise.
- Investigación en psicología computacional y análisis de discurso: anotar corpus de diálogos en chino simplificado con las ocho categorías del dataset Chinese-MEDD, con métricas de test publicadas (accuracy 88,70%, macro-F1 0,8884).
- Monitorización de comunidades en línea: procesar mensajes de foros o redes en chino simplificado para detectar picos de Surprise o Anger y activar alertas tempranas.
- Preprocesamiento para pipelines de NLP: generar características emocionales por turno que alimenten modelos posteriores de resumen, respuesta automática o análisis de tendencias.
- Evaluación de calidad de chatbots: comparar la emoción predicha del texto generado por un asistente frente a la emoción esperada del usuario para detectar desalineaciones.
- Filtrado de datos para entrenamiento: seleccionar subconjuntos de diálogos con emociones concretas (por ejemplo, Anger o Sadness) para construir datasets balanceados de otras tareas.

## Benchmarks y rendimiento

Resultados publicados en el split de test reservado de Chinese-MEDD-zh-Hans (416 ejemplos):

| Metrica | Valor |
|---|---|
| Accuracy | 88,70% (369/416) |
| Macro-F1 | 0,8884 |
| Weighted-F1 | 0,8870 |

Desglose por etiqueta:

| Label | Precision | Recall | F1 | N |
|---|---:|---:|---:|---:|
| Neutral | 0,8529 | 0,8169 | 0,8345 | 71 |
| Concern | 0,8793 | 0,9107 | 0,8947 | 56 |
| Happiness | 0,9016 | 0,9322 | 0,9167 | 59 |
| Anger | 0,9608 | 0,9245 | 0,9423 | 53 |
| Sadness | 0,9167 | 0,8980 | 0,9072 | 49 |
| Questioning | 0,8919 | 0,8684 | 0,8800 | 38 |
| Surprise | 0,8269 | 0,8600 | 0,8431 | 50 |
| Disgust | 0,8780 | 0,9000 | 0,8889 | 40 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor indica que el split mide rendimiento sobre la misma distribución de origen y que no se ha establecido el rendimiento en Weibo ni en disclosures de NSSI.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 559,9 M de parámetros en precisión FP32, el peso ocupa aproximadamente 2,2 GB; en FP16/BF16 alrededor de 1,1 GB; en cuantización de 8 bits aproximadamente 0,6 GB y en 4 bits alrededor de 0,3 GB (estimaciones a partir del número de parámetros; no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16/BF16; A100, H100, L4, T4 o RTX 3090/4090 son suficientes y sobradas para clasificación por lotes.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, e incluso en GPU integradas con cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers (pipeline `text-classification`), text-embeddings-inference según las etiquetas del Hub, y servidores de inferencia compatibles con endpoints. No se indica soporte explícito de llama.cpp, Ollama o vLLM en la información disponible.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chinese-Emotion-zh-Hans (Lsthf) | 559,9 M | 512 tokens | Clasificación de 8 emociones en chino simplificado | no disponible | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| joeddav/xlm-roberta-large-xnli | ~559 M | 512 tokens | Clasificación zero-shot multilingüe (NLI) | no disponible | Hugging Face |
| XLM-RoBERTa-large (FacebookAI) | ~559 M | 512 tokens | Encoder multilingüe base | MIT (según el modelo original) | Hugging Face |

La comparativa se limita a modelos de la misma familia de encoder; no se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada para comparar rendimiento numéricamente. El modelo destaca frente a XLM-RoBERTa-large-XNLI por estar especializado en emociones en chino simplificado con métricas publicadas, pero no se han encontrado comparaciones directas con otros clasificadores de emociones en chino en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento se limita a la distribución de Chinese-MEDD; el autor advierte de que la conversión a chino simplificado no elimina variación regional.
- Riesgo de alucinación: al ser un clasificador, no genera texto, pero puede asignar etiquetas erróneas con confianza alta en textos fuera de distribución.
- Limitaciones de contexto e idioma: solo chino (zh); longitud máxima de 512 tokens; no se ha establecido el rendimiento en Weibo ni en disclosures de NSSI.
- Restricciones de licencia: la licencia no está disponible en la información proporcionada, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- Caveat para producción: las predicciones describen texto y no deben interpretarse como evaluaciones clínicas; el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- El split de test mide rendimiento sobre la misma distribución de origen y utterances relacionadas pueden compartir redacción o contexto, lo que puede sobreestimar el rendimiento en dominios nuevos.
- No se han publicado datos de cuantización, latencia ni throughput, lo que dificulta planificar despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lsthf/Chinese-Emotion-zh-Hans
- Modelo base: https://huggingface.co/joeddav/xlm-roberta-large-xnli/tree/b227ee8435ceadfa86dc1368a34254e2838bf242
- Dataset: https://huggingface.co/datasets/Johnson8187/Chinese_Multi-Emotion_Dialogue_Dataset
