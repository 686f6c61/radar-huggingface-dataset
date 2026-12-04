# bamnlp/emotionhub-xlmr-base-full-po-emo-reader

## Resumen

El modelo `emotionhub-xlmr-base-full-po-emo-reader` es un clasificador de emociones multilabel desarrollado por BamNLP (Universidad de Bamberg) para la plataforma emotionanalysis.de. Se construye mediante fine-tuning del encoder multilingüe FacebookAI/xlm-roberta-base y resuelve la tarea de asignar una o varias etiquetas emocionales a un texto corto, devolviendo una probabilidad independiente por emoción tras aplicar una sigmoide sobre los logits.

El modelo está especializado en emociones estéticas del corpus PO-EMO (poesía en alemán e inglés) combinadas con el conjunto compartido de etiquetas de emotionanalysis.de. Las etiquetas cubiertas son anger, fear, joy, sadness, none, nostalgia y suspense, con umbrales calibrados por clase (por ejemplo, sadness 0.70 frente a nostalgia 0.10), lo que refleja el desequilibrio del corpus original.

Es relevante para pipelines de análisis emocional en dominios literarios y creativos, donde las taxonomías emocionales estándar (Ekman) no bastan y se requieren categorías como nostalgia o suspense. Su tamaño compacto (278 millones de parámetros, 0,6 GB en float16) lo hace desplegable en infraestructura modesta, aunque su macro-F1 de validación (0,392) indica un rendimiento moderado que exige validación adicional antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificación multilabel |
| Parametros totales | 278.049.031 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso trunca a 256 tokens |
| Tipos de cuantizacion | pesos publicados en float16; cuantizaciones GGUF/INT8 no disponibles oficialmente |
| Idiomas soportados | de, en |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Etiquetas | anger, fear, joy, sadness, none, nostalgia, suspense |
| Umbrales por clase | anger 0.30, fear 0.15, joy 0.25, sadness 0.70, none 0.50, nostalgia 0.10, suspense 0.10 |
| Macro-F1 (validación) | 0.392 |
| Tamaño del repo | 0,6 GB |

## Arquitectura y entrenamiento

El modelo es un XLM-RoBERTa base (transformer encoder de 12 capas, dimensión oculta 768, 12 cabezas de atención, vocabulario SentencePiece de 250 002 tokens) al que se le añade una cabeza lineal de clasificación con una salida por etiqueta. La función de activación final es una sigmoide, lo que permite el enfoque multilabel: cada emoción se predice de forma independiente según su umbral calibrado. El entrenamiento se realizó con semilla 13 sobre el corpus PO-EMO (Haider, Eger, Kim, Klinger, Menninghaus, 2020, LREC), que anota emociones estéticas en poesía alemana e inglesa. No se documenta en la model card el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente a clasificación).

La innovación principal no está en la arquitectura, sino en la estrategia de umbrales ajustados por clase, que compensa el fuerte desbalanceo del corpus. La documentación indica que, si ninguna etiqueta supera su umbral, se devuelve la más probable, garantizando al menos una predicción. No se mencionan técnicas de decodificación especulativa ni atención lineal.

## Capacidades

- Clasificación multilabel de emociones en textos cortos en alemán e inglés.
- Salida de una probabilidad calibrada por emoción (sigmoide sobre logits).
- Etiquetas específicas para dominios literarios y creativos: nostalgia y suspense, además de las básicas.
- Gestión de textos sin carga emocional clara mediante la etiqueta `none`.
- Procesamiento por lotes (batching) con padding y truncamiento configurables.
- Integración nativa con la librería transformers y con text-embeddings-inference (endpoints compatibles).
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Análisis emocional de poesía y narrativa: el modelo está entrenado sobre PO-EMO, por lo que es adecuado para etiquetar corpus literarios con emociones estéticas (nostalgia, suspense) que las taxonomías estándar no capturan.
- Moderación de contenido creativo: clasificar textos de comunidades de escritura para detectar tonos de miedo, tristeza o enfado y enrutar revisiones humanas.
- Investigación en humanidades digitales: anotación asistida de grandes corpus literarios en alemán e inglés para estudios de recepción emocional.
- Enriquecimiento de metadatos editoriales: generar etiquetas emocionales por fragmento para sistemas de recomendación de lecturas.
- Análisis de reseñas y comentarios culturales: extraer perfiles emocionales de críticas de libros, cine o series en ambos idiomas.
- Filtrado previo en pipelines de atención al cliente creativa: detectar frustración o entusiasmo en mensajes cortos antes de derivar a un agente humano, siempre con validación adicional dado el F1 moderado.
- Preprocesado para modelos generativos: usar las etiquetas emocionales como condición o contexto en sistemas de generación de texto con control de tono.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 (validación, umbrales ajustados) | 0.392 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. El único dato de rendimiento reportado es el macro-F1 de validación de 0,392, que debe interpretarse con cautela por el desbalanceo del corpus y la presencia de etiquetas poco frecuentes.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 0,6 GB de pesos más overhead de activaciones; en la práctica cabe en cualquier GPU con 2 GB o más.
- En CPU es viable para lotes pequeños, con latencia de decenas de milisegundos por texto corto.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o profesional (A100, H100) para alto throughput; no requiere aceleradores de gama alta.
- Cabe holgadamente en GPU consumer, incluidas GTX 1650 o superiores con al menos 2 GB de VRAM.
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference (endpoints compatibles), exportación a ONNX; llama.cpp y Ollama no son opciones nativas para este encoder de clasificación.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-full-po-emo-reader | 278 M | no disponible (ejemplo a 256 tokens) | de, en | CC BY 4.0 | Multilabel con etiquetas estéticas (nostalgia, suspense); macro-F1 0,392 |
| FacebookAI/xlm-roberta-base | 278 M | 512 tokens | 100 idiomas | MIT | Modelo base sin fine-tuning emocional; requiere entrenamiento propio |
| j-hartmann/emotion-english-distilroberta-base | 82 M | 512 tokens | en | Apache 2.0 | Clasificador de 7 emociones Ekman en inglés; no cubre alemán ni emociones estéticas |
| bhadresh-savani/bert-base-uncased-emotion | 110 M | 512 tokens | en | Apache 2.0 | Clasificador de 6 emociones en inglés; monolingüe y sin etiquetas literarias |

No se dispone de comparativas directas con otros modelos de la familia emotionhub de BamNLP en la información proporcionada.

## Limitaciones y advertencias

- El macro-F1 de validación (0,392) es moderado; el rendimiento por clase puede variar mucho y las etiquetas minoritarias (nostalgia, suspense) son propensas a errores.
- Entrenado sobre poesía; su comportamiento en otros dominios (redes sociales, atención al cliente, prensa) no está validado y puede degradarse.
- Solo cubre alemán e inglés; otros idiomas no están soportados aunque el modelo base sea multilingüe.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de falsos positivos/negativos en la clasificación, especialmente con umbrales bajos como nostalgia (0,10).
- Los sesgos del corpus PO-EMO (selección literaria, anotadores concretos) pueden propagarse a las predicciones.
- Licencia CC BY 4.0: permite uso comercial con atribución; es obligatorio citar los papers de los corpus de entrenamiento según la model card.
- La longitud de contexto efectiva no está documentada; el ejemplo oficial trunca a 256 tokens, por lo que textos largos pueden perder información emocional.
- No debe usarse como único mecanismo en decisiones sensibles (moderación, salud mental) sin revisión humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-full-po-emo-reader
- Plataforma emotionanalysis.de: https://www.emotionanalysis.de/
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Paper PO-EMO (Haider et al., 2020, LREC): no disponible enlace directo en la información proporcionada
- Repositorio del autor BamNLP: no disponible enlace directo en la información proporcionada
