# bamnlp/emotionhub-deberta-v3-base-x-envent-writer

## Resumen

x-enVENT (writer) es un clasificador de emociones multi-etiqueta en inglés desarrollado por BamNLP (Universidad de Bamberg) y publicado dentro del ecosistema emotionanalysis.de. Se trata de un ajuste fino de `microsoft/deberta-v3-base` (184 millones de parámetros) que asigna a un texto una probabilidad independiente para cada una de ocho emociones (anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust) más una etiqueta `none`, mediante una activación sigmoide sobre los logits en lugar de un softmax exclusivo.

El modelo resuelve el problema del reconocimiento de emociones en descripciones de eventos desde la perspectiva del experimentador, un caso especialmente relevante para análisis de narrativas, periodismo y estudios computacionales del afecto, donde un mismo evento puede evocar emociones simultáneas y no excluyentes. Frente a clasificadores de emoción de etiqueta única, el enfoque multi-etiqueta con umbrales calibrados por clase permite capturar esa ambigüedad de forma explícita.

Es relevante ahora porque forma parte de una familia de clasificadores especializados por corpus (emotionhub) que comparten arquitectura y convenciones de inferencia, lo que facilita integrarlos en pipelines de análisis emocional a escala. Su licencia CC BY 4.0 y su tamaño contenido lo hacen desplegable en infraestructura modesta, aunque su adopción pública es todavía muy incipiente (7 descargas y 0 likes en el momento de la consulta).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v2, ajuste fino de `microsoft/deberta-v3-base`) |
| Parámetros totales | 184.429.065 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite de DeBERTa-v3; el ejemplo de la model card trunca a 256) |
| Tipos de cuantización | pesos publicados en float16; cuantización adicional no documentada (compatible con cuantizaciones estándar de transformers/ONNX no verificadas) |
| Idiomas soportados | en (inglés) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Tarea | clasificación de texto multi-etiqueta (9 etiquetas) |
| Etiquetas | anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none |
| Umbrales calibrados | anger 0.80, disgust 0.50, fear 0.65, joy 0.85, sadness 0.50, surprise 0.50, shame_guilt 0.55, trust 0.50, none 0.40 |
| Macro-F1 (validación) | 0.674 |
| Tamaño del repositorio | 0.4 GB |

## Arquitectura y entrenamiento

El modelo es un encoder transformer DeBERTa-v2 en su variante base, ajustado para clasificación de secuencias con una cabeza de 9 salidas. DeBERTa introduce atención disentada (contenido y posición tratados por separado) y un mecanismo de atención relativa mejorado respecto a BERT, lo que en tareas de clasificación fina sobre texto corto suele traducirse en una mayor sensibilidad a matices léxicos y sintácticos. La salida no pasa por softmax: cada etiqueta se activa de forma independiente con sigmoide, y la predicción final aplica umbrales específicos por emoción (ajustados presumiblemente sobre el conjunto de validación) con una regla de reserva que selecciona la etiqueta más probable si ninguna supera su umbral.

El ajuste fino se realizó sobre el corpus x-enVENT (Troiano, Oberländer, Wegge y Klinger, 2022), un conjunto de descripciones de eventos anotadas con emoción y appraisal desde la perspectiva del experimentador, con semilla 13. La model card no documenta el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de regularización adicionales, destilación o aumentación de datos. Tampoco se indica si hubo calibración post-hoc más allá del ajuste de umbrales ni qué partición exacta se usó para la validación reportada.

## Capacidades

- Clasificación multi-etiqueta de emociones en inglés: devuelve una probabilidad independiente por cada una de las ocho emociones más `none`.
- Manejo de emociones coexistentes: al no usar softmax, permite que un mismo texto active varias emociones a la vez (por ejemplo, joy y trust).
- Umbrales por clase calibrados y almacenados en `card.json`, lo que permite ajustar la sensibilidad del modelo sin reentrenar.
- Regla de reserva ante ausencia de activaciones: siempre devuelve al menos la emoción más probable.
- Integración nativa con `transformers` (`AutoModelForSequenceClassification`, `AutoTokenizer`).
- Compatibilidad declarada con Text Embeddings Inference y endpoints compatibles.
- No soporta generación de texto, tool calling, razonamiento multi-paso, visión ni audio: es exclusivamente un clasificador.

## Casos de uso

- Análisis de opiniones y reseñas: clasificar reseñas de producto o servicios en las ocho emociones para segmentar la respuesta del cliente y priorizar casos con anger o disgust elevados, usando los umbrales calibrados para controlar falsos positivos.
- Monitorización de redes sociales y medios: procesar titulares y publicaciones en inglés para detectar picos de fear, sadness o surprise asociados a eventos noticiosos, aprovechando el entrenamiento sobre descripciones de eventos.
- Investigación en análisis del afecto: anotar corpus narrativos o periodísticos con emociones del experimentador, un esquema poco cubierto por clasificadores de etiqueta única, y comparar con anotaciones humanas usando el macro-F1 de referencia (0.674).
- Moderación y bienestar comunitario: señalizar mensajes con shame_guilt o sadness en foros de soporte para derivarlos a revisión humana, sin sustituir la decisión del moderador.
- Enriquecimiento de bases de datos de atención al cliente: etiquetar tickets en inglés con emociones para alimentar dashboards de experiencia de cliente y análisis de tendencias por periodo.
- Filtrado previo en pipelines de NLP: actuar como primera etapa que descarta o prioriza documentos antes de modelos generativos más costosos, dado su reducido tamaño (0.4 GB) y su baja latencia esperada.
- Análisis literario y de guiones: detectar la carga emocional de pasajes narrativos en inglés para estudios de recepción o para etiquetar datasets de entrenamiento de otros modelos.

## Benchmarks y rendimiento

| Métrica | Valor | Contexto |
|---|---|---|
| Macro-F1 (validación) | 0.674 | Reportado en la model card sobre la partición de validación de x-enVENT |

No se han publicado resultados de benchmarks adicionales (MMLU, GLUE, GoEmotions, etc.) en la información disponible, ni comparaciones numéricas con otros clasificadores de emoción.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.4 GB en float16 y alrededor de 0.8 GB en float32 para los pesos; con activaciones y batch pequeño, menos de 2 GB en la mayoría de configuraciones.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona bien en T4, L4, RTX 3060 en adelante, A10, A100 y H100 (estas últimas sobredimensionadas para este modelo).
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1660, RTX 2060, RTX 3060, RTX 4090, etc.) e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: `transformers` en PyTorch, Text Embeddings Inference (declarado compatible), endpoints de Hugging Face, ONNX Runtime tras exportación, y servidores de inferencia estándar para clasificación; no se documenta soporte específico de vLLM o llama.cpp para este modelo.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño (184 M de parámetros) se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-x-envent-writer | 184 M | 512 tokens | Emoción multi-etiqueta (9 etiquetas) | CC BY 4.0 | Hugging Face |
| `microsoft/deberta-v3-base` (modelo base) | 184 M | 512 tokens | Masked LM / base para ajuste fino | MIT | Hugging Face |
| Clasificadores de emoción tipo GoEmotions (p. ej. RoBERTa-base ajustado) | ~125 M | 512 tokens | Emoción multi-etiqueta (28 etiquetas en GoEmotions) | variable (a menudo Apache 2.0 o MIT) | Hugging Face |

La comparación numérica de rendimiento con alternativas no está disponible: la model card solo reporta el macro-F1 de validación propio (0.674) y no ofrece resultados cruzados con otros clasificadores de emoción sobre el mismo conjunto de evaluación.

## Limitaciones y advertencias

- Solo inglés: no se ha entrenado ni evaluado en otros idiomas, por lo que su uso en castellano u otras lenguas no es fiable.
- Dominio restringido: el entrenamiento se limita a x-enVENT (descripciones de eventos con perspectiva del experimentador); el rendimiento puede degradarse en otros géneros (chats, tuits informales, textos técnicos).
- Riesgo de alucinación de etiquetas: al ser multi-etiqueta con umbrales ajustados, textos ambiguos pueden activar emociones no presentes; la regla de reserva garantiza siempre una predicción, aunque sea de baja confianza.
- Umbrales calibrados sobre una partición concreta: pueden no transferirse bien a otros dominios; conviene recalibrarlos con datos propios antes de producción.
- Macro-F1 de validación moderado (0.674): insuficiente para decisiones automatizadas de alto impacto sin revisión humana.
- Sesgos no documentados: la model card no incluye análisis de sesgos demográficos, de género ni culturales.
- Licencia CC BY 4.0: permite uso comercial con atribución; es obligatorio citar los trabajos de los corpus de entrenamiento (x-enVENT, LREC 2022) y respetar la atribución al autor.
- Metadatos incompletos: no se documentan tokens de entrenamiento, composición del dataset ni detalles de calibración, lo que dificulta la reproducibilidad.
- Adopción muy baja (7 descargas): no hay evidencia comunitaria de robustez en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-x-envent-writer
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Portal del proyecto: https://www.emotionanalysis.de/
- Paper del corpus x-enVENT: Troiano, Oberländer, Wegge, Klinger (2022), "x-enVENT: A Corpus of Event Descriptions with Experiencer-specific Emotion and Appraisal Annotations", LREC.
