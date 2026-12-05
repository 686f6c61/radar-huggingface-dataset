# bamnlp/emotionhub-xlmr-base-po-emo-reader

## Resumen

PO-EMO (reader) es un clasificador multi-etiqueta de emociones en texto desarrollado por BamNLP, el grupo de investigación en procesamiento de lenguaje natural de la Universidad de Bamberg, y publicado bajo el paraguas del proyecto emotionanalysis.de. El modelo parte de FacebookAI/xlm-roberta-base, un transformer encoder de tipo XLM-RoBERTa con 278 millones de parámetros, y se ha ajustado finamente para predecir cinco etiquetas de emoción (anger, fear, joy, sadness, none) sobre textos en alemán e inglés. Su particularidad es que está entrenado sobre el corpus PO-EMO, un conjunto de poesía alemana e inglesa anotado con emociones estéticas, lo que lo orienta a dominios literarios más que a texto conversacional genérico.

La arquitectura es la de un encoder Transformer bidireccional con clasificación por token [CLS], usando una cabeza de clasificación multi-etiqueta con activación sigmoide en lugar de softmax, de modo que devuelve una probabilidad independiente por emoción. El modelo aplica umbrales por etiqueta ajustados (anger 0.10, fear 0.40, joy 0.30, sadness 0.40, none 0.50) y, si ninguna etiqueta supera su umbral, recurre a la más probable. Los pesos se distribuyen en float16 y el repositorio ocupa unos 0.6 GB, lo que lo hace muy ligero para despliegue.

Es relevante ahora por su carácter especializado: frente a clasificadores de emoción entrenados en redes sociales o reseñas, PO-EMO reader está pensado para analizar emociones en poesía, un dominio con lenguaje figurado, ambigüedad y registro literario. Con solo 4 descargas y 0 likes en el momento de la consulta, es un modelo de nicho, útil para investigación en humanidades digitales y análisis literario computacional más que para producción generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder XLM-RoBERTa (base), clasificación multi-etiqueta con sigmoide |
| Parametros totales | 278.047.493 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (la model card usa max_length=256 en el ejemplo de uso) |
| Tipos de cuantizacion | no disponible (pesos publicados en float16; compatible con cuantización estándar de transformers, pero no se documentan variantes) |
| Idiomas soportados | alemán (de), inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (float16), más tokenizer y card.json con etiquetas y umbrales |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de FacebookAI/xlm-roberta-base, un encoder Transformer multilingüe preentrenado con enmascaramiento de tokens sobre corpus multilingües. Sobre esa base se añade una cabeza de clasificación de secuencias con cinco salidas (anger, fear, joy, sadness, none) y se entrena con pérdida binaria independiente por etiqueta, ya que la inferencia aplica sigmoide sobre los logits y umbrales por clase. No se documenta en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset más allá del corpus PO-EMO, ni si se usaron técnicas de RLHF o DPO (poco habituales en clasificación).

El entrenamiento se realizó sobre el corpus PO-EMO (Haider, Eger, Kim, Klinger, Menninghaus, 2020, LREC), que conceptualiza, anota y modela emociones estéticas en poesía alemana e inglesa. La model card indica una semilla fija (seed 13) y reporta un macro-F1 de validación de 0.472, un valor moderado que refleja la dificultad del dominio literario y la ambigüedad inherente a las emociones estéticas. Los umbrales por etiqueta están calibrados y almacenados en card.json, lo que constituye la innovación práctica principal: permite ajustar la sensibilidad por emoción en lugar de usar un corte uniforme.

## Capacidades

- Clasificación multi-etiqueta de emociones: devuelve una probabilidad independiente para anger, fear, joy, sadness y none.
- Aplicación de umbrales ajustados por etiqueta (anger 0.10, fear 0.40, joy 0.30, sadness 0.40, none 0.50) con fallback a la etiqueta más probable.
- Procesamiento bilingüe alemán-inglés gracias al preentrenamiento multilingüe de XLM-R.
- Análisis de texto literario y poético, incluyendo lenguaje figurado y registro estético.
- Inferencia por lotes con padding y truncado configurables (el ejemplo usa max_length=256).
- Compatibilidad con text-embeddings-inference y endpoints compatibles según los tags del repositorio.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito: es un clasificador, no un modelo generativo.

## Casos de uso

- Análisis literario computacional: clasificar poemas o fragmentos en alemán e inglés por emoción dominante para estudios de corpus, comparando épocas, autores o movimientos estéticos con métricas agregadas de anger, fear, joy y sadness.
- Humanidades digitales y docencia: etiquetar automáticamente antologías poéticas para construir índices temáticos o visualizaciones de la distribución emocional de un corpus, aprovechando que el modelo fue entrenado específicamente en poesía.
- Moderación de contenido literario en plataformas: detectar textos con carga emocional negativa (fear, sadness, anger) en foros de escritura creativa para priorizar revisión humana, usando los umbrales ajustados para reducir falsos positivos.
- Investigación en psicología y estética empírica: medir la respuesta emocional evocada por estímulos textuales en experimentos, donde el modelo actúa como anotador automático de segundo nivel frente a anotaciones humanas.
- Enriquecimiento de metadatos editoriales: añadir etiquetas emocionales a catálogos de poesía o ficción breve para sistemas de recomendación y búsqueda facetada, con inferencia ligera (0.6 GB) apta para CPU.
- Filtrado previo en pipelines de anotación: usar el clasificador como primera pasada para seleccionar qué textos requieren anotación humana detallada, reduciendo coste en proyectos de etiquetado a gran escala.
- Análisis de opinión en alemán e inglés: aunque no es su dominio principal, puede aplicarse a reseñas o comentarios breves para extraer señales emocionales básicas, siempre validando el rendimiento fuera del dominio poético.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| Macro-F1 de validación (PO-EMO) | 0.472 | Reportado en la model card, entrenamiento con seed 13 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. El único dato de rendimiento es el macro-F1 de validación de 0.472 sobre el corpus PO-EMO, que debe interpretarse como un rendimiento moderado condicionado por la dificultad del dominio literario y la subjetividad de las emociones estéticas.

## Requisitos de hardware

- VRAM estimada para inferencia: en float16, aproximadamente 0.6 GB de pesos más activaciones; con lotes pequeños cabe holgadamente en menos de 2 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna sirve; una RTX 3060, RTX 4090, A100 o H100 ejecutan el modelo sin problema. Para lotes grandes, una GPU con 8-16 GB es más que suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos 2 GB de VRAM; también funciona en CPU con latencia aceptable para lotes moderados.
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference (según tags), endpoints compatibles de Hugging Face; al ser un encoder de clasificación, también es viable exportarlo a ONNX o cuantizarlo con las herramientas estándar de transformers, aunque no se documentan variantes oficiales.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño (278 M de parámetros) se espera un throughput alto en GPU y decenas de milisegundos por lote en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-po-emo-reader | 278 M | no disponible | de, en | Clasificación multi-etiqueta de emociones (poesía) | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 tokens | 100 idiomas | Modelo base, sin cabeza de clasificación | MIT | Hugging Face |
| Clasificadores de emoción tipo GoEmotions (p. ej. ajustes de RoBERTa) | ~125 M | 512 tokens | en (mayoritariamente) | Clasificación multi-etiqueta de emociones en redes sociales | variable (MIT/Apache en muchos casos) | Hugging Face |

La comparación directa con clasificadores de emoción genéricos no está disponible con datos de rendimiento en la información proporcionada. Frente a XLM-R base, este modelo añade la cabeza de clasificación y el ajuste al dominio poético; frente a clasificadores entrenados en redes sociales, se diferencia por el dominio literario y el bilingüismo alemán-inglés, a costa de un macro-F1 moderado (0.472) y de un alcance de etiquetas reducido (cuatro emociones más none).

## Limitaciones y advertencias

- Rendimiento moderado: el macro-F1 de validación de 0.472 indica que la clasificación es imperfecta, especialmente en un dominio tan ambiguo como la poesía.
- Dominio restringido: entrenado sobre poesía alemana e inglesa; su transferencia a texto conversacional, redes sociales o documentos técnicos no está validada y puede degradarse notablemente.
- Solo cuatro emociones más none: no cubre emociones como sorpresa, disgusto, confianza o anticipación, lo que limita su uso como detector emocional general.
- Idiomas limitados a alemán e inglés: no se garantiza comportamiento en castellano ni en otras lenguas, pese al preentrenamiento multilingüe de XLM-R.
- Riesgo de falsos positivos y negativos por los umbrales ajustados: el umbral bajo de anger (0.10) puede disparar detecciones de ira en textos con lenguaje figurado; conviene calibrar los umbrales con datos propios.
- Sesgos potenciales: al derivar de un corpus poético histórico, puede reflejar sesgos culturales y de género de las obras anotadas; no se documentan análisis de sesgo en la información disponible.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero la model card pide citar los papers de los corpus de entrenamiento (PO-EMO, LREC 2020), lo que debe respetarse en publicaciones y productos derivados.
- Escasa adopción: 4 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de validación externa independiente.
- No es un modelo generativo: no admite tool calling, agentes ni razonamiento multi-paso; cualquier expectativa en ese sentido es inadecuada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-po-emo-reader
- Proyecto emotionanalysis.de: https://www.emotionanalysis.de/
- Modelo base XLM-RoBERTa: https://huggingface.co/FacebookAI/xlm-roberta-base
- Paper del corpus PO-EMO: Haider, Eger, Kim, Klinger, Menninghaus (2020), "PO-EMO: Conceptualization, Annotation, and Modeling of Aesthetic Emotions in German and English Poetry", LREC (referencia citada en la model card; no se proporciona URL directa en la información disponible)
