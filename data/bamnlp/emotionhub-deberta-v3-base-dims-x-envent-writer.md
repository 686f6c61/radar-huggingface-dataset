# bamnlp/emotionhub-deberta-v3-base-dims-x-envent-writer

## Resumen

El modelo `bamnlp/emotionhub-deberta-v3-base-dims-x-envent-writer` es un clasificador de texto especializado en el análisis de emociones y dimensiones de appraisal (valoración cognitiva de eventos), desarrollado por el grupo bamnlp y distribuido a través de Hugging Face. Se construye mediante fine-tuning del modelo base `microsoft/deberta-v3-base`, un transformer encoder de 184 millones de parámetros, sobre el corpus x-enVENT (writer), un conjunto de descripciones de eventos anotadas con emociones específicas del experimentador y valoraciones cognitivas.

El modelo resuelve una tarea de clasificación multi-etiqueta y regresión multi-dimensional: por un lado predice nueve categorías emocionales (anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none) mediante sigmoid y umbrales definidos en `card.json`; por otro, estima 22 dimensiones de appraisal (suddenness, familiarity, pleasantness, goal_relevance, control, etc.) en el rango 0..1, mapeadas desde la escala original 1-5.

Es relevante para investigadores en psicología computacional y NLP afectivo que necesiten un modelo ligero, entrenado sobre un único corpus, con arquitectura DeBERTa-v3 y licencia permisiva CC BY 4.0. Su tamaño reducido (0.4 GB) permite despliegue en hardware modesto, y su diseño de cabezas de salida separadas sobre el primer token del último estado oculto lo hace fácilmente extensible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base, atención disentangled con contenido y posición) |
| Parametros totales | 184.429.065 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo usa truncation a 256 tokens; DeBERTa-v3-base soporta hasta 512) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantización posible vía transformers/onnx, no documentada) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (modelo) + heads.pt (cabezas de salida) + card.json (umbrales y dimensiones) |

## Arquitectura y entrenamiento

El modelo se basa en DeBERTa-v3-base de Microsoft, un transformer encoder que introduce atención disentangled (vectores de contenido y posición separados) y un mecanismo de atención con posición relativa mejorado respecto a DeBERTa original. Sobre la representación del primer token del último estado oculto se aplican cabezas de salida independientes: una para las categorías emocionales (sigmoid + umbrales) y otra para las 22 dimensiones de appraisal (regresión con sigmoid, salida en 0..1). Cada cabeza es una red secuencial pequeña (Dropout 0.1, Linear, Tanh, Dropout 0.1, Linear) almacenada en `heads.pt`.

El entrenamiento se realizó sobre el corpus x-enVENT (writer), descrito en Troiano, Oberländer, Wegge y Klinger (2022), con semilla 13. El corpus contiene descripciones de eventos con anotaciones de emoción y appraisal específicas del experimentador. La puntuación de validación reportada es 0.605 (Pearson r para dimensiones valoradas y macro-F1 para las de sí/no) bajo el esquema x-envent-22. No se documentan detalles sobre número de tokens de entrenamiento, composición del dataset más allá del corpus citado, ni uso de RLHF/DPO (no aplicable en un clasificador).

## Capacidades

- Clasificación multi-etiqueta de emociones en inglés: anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none.
- Predicción de 22 dimensiones de appraisal (x-envent-22) en rango 0..1: suddenness, familiarity, pleasantness, understand, goal_relevance, self_responsibility, other_responsibility, situational_responsibility, effort, exert, attend, consider, outcome_probability, expectation_discrepancy, goal_conduciveness, urgency, self_control, other_control, situational_control, adjustment_check, internal_check, external_check.
- Procesamiento de texto corto y medio (el ejemplo trunca a 256 tokens).
- Integración con la librería transformers mediante `AutoModelForSequenceClassification` y `AutoTokenizer`.
- Compatible con text-embeddings-inference y endpoints de Hugging Face (tags `text-embeddings-inference`, `endpoints_compatible`).
- No soporta tool calling, agentes, visión, audio ni generación de texto: es un encoder de clasificación.

## Casos de uso

- Análisis de sentimiento emocional fino en redes sociales: el modelo permite etiquetar publicaciones con categorías emocionales y dimensiones de appraisal, útil para estudios de opinión o monitorización de bienestar.
- Investigación en psicología computacional: permite replicar o extender estudios sobre appraisal emocional usando las 22 dimensiones en 0..1 como variables continuas.
- Detección de emociones en narrativas y descripciones de eventos: adecuado para corpus de diarios, testimonios o relatos donde el appraisal (control, responsabilidad, urgencia) aporta matices.
- Filtrado y moderación de contenido: la detección de shame_guilt, fear o anger puede alimentar sistemas de alerta en comunidades online.
- Anotación asistida de datasets: el modelo puede pre-anotar emociones y appraisals para revisión humana, reduciendo coste en proyectos de etiquetado.
- Análisis de experiencia de usuario: evaluación de reacciones emocionales en encuestas abiertas o feedback textual de productos.
- Investigación de mercado: clasificación de reseñas por dimensiones emocionales y cognitivas para segmentar opiniones.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validación (Pearson r dimensiones valoradas, macro-F1 sí/no) | 0.605 |
| Esquema | x-envent-22 |

No se han publicado resultados de benchmarks adicionales (MMLU, GLUE, etc.) en la información disponible. El único dato de rendimiento es la puntuación de validación de 0.605 reportada en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0.7-0.8 GB (184M parámetros × 4 bytes + overhead).
- VRAM estimada en fp16/bf16: aproximadamente 0.4 GB.
- Cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4060, GTX 1660, etc.) e incluso en CPU para lotes pequeños.
- GPU recomendadas para alto throughput: A100, H100, L4, T4; para desarrollo: RTX 4090 o RTX 3090.
- Opciones de despliegue: transformers (nativo), text-embeddings-inference, endpoints de Hugging Face, ONNX Runtime y TorchScript mediante exportación.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU (cientos de textos por segundo en lote), pero no se documenta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-dims-x-envent-writer | 184M | No disponible (ejemplo 256) | Emoción + appraisal multi-etiqueta/regresión | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | 184M | 512 | Modelo base (no clasificador emocional) | MIT | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | ~82M | 512 | Clasificación de emociones (7 clases) | MIT | Hugging Face |
| bhadresh-savani/bert-base-uncased-emotion | ~110M | 512 | Clasificación de emociones (6 clases) | Apache 2.0 | Hugging Face |

El modelo de bamnlp se distingue por incluir dimensiones de appraisal además de categorías emocionales, algo que los clasificadores emocionales estándar no ofrecen. Frente a alternativas como DistilRoBERTa o BERT-base, su licencia CC BY 4.0 es más restrictiva que MIT o Apache 2.0 en cuanto a atribución, pero permite uso comercial con citación.

## Limitaciones y advertencias

- Entrenado sobre un único corpus (x-enVENT writer), lo que limita la generalización a otros dominios o estilos de texto.
- Solo soporta inglés; no hay capacidades multilingües.
- La puntuación de validación de 0.605 indica un rendimiento moderado; los umbrales de emoción deben calibrarse según el caso de uso.
- Riesgo de alucinación no aplicable (no genera texto), pero sí de falsos positivos/negativos en clasificación.
- Sesgos potenciales derivados del corpus de entrenamiento (descripciones de eventos de un contexto académico específico).
- Licencia CC BY 4.0: requiere atribución y citación de los papers del corpus (Troiano et al., 2022) y del modelo.
- El uso de `heads.pt` requiere cargar manualmente las cabezas de salida; no están integradas en `AutoModelForSequenceClassification` de forma nativa.
- No apto para generación, razonamiento multi-paso, tool calling ni tareas multimodales.

## Enlaces

- Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-dims-x-envent-writer
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Paper del corpus x-enVENT: https://aclanthology.org/2022.lrec-1.146/
- Datos del corpus (formato unificado): https://www.emotionanalysis.de/datasets/#x-envent@writer
- Sitio del proyecto emotionanalysis.de: https://www.emotionanalysis.de/
