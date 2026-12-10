# bamnlp/emotionhub-xlmr-base-dims-context-contarga-reader

## Resumen

EmotionHub XLM-R Base Dims Context-ContArgA Reader es un modelo de clasificación de texto desarrollado por el grupo bamnlp, orientado a la predicción de dimensiones emocionales y valoraciones cognitivas (appraisals) sobre textos argumentativos. Se construye mediante fine-tuning de FacebookAI/xlm-roberta-base, un transformer encoder multilingüe de 278 millones de parámetros, y se publica con licencia CC BY 4.0.

El modelo no predice emociones de forma genérica sobre texto libre: está diseñado para operar exclusivamente sobre un marco de entrada fijo que describe un escenario argumentativo (quién plantea un argumento, sobre qué tema, cuál es la postura del receptor y su familiaridad con el tema). A partir de ese marco, estima ocho categorías emocionales (ira, asco, miedo, alegría, tristeza, sorpresa, vergüenza/culpa y confianza) y quince dimensiones de appraisal del esquema contarga-15, todas normalizadas en el rango 0..1.

Es relevante por su carácter especializado: forma parte del ecosistema emotionanalysis.de, que unifica distintos corpus emocionales bajo un formato común y publica cabezas de salida ligeras sobre un backbone compartido. Su utilidad es fundamentalmente de investigación en análisis emocional contextualizado de argumentos, no de despliegue generalista. El rendimiento reportado es modesto (Pearson r / macro-F1 agregado de 0,139 en validación), lo que conviene tener en cuenta antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabezas lineales de clasificación multi-etiqueta |
| Parametros totales | 278.049.800 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite de XLM-R base); el ejemplo de uso trunca a 256 |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantización estándar de transformers) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (modelo) y heads.pt (cabezas auxiliares en PyTorch) |

## Arquitectura y entrenamiento

El modelo reutiliza el backbone de XLM-RoBERTa base, un transformer encoder de 12 capas y 278 millones de parámetros. Sobre la representación del primer token (último estado oculto de la posición 0) se aplican cabezas de salida pequeñas: para cada tarea de appraisal, una red secuencial con dropout (0,1), capa lineal de tamaño hidden_size, activación tanh, segundo dropout y capa lineal final con una dimensión por atributo. Las categorías emocionales se obtienen aplicando sigmoide sobre los logits y umbralizando según los valores definidos en card.json.

El entrenamiento se realizó sobre un único corpus, Context-ContArgA (reader), descrito en Greschner, Weber y Klinger (2026), con semilla 13. Los datos siguen el formato unificado de emotionanalysis.de. No se documenta en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (poco habituales en un modelo encoder de clasificación). Las quince dimensiones de appraisal del esquema contarga-15 (súbita, supresión, familiaridad, agradabilidad, desagradabilidad, importancia consecuencial, consecuencialidad positiva y negativa, manejabilidad de consecuencias, comprobación interna y externa, urgencia de respuesta, esfuerzo cognitivo y comprobaciones internas/externas del argumento) se mapean desde su escala original 1-5 a 0..1.

## Capacidades

- Clasificación multi-etiqueta de ocho emociones: anger, disgust, fear, joy, sadness, surprise, shame_guilt y trust.
- Predicción de quince dimensiones de appraisal del esquema contarga-15, con valores continuos en 0..1.
- Procesamiento de textos en inglés dentro de un marco fijo que describe un escenario argumentativo.
- Salida simultánea de emociones (con umbrales) y appraisals (valores continuos) en una sola pasada.
- No soporta tool calling ni function calling.
- No está orientado a razonamiento multi-paso ni a comportamiento agente.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada: aunque el backbone XLM-R es multilingüe, el fine-tuning y la evaluación se restringen al inglés.

## Casos de uso

- Investigación en appraisal emocional de argumentos: el modelo permite estimar cómo un receptor hipotético valora un argumento (urgencia, esfuerzo cognitivo, consecuencialidad) en estudios de psicología cognitiva o lingüística computacional, siempre que los textos se construyan en el marco fijo.
- Análisis de recepción de mensajes persuasivos: dado un argumento sobre un tema concreto y un perfil de receptor (postura y familiaridad), se obtienen las emociones y appraisals esperados, útil para diseñar o evaluar campañas de comunicación.
- Generación de datos sintéticos etiquetados: al aplicar el modelo sobre plantillas del marco, se pueden producir anotaciones emocionales y de appraisal a escala para aumentar corpus pequeños, con la cautela de la baja fiabilidad reportada.
- Evaluación de modelos generativos: comparar las emociones y appraisals que un LLM atribuye a un receptor con las predicciones de este modelo como referencia especializada.
- Docencia y experimentación en NLP emocional: el reducido tamaño (0,6 GB de repo) y su API sencilla con transformers lo hacen adecuado para prácticas sobre clasificación multi-etiqueta y cabezas auxiliares.
- Análisis de debates y foros estructurados: si se reformulan las intervenciones al marco requerido, se puede estimar la carga emocional y la valoración cognitiva de argumentos en hilos de discusión.
- Filtrado y priorización de contenido argumentativo: usar las dimensiones de urgencia de respuesta o consecuencialidad para ordenar argumentos en un pipeline de revisión humana.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validación (Pearson r para dimensiones valoradas, macro-F1 para sí/no), esquema contarga-15 | 0,139 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. La única métrica reportada es el score agregado de validación de 0,139, que indica un rendimiento bajo y debe interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB (278 M parámetros × 4 bytes) más activaciones y cabezas auxiliares; en fp16 alrededor de 0,6 GB.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para lotes pequeños.
- GPU recomendadas para mayor throughput: A100, H100 o L4 si se procesan grandes volúmenes; para uso individual, cualquier GPU con 4 GB o más es suficiente.
- Opciones de despliegue: transformers (vía AutoModelForSequenceClassification), text-embeddings-inference (el repo incluye el tag endpoints_compatible) y serving estándar de Hugging Face Endpoints. No se documenta soporte específico para vLLM, llama.cpp u Ollama, que no están orientados a este tipo de encoder de clasificación.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera un throughput alto en GPU y aceptable en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Notas |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-dims-context-contarga-reader | 278 M | 512 | Emociones + appraisals (marco fijo) | CC BY 4.0 | Score de validación 0,139 |
| FacebookAI/xlm-roberta-base | 278 M | 512 | Modelo base (representaciones) | MIT | Requiere fine-tuning para clasificación |
| Modelos de emoción genéricos basados en RoBERTa/XLM-R | ~125-278 M | 512 | Clasificación de emociones en texto libre | Variable | No cubren dimensiones de appraisal |

No se dispone en la información proporcionada de comparativas numéricas con alternativas equivalentes; los modelos de la tabla son referencias estructurales, no una comparación de rendimiento medida.

## Limitaciones y advertencias

- Rendimiento bajo reportado: el score de validación de 0,139 (Pearson r / macro-F1) sugiere predicciones poco fiables; no debería usarse como único criterio en decisiones sensibles.
- Uso restringido al marco de entrada: el modelo solo debe aplicarse a textos con la plantilla exacta descrita; fuera de ella, las predicciones carecen de validez.
- Entrenado sobre un único corpus y una única semilla (13), lo que limita la generalización y aumenta el riesgo de sobreajuste.
- Solo inglés: aunque el backbone es multilingüe, el fine-tuning no cubre otros idiomas.
- Riesgo de sesgos: al modelar emociones de receptores hipotéticos descritos por edad, género o postura, puede reproducir estereotipos presentes en el corpus de entrenamiento.
- Riesgo de alucinación en el sentido de asignar emociones o appraisals no fundamentados, dado el bajo rendimiento medido.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero exige citar los trabajos del corpus de entrenamiento (Greschner, Weber y Klinger, 2026).
- No apto para despliegues de propósito general ni como sustituto de anotación humana en contextos de alto riesgo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-dims-context-contarga-reader
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Paper del corpus (LREC 2026): https://aclanthology.org/2026.lrec-main.659/
- Datos en formato unificado: https://www.emotionanalysis.de/datasets/#context-contarga@reader
- Portal del proyecto: https://www.emotionanalysis.de
