# bamnlp/emotionhub-deberta-v3-base-full-contarga-reader

## Resumen

El modelo `emotionhub-deberta-v3-base-full-contarga-reader` es un clasificador de emociones multietiqueta desarrollado por BamNLP (Universidad de Bamberg) y publicado dentro del ecosistema EmotionHub de emotionanalysis.de. Se trata de un ajuste fino (fine-tuning) del modelo base `microsoft/deberta-v3-base`, orientado a predecir diez emociones distintas sobre texto en inglés: anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, pride y relief.

El problema que resuelve es la detección simultánea de múltiples emociones en un mismo fragmento de texto, algo habitual en el análisis de discurso argumentativo, donde un enunciado puede vehicular a la vez confianza y orgullo, o miedo y sorpresa. Frente a clasificadores de emoción de etiqueta única, este modelo aplica una sigmoide sobre los logits y umbrales por etiqueta ajustados, lo que permite salidas multietiqueta calibradas.

Es relevante en el contexto de la investigación en análisis de emociones aplicado a corpus argumentativos, en concreto al corpus ContArgA (Contextualized Argument Appraisal), presentado en LREC 2026. El modelo tiene 184,4 millones de parámetros, una ventana de contexto de 256 tokens según el ejemplo de uso de la model card, y se distribuye con licencia CC BY 4.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base, atención disentangled) |
| Parámetros totales | 184.429.834 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (según el ejemplo de la model card; el máximo nativo de DeBERTa-v3-base no se indica en la información disponible) |
| Tipos de cuantización | Pesos en float16; no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo se basa en DeBERTa-v3-base, un transformer encoder con atención disentangled (contenido y posición separados) y embeddings de posición relativos. Sobre esta base se añade una cabeza de clasificación de secuencias (`AutoModelForSequenceClassification`) con diez salidas correspondientes a las diez emociones. La inferencia aplica una activación sigmoide sobre los logits para obtener una probabilidad independiente por emoción, y se predice una etiqueta si su probabilidad supera el umbral ajustado específico de esa emoción (anger 0.20, disgust 0.20, fear 0.15, joy 0.25, sadness 0.30, surprise 0.15, shame_guilt 0.25, trust 0.30, pride 0.10, relief 0.20). Si ninguna etiqueta alcanza su umbral, se devuelve la más probable.

El ajuste fino se realizó sobre el corpus ContArgA (reader), descrito en Greschner, Weber y Klinger (2026), "Trust Me, I Can Convince You: The Contextualized Argument Appraisal Framework and the ContArgA Corpus" (LREC). El entrenamiento se ejecutó con semilla 13. Las etiquetas combinan las etiquetas compartidas de emotionanalysis.de con las etiquetas propias del corpus que no tienen contrapartida en el conjunto compartido, nombradas tal como aparecen en el corpus. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO (poco probable en un clasificador de este tipo).

## Capacidades

- Clasificación de emociones multietiqueta en texto en inglés, con diez categorías: anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, pride y relief.
- Salida de una probabilidad independiente por emoción mediante sigmoide sobre los logits.
- Predicción con umbrales ajustados por etiqueta, lo que permite controlar la sensibilidad de cada emoción por separado.
- Fallback a la emoción más probable cuando ninguna supera su umbral.
- Procesamiento de lotes de textos con padding y truncación (`padding=True, truncation=True`).
- Compatible con `text-embeddings-inference` y con endpoints de Hugging Face (tags `endpoints_compatible`).
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento (thinking mode); es un clasificador puro.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Análisis de discurso argumentativo: el modelo se entrenó sobre el corpus ContArgA y permite detectar las emociones asociadas a premisas y conclusiones en debates, ensayos o discursos, facilitando estudios sobre cómo la carga emocional influye en la persuasión.
- Moderación de contenido con matiz emocional: clasificar mensajes de foros o redes en las diez emociones permite priorizar revisiones donde aparezcan combinaciones de anger, disgust o fear, en lugar de usar un único indicador de toxicidad.
- Investigación en psicología y lingüística computacional: la salida multietiqueta con probabilidades por emoción permite análisis estadísticos finos (correlaciones entre emociones, distribución de shame_guilt y pride en corpus concretos) sin depender de etiquetas duras.
- Monitorización de opinión pública: procesar lotes de comentarios o reseñas en inglés para agregar la distribución de emociones (trust, joy, sadness) por producto, evento o periodo temporal.
- Anotación asistida de corpus: usar las predicciones como preetiquetado en flujos de anotación humana, con umbrales ajustables para controlar el equilibrio entre precisión y cobertura por emoción.
- Análisis de atención al cliente: detectar emociones negativas (anger, disgust, sadness) en transcripciones o correos en inglés para enrutar casos sensibles a agentes humanos con contexto emocional.
- Investigación sobre desinformación: analizar la carga emocional (fear, surprise, anger) de titulares y mensajes virales como variable explicativa en estudios de propagación.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Validation macro-F1 | 0.416 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.), que por otra parte no aplican a un clasificador de emociones. El único dato de rendimiento reportado es el macro-F1 de validación de 0.416, que debe interpretarse en el contexto de una tarea multietiqueta con diez clases y umbrales por etiqueta.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,8 GB en float16 (184 M de parámetros) más el overhead de activaciones y batch; en la práctica cabe en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobradamente suficiente; para lotes grandes o alto throughput, A100 o H100 no son necesarias pero ofrecen mayor paralelismo.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference, endpoints de Hugging Face; también es viable exportarlo a ONNX o cuantizarlo a int8 para CPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, la latencia por lote pequeño en GPU debería ser de milisegundos, pero no se aportan cifras verificadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-full-contarga-reader | 184,4 M | 256 tokens (según uso) | Clasificación multietiqueta de 10 emociones (en) | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | 184,4 M | 512 tokens (nativo) | Modelo base (MLM) | MIT | Hugging Face |
| Modelos de emoción de etiqueta única basados en RoBERTa/BERT (p. ej., GoEmotions) | ~125-355 M | 512 tokens | Clasificación de emoción (a menudo 27 etiquetas de GoEmotions) | Variable | Hugging Face |

La comparación directa con otros clasificadores de emoción requiere verificar las métricas sobre el mismo conjunto de evaluación, dato que no está disponible en esta información. La principal diferencia frente a alternativas genéricas es su especialización en el corpus ContArgA y su esquema de umbrales ajustados por etiqueta.

## Limitaciones y advertencias

- Solo admite inglés; el rendimiento en otros idiomas no está evaluado y probablemente sea deficiente.
- El macro-F1 de validación es 0.416, relativamente modesto; en producción conviene validar sobre datos propios antes de confiar en las predicciones.
- Los umbrales por etiqueta están ajustados para este corpus concreto y pueden no transferirse bien a otros dominios; es recomendable recalibrarlos.
- Riesgo de alucinación de etiquetas: al ser multietiqueta con umbrales bajos (pride 0.10, fear 0.15), puede predecir emociones poco evidentes en textos ambiguos.
- Sesgos del corpus de entrenamiento (ContArgA, argumentación) pueden no representar otros géneros textuales como redes sociales o conversación espontánea.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero exige citar los papers de los corpus de entrenamiento indicados por el autor.
- El modelo se distribuye en float16; si se usa en CPU o se cuantiza, verificar que la precisión se mantiene.
- No es un modelo generativo: no debe usarse para tareas de generación de texto, razonamiento o diálogo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-full-contarga-reader
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Plataforma EmotionHub: https://www.emotionanalysis.de/
- Dataset ContArgA (reader) en formato unificado: https://www.emotionanalysis.de/datasets/#contarga@reader
- Paper del corpus: Greschner, Weber, Klinger (2026), "Trust Me, I Can Convince You: The Contextualized Argument Appraisal Framework and the ContArgA Corpus", LREC: https://aclanthology.org/2026.lrec-main.659/
