# bamnlp/emotionhub-xlmr-base-dims-appraisal-enisear-writer

## Resumen

EmotionHub XLM-R Base Dims Appraisal enISEAR (writer) es un modelo de clasificación de texto especializado en el análisis de emociones y dimensiones de valoración (appraisal) psicológica, desarrollado por el grupo de investigación bamnlp. Se construye sobre el encoder multilingüe FacebookAI/xlm-roberta-base mediante fine-tuning sobre el corpus Appraisal-enISEAR en su variante "writer", y forma parte de la familia de modelos EmotionHub publicados bajo el paraguas de emotionanalysis.de.

El modelo resuelve una tarea concreta y poco cubierta por los LLM generalistas: la predicción simultánea de categorías emocionales (ira, asco, miedo, alegría, tristeza, vergüenza/culpa) y de siete dimensiones de appraisal del esquema Smith-Ellsworth (atención, certeza, esfuerzo, agradabilidad, responsabilidad, control y circunstancia). Cada salida se devuelve en el rango 0..1, lo que facilita su integración en pipelines de análisis psicológico y de experiencia de usuario.

Con 278 millones de parámetros y un repositorio de apenas 0,6 GB, es un modelo compacto pensado para inferencia en CPU o GPUs modestas. Su relevancia actual reside en que expone de forma abierta (licencia CC BY 4.0) una funcionalidad de análisis emocional fino que normalmente requiere modelos propietarios o anotaciones humanas costosas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabezas de clasificación lineales adicionales |
| Parámetros totales | 278.048.262 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 514 tokens (máximo de XLM-R base; la model card usa truncamiento a 256) |
| Tipos de cuantización | no disponible (pesos en fp32; compatible con cuantización estándar de transformers) |
| Idiomas soportados | inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (modelo base) y heads.pt (cabezas auxiliares en PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de FacebookAI/xlm-roberta-base, un encoder transformer de 12 capas y 768 dimensiones de ocultación. Sobre la representación del primer token (posición [CLS] del último estado oculto) se montan pequeñas cabezas de salida específicas por tarea: una para las seis categorías emocionales (con activación sigmoide y umbrales definidos en card.json) y otra para las siete dimensiones de appraisal Smith-Ellsworth, cuyas puntuaciones originales en escala 0-3 se reescalan a 0..1. Cada cabeza es una red secuencial de dos capas lineales con dropout 0,1 y activación tanh intermedia, guardada en el fichero heads.pt.

El fine-tuning se realizó exclusivamente sobre el corpus Appraisal-enISEAR en su variante "writer", derivado del trabajo de Hofmann, Troiano, Sassenberg y Klinger (COLING 2020) sobre teorías de appraisal para clasificación de emociones en texto. La model card indica una semilla fija (seed 13) y un único corpus de entrenamiento, lo que limita la diversidad de dominio. La validación reportada es de 0,732 en el esquema smith-ellsworth-7, combinando Pearson r para las dimensiones puntuadas y macro-F1 para las binarias. No se documentan fases de RLHF ni DPO, algo esperable en un modelo de clasificación.

## Capacidades

- Clasificación multi-etiqueta de seis emociones básicas: anger, disgust, fear, joy, sadness y shame_guilt, con umbrales calibrados en card.json.
- Predicción de siete dimensiones de appraisal Smith-Ellsworth: attention, certainty, effort, pleasant, responsibility, control y circumstance, normalizadas a 0..1.
- Salida numérica continua por dimensión, apta para regresión y ranking, no solo para etiquetado discreto.
- Procesamiento de texto en inglés con truncamiento configurable (la model card usa 256 tokens).
- No soporta tool calling ni function calling: es un encoder de clasificación, no un modelo generativo.
- No dispone de modo de razonamiento, visión, audio ni capacidades agénticas.
- Capacidad multilingüe limitada al inglés, pese a heredar el tokenizador multilingüe de XLM-R.

## Casos de uso

- Análisis de experiencia de cliente: procesar reseñas o tickets en inglés y extraer no solo la emoción dominante sino también dimensiones como control o responsabilidad percibida, útiles para priorizar incidencias.
- Investigación en psicología computacional: sustituir o complementar anotaciones humanas de appraisal en estudios con corpus en inglés, aprovechando las siete dimensiones del esquema Smith-Ellsworth.
- Moderación de contenido sensible: detectar ira, asco o miedo en comentarios y escalar según umbrales configurables definidos en card.json.
- Análisis de narrativas y sueños: tal como muestra el ejemplo de la model card, clasificar relatos breves y obtener un perfil emocional y de appraisal del texto.
- Monitorización de salud mental en foros: identificar señales de vergüenza/culpa o tristeza junto con baja percepción de control, como señal de alerta temprana.
- Enriquecimiento de datasets para entrenamiento: generar etiquetas automáticas de emociones y appraisal sobre grandes volúmenes de texto en inglés para preanotar corpus posteriores.
- Investigación de mercado: analizar opiniones de producto y correlacionar la dimensión "pleasant" con métricas de satisfacción declarada.

## Benchmarks y rendimiento

| Esquema | Métrica | Resultado |
|---|---|---|
| smith-ellsworth-7 | Pearson r (dimensiones puntuadas) + macro-F1 (binarias) | 0,732 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de una tarea de clasificación especializada y no de un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1,1 GB para los 278 millones de parámetros, más el overhead de activaciones (pequeño con batches moderados).
- Cabe holgadamente en GPUs de consumo: RTX 3060, RTX 4060, RTX 4090, así como en CPU para volúmenes moderados.
- GPU recomendadas para alto throughput: A100, H100 o L4 si se procesan millones de textos.
- Opciones de despliegue: transformers (nativo), Hugging Face Text Embeddings Inference (el tag text-embeddings-inference está presente), endpoints compatibles de Hugging Face, y exportación a ONNX o cuantización dinámica para CPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, se espera un throughput de miles de textos por segundo en GPU moderna con batches grandes, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-dims-appraisal-enisear-writer | 278 M | 514 tokens | Emociones + appraisal (7 dims) | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 514 tokens | Representaciones generales | MIT | Hugging Face |
| Modelos EmotionHub de otras variantes (p. ej. reader) | ~278 M | 514 tokens | Emociones + appraisal | CC BY 4.0 | Hugging Face (familia bamnlp) |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada. La comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre un único corpus (Appraisal-enISEAR, variante writer), lo que reduce la generalización a otros dominios y estilos.
- Solo admite inglés; el tokenizador multilingüe no implica capacidad real en otros idiomas.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de calibración deficiente: las puntuaciones 0..1 son estimaciones y pueden no estar bien calibradas fuera del dominio de entrenamiento.
- Los umbrales de las categorías emocionales están fijados en card.json y deben validarse en el dominio de destino antes de usarse en producción.
- Licencia CC BY 4.0: permite uso comercial con atribución; es obligatorio citar los papers del corpus de entrenamiento (Hofmann et al., COLING 2020).
- El modelo requiere cargar las cabezas auxiliares desde heads.pt además del modelo principal; un uso incorrecto de la API puede producir salidas sin sentido.
- Sin datos publicados de sesgos demográficos ni de robustez ante texto adversarial.
- Contexto máximo de 514 tokens: textos largos deben truncarse o dividirse, con pérdida de información.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-dims-appraisal-enisear-writer
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Paper del corpus (Hofmann et al., COLING 2020): https://aclanthology.org/2020.coling-main.11/
- Datasets en formato unificado: https://www.emotionanalysis.de/datasets/#appraisal-enisear@writer
- Portal emotionanalysis.de: https://www.emotionanalysis.de/
