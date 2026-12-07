# bamnlp/emotionhub-xlmr-base-blogs-aman-writer

## Resumen

El modelo `bamnlp/emotionhub-xlmr-base-blogs-aman-writer` es un clasificador multi-etiqueta de emociones desarrollado por el grupo BamNLP de la Universidad de Bamberg (Alemania), dentro del proyecto EmotionHub disponible en emotionanalysis.de. Se trata de un ajuste fino (fine-tuning) del encoder multilingüe XLM-RoBERTa base de Facebook AI sobre el corpus Blogs de Aman y Szpakowicz (2007), en su variante de anotación por escritor. El modelo resuelve la tarea de detectar expresiones de emoción en texto en inglés, asignando una probabilidad independiente a cada una de seis emociones básicas más una clase "none".

Técnicamente es un transformer encoder de tipo XLM-RoBERTa con 278 millones de parámetros, adaptado como cabeza de clasificación de secuencias con siete salidas y activación sigmoide (una por etiqueta, no softmax). El modelo se distribuye en `float16` con pesos en safetensors y una licencia CC BY-SA 4.0, heredada de la naturaleza share-alike del corpus de entrenamiento. Su relevancia radica en que forma parte de una familia estandarizada de clasificadores de emoción con umbrales calibrados por etiqueta, lo que facilita la comparación entre corpus y dominios dentro del ecosistema EmotionHub.

El modelo está pensado para investigación en análisis de emociones y para integrarse en pipelines de clasificación de texto corto o medio (entradas truncadas a 256 tokens en el ejemplo de uso). No es un modelo generativo ni conversacional: su única salida es un vector de siete probabilidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificación de secuencias |
| Parametros totales | 278.049.031 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (máximo de XLM-RoBERTa); el ejemplo de uso trunca a 256 |
| Tipos de cuantizacion | Pesos publicados en float16; cuantización adicional no documentada (compatible con cuantización estándar de transformers/bitsandbytes, no verificada por el autor) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |
| Etiquetas | anger, disgust, fear, joy, sadness, surprise, none |
| Umbrales ajustados | anger 0.70, disgust 0.35, fear 0.50, joy 0.55, sadness 0.60, surprise 0.25, none 0.80 |
| Macro-F1 de validación | 0.695 |
| Semilla de entrenamiento | 13 |
| Tamaño del repositorio | 0.6 GB |
| Modelo base | FacebookAI/xlm-roberta-base |

## Arquitectura y entrenamiento

El modelo parte de `FacebookAI/xlm-roberta-base`, un encoder transformer de 12 capas y 278 millones de parámetros preentrenado de forma multilingüe sobre datos de 100 idiomas. Sobre esta base se añade una cabeza de clasificación lineal con siete salidas y se ajusta de forma supervisada sobre el corpus Blogs de Aman y Szpakowicz (2007), en la variante de anotación "writer". La formulación es multi-etiqueta: se aplica una sigmoide sobre los logits para obtener una probabilidad independiente por emoción, y se predice cada emoción cuyo valor supere un umbral específico ajustado por etiqueta (recogido en `card.json`). Si ninguna etiqueta supera su umbral, se devuelve la más probable.

No se documenta en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de regularización adicionales más allá del ajuste fino estándar. El autor reporta un macro-F1 de validación de 0.695 con semilla 13. Los pesos se publican en `float16`. La innovación principal del modelo no es arquitectónica, sino metodológica: la calibración de umbrales por emoción, que permite ajustar el compromiso entre precisión y exhaustividad de forma diferenciada para cada clase, algo especialmente útil en problemas multi-etiqueta con clases desbalanceadas.

## Capacidades

- Clasificación multi-etiqueta de emociones en inglés: asigna probabilidad independiente a anger, disgust, fear, joy, sadness, surprise y none.
- Detección de múltiples emociones simultáneas en un mismo texto (formulación sigmoide, no softmax).
- Umbrales calibrados por etiqueta para control fino de precisión/exhaustividad.
- Procesamiento de texto corto y medio (hasta 512 tokens; el ejemplo trunca a 256).
- Inferencia batch (el ejemplo usa tokenización con padding y truncation).
- Compatible con `text-embeddings-inference` y endpoints de Hugging Face (según tags del repositorio).
- No soporta tool calling, function calling, agentes, visión, audio ni generación de texto.
- Capacidad multilingüe limitada al inglés pese a la base XLM-R multilingüe: el ajuste se realizó solo sobre datos en inglés.

## Casos de uso

- Análisis de sentimiento emocional en redes sociales y foros: el modelo permite etiquetar publicaciones cortas con una o varias emociones, útil para monitorización de opinión pública y detección temprana de malestar.
- Moderación de comunidades online: clasificar mensajes con alta probabilidad de anger o disgust para priorizar revisión humana, usando los umbrales calibrados para reducir falsos positivos.
- Investigación en psicología computacional: análisis de corpus textuales (blogs, diarios) para estudiar la distribución de emociones en función de variables demográficas o temporales.
- Enriquecimiento de datasets para entrenamiento de modelos generativos: etiquetar grandes volúmenes de texto con emociones para construir datasets condicionados por emoción.
- Análisis de reseñas de productos o servicios: detectar joy, sadness o surprise en opiniones de clientes para segmentar feedback y priorizar respuestas.
- Sistemas de alerta en atención al cliente: identificar conversaciones con presencia de fear o anger para escalar a agentes humanos o disparar protocolos de contención.
- Investigación en análisis literario o de blogs: estudiar la evolución emocional de un autor o de un corpus narrativo a lo largo del tiempo.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Macro-F1 de validación (Blogs, writer) | 0.695 | Reportado por el autor, semilla 13 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. El único dato de rendimiento reportado es el macro-F1 de validación sobre el propio corpus de ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.6 GB en float16 (tamaño del repositorio); en float32 alrededor de 1.1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en GPU consumer (GTX 1650, RTX 3060, RTX 4090) y en CPU para volúmenes moderados.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna, incluidas integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference, endpoints de Hugging Face; no se documenta soporte específico para vLLM, llama.cpp u Ollama (el modelo no es generativo, por lo que llama.cpp no es aplicable).
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera latencia de milisegundos por lote en GPU moderna, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-blogs-aman-writer | 278 M | 512 | Clasificación multi-etiqueta de emociones (en) | CC BY-SA 4.0 | Hugging Face |
| Otros modelos de la familia EmotionHub (BamNLP) | 278 M (base XLM-R) | 512 | Clasificación multi-etiqueta de emociones (distintos corpus) | CC BY-SA 4.0 | Hugging Face |
| Clasificadores de emoción basados en BERT/RoBERTa (por ejemplo, GoEmotions) | 110-355 M | 512 | Clasificación multi-etiqueta de emociones (en) | Varía (MIT, Apache 2.0) | Hugging Face, papers |

No se dispone en la información proporcionada de resultados comparativos de benchmarks frente a estos modelos alternativos. La comparación se limita a parámetros, contexto, tarea y licencia. La principal diferencia frente a alternativas como los clasificadores entrenados sobre GoEmotions es el corpus de entrenamiento (Blogs de Aman y Szpakowicz) y la calibración de umbrales por etiqueta.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre datos en inglés: el rendimiento en otros idiomas, aunque la base XLM-R sea multilingüe, no está garantizado ni evaluado.
- Corpus de entrenamiento pequeño y específico (blogs de 2007): posible sesgo hacia el estilo y temática de ese dominio; el rendimiento en otros géneros (redes sociales, prensa, literatura) puede degradarse.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y negativos en la clasificación, especialmente en textos ambiguos o irónicos.
- Las emociones se limitan a seis categorías básicas más "none"; no cubre emociones complejas (orgullo, vergüenza, nostalgia, etc.).
- Licencia CC BY-SA 4.0: el uso comercial es posible, pero obliga a compartir obras derivadas bajo la misma licencia y a atribuir. El autor pide citar los papers del corpus (Aman y Szpakowicz, 2007) y acreditar a Saima Aman y Stan Szpakowicz.
- El modelo se distribuye en float16; para reproducir exactamente los resultados reportados conviene usar el mismo preprocesado y umbrales de `card.json`.
- No es un modelo generativo: no debe usarse para tareas de generación, diálogo ni razonamiento.
- El tamaño del repositorio (0.6 GB) y el número de descargas (0) sugieren un modelo reciente y poco validado por la comunidad; conviene evaluarlo en el dominio objetivo antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-blogs-aman-writer
- Proyecto EmotionHub / emotionanalysis.de: https://www.emotionanalysis.de/
- Dataset Blogs (Aman & Szpakowicz), formato unificado: https://www.emotionanalysis.de/datasets/#blogs-aman@writer
- Paper del corpus: Aman, S. y Szpakowicz, S. (2007). Identifying Expressions of Emotion in Text. Text, Speech and Dialogue (TSD 2007), LNCS 4629, Springer. https://doi.org/10.1007/978-3-540-74628-7_27
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
