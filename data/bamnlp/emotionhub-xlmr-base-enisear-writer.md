# bamnlp/emotionhub-xlmr-base-enisear-writer

## Resumen

El modelo `bamnlp/emotionhub-xlmr-base-enisear-writer` es un clasificador de emociones multietiqueta desarrollado por BamNLP (Universidad de Bamberg) y publicado como parte del ecosistema emotionanalysis.de. Se trata de un fine-tuning de `FacebookAI/xlm-roberta-base` sobre el corpus enISEAR en su variante "writer", un conjunto de textos en inglés anotados con seis emociones: ira, asco, miedo, alegría, tristeza y vergüenza/culpa. El modelo resuelve la tarea de identificar simultáneamente una o varias emociones presentes en un texto corto, en lugar de asignar una única clase excluyente.

La arquitectura es la de XLM-RoBERTa base (transformer encoder con 278 millones de parámetros), adaptada con una cabeza de clasificación de seis salidas y entrenada con pérdida de entidad independiente (sigmoid por etiqueta), lo que permite la predicción multietiqueta. Los pesos se distribuyen en float16 y la licencia es CC BY 4.0, lo que facilita su uso comercial con atribución.

Su relevancia actual radica en que forma parte de una familia de clasificadores de emociones unificados (EmotionHub) que comparten formato de datos y umbrales ajustados por etiqueta, lo que simplifica la integración en pipelines de análisis de opinión, moderación de contenido o investigación en psicología computacional. El modelo es pequeño, rápido y desplegable en CPU o GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificación multietiqueta |
| Parametros totales | 278.048.262 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (límite de XLM-RoBERTa; en el ejemplo de uso se trunca a 256) |
| Tipos de cuantizacion | float16 (pesos publicados); cuantización adicional no documentada |
| Idiomas soportados | en (inglés) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `FacebookAI/xlm-roberta-base`, un transformer encoder multilingüe preentrenado con enmascaramiento de tokens sobre 100 idiomas. Sobre él se añade una cabeza de clasificación lineal con seis salidas, entrenada con activación sigmoid y umbrales ajustados por etiqueta (ira 0.50, asco 0.50, miedo 0.55, alegría 0.40, tristeza 0.50, vergüenza/culpa 0.70). Esta configuración permite que un mismo texto active varias emociones simultáneamente, algo que los clasificadores softmax de clase única no capturan.

El entrenamiento se realizó sobre el corpus enISEAR en su variante writer, descrito en Troiano, Padó y Klinger (2019), que recoge eventos personales anotados con emociones por crowdsourcing. La model card indica una semilla fija (seed 13) y reporta un macro-F1 de validación de 0.777. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (poco habituales en clasificadores de este tamaño). Tampoco se detallan innovaciones técnicas adicionales más allá del ajuste de umbrales por etiqueta.

## Capacidades

- Clasificación de emociones multietiqueta en textos en inglés: devuelve una probabilidad por cada una de las seis emociones (ira, asco, miedo, alegría, tristeza, vergüenza/culpa).
- Predicción con umbrales ajustados por etiqueta y fallback a la emoción más probable cuando ninguna supera su umbral.
- Procesamiento de textos cortos y medios (hasta 512 tokens, con truncamiento configurable).
- Integración con la librería `transformers` y con Text Embeddings Inference / endpoints compatibles.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- Capacidades multilingües limitadas al inglés pese a partir de un modelo base multilingüe.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Análisis de opiniones y reseñas: clasificar reseñas de producto o comentarios en redes sociales para detectar emociones dominantes (por ejemplo, ira o alegría) y priorizar la atención al cliente según la carga emocional.
- Moderación de contenido: identificar textos con alta probabilidad de miedo, asco o ira para enrutarlos a revisión humana, usando los umbrales ajustados para reducir falsos positivos en cada emoción.
- Investigación en psicología computacional: etiquetar corpus de eventos personales con las seis emociones del esquema enISEAR, aprovechando que el modelo sigue el formato unificado de emotionanalysis.de.
- Monitorización de salud mental en foros: detectar señales de tristeza o vergüenza/culpa en publicaciones de apoyo, siempre como herramienta de triaje y no de diagnóstico.
- Análisis de conversaciones de atención al cliente: procesar transcripciones por turnos y agregar la distribución emocional para medir la evolución del tono a lo largo de la interacción.
- Enriquecimiento de datasets para entrenamiento: generar etiquetas preliminares multietiqueta sobre grandes volúmenes de texto en inglés que luego se validan manualmente, acelerando la anotación.
- Sistemas de recomendación sensibles al tono: ajustar la selección de contenido según la emoción detectada en el historial de texto del usuario, con las cautelas éticas correspondientes.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Macro-F1 de validación (enISEAR writer) | 0.777 | Reportado en la model card |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un clasificador y no de un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: en float16, aproximadamente 0,6 GB de pesos más overhead de activaciones; en la práctica cabe holgadamente en menos de 2 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM (RTX 3050, RTX 4060, T4, A10). Para lotes grandes, A100 o H100 no son necesarias pero aceleran el throughput.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: `transformers` con PyTorch, Text Embeddings Inference (TEI), endpoints compatibles de Hugging Face, ONNX Runtime y servidores de inferencia ligeros.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamaño del modelo se espera latencia de milisegundos por lote en GPU y de decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-enisear-writer | 278 M | 512 | Clasificación multietiqueta de 6 emociones (en) | CC BY 4.0 | Hugging Face |
| bamnlp/emotionhub-xlmr-base (otros fine-tunings de la familia) | 278 M | 512 | Clasificación de emociones según corpus de entrenamiento | CC BY 4.0 | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | ~82 M | 512 | Clasificación de 7 emociones (en) | Apache 2.0 | Hugging Face |
| bhadresh-savani/bert-base-uncased-emotion | ~110 M | 512 | Clasificación de 6 emociones (en) | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada; la comparación se limita a parámetros, contexto, tarea y licencia.

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés: el rendimiento en otros idiomas no está validado pese a la base multilingüe.
- Riesgo de sesgo: el corpus enISEAR procede de anotación por crowdsourcing de eventos personales, lo que puede introducir sesgos culturales y demográficos en la percepción de las emociones.
- Los umbrales por etiqueta están ajustados sobre el conjunto de validación de enISEAR writer; pueden no transferirse bien a otros dominios (redes sociales, texto técnico, diálogo).
- Es un clasificador, no un generador: no razona ni explica sus predicciones; la salida es una probabilidad por etiqueta.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero la model card solicita citar los papers de los corpus de entrenamiento.
- El truncamiento a 256 tokens en el ejemplo de uso implica que textos largos pierden información; para documentos extensos conviene segmentar.
- Con solo 3 descargas y 0 likes en el momento de la consulta, la validación comunitaria es muy limitada; conviene evaluar el modelo en el dominio objetivo antes de producción.
- No debe usarse como herramienta de diagnóstico clínico ni para decisiones automatizadas de alto impacto sobre personas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-enisear-writer
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Portal emotionanalysis.de: https://www.emotionanalysis.de/
- Datasets enISEAR (formato unificado): https://www.emotionanalysis.de/datasets/#enisear@writer
- Paper de referencia (Troiano, Padó, Klinger, 2019): https://aclanthology.org/P19-1391/
