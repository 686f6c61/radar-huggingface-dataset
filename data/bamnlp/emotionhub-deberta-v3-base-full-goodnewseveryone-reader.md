# bamnlp/emotionhub-deberta-v3-base-full-goodnewseveryone-reader

## Resumen

EmotionHub DeBERTa-v3-base (variante GoodNewsEveryone reader, todas las etiquetas) es un clasificador de emociones multietiqueta desarrollado por BamNLP, grupo de investigación de la Universidad de Bamberg, publicado en el marco del proyecto emotionanalysis.de. El modelo parte de `microsoft/deberta-v3-base` y se ha afinado sobre el corpus GoodNewsEveryone (Bostan, Kim y Klinger, 2020), un conjunto de titulares de noticias anotados con emociones, roles semánticos y percepción del lector. Su función es asignar a un texto una probabilidad independiente por cada una de las doce emociones del inventario, en lugar de forzar una única clase mutuamente excluyente.

Técnicamente es un transformer encoder DeBERTa-v2/v3 de 184.431.372 parámetros (aproximadamente 184 M), con pesos almacenados en float16 y un repositorio de 0,4 GB. La tarea se resuelve con una cabeza de clasificación sobre los logits y una sigmoide por etiqueta, aplicando después umbrales ajustados por emoción definidos en el fichero `card.json` del repositorio. Es relevante para quien necesite análisis emocional fino en titulares periodísticos en inglés con control explícito de la sensibilidad por clase, algo que los clasificadores de emoción de clase única no ofrecen.

El modelo está pensado para inglés exclusivamente, con licencia CC BY 4.0 sobre los pesos, y constituye una pieza de un conjunto más amplio de clasificadores EmotionHub que comparten arquitectura base y formato de etiquetas unificado. Su macro-F1 de validación es de 0,250, un dato que conviene leer con cautela y que refleja la dificultad del corpus y del esquema multietiqueta con umbrales ajustados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DeBERTa-v3 (familia DeBERTa-v2), con cabeza de clasificación multietiqueta |
| Parametros totales | 184.431.372 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso trunca a 256 tokens |
| Tipos de cuantizacion | pesos publicados en float16; no se documentan otras cuantizaciones |
| Idiomas soportados | en (ingles) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Etiquetas | anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none, love (incluye like), positive anticipation (incluye optimism), pride |
| Umbrales por etiqueta | anger 0.20, disgust 0.75, fear 0.50, joy 0.10, sadness 0.75, surprise 0.25, shame_guilt 0.50, trust 0.50, none 0.15, love 0.50, positive anticipation 0.30, pride 0.50 |
| Macro-F1 de validacion | 0.250 |
| Semilla de entrenamiento | 13 |
| Modelo base | microsoft/deberta-v3-base |
| Tamano del repositorio | 0,4 GB |
| Descargas | 15 |
| Compatibilidad de despliegue | text-embeddings-inference, endpoints compatible |

## Arquitectura y entrenamiento

El modelo es un encoder DeBERTa-v3-base (arquitectura DeBERTa-v2 en la práctica, con atención desenredada y embeddings de posición relativos) al que se le añade una cabeza lineal de clasificación con una salida por emoción. La inferencia aplica una sigmoide sobre los logits, de modo que cada etiqueta recibe una probabilidad independiente; la decisión final combina los umbrales ajustados por emoción recogidos en `card.json` y, si ninguno se supera, se devuelve la etiqueta más probable. Este esquema permite que un mismo texto active varias emociones simultáneamente, algo habitual en titulares periodísticos.

El ajuste fino se realizó sobre el corpus GoodNewsEveryone en su partición reader, es decir, las anotaciones de percepción del lector, en el formato unificado de emotionanalysis.de, con semilla 13. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineación; tampoco se documentan innovaciones de decodificación o atención más allá de las propias de DeBERTa. Los pesos se publican en float16 y el repositorio incluye el fichero `card.json` con etiquetas y umbrales, lo que hace el comportamiento del clasificador reproducible sin recalibrar.

## Capacidades

- Clasificación de emociones multietiqueta en inglés: devuelve una probabilidad por cada una de las doce etiquetas del inventario.
- Umbrales ajustados por emoción, lo que permite modular la sensibilidad de clases concretas (por ejemplo, joy con 0.10 frente a disgust o sadness con 0.75).
- Etiqueta de reserva `none` para textos sin carga emocional clara, con umbral propio de 0.15.
- Etiquetas compuestas: `love` incluye `like` y `positive anticipation` incluye `optimism`, según la definición del corpus.
- Integración directa con `transformers` mediante `AutoModelForSequenceClassification` y `AutoTokenizer`.
- Compatibilidad declarada con text-embeddings-inference y endpoints compatibles, lo que facilita el despliegue como servicio HTTP.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión ni audio: es un clasificador de texto puro.
- Capacidad multilingüe limitada al inglés; no se declaran otros idiomas.

## Casos de uso

- Análisis de titulares de prensa: el modelo se entrenó sobre titulares de noticias, por lo que es adecuado para monitorizar la carga emocional de portadas y feeds RSS, etiquetando cada titular con una o varias emociones y agregando series temporales por medio o sección.
- Moderación de comunidades y comentarios: al devolver probabilidades independientes, permite filtrar por combinaciones concretas (por ejemplo, `anger` y `disgust` simultáneos) en lugar de una única clase dominante, con umbrales ajustables según la política de la plataforma.
- Investigación en psicología y comunicación: el esquema de etiquetas y los umbrales publicados hacen el etiquetado reproducible entre estudios; el fichero `card.json` permite citar exactamente la configuración utilizada.
- Enriquecimiento de datasets para entrenamiento: generar etiquetas emocionales débiles sobre grandes volúmenes de texto en inglés para preentrenar o aumentar otros modelos, dado el reducido coste computacional de un encoder de 184 M de parámetros.
- Análisis de opinión de producto y reseñas: detectar `trust`, `pride` o `shame_guilt` en reseñas y encuestas abiertas, etiquetas que los analizadores de sentimiento positivo/negativo convencionales no capturan.
- Clasificación por lotes en CPU: con 184 M de parámetros y pesos en float16, el modelo puede ejecutarse en CPU para lotes moderados, lo que lo hace viable en pipelines de ingesta sin GPU dedicada.
- Señal auxiliar en sistemas de recomendación de contenido: incorporar la emoción predominante de un titular como característica adicional para diversificar o filtrar recomendaciones.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Macro-F1 (validacion) | 0.250 | Conjunto de validación del corpus GoodNewsEveryone (reader), umbrales ajustados |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, ni comparaciones numéricas con otros clasificadores de emoción. El único dato de rendimiento reportado es el macro-F1 de validación de 0,250.

## Requisitos de hardware

- VRAM estimada para inferencia: en float16, los 184 M de parámetros ocupan aproximadamente 0,37 GB; con overhead de activaciones y tokenizador, menos de 1 GB para lotes pequeños. En float32, alrededor de 0,74 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo está sobredimensionado para estas últimas y no las aprovecha.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- CPU: viable para inferencia por lotes; un encoder de 184 M con secuencias de 256 tokens se procesa a velocidades razonables en CPU multinúcleo.
- Opciones de despliegue: `transformers` en Python, text-embeddings-inference, endpoints compatibles, y exportación a ONNX si se necesita optimización adicional. No se documentan integraciones específicas con vLLM, llama.cpp u Ollama, que no son adecuadas para este tipo de encoder.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-full-goodnewseveryone-reader | 184 M | no disponible (ejemplo a 256 tokens) | Clasificación de emociones multietiqueta (12 etiquetas) | CC BY 4.0 | Hugging Face |
| bamnlp/emotionhub-deberta-v3-base (otras variantes del proyecto) | 184 M | no disponible | Clasificación de emociones multietiqueta | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | 184 M | 512 tokens (modelo base) | Modelo base de lenguaje, sin cabeza de clasificación | MIT | Hugging Face |

La comparación con otras variantes de EmotionHub y con el modelo base es la más directa, ya que comparten arquitectura y tamaño. No se dispone de datos de rendimiento de esas alternativas en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de calidad. Frente a clasificadores de emoción de clase única, la diferencia principal es el esquema multietiqueta con umbrales por clase y la disponibilidad del fichero de configuración de umbrales.

## Limitaciones y advertencias

- El macro-F1 de validación es de 0,250, un valor bajo que sugiere un rendimiento modesto en el conjunto de validación; conviene validar el modelo en el dominio objetivo antes de usarlo en producción.
- El modelo solo admite inglés; no se ha entrenado ni evaluado en otros idiomas.
- Está entrenado sobre titulares de noticias (GoodNewsEveryone), por lo que puede generalizar mal a otros registros como conversación informal, textos técnicos o redes sociales.
- Los umbrales por emoción están ajustados a un corpus concreto; reutilizarlos sin recalibrar en otro dominio puede sesgar las predicciones hacia clases con umbral bajo (joy 0.10) o suprimir clases con umbral alto (disgust y sadness 0.75).
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de falsos positivos y negativos en la clasificación, especialmente en textos ambiguos o irónicos.
- La licencia CC BY 4.0 permite uso comercial con atribución; es necesario citar los papers de los corpus de entrenamiento según indica el autor, en particular Bostan, Kim y Klinger (2020).
- No se documentan sesgos demográficos o culturales del corpus; al tratarse de titulares periodísticos, puede heredar los sesgos editoriales de las fuentes originales.
- El repositorio tiene muy pocas descargas (15) y ningún like, lo que indica una validación externa limitada por parte de la comunidad.
- No se especifica la longitud máxima de contexto soportada por el modelo afinado; el ejemplo de uso trunca a 256 tokens, por lo que textos más largos pueden perder información relevante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-full-goodnewseveryone-reader
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Proyecto emotionanalysis.de: https://www.emotionanalysis.de/
- Datasets del proyecto: https://www.emotionanalysis.de/datasets/#goodnewseveryone@reader
- Paper del corpus GoodNewsEveryone (LREC 2020): https://aclanthology.org/2020.lrec-1.194/
