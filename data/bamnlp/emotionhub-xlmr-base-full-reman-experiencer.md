# bamnlp/emotionhub-xlmr-base-full-reman-experiencer

## Resumen

REMAN (experiencer) es un clasificador de emociones multi-etiqueta desarrollado por BamNLP (Universidad de Bamberg) dentro del ecosistema emotionanalysis.de. Se construye mediante fine-tuning de FacebookAI/xlm-roberta-base sobre el corpus REMAN, un conjunto de anotación de roles semánticos de emociones en textos literarios (Kim y Klinger, COLING 2018). El modelo asigna una probabilidad independiente a cada una de diez etiquetas emocionales mediante una cabeza de clasificación con activación sigmoide.

El modelo resuelve un problema concreto: la detección de emociones expresadas por el experimentador (quien siente la emoción) en textos narrativos, con etiquetas alineadas al esquema compartido de emotionanalysis.de más las etiquetas propias del corpus sin equivalente en dicho esquema. Frente a clasificadores de emoción de etiqueta única, permite que un mismo fragmento active simultáneamente varias emociones (por ejemplo, tristeza y confianza), lo que refleja mejor la anotación real de corpus literarios.

Con 278 millones de parámetros y pesos en float16, es un modelo compacto pensado para inferencia económica en CPU o GPU de gama baja. Su relevancia actual radica en su integración en un marco unificado de evaluación de emociones: comparte esquema de etiquetas, formato de datos y umbrales calibrados con el resto de modelos de la familia EmotionHub, lo que facilita comparaciones controladas entre corpus y arquitecturas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificación multi-etiqueta |
| Parametros totales | 278.051.338 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite de XLM-RoBERTa); el ejemplo de uso trunca a 256 |
| Tipos de cuantizacion | Pesos publicados en float16; cuantización adicional no documentada |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Etiquetas | anger, disgust, fear, joy, sadness, surprise, trust, none, anticipation, other emotion |
| Umbrales ajustados | anger 0.15, disgust 0.60, fear 0.65, joy 0.60, sadness 0.50, surprise 0.45, trust 0.30, none 0.75, anticipation 0.50, other emotion 0.30 |
| Macro-F1 de validación | 0.417 |
| Modelo base | FacebookAI/xlm-roberta-base |
| Tamaño del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

El modelo parte de XLM-RoBERTa base, un transformer encoder con 12 capas, atención multi-cabeza estándar y embeddings multilingües preentrenados sobre corpus masivos. Sobre la representación del token de clasificación se añade una cabeza lineal que produce diez logits, uno por etiqueta emocional, y se aplica una sigmoide independiente a cada uno. Este diseño multi-etiqueta contrasta con la softmax de etiqueta única y permite combinaciones de emociones.

El fine-tuning se realizó sobre la partición de experimentador del corpus REMAN, con semilla 13, en el formato unificado de emotionanalysis.de. La model card no detalla el número de ejemplos de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de regularización o ajuste de hiperparámetros más allá del ajuste de umbrales por etiqueta. Los umbrales publicados en card.json están calibrados individualmente, lo que sugiere una optimización orientada a equilibrar precisión y cobertura por clase en el conjunto de validación. No se documenta el uso de RLHF, DPO ni decodificación especulativa, coherente con un modelo discriminativo de clasificación.

## Capacidades

- Clasificación multi-etiqueta de emociones en texto en inglés: asigna una probabilidad independiente a cada una de las diez etiquetas.
- Detección de emociones expresadas por el experimentador en textos narrativos y literarios.
- Manejo de la etiqueta `none` para fragmentos sin carga emocional, con umbral específico de 0,75.
- Etiqueta `other emotion` para emociones fuera del conjunto compartido, con umbral de 0,30.
- Salida calibrada con umbrales por etiqueta ajustados sobre validación.
- Compatible con text-embeddings-inference y endpoints de Hugging Face.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- Capacidad multilingüe limitada: aunque el modelo base es multilingüe, el fine-tuning y la evaluación se restringen al inglés.

## Casos de uso

- Análisis de sentimiento emocional en reseñas y redes sociales: el modelo permite detectar combinaciones de emociones (por ejemplo, sorpresa y alegría) en textos cortos, útil para paneles de monitorización de opinión pública con granularidad superior al sentimiento positivo/negativo.
- Investigación en análisis literario computacional: al estar entrenado sobre REMAN, es adecuado para estudiar la atribución de emociones a personajes en narrativa, replicando el esquema de roles semánticos del corpus original.
- Moderación de contenido sensible: la detección de miedo, ira o asco con umbrales calibrados permite priorizar revisiones humanas en foros y comentarios, aunque su macro-F1 de 0,417 exige validación adicional en el dominio objetivo.
- Enriquecimiento de datasets para entrenamiento: el modelo puede etiquetar automáticamente grandes volúmenes de texto en inglés para generar datos de preentrenamiento o aumentar corpus anotados manualmente.
- Sistemas de atención al cliente con enrutamiento emocional: clasificar el estado emocional del usuario en cada turno permite derivar conversaciones con alta ira o frustración a agentes especializados; su tamaño compacto facilita el despliegue en tiempo real.
- Investigación en psicología y ciencias sociales: análisis de diarios, entrevistas o corpus clínicos en inglés para estudiar patrones emocionales, siempre con supervisión humana dada la tasa de error del modelo.
- Evaluación comparativa de modelos de emoción: al compartir esquema y umbrales con la familia EmotionHub, sirve como referencia en estudios que comparan arquitecturas o corpus bajo un marco unificado.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Macro-F1 en validación (REMAN, experimentador) | 0,417 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo de clasificación y no de generación.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 0,6 GB de pesos; con activaciones y overhead de runtime, entre 1 y 2 GB.
- Cabe en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y cualquier GPU con al menos 2 GB de VRAM.
- Ejecutable en CPU sin GPU para lotes pequeños, con latencia de decenas de milisegundos por muestra.
- Opciones de despliegue: transformers (referencia), text-embeddings-inference (soporte declarado en los tags), endpoints de Hugging Face; no se documenta soporte nativo de vLLM, llama.cpp ni Ollama, aunque la conversión a GGUF sería viable por el tamaño.
- Throughput estimado: no disponible en la información proporcionada; para un encoder de 278 millones de parámetros en float16 sobre GPU moderna se esperan cientos de muestras por segundo en lotes, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-full-reman-experiencer | 278 M | 512 tokens | Clasificación multi-etiqueta de emociones (en) | CC BY 4.0 | Hugging Face |
| bamnlp/emotionhub-xlmr-base-full-* (otras variantes de la familia) | 278 M | 512 tokens | Clasificación de emociones sobre otros corpus | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 tokens | Modelo base multilingüe (preentrenamiento) | MIT | Hugging Face |
| Modelos de emoción basados en RoBERTa (por ejemplo, variantes de GoEmotions) | ~125-355 M | 512 tokens | Clasificación de emociones (en) | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Macro-F1 de validación de 0,417: el rendimiento es moderado y exige validación en el dominio de producción antes de un uso crítico.
- Entrenado exclusivamente sobre REMAN, un corpus literario; puede generalizar mal a otros géneros (redes sociales, conversación, texto técnico).
- Solo inglés: aunque el modelo base es multilingüe, el fine-tuning no cubre otros idiomas y las predicciones en ellos no están validadas.
- Riesgo de falsos negativos y positivos por los umbrales ajustados: los umbrales bajos (ira 0,15, confianza 0,30) favorecen la cobertura a costa de precisión en esas clases.
- Sesgos del corpus de origen: REMAN proviene de anotación literaria con posibles sesgos culturales y de género en la atribución de emociones; no se documenta análisis de sesgo.
- Licencia CC BY 4.0: permite uso comercial con atribución; es obligatorio citar los papers de los corpus de entrenamiento (Kim y Klinger, 2018) además de la licencia.
- No es un modelo generativo: no debe emplearse para generar texto, razonar o responder preguntas.
- La etiqueta `none` con umbral 0,75 implica que fragmentos ambiguos pueden clasificarse como emocionales por defecto.
- No se documenta el proceso de ajuste de umbrales ni el tamaño del conjunto de validación, lo que dificulta reproducir la calibración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-full-reman-experiencer
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Portal emotionanalysis.de: https://www.emotionanalysis.de/
- Datasets REMAN en formato unificado: https://www.emotionanalysis.de/datasets/#reman@experiencer
- Paper de REMAN (Kim y Klinger, COLING 2018): https://aclanthology.org/C18-1114/
