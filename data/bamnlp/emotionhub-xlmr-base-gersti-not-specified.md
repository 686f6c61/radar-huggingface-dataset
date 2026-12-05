# bamnlp/emotionhub-xlmr-base-gersti-not-specified

## Resumen

GerSti (not-specified) es un clasificador de emociones multietiqueta en alemán desarrollado por BamNLP (Universidad de Bamberg) y publicado dentro del proyecto emotionanalysis.de. Se construye mediante fine-tuning de FacebookAI/xlm-roberta-base, un transformer encoder de tipo XLM-RoBERTa con 278 millones de parámetros, sobre el corpus GerSti de titulares de noticias alemanas. El modelo resuelve una tarea de clasificación de texto multietiqueta: asigna una probabilidad independiente a cada una de ocho categorías emocionales (anger, disgust, fear, joy, sadness, surprise, shame_guilt y none) mediante una activación sigmoide sobre los logits.

La relevancia del modelo es acotada y muy específica: se trata de un checkpoint de investigación orientado al análisis de emociones en titulares periodísticos en alemán, con umbrales de decisión ajustados por etiqueta y un macro-F1 de validación de 0,490. No es un modelo generativo ni un asistente conversacional, sino un clasificador discriminativo pensado para pipelines de análisis de contenido, moderación o estudios de opinión. Su licencia CC BY 4.0 permite uso comercial con atribución, y su reducido tamaño (0,6 GB en float16) facilita el despliegue en hardware modesto.

La ficha se basa exclusivamente en la model card y en los metadatos públicos del repositorio; cualquier dato no publicado se indica como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base), clasificación de secuencias |
| Parámetros totales | 278.049.800 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card usa `max_length=256` en el ejemplo de inferencia; el máximo nativo de XLM-RoBERTa base es 512 tokens) |
| Tipos de cuantización | Pesos publicados en float16; cuantización adicional no documentada (compatible con cuantización estándar de transformers/bitsandbytes) |
| Idiomas soportados | Alemán (de) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Etiquetas | anger, disgust, fear, joy, sadness, surprise, shame_guilt, none |
| Umbrales ajustados | anger 0.50, disgust 0.50, fear 0.60, joy 0.60, sadness 0.70, surprise 0.55, shame_guilt 0.50, none 0.25 |
| Macro-F1 (validación) | 0,490 |
| Tamaño del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

El modelo parte de FacebookAI/xlm-roberta-base, un transformer encoder de 12 capas y 278 millones de parámetros preentrenado de forma multilingüe con objetivos de lenguaje enmascarado. Sobre esa base se añade una cabeza de clasificación de secuencias con ocho salidas, entrenada con pérdida de entropía cruzada binaria (una salida por emoción) y activación sigmoide en inferencia, lo que permite predicción multietiqueta: un mismo texto puede activar varias emociones simultáneamente. Los pesos se publican en float16.

El fine-tuning se realizó sobre el corpus GerSti (Doan Dang, Oberländer y Klinger, 2021, "Emotion Stimulus Detection in German News Headlines", KONVENS), con semilla 13 y la configuración "not-specified" del proyecto. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF, DPO o aumentación de datos. Los umbrales por etiqueta están ajustados y se distribuyen en el fichero `card.json` del repositorio, lo que constituye la innovación práctica principal: la decisión no es un argmax simple, sino un umbral calibrado por clase, con fallback a la etiqueta más probable si ninguna supera su umbral.

## Capacidades

- Clasificación de emociones multietiqueta en alemán: devuelve una probabilidad independiente por cada una de las ocho etiquetas.
- Decisión calibrada por umbral: cada emoción tiene su propio umbral ajustado (de 0,25 a 0,70), lo que permite controlar la sensibilidad por clase.
- Fallback determinista: si ninguna etiqueta supera su umbral, se devuelve la más probable.
- Procesamiento de titulares y textos cortos: el ejemplo de la model card usa truncamiento a 256 tokens.
- Inferencia por lotes: el tokenizador y el modelo admiten `padding=True` para procesar múltiples textos en una pasada.
- Compatibilidad con Text Embeddings Inference y endpoints compatibles, según las etiquetas del repositorio.
- No soporta generación de texto, tool calling, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe: no documentada; el modelo está entrenado y evaluado para alemán.

## Casos de uso

- Análisis de titulares de prensa: clasificar titulares alemanes por carga emocional (ira, miedo, alegría, tristeza) para estudios de framing mediático, aprovechando que el corpus de entrenamiento son precisamente titulares de noticias.
- Monitorización de reputación de marca: procesar menciones y reseñas en alemán para detectar picos de emociones negativas (anger, disgust, fear) y priorizar alertas en un panel de social listening.
- Moderación de comunidades: etiquetar comentarios en foros germanoparlantes con señales de shame_guilt o disgust como entrada a un sistema de revisión humana, usando los umbrales ajustados para reducir falsos positivos.
- Investigación en psicología computacional: extraer distribuciones emocionales multietiqueta de corpus textuales para análisis estadísticos, con la ventaja de que el modelo devuelve probabilidades continuas en lugar de una clase única.
- Enriquecimiento de datasets: añadir metadatos emocionales a grandes volúmenes de texto alemán en pipelines de preprocesamiento, dado el bajo coste computacional de un encoder de 278 M de parámetros.
- Clasificación previa en pipelines de atención al cliente: derivar tickets o mensajes con carga emocional alta a agentes humanos, usando la etiqueta "none" (umbral 0,25) para filtrar contenido neutro.
- Detección de estímulos emocionales en textos breves: al estar entrenado sobre el corpus GerSti de estímulos en titulares, es adecuado para localizar qué frases cortas activan una emoción concreta en alemán.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Macro-F1 (validación, conjunto GerSti) | 0,490 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. El único dato de rendimiento documentado es el macro-F1 de validación de 0,490, que debe interpretarse en el contexto de una tarea multietiqueta con ocho clases y umbrales ajustados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en float16 para los pesos; en la práctica, entre 1 y 2 GB con activaciones y tokenizador para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; modelos como RTX 3060, RTX 4060, T4, L4 o superiores son suficientes. Para lotes grandes, A10G o A100 aportan margen.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650 en adelante con 4 GB o más); también puede ejecutarse en CPU con latencia aceptable para textos cortos.
- Opciones de despliegue: transformers (PyTorch), Text Embeddings Inference (etiqueta `text-embeddings-inference`), endpoints compatibles; también es viable exportarlo a ONNX o cuantizarlo con bitsandbytes para reducir memoria.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera un throughput alto en GPU para lotes de textos cortos, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-gersti-not-specified | 278 M | No disponible (ejemplo a 256 tokens) | Clasificación multietiqueta de emociones en alemán | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 tokens | Modelo base multilingüe (no clasificador) | MIT | Hugging Face |
| Alternativas de clasificación de emociones en alemán | No disponible | No disponible | Clasificación de emociones | No disponible | No disponible |

No se dispone en la información proporcionada de benchmarks comparativos con otros clasificadores de emociones, por lo que no es posible establecer una comparación cuantitativa de rendimiento. La comparación con el modelo base es estructural (misma arquitectura y número de parámetros), no de rendimiento en la tarea.

## Limitaciones y advertencias

- Rendimiento moderado: el macro-F1 de validación de 0,490 indica que la clasificación multietiqueta es difícil y que el modelo comete errores sustanciales; no debe usarse como única fuente de decisión en aplicaciones sensibles.
- Dominio restringido: entrenado sobre titulares de noticias alemanas (corpus GerSti); su comportamiento en otros registros (conversación, textos técnicos, redes sociales) no está validado.
- Idioma único: solo se documenta alemán; no hay evidencia de transferencia a otros idiomas pese a la base multilingüe.
- Riesgo de sesgo: el corpus de entrenamiento son titulares periodísticos, lo que puede introducir sesgos de dominio, temáticos y de estilo; no se documentan análisis de sesgo.
- Umbrales dependientes del dominio: los umbrales ajustados (por ejemplo, sadness 0,70 frente a none 0,25) están calibrados sobre el conjunto de validación de GerSti y pueden no transferirse a otros datos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y negativos en la asignación de emociones.
- Licencia: CC BY 4.0 permite uso comercial con atribución; es obligatorio citar los papers de los corpus de entrenamiento según indica la model card.
- Configuración "not-specified": la model card no detalla hiperparámetros de entrenamiento, composición del dataset ni número de tokens, lo que dificulta la reproducibilidad.
- Fecha de creación futura en los metadatos (2026-11-23): conviene verificar la vigencia del repositorio antes de integrarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-gersti-not-specified
- Proyecto emotionanalysis.de: https://www.emotionanalysis.de/
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Paper del corpus GerSti: Doan Dang, Oberländer, Klinger (2021). "Emotion Stimulus Detection in German News Headlines". KONVENS.
