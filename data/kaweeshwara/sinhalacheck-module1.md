# Kaweeshwara/sinhalacheck-module1

## Resumen

SinhalaCheck-module1 es un clasificador binario de credibilidad de noticias en cingalés, desarrollado por Kaweeshwara P.D.S. (IT22331304) en el marco del proyecto de investigación de fin de grado SinhalaCheck (R26-IT-158) del SLIIT. El modelo parte de sentence-transformers/LaBSE, un encoder multilingüe de 470,9 millones de parámetros, y se afina para la tarea de clasificación de texto con dos etiquetas: CREDIBLE (1) y NOT_CREDIBLE (0).

El problema que aborda es la desinformación en cingalés, un idioma con escasos recursos computacionales y poca cobertura en herramientas de verificación automática. El modelo se entrena sobre el LIRNEasia Sinhala Misinformation Corpus, compuesto por 3.000 documentos periodísticos, y se presenta como una alternativa a clasificadores clásicos como TF-IDF con SVM y a modelos específicos del idioma como SinBERT-large.

La relevancia actual del modelo es doble: por un lado, demuestra que un encoder multilingüe preentrenado como LaBSE puede transferirse con éxito a una tarea de clasificación de credibilidad en un idioma de bajos recursos; por otro, publica bajo licencia Apache 2.0, lo que facilita su reutilización en sistemas de moderación y verificación periodística. El modelo tiene un uso muy específico y un alcance limitado: clasifica el estilo de escritura, no la veracidad factual.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT), fine-tune de sentence-transformers/LaBSE |
| Parámetros totales | 470.928.386 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (máximo; los artículos más largos se truncan) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | cingalés (si); el modelo base LaBSE es multilingüe, pero el fine-tune está orientado a cingalés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer tipo BERT heredado de LaBSE (Language-agnostic BERT Sentence Embedding), con 470,9 millones de parámetros y una cabeza de clasificación binaria añadida para la tarea de credibilidad. LaBSE fue preentrenado con objetivos de modelado de lenguaje enmascarado y traducción, lo que le proporciona representaciones multilingües alineadas; el fine-tune adapta esas representaciones al dominio periodístico cingalés.

El entrenamiento se realizó sobre el LIRNEasia Sinhala Misinformation Corpus, con 3.000 documentos distribuidos en dos clases: 1.003 marcados como CREDIBLE y 1.997 como NOT_CREDIBLE (que agrupa las categorías UNCERTAIN, PARTIAL y FALSE). La evaluación se llevó a cabo mediante validación cruzada de 5 pliegues sobre el total de 3.000 documentos. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset más allá de los recuentos por clase, ni si se aplicaron técnicas de RLHF o DPO; por el tipo de tarea, se trata de un ajuste supervisado clásico con entropía cruzada.

## Capacidades

- Clasificación binaria de credibilidad de texto periodístico en cingalés: devuelve CREDIBLE (1) o NOT_CREDIBLE (0).
- Procesamiento de documentos de hasta 512 tokens; los textos más largos se truncan.
- Especialización en el dominio de noticias y desinformación en cingalés.
- No soporta tool calling ni function calling: es un modelo de clasificación, no un generador de texto.
- No dispone de modo de razonamiento multi-paso ni capacidades de agente.
- No tiene capacidades multimodales (visión, audio) ni generación de texto libre.
- Capacidad multilingüe limitada: aunque el modelo base LaBSE es multilingüe, el fine-tune está entrenado únicamente con datos en cingalés.

## Casos de uso

- Moderación de contenidos en plataformas de noticias en cingalés: el modelo puede puntuar automáticamente artículos y priorizar la revisión humana de aquellos clasificados como NOT_CREDIBLE, reduciendo la carga de los equipos de moderación.
- Verificación asistida en redacciones periodísticas: integrado en el flujo de publicación, actúa como una señal adicional que alerta al editor sobre textos con patrones lingüísticos asociados a desinformación.
- Investigación sobre desinformación en idiomas de bajos recursos: sirve como línea base reproducible (Apache 2.0) para comparar nuevas técnicas de clasificación en cingalés.
- Filtrado previo en agregadores de noticias: al procesar lotes de artículos de hasta 512 tokens, permite descartar o marcar candidatos antes de un análisis más costoso con modelos generativos.
- Monitorización de campañas de desinformación: desplegado sobre un flujo continuo de publicaciones, permite agregar estadísticas de credibilidad por medio o por período temporal.
- Enseñanza y demostración de NLP en cingalés: el modelo y su model card documentan un pipeline completo (corpus, métricas, comparación con baselines) útil para cursos y talleres de procesamiento del lenguaje natural.

## Benchmarks y rendimiento

Resultados publicados en la model card (validación cruzada de 5 pliegues, n = 3.000):

| Métrica / comparación | Resultado |
|---|---|
| Macro-F1 | 0,753 ± 0,013 |
| Accuracy | 0,777 |
| Mejora frente a TF-IDF + SVM | +0,058 macro-F1 (IC 95 %: 0,040–0,076, bootstrap emparejado) |
| Mejora frente a SinBERT-large | +0,044 macro-F1 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, lo cual es esperable dado que se trata de un clasificador especializado y no de un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,9 GB solo para los pesos (470,9 M de parámetros × 4 bytes), más el overhead de activaciones y del tokenizador; en la práctica, entre 2 y 3 GB.
- En fp16/bf16, los pesos ocupan alrededor de 0,95 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, etc.).
- GPU recomendadas para producción con alto throughput: A100, H100 o L4; para desarrollo y lotes pequeños, RTX 4090 o RTX 3090 son más que suficientes.
- Cabe en CPU para inferencia por lotes de tamaño moderado, aunque con mayor latencia.
- Opciones de despliegue: transformers con PyTorch, Text Embeddings Inference (TEI) para servir clasificadores, ONNX Runtime y pipelines de Hugging Face. No se dispone de pesos GGUF publicados, por lo que llama.cpp u Ollama requerirían una conversión previa.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SinhalaCheck-module1 | 470,9 M | 512 tokens | Clasificación de credibilidad en cingalés | Apache 2.0 | Hugging Face |
| SinBERT-large | no disponible | no disponible | Modelo de lenguaje en cingalés | no disponible | no disponible |
| TF-IDF + SVM (baseline) | no aplica | no aplica | Clasificación de texto | no aplica | Implementación propia |
| LaBSE (modelo base) | 470,9 M | 512 tokens | Embeddings multilingües | Apache 2.0 | Hugging Face |

La comparación se limita a los baselines citados en la model card; no se dispone de datos de rendimiento de SinBERT-large más allá de la diferencia de macro-F1 reportada (+0,044 a favor de SinhalaCheck-module1).

## Limitaciones y advertencias

- El modelo evalúa la credibilidad del estilo de escritura, no la veracidad factual de los hechos: un texto puede clasificarse como CREDIBLE sin ser cierto.
- Rendimiento débil en la separación entre FALSE y UNCERTAIN, debido a que solo hay 110 ejemplos de esas categorías en el corpus de entrenamiento.
- Límite estricto de 512 tokens: los artículos más largos se truncan, lo que puede eliminar información relevante para la clasificación.
- Entrenado exclusivamente con datos en cingalés; no se garantiza su comportamiento en otros idiomas aunque el modelo base sea multilingüe.
- Riesgo de sesgo derivado de la distribución del corpus (1.003 CREDIBLE frente a 1.997 NOT_CREDIBLE) y de las fuentes periodísticas concretas de LIRNEasia.
- Posible sobreajuste al dominio y al estilo de las publicaciones del corpus; el rendimiento en medios no representados puede degradarse.
- Licencia Apache 2.0: permite uso comercial y modificación, pero no se ofrece ninguna garantía sobre la exactitud de las clasificaciones.
- No debe usarse como único criterio para etiquetar contenidos como desinformación en producción; se recomienda combinarlo con revisión humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kaweeshwara/sinhalacheck-module1
- Modelo base LaBSE: https://huggingface.co/sentence-transformers/LaBSE
- LIRNEasia (fuente del corpus): https://lirneasia.net/
- SLIIT (institución del autor): https://www.sliit.lk/
