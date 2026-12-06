# Juanitotk25/xlmr-prostata-bs32

## Resumen

xlmr-prostata-bs32 es un modelo de clasificación de tokens (token classification) obtenido mediante fine-tuning de `xlm-roberta-large` para tareas de reconocimiento de entidades nombradas (NER) sobre textos en castellano del dominio de la próstata. Lo desarrolla el usuario Juanitotk25 y se publica en Hugging Face bajo el pipeline `token-classification`, con etiquetas `ner` y `es`. Su propósito es identificar y etiquetar entidades clínicas en documentos médicos relacionados con la próstata, un caso de uso habitual en extracción de información de informes clínicos.

El modelo parte de la arquitectura XLM-RoBERTa en su variante large, con 558.862.357 parámetros totales según los pesos en safetensors, y se ha entrenado durante 6 épocas con un batch size efectivo de 32 y un learning rate de 1,5e-05. El repositorio ocupa 2,3 GB y los pesos están en formato safetensors.

Es relevante para equipos que necesitan un extractor de entidades especializado en un dominio clínico concreto en español, con métricas de test altas (F1 de 0,9603 y accuracy de 0,9930 según seqeval), aunque con un alcance muy acotado al dominio prostático y sin información publicada sobre la composición del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa large) |
| Parametros totales | 558.862.357 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la arquitectura XLM-RoBERTa admite hasta 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es (español) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `xlm-roberta-large`, un transformer encoder multilingüe basado en RoBERTa con tokenizador SentencePiece. La tarea es clasificación de tokens a nivel de entidad (NER), por lo que la cabeza de salida es una capa de clasificación token a token sobre las representaciones del encoder. No se trata de un modelo generativo ni de un modelo MoE.

Según la model card, el entrenamiento usó un batch size efectivo de 32, 6 épocas (la mejor fue la 6) y un learning rate de 1,5e-05. No se especifica el número de tokens de entrenamiento, la composición del dataset, el esquema de etiquetas ni si hubo técnicas adicionales como RLHF o DPO (no aplicables a este tipo de modelo). Tampoco se documenta la estrategia de validación ni el conjunto de datos de origen.

## Capacidades

- Reconocimiento de entidades nombradas (NER) en textos en español del dominio de la próstata.
- Clasificación de tokens a nivel de entidad, adecuada para extracción de información clínica estructurada.
- Especialización de dominio: entrenado específicamente sobre terminología prostática, lo que puede mejorar la precisión frente a modelos NER genéricos en ese subdominio.
- No dispone de generación de texto, razonamiento, código, matemáticas ni visión.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al español según la model card, aunque el backbone XLM-RoBERTa es multilingüe por origen.
- No se documentan capacidades especiales como modo thinking, audio o visión.

## Casos de uso

- Extracción de entidades clínicas en informes de próstata: el modelo etiqueta tokens correspondientes a hallazgos, localizaciones, procedimientos o valores en textos clínicos, permitiendo poblar bases de datos estructuradas a partir de informes en texto libre.
- Anonimización y enmascarado de datos personales en documentación médica: al detectar entidades, puede integrarse en un pipeline previo a la seudonimización de informes urológicos.
- Indexación semántica de historiales clínicos: las entidades extraídas alimentan motores de búsqueda o sistemas de recuperación de información sobre pacientes con patología prostática.
- Codificación asistida de diagnósticos: las entidades detectadas pueden mapearse a códigos CIE-10 o SNOMED en un paso posterior, reduciendo la revisión manual.
- Investigación clínica y farmacovigilancia: extracción de menciones de tratamientos, efectos adversos y procedimientos en corpus de ensayos o notas clínicas del ámbito prostático.
- Preprocesado para modelos generativos: servir como capa de extracción estructurada antes de pasar los datos a un LLM que redacte resúmenes o responda preguntas sobre el historial.
- Control de calidad de datos: detección de entidades mal formadas o inconsistentes en bases de datos clínicas ya digitalizadas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test, evaluados con seqeval:

| Métrica | Valor |
|---|---|
| Precision | 0,9581 |
| Recall | 0,9625 |
| F1 | 0,9603 |
| Accuracy | 0,9930 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,2 GB solo para pesos (558,9 M de parámetros × 4 bytes), más overhead de activaciones y tokenizador; en la práctica, entre 3 y 4 GB.
- En fp16: alrededor de 1,1 GB de pesos, con un consumo total estimado de 2 a 3 GB.
- Cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4090 (24 GB) y en GPUs de gama media con 6-8 GB.
- GPU recomendadas para producción: A10G, L4, A100 o H100 para lotes grandes y alta concurrencia; también es viable en CPU para volúmenes moderados.
- Opciones de despliegue: Hugging Face Transformers, Text Embeddings Inference (TEI) no aplica por ser token classification, vLLM no soporta este pipeline de forma nativa, por lo que se recomienda Transformers con `pipeline("token-classification")`, TorchServe o FastAPI con batching dinámico.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xlmr-prostata-bs32 | 558,9 M | no disponible | NER dominio próstata (es) | no disponible | Hugging Face |
| xlm-roberta-large (base) | 558,9 M | 512 tokens | NER genérico multilingüe | MIT | Hugging Face |
| PlanTL-GOB-ES/bsc-bio-ehr-es | ~110 M | 512 tokens | NER clínico en español | Apache 2.0 | Hugging Face |
| PlanTL-GOB-ES/roberta-base-bne | ~125 M | 512 tokens | NER general en español | Apache 2.0 | Hugging Face |

La comparativa con modelos clínicos específicos en español es limitada porque no se dispone de resultados de benchmarks del modelo evaluado frente a ellos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en el dominio de la próstata; su rendimiento fuera de ese subdominio probablemente se degrade de forma significativa.
- No se documenta la composición del dataset de entrenamiento, lo que impide evaluar sesgos de muestreo, representatividad demográfica o posibles fugas de datos.
- Riesgo de alucinación de entidades: como todo modelo NER, puede etiquetar tokens que no son entidades o perder entidades poco frecuentes.
- Las métricas de test (F1 0,9603) proceden de la model card del autor y no han sido verificadas de forma independiente; además, no se especifica el tamaño ni la procedencia del conjunto de test.
- La licencia no está disponible, lo que impide confirmar si se permite uso comercial; es un bloqueo potencial para producción.
- El modelo solo declara soporte para español; su uso en otros idiomas no está validado.
- No se documenta la longitud de contexto efectiva ni el esquema de etiquetas (BIO, BILUO u otro), lo que complica la integración directa en pipelines existentes.
- El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria ni mantenimiento conocido.
- En producción, conviene validar el modelo con datos propios del centro o institución antes de desplegarlo, dado el carácter sensible del dominio clínico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Juanitotk25/xlmr-prostata-bs32
- Modelo base XLM-RoBERTa large: https://huggingface.co/FacebookAI/xlm-roberta-large
- Documentación de seqeval: https://github.com/chakki-works/seqeval
- Documentación de token classification en Transformers: https://huggingface.co/docs/transformers/tasks/token_classification
