# Juanitotk25/beto-prostata-bs32

## Resumen

beto-prostata-bs32 es un modelo de clasificación de tokens (token classification) especializado en reconocimiento de entidades nombradas (NER) sobre textos del dominio de próstata. Lo desarrolla el usuario Juanitotk25 y se construye mediante fine-tuning del modelo base `dccuchile/bert-base-spanish-wwm-cased`, un BERT en español entrenado con whole word masking y casing. El modelo resuelve la tarea de identificar y etiquetar entidades clínicas o biomédicas en fragmentos de texto en español relacionados con la próstata.

Arquitectura: transformer encoder tipo BERT con 109.276.437 parámetros totales, pesos en formato safetensors y un tamaño de repositorio de 0,4 GB. Es un modelo de propósito específico, no generativo: no produce texto libre, sino etiquetas por token, lo que lo hace adecuado para pipelines de extracción de información estructurada en historiales clínicos, informes urológicos o literatura biomédica.

Su relevancia es acotada: se trata de un artefacto de fine-tuning con cero descargas y cero likes en el momento de la consulta, sin licencia declarada y con información muy limitada sobre el dataset de entrenamiento y el esquema de etiquetas. Resulta útil como ejemplo de adaptación de BETO a un dominio concreto y como base para tareas de NER clínico en español, pero requiere validación adicional antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (base, cased, whole word masking) |
| Parametros totales | 109.276.437 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base BETO admite 512 tokens, dato no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es (español) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `dccuchile/bert-base-spanish-wwm-cased`, un BERT base en español con whole word masking y casing, y se somete a fine-tuning supervisado para token classification con la etiqueta de pipeline `ner`. La model card indica un batch size efectivo de 32, 6 épocas de entrenamiento (con la mejor época en la 5) y una tasa de aprendizaje de 3e-05. No se especifica el número de tokens de entrenamiento, la composición del dataset, el esquema exacto de etiquetas ni si se aplicaron técnicas de regularización adicionales.

No hay información sobre el corpus utilizado más allá de que el dominio es "próstata", ni sobre procesos de RLHF, DPO u otras fases de alineación (no aplicables a un modelo de clasificación). Tampoco se documentan innovaciones técnicas más allá del fine-tuning estándar sobre BETO.

## Capacidades

- Clasificación de tokens y reconocimiento de entidades nombradas (NER) en español.
- Extracción de entidades en textos del dominio de próstata (el esquema concreto de etiquetas no está documentado en la model card).
- Procesamiento de secuencias de entrada propias de un BERT base (hasta 512 tokens según el modelo original, no confirmado explícitamente).
- No soporta generación de texto, tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo thinking, visión, audio ni capacidades multimodales.
- Capacidad multilingüe limitada al español.

## Casos de uso

- Extracción de entidades clínicas en informes urológicos: el modelo puede etiquetar términos relacionados con próstata en historiales electrónicos, facilitando la estructuración de datos para estudios retrospectivos.
- Anonimización asistida de documentos clínicos: combinado con un esquema de etiquetas que incluya datos personales, permitiría localizar menciones sensibles antes de su publicación.
- Indexación semántica de literatura biomédica en español: al extraer entidades de próstata, se pueden construir índices para motores de búsqueda especializados.
- Preprocesamiento para pipelines de NLP clínico: sirve como primer paso de extracción antes de tareas de relación entre entidades o normalización a ontologías (SNOMED, UMLS).
- Análisis de conversaciones o notas de consulta: permite detectar menciones a patologías prostáticas en transcripciones para su clasificación posterior.
- Prototipado e investigación en NER biomédico en español: útil como baseline para comparar con modelos más grandes o con esquemas de etiquetas distintos.
- Filtrado de corpus: puede emplearse para seleccionar documentos relevantes sobre próstata dentro de repositorios más amplios.

## Benchmarks y rendimiento

La model card reporta métricas en test calculadas con seqeval:

| Metrica | Valor |
|---|---|
| Precision | 0.9594 |
| Recall | 0.9686 |
| F1 | 0.9640 |
| Accuracy | 0.9940 |

No se proporcionan comparaciones con otros modelos ni detalles sobre el conjunto de test (tamaño, distribución, esquema de etiquetas), por lo que estos valores deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: en torno a 0,45 GB solo para pesos, más memoria para activaciones y batch; en la práctica, menos de 2 GB en la mayoría de configuraciones.
- En FP16 o cuantización de 8 bits, la huella de pesos baja a aproximadamente 0,22 GB, lo que permite ejecución en GPU de gama baja.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es más que suficiente; también funciona en CPU para cargas moderadas.
- Cabe holgadamente en GPU consumer e incluso en entornos con poca VRAM.
- Opciones de despliegue: Hugging Face Transformers, pipelines de token-classification, ONNX Runtime, así como servidores de inferencia compatibles con modelos BERT (por ejemplo, Text Embeddings Inference o soluciones genéricas basadas en Transformers). No se documenta soporte específico para vLLM o llama.cpp, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| beto-prostata-bs32 | 109.276.437 | no disponible | NER dominio próstata (es) | no disponible | Hugging Face |
| dccuchile/bert-base-spanish-wwm-cased | ~110 M | 512 | Modelo base español (MLM) | no disponible en esta ficha | Hugging Face |
| PlanTL-GOB-ES/bsc-bio-ehr-es | ~110 M (BERT base) | 512 | NER biomédico en español | no disponible en esta ficha | Hugging Face |
| mrm8488/bert-spanish-cased-finetuned-ner | ~110 M | 512 | NER general en español | no disponible en esta ficha | Hugging Face |

La comparación con alternativas biomédicas específicas debe hacerse con cuidado: los modelos de la familia BSC (PlanTL) están entrenados sobre corpus clínicos amplios, mientras que este modelo se limita al dominio de próstata y carece de documentación sobre su dataset.

## Limitaciones y advertencias

- No se declara licencia, lo que impide conocer las restricciones de uso comercial.
- El esquema de etiquetas no está documentado, lo que dificulta su reutilización directa.
- El dataset de entrenamiento no se describe (tamaño, procedencia, posibles sesgos), por lo que el riesgo de sesgos es desconocido.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y negativos en la extracción de entidades.
- El modelo está limitado al español y a un dominio muy concreto (próstata); su generalización a otros dominios clínicos es incierta.
- Las métricas reportadas (F1 0.9640) no vienen acompañadas de información sobre el conjunto de test, por lo que pueden no ser representativas.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni validación externa.
- No apto para generación de texto, agentes ni tareas de razonamiento; es exclusivamente un clasificador de tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Juanitotk25/beto-prostata-bs32
- Modelo base BETO: https://huggingface.co/dccuchile/bert-base-spanish-wwm-cased
