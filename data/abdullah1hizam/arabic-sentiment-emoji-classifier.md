# Abdullah1Hizam/arabic-sentiment-emoji-classifier

## Resumen

`arabic-sentiment-emoji-classifier` es un modelo de clasificación de sentimiento para reseñas en árabe desarrollado por Abdullah1Hizam. No es una red neuronal profunda ni un transformer: se trata de un pipeline clásico de `scikit-learn` (el autor lo etiqueta explícitamente con `scikit-learn`) entrenado sobre un conjunto de 20.000 muestras de test y orientado a clasificar reseñas en tres clases: Positive, Mixed y Negative, incorporando procesamiento de emojis en el preprocesado.

El interés del proyecto es metodológico más que de rendimiento: la model card documenta una comparativa experimental del efecto de distintas técnicas de normalización sobre la precisión, incluyendo limpieza de texto, protección de herramientas de negación, stemming ligero con ArabicLightStemmer y lematización con CAMeL Tools. Los resultados registrados sitúan la accuracy entre 0,635 y 0,651 según la variante de preprocesado.

Es relevante como referencia reproducible para tareas de análisis de opiniones en árabe con recursos limitados, y como ejemplo de cómo el preprocesado específico del árabe (negación, clíticos, emojis) afecta de forma medible al rendimiento en clasificación de sentimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline clasico de scikit-learn (no se especifica el estimador concreto) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificacion, no generativo) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | arabe (`ar`) |
| Licencia | MIT |
| Formato de pesos | no disponible (artefacto de scikit-learn, presumiblemente pickle/joblib, no confirmado) |

## Arquitectura y entrenamiento

El modelo se construye a partir del cuaderno `assignment3_with_emoji_processing-1.ipynb`, según indica la propia model card. El enfoque consiste en un pipeline de procesamiento de lenguaje natural en arabe seguido de un clasificador de `scikit-learn` entrenado para etiquetar reseñas en tres categorías (Positive, Mixed, Negative).

El entrenamiento evalúa de forma comparativa cuatro variantes de preprocesado: `cleaned_text`, `cleaned_text_enhanced`, `lemmatized_text` y `stemmed_text`. Las técnicas aplicadas incluyen limpieza de texto, protección de herramientas de negación (para evitar que la negación se pierda durante la normalización), stemming ligero mediante ArabicLightStemmer y lematización con CAMeL Tools. El procesamiento de emojis forma parte del pipeline, tal como refleja el nombre del modelo y las etiquetas. No se documenta el número de tokens de entrenamiento, la composición exacta del corpus, ni si se empleó validación cruzada o ajuste de hiperparámetros.

## Capacidades

- Clasificación de sentimiento en tres clases (Positive, Mixed, Negative) para reseñas en árabe.
- Procesamiento de emojis integrado en el pipeline de preprocesado.
- Manejo de negación mediante técnicas de protección específicas del árabe.
- Normalización morfológica mediante stemming ligero (ArabicLightStemmer) y lematización (CAMeL Tools).
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades multimodales.
- No es un modelo multilingüe: está restringido al árabe (`ar`).

## Casos de uso

- Análisis de opiniones en comercio electrónico: clasificar reseñas de productos en árabe en positivas, mixtas o negativas para agregar puntuaciones de satisfacción por producto o vendedor. Adecuado por su entrenamiento específico en reseñas y su manejo de emojis, frecuentes en este dominio.
- Monitorización de reputación en redes sociales: procesar menciones y comentarios en árabe para detectar sentimiento negativo de forma temprana, aprovechando la protección de negación para no invertir el signo de frases como "no es bueno".
- Moderación de contenido y priorización de quejas: enrutar automáticamente reseñas negativas hacia equipos de atención al cliente, usando la clase Mixed para separar casos ambiguos que requieren revisión humana.
- Análisis de encuestas abiertas: clasificar respuestas de texto libre en árabe en estudios de satisfacción, con la ventaja de que el pipeline es ligero y desplegable en CPU.
- Enriquecimiento de datasets para entrenamiento: usar el clasificador como etiquetador débil para preanotar grandes volúmenes de reseñas en árabe antes de una revisión manual.
- Investigación académica en PLN árabe: reproducir la comparativa de preprocesado (limpieza, negación, stemming, lematización) documentada en la model card como línea base en experimentos de clasificación de sentimiento.

## Benchmarks y rendimiento

La model card reporta accuracy sobre 20.000 muestras de test para cada variante de preprocesado:

| Variante de preprocesado | Accuracy |
|---|---|
| cleaned_text | 0,65105 |
| cleaned_text_enhanced | 0,65105 |
| lemmatized_text | 0,64025 |
| stemmed_text | 0,63555 |

No se han publicado resultados de benchmarks adicionales (F1, precisión/recall por clase, comparación con modelos de referencia) en la información disponible. No se han publicado resultados de benchmarks en la informacion disponible más allá de los valores anteriores.

## Requisitos de hardware

- Al tratarse de un pipeline de `scikit-learn`, la inferencia puede ejecutarse en CPU sin GPU.
- VRAM estimada: 0 GB (no requiere GPU).
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente.
- Cabe en cualquier equipo consumer, incluidos portátiles sin GPU dedicada.
- Opciones de despliegue: serialización estándar de scikit-learn (pickle/joblib) servida mediante FastAPI, Flask o un microservicio; no es compatible con vLLM, llama.cpp, Ollama ni TGI, que son runners para modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada; en un pipeline clásico de este tipo suelen ser del orden de milisegundos por muestra en CPU, pero no se confirma con datos del autor.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Abdullah1Hizam/arabic-sentiment-emoji-classifier | Pipeline scikit-learn | no disponible | no aplica | Accuracy 0,635-0,651 (20.000 muestras) | MIT | Hugging Face |
| Modelos de sentimiento árabe basados en transformers (p. ej. MARBERT, AraBERT fine-tuned) | Transformer encoder | cientos de millones (no confirmado en esta ficha) | 512 tokens típicamente | no disponible en esta ficha | variable según modelo | Hugging Face |
| Modelos de sentimiento árabe basados en léxicos o Naive Bayes | Clásico | no disponible | no aplica | no disponible en esta ficha | variable | variable |

No se dispone de datos verificados de los modelos alternativos en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Cualitativamente, este modelo es más ligero y desplegable en CPU que un transformer, a costa de una accuracy moderada (en torno al 65 %).

## Limitaciones y advertencias

- La accuracy reportada (0,635-0,651) es moderada; un 35-36 % de error en clasificación de tres clases limita su uso en producción sin revisión humana.
- No se documenta el estimador concreto de scikit-learn ni la composición del corpus de entrenamiento, lo que dificulta evaluar sesgos y generalización.
- El modelo está restringido al árabe; no debe aplicarse a otros idiomas.
- Riesgo de alucinación no aplica (no es generativo), pero sí riesgo de clasificación errónea en reseñas ambiguas o sarcásticas, especialmente en la clase Mixed.
- La variante `cleaned_text_enhanced` no mejora sobre `cleaned_text` (misma accuracy 0,65105), lo que sugiere que las mejoras de preprocesado adicionales no aportan ganancia medible en este dataset.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución y sin garantía.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni mantenimiento activo.
- No se especifica el formato exacto de los pesos ni si el artefacto incluye el vectorizador y el clasificador empaquetados.

## Enlaces

- Hugging Face: https://huggingface.co/Abdullah1Hizam/arabic-sentiment-emoji-classifier
- Cuaderno de referencia citado en la model card: `assignment3_with_emoji_processing-1.ipynb` (no se proporciona URL)
- ArabicLightStemmer: no se proporciona URL en la información disponible
- CAMeL Tools: no se proporciona URL en la información disponible
