# kathembo-tsongo/afroxlmr-swahili-sentiment

## Resumen

afroxlmr-swahili-sentiment (también llamado "Hisia") es un clasificador de sentimiento en suajili (kiswahili) desarrollado por Kathembo Tsongo Dieudonne en el marco del NLP Mini Project 2026 de la Strathmore University. Se trata de un fine-tuning completo de AfroXLMR-base, un modelo multilingüe basado en XLM-RoBERTa adaptado a lenguas africanas mediante fine-tuning adaptativo multilingüe (Alabi et al., 2022), sobre el subconjunto de suajili del corpus AfriSenti (SemEval-2023 Task 12).

El modelo resuelve una tarea de clasificación de texto en tres clases (negativo, neutro, positivo) sobre publicaciones de redes sociales en suajili. Con 278 millones de parámetros y una ventana de contexto heredada de XLM-RoBERTa (512 tokens), está pensado para análisis de opinión en textos cortos de Twitter, un caso de uso relevante para el procesamiento de lenguas africanas de bajos recursos, donde los modelos multilingües genéricos suelen rendir peor que los adaptados específicamente al dominio lingüístico.

Es relevante ahora porque demuestra que un fine-tuning ligero (12 minutos en una T4 de Colab) sobre un backbone adaptado a lenguas africanas supera a alternativas como XLM-R base o TF-IDF + regresión logística en el conjunto de test de AfriSenti suajili, con una licencia permisiva CC BY 4.0 que facilita su reutilización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa) con cabeza de clasificación de 3 clases |
| Parametros totales | 278.045.955 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens (heredada de XLM-RoBERTa; no especificada en la model card) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantización estándar de transformers) |
| Idiomas soportados | Suajili (sw / kiswahili) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de AfroXLMR-base, un encoder transformer multilingüe derivado de XLM-RoBERTa-base que ha pasado por un proceso de fine-tuning adaptativo multilingüe sobre corpus de lenguas africanas. Sobre ese backbone se añade una cabeza de clasificación de tres clases y se realiza un fine-tuning completo con pérdida de entropía cruzada estándar (sin ponderación de clases).

El entrenamiento utilizó el subconjunto de suajili de AfriSenti (tuits anotados, licencia CC BY 4.0) con los splits oficiales tras eliminar duplicados y solapamientos entre train y test: 1.797 ejemplos de entrenamiento, 453 de validación y 748 de test. La distribución de etiquetas está desbalanceada: aproximadamente 59 % neutro, 30 % positivo y 11 % negativo. Se empleó AdamW con learning rate 2e-5, warm-up lineal del 10 %, batch size 16, precisión fp16, hasta 6 épocas con early stopping (paciencia 2) sobre macro-F1 de validación, semilla 42. La mejor época fue la 5 y el entrenamiento completo duró unos 12 minutos en una GPU T4 de Google Colab.

## Capacidades

- Clasificación de sentimiento en suajili en tres clases: negativo, neutro y positivo.
- Procesamiento de texto corto de redes sociales (tuits), con preprocesado recomendado para eliminar URL y menciones.
- Inferencia mediante la librería `transformers` con el pipeline `text-classification`.
- Compatibilidad con Text Embeddings Inference (TEI) y endpoints compatibles según los tags del repositorio.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades multimodales: es un clasificador discriminativo.

## Casos de uso

- Monitorización de opinión en redes sociales en suajili: el modelo clasifica tuits en negativo, neutro o positivo, permitiendo agregar tendencias de sentimiento sobre cuentas, temas o regiones de habla suajili (Kenia, Tanzania, Uganda) con un coste computacional bajo.
- Análisis de atención al cliente en canales sociales: se puede integrar en un pipeline que recoja menciones a una marca y marque automáticamente las negativas para revisión humana, aprovechando que el modelo está entrenado específicamente sobre texto informal de Twitter.
- Investigación en NLP para lenguas africanas: sirve como línea base reproducible (semilla fija, hiperparámetros documentados) para comparar técnicas de adaptación lingüística frente a XLM-R base o enfoques clásicos como TF-IDF.
- Filtrado previo en sistemas de encuestas o feedback: clasificar respuestas abiertas cortas en suajili para enrutar quejas, comentarios neutros o elogios hacia colas de procesamiento distintas.
- Detección temprana de crisis o quejas por servicios públicos: el modelo identifica tuits negativos sobre cortes de electricidad, agua u otros servicios, como ilustra el ejemplo de la model card ("Umeme umekatika tena leo, hii ni aibu kubwa").
- Anotación asistida para construcción de datasets: preetiquetar grandes volúmenes de tuits en suajili antes de una revisión humana, reduciendo el coste de anotación manual en proyectos de investigación lingüística.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de test de AfriSenti suajili (748 tuits), no verificados de forma independiente:

| Modelo | Accuracy | Weighted F1 | Macro F1 | F1 negativo | F1 neutro | F1 positivo |
|---|---|---|---|---|---|---|
| Clase mayoritaria | 0.594 | 0.442 | 0.248 | 0.000 | 0.745 | 0.000 |
| TF-IDF + regresión logística | 0.575 | 0.568 | 0.475 | 0.295 | 0.673 | 0.458 |
| XLM-R base, pérdida ponderada | 0.541 | 0.549 | 0.519 | 0.469 | 0.589 | 0.497 |
| AfroXLMR base, pérdida ponderada | 0.519 | 0.522 | 0.511 | 0.486 | 0.532 | 0.517 |
| XLM-R base, pérdida estándar | 0.592 | 0.442 | 0.248 | 0.000 | 0.745 | 0.000 |
| **Este modelo** (AfroXLMR base, pérdida estándar) | **0.616** | **0.612** | **0.566** | **0.534** | 0.702 | 0.461 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB para los pesos (278 M de parámetros); en fp16 unos 0,55 GB. Con overhead de activaciones y batch pequeño, cabe holgadamente en menos de 2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna sirve (RTX 3060, RTX 4090, T4); también funciona en CPU para volúmenes moderados de inferencia.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 4 GB o más de VRAM, e incluso en CPU.
- Opciones de despliegue: `transformers` (pipeline de text-classification), Text Embeddings Inference (TEI), endpoints compatibles de Hugging Face. No hay pesos GGUF publicados, aunque es convertible a ONNX o cuantizable con las herramientas estándar.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El entrenamiento completo (6 épocas sobre 1.797 ejemplos) tardó unos 12 minutos en una T4, lo que da una idea del bajo coste computacional del modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro F1 (AfriSenti sw) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| afroxlmr-swahili-sentiment | 278 M | 512 tokens | 0.566 | CC BY 4.0 | Hugging Face |
| XLM-R base (fine-tuned, pérdida estándar) | ~278 M | 512 tokens | 0.248 | MIT (base) | Hugging Face |
| XLM-R base (fine-tuned, pérdida ponderada) | ~278 M | 512 tokens | 0.519 | MIT (base) | Hugging Face |
| AfroXLMR base (fine-tuned, pérdida ponderada) | ~278 M | 512 tokens | 0.511 | CC BY 4.0 (base) | Hugging Face |
| TF-IDF + regresión logística | No aplica | No aplica | 0.475 | No aplica | Implementación propia |

La comparativa se limita a las variantes evaluadas por el propio autor en la model card; no se dispone de datos de otros clasificadores de sentimiento en suajili publicados en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre tuits; no se ha medido su rendimiento en SMS, documentos largos ni texto keniano con abundante *Sheng*.
- Las noticias neutras sobre eventos negativos (delitos, accidentes, penalidades) se predicen a menudo como negativas.
- El sarcasmo y el sentimiento mixto siguen siendo difíciles de clasificar correctamente.
- Los resultados provienen de una única ejecución de entrenamiento (una semilla) sobre un conjunto pequeño; es esperable una variación de algunos puntos porcentuales.
- El conjunto de datos está desbalanceado (11 % negativo), lo que afecta al F1 de la clase negativa y a la calibración de las predicciones.
- Licencia CC BY 4.0: permite uso comercial con atribución; es necesario citar al autor y respetar los términos de la licencia.
- El modelo no ha sido verificado de forma independiente (métricas marcadas como `verified: false` en el model-index).
- Es un clasificador de dominio específico (sentimiento en tuits en suajili); no debe usarse como modelo generativo ni para tareas fuera de su ámbito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kathembo-tsongo/afroxlmr-swahili-sentiment
- Modelo base: https://huggingface.co/Davlan/afro-xlmr-base
- Código del proyecto: https://github.com/kathembo-tsongo/kiswahili-sentiment
- Dataset AfriSenti / SemEval-2023 Task 12: https://github.com/afrisenti-semeval/afrisent-semeval-2023
- Paper AfroXLMR (Alabi et al., COLING 2022): Adapting Pre-trained Language Models to African Languages via Multilingual Adaptive Fine-Tuning
- Paper AfriSenti (Muhammad et al., EMNLP 2023): AfriSenti: A Twitter Sentiment Analysis Benchmark for African Languages
