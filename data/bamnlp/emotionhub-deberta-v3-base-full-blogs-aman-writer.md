# bamnlp/emotionhub-deberta-v3-base-full-blogs-aman-writer

## Resumen

EmotionHub DeBERTa-v3-base (blogs Aman & Szpakowicz, variante writer) es un clasificador de emociones multi-etiqueta desarrollado por BamNLP, el grupo de investigación en procesamiento del lenguaje natural de la Universidad de Bamberg. Se construye mediante fine-tuning del modelo base `microsoft/deberta-v3-base` sobre el corpus de blogs de Aman y Szpakowicz (2007), un conjunto de textos anotados con expresiones emocionales, en el marco del proyecto emotionanalysis.de, que unifica distintos corpus bajo un esquema común de etiquetas.

El modelo resuelve una tarea de clasificación de emociones en inglés: dado un texto, devuelve una probabilidad independiente por cada emoción (anger, disgust, fear, joy, sadness, surprise, none y mixed emotion) mediante una activación sigmoide sobre los logits. A diferencia de un clasificador softmax de etiqueta única, permite que un mismo texto active varias emociones simultáneamente, lo que se ajusta mejor a la naturaleza mixta de la expresión emocional en lenguaje natural.

Con 184.428.296 parámetros, pesos en float16 y un tamaño de repositorio de 0,4 GB, es un modelo compacto y desplegable en hardware modesto. Su relevancia actual reside en que ofrece un pipeline listo para producción (compatible con text-embeddings-inference y endpoints) dentro de un ecosistema de clasificadores emocionales estandarizados, con umbrales de decisión ya calibrados por etiqueta y una validación macro-F1 de 0,673.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3), clasificación de secuencias |
| Parametros totales | 184.428.296 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite de DeBERTa-v3-base); en el ejemplo de uso se trunca a 256 |
| Tipos de cuantizacion | no disponible (pesos publicados en float16; cuantizaciones adicionales no documentadas) |
| Idiomas soportados | en (inglés) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `microsoft/deberta-v3-base`, un transformer encoder con atención desenredada (disentangled attention) y embeddings relativos de posición. La cabeza de clasificación es lineal sobre el token de pooling y se entrena con una pérdida multi-etiqueta (sigmoide por etiqueta), de modo que cada una de las ocho emociones recibe una probabilidad independiente. Los pesos se publican en float16.

El entrenamiento se realizó sobre el corpus de blogs de Aman y Szpakowicz (2007), "Identifying Expressions of Emotion in Text", en su versión unificada del proyecto emotionanalysis.de. La model card indica una semilla concreta (seed 13), lo que sugiere un único run de fine-tuning más que un ensemble. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables, en todo caso, a una tarea de clasificación). La innovación destacable es la calibración de umbrales por etiqueta (anger 0,60; disgust 0,75; fear 0,85; joy 0,85; sadness 0,85; surprise 0,90; none 0,30; mixed emotion 0,35), que se aplican tras la sigmoide y que se distribuyen en el fichero `card.json` junto con las etiquetas.

## Capacidades

- Clasificación de emociones multi-etiqueta en inglés con ocho categorías: anger, disgust, fear, joy, sadness, surprise, none y mixed emotion.
- Salida de una probabilidad calibrada por emoción mediante sigmoide sobre los logits.
- Aplicación de umbrales de decisión ajustados por etiqueta, con fallback a la emoción más probable si ninguna supera su umbral.
- Procesamiento de textos de hasta 512 tokens (truncado configurable; el ejemplo oficial usa 256).
- Detección de emoción mixta como etiqueta propia, útil para textos con señales emocionales contradictorias.
- Integración directa con la librería transformers (`AutoModelForSequenceClassification`, `AutoTokenizer`).
- Compatibilidad con text-embeddings-inference y endpoints de Hugging Face.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento: es exclusivamente un clasificador de texto.

## Casos de uso

- Moderación de contenido emocional en foros y comunidades: el modelo etiqueta cada mensaje con probabilidades de anger, disgust o fear, lo que permite priorizar revisiones humanas en hilos con alta carga emocional negativa, aprovechando su ventana de 512 tokens para mensajes completos.
- Análisis de sentimiento y emoción en reseñas de producto o blogs: al ser multi-etiqueta, captura reacciones mixtas (por ejemplo, joy y sadness simultáneas) que un clasificador de etiqueta única perdería, y su umbral de "mixed emotion" a 0,35 lo hace sensible a esas combinaciones.
- Monitorización de salud mental en textos de apoyo: la detección temprana de sadness y fear en publicaciones de usuarios permite activar protocolos de acompañamiento, con la advertencia de que es una señal auxiliar y no un diagnóstico.
- Investigación en lingüística computacional: el modelo sirve como baseline reproducible sobre el corpus de blogs de Aman y Szpakowicz, con macro-F1 de validación de 0,673 y umbrales documentados, facilitando comparaciones entre corpus del ecosistema emotionanalysis.de.
- Enrutamiento inteligente en atención al cliente: clasificar el tono emocional de un ticket entrante (anger, disgust) para derivarlo a un agente especializado o a un flujo de disculpa prioritaria, con latencia baja gracias a sus 184 millones de parámetros.
- Enriquecimiento de datasets y pipelines de anotación: el modelo puede preetiquetar grandes volúmenes de texto en inglés antes de la revisión humana, reduciendo el coste de anotación en proyectos de análisis emocional a escala.
- Análisis de opinión pública en redes y prensa: procesar titulares y comentarios en inglés para medir la distribución de emociones a lo largo del tiempo, desplegando el modelo con text-embeddings-inference en un servicio HTTP.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Macro-F1 (validación) | 0,673 | Blogs (Aman & Szpakowicz), variante writer, seed 13 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, GLUE, etc.) ni comparaciones con otros clasificadores emocionales. El único dato de rendimiento reportado es el macro-F1 de validación sobre el propio corpus de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en float16 para los pesos; con activaciones y batch pequeño, menos de 2 GB en total.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; funciona bien en T4, L4, RTX 3060, RTX 4090, A10, A100 y H100 (estas últimas sobredimensionadas para el tamaño del modelo).
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: transformers en Python, text-embeddings-inference, endpoints de Hugging Face; también es viable exportarlo a ONNX o cuantizarlo para CPU, aunque estas rutas no están documentadas en la model card.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño (184 M de parámetros) se espera un throughput alto en GPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-full-blogs-aman-writer | 184,4 M | 512 tokens | Clasificación multi-etiqueta de 8 emociones (en) | CC BY-SA 4.0 | Hugging Face |
| bamnlp/emotionhub-deberta-v3-base (otras variantes de corpus) | ~184 M | 512 tokens | Clasificación emocional multi-etiqueta (en) | CC BY-SA 4.0 | Hugging Face (mismo autor) |
| microsoft/deberta-v3-base | 184,4 M | 512 tokens | Modelo base de lenguaje (encoder) | MIT | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | ~82 M | 512 tokens | Clasificación de emociones de etiqueta única (7 clases) | MIT | Hugging Face |

La comparación con otras variantes del proyecto emotionanalysis.de es la más directa, ya que comparten arquitectura y esquema de etiquetas pero difieren en el corpus de fine-tuning. Frente al modelo base de Microsoft, la diferencia es la cabeza de clasificación y el entrenamiento supervisado. Frente a clasificadores como el de DistilRoBERTa, la diferencia clave es el enfoque multi-etiqueta con umbrales calibrados frente a la etiqueta única. No se dispone de datos de rendimiento comparativos publicados en la información disponible.

## Limitaciones y advertencias

- Entrenado únicamente en inglés: su uso en otros idiomas no está validado y probablemente degrade el rendimiento.
- El corpus de entrenamiento son blogs de un dominio y estilo concretos; la generalización a otros registros (conversación, técnico, redes sociales) no está garantizada.
- Macro-F1 de validación de 0,673: rendimiento moderado, con margen de error apreciable en las etiquetas menos frecuentes.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de falsos positivos y negativos en la clasificación, especialmente cerca de los umbrales calibrados.
- La etiqueta "none" tiene un umbral bajo (0,30), lo que puede hacer que textos neutros se clasifiquen como emocionales si otras etiquetas superan sus umbrales.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a compartir bajo la misma licencia las obras derivadas y a atribuir. Los pesos se comparten bajo share-alike porque los datos de entrenamiento lo exigen.
- La model card pide citar los papers del corpus (Aman y Szpakowicz, 2007) y acreditar a Saima Aman y Stan Szpakowicz siempre que se use el modelo o los datos.
- Sin datos publicados sobre sesgos demográficos o culturales; conviene auditar el comportamiento en subpoblaciones antes de usarlo en producción.
- No es un modelo generativo ni un agente: no soporta tool calling, razonamiento multi-paso ni instrucciones en lenguaje natural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-full-blogs-aman-writer
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Proyecto emotionanalysis.de: https://www.emotionanalysis.de/
- Datasets unificados (blogs Aman & Szpakowicz, writer): https://www.emotionanalysis.de/datasets/#blogs-aman@writer
- Paper del corpus: Aman, Szpakowicz (2007), "Identifying Expressions of Emotion in Text", TSD 2007, LNCS 4629, Springer: https://doi.org/10.1007/978-3-540-74628-7_27
