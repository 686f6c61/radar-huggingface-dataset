# bamnlp/emotionhub-xlmr-base-dims-contarga-reader

## Resumen

ContArgA (reader) es un modelo de clasificación de texto derivado de FacebookAI/xlm-roberta-base, publicado por el grupo bamnlp y vinculado al ecosistema emotionanalysis.de. Su función es predecir, a partir de un texto en inglés, ocho categorías emocionales (anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust) y quince dimensiones de appraisal del esquema ContArgA-15, que modelan cómo un lector evalúa un argumento o una situación (súbita, familiar, agradable, consecuencial, etc.).

Técnicamente es un XLM-RoBERTa base (278 millones de parámetros) con la cabeza de clasificación estándar de `transformers` más un conjunto de cabezas auxiliares (`heads.pt`) que se aplican sobre el último estado oculto del primer token. Todas las salidas se mapean a un rango 0..1 mediante sigmoide, y las categorías emocionales requieren umbrales específicos definidos en `card.json`.

Su relevancia es acotada: se trata de un modelo de investigación entrenado sobre un único corpus (ContArgA, LREC 2026) y con un rendimiento de validación bajo (Pearson r / macro-F1 agregado de 0,217), lo que lo sitúa como una pieza exploratoria dentro de un marco de análisis emocional más amplio, no como un clasificador listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabezas de clasificación múltiple |
| Parámetros totales | 278.049.800 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite de XLM-RoBERTa); el ejemplo de uso trunca a 256 |
| Tipos de cuantización | no disponible (pesos safetensors en fp32/fp16; compatible con cuantización estándar de transformers) |
| Idiomas soportados | en (inglés) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (modelo) + `heads.pt` (cabezas auxiliares, PyTorch) |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder de XLM-RoBERTa base y añade dos tipos de salida. Por un lado, una cabeza de clasificación multi-etiqueta estándar (`AutoModelForSequenceClassification`) para las ocho categorías emocionales, con sigmoide por logit y umbrales por clase almacenados en `card.json`. Por otro, un conjunto de cabezas auxiliares independientes, una por tarea de appraisal, cada una implementada como `Dropout(0.1) → Linear(hidden, hidden) → Tanh → Dropout(0.1) → Linear(hidden, n_dims)`, que operan sobre el último estado oculto del primer token.

El entrenamiento se realizó sobre el corpus ContArgA (Greschner, Weber y Klinger, 2026), un único corpus anotado con el esquema ContArgA-15, con semilla 13. Las quince dimensiones de appraisal se reescalan de la escala original 1–5 a 0..1. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO (no aplicable en un encoder de clasificación). La puntuación de validación reportada es de 0,217 combinando Pearson r para dimensiones valoradas y macro-F1 para las binarias.

## Capacidades

- Clasificación multi-etiqueta de ocho emociones: anger, disgust, fear, joy, sadness, surprise, shame_guilt y trust, con umbrales por clase.
- Predicción de quince dimensiones de appraisal ContArgA-15: suddenness, suppression, familiarity, pleasantness, unpleasantness, consequencial_importance, positive_consequentiality, negative_consequentiality, consequence_manageability, internal_check, external_check, response_urgency, cognitive_effort, argument_internal_check y argument_external_check.
- Salidas continuas normalizadas en 0..1 para todas las dimensiones.
- Procesamiento de texto en inglés con truncado a 256 tokens en el ejemplo oficial (máximo arquitectónico de 512).
- Integración con `transformers` y con Text Embeddings Inference (tag `text-embeddings-inference`, `endpoints_compatible`).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Análisis de opiniones y reseñas: clasificar reseñas en inglés en las ocho emociones básicas para segmentar la respuesta de atención al cliente según el tono emocional detectado.
- Investigación en psicología y lingüística computacional: obtener las quince dimensiones de appraisal sobre corpus argumentativos para estudiar cómo la evaluación cognitiva de un argumento correlaciona con su aceptación.
- Moderación de contenido sensible: usar las dimensiones de valencia (pleasantness, unpleasantness) y urgencia de respuesta como señales auxiliares para priorizar revisiones humanas.
- Detección de argumentación persuasiva: combinar `argument_internal_check` y `argument_external_check` con las emociones trust y surprise para identificar pasajes con alta carga persuasiva.
- Análisis de narrativas y sueños: tal como muestra el ejemplo de la model card, procesar relatos breves (sueños, anécdotas) para extraer el perfil emocional y de appraisal del lector.
- Enriquecimiento de datasets: generar etiquetas emocionales y de appraisal a escala sobre textos en inglés para preanotar corpus antes de una revisión humana.
- Filtrado previo en pipelines de RRHH o soporte: detectar urgencia y carga emocional negativa en tickets en inglés para enrutarlos a agentes especializados.

## Benchmarks y rendimiento

| Métrica | Esquema | Valor |
|---|---|---|
| Pearson r (dimensiones valoradas) / macro-F1 (binarias) | contarga-15 | 0,217 |

No se han publicado resultados de benchmarks adicionales (MMLU, GLUE, etc.) en la información disponible. El valor 0,217 corresponde a la validación reportada por el autor y es bajo en términos absolutos, lo que debe tenerse en cuenta al interpretar las predicciones.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en fp32 (278 M parámetros) y unos 0,6 GB en fp16; con cuantización de 8 bits se reduce a unos 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090, A100 o H100 son sobradas para este tamaño.
- Cabe holgadamente en GPU de consumo, incluidas GTX 1650, RTX 3050 y superiores, e incluso en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` (con carga manual de `heads.pt`), Text Embeddings Inference (compatible con endpoints), y servidores de inferencia estándar de Hugging Face. No se documenta soporte nativo en vLLM, llama.cpp u Ollama para este modelo de clasificación.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-dims-contarga-reader | 278 M | 512 | Emociones + appraisal ContArgA-15 (en) | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 | Modelo base multilingüe (100 idiomas) | MIT | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | ~82 M | 512 | Clasificación de 7 emociones (en) | Apache 2.0 | Hugging Face |
| SamLowe/roberta-base-go_emotions | ~125 M | 512 | 28 emociones GoEmotions (en) | MIT | Hugging Face |

Frente a los clasificadores emocionales generalistas, este modelo añade las dimensiones de appraisal, pero con un rendimiento de validación notablemente inferior y un alcance limitado al inglés y a un único corpus. Para tareas de emoción pura en inglés, las alternativas basadas en RoBERTa/DistilRoBERTa ofrecen mayor cobertura y licencias más permisivas.

## Limitaciones y advertencias

- Rendimiento de validación bajo (0,217 agregado), lo que implica una fiabilidad limitada de las predicciones, especialmente en las dimensiones de appraisal.
- Entrenado sobre un único corpus (ContArgA), con riesgo de sobreajuste al dominio y al estilo de anotación de ese corpus.
- Solo soporta inglés; no se garantiza un comportamiento correcto en otros idiomas pese a la base multilingüe XLM-RoBERTa.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de falsos positivos y negativos en la clasificación, con umbrales que deben calibrarse por caso de uso.
- Los sesgos del corpus de entrenamiento (anotadores, temática argumentativa) se heredan en las predicciones.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero exige citar los papers del corpus de entrenamiento (Greschner, Weber y Klinger, 2026).
- Requiere cargar manualmente `heads.pt` y `card.json` además del modelo base; no es un pipeline de clasificación estándar de un solo paso.
- No dispone de documentación sobre calibración, ni de métricas por dimensión, lo que dificulta su uso directo en producción sin validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-dims-contarga-reader
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Plataforma emotionanalysis.de: https://emotionanalysis.de
- Referencia del corpus: Greschner, Weber y Klinger (2026), "Trust Me, I Can Convince You: The Contextualized Argument Appraisal Framework and the ContArgA Corpus", LREC.
