# bamnlp/emotionhub-xlmr-base-emotales-writer

## Resumen

EmoTales (writer) es un clasificador de emociones multi-etiqueta desarrollado por BamNLP (Universidad de Bamberg) y publicado bajo el identificador `bamnlp/emotionhub-xlmr-base-emotales-writer`. Se construye mediante fine-tuning del modelo base `FacebookAI/xlm-roberta-base` sobre el corpus EmoTales, un conjunto de cuentos populares con anotaciones emocionales descrito por Francisco, Hervás, Peinado y Gervás en 2012. El modelo resuelve una tarea de clasificación de texto: asignar una o varias de siete categorías emocionales (anger, disgust, fear, joy, sadness, surprise, none) a un fragmento de texto en inglés.

La arquitectura es la de XLM-RoBERTa base, un transformer encoder con 278.049.031 parámetros, adaptado como cabeza de clasificación de secuencias. A diferencia de un clasificador softmax convencional, emplea una capa sigmoide que produce una probabilidad independiente por emoción, permitiendo predicciones multi-etiqueta. El modelo aplica umbrales ajustados por clase (por ejemplo, 0.85 para joy y 0.10 para surprise) y, si ninguna emoción supera su umbral, devuelve la más probable.

Es relevante como pieza de un ecosistema más amplio de clasificación emocional orientado a análisis literario y de narrativa, con pesos en float16 y un tamaño de repositorio reducido (0.6 GB). Su licencia CC BY 4.0 facilita la reutilización con atribución, aunque el rendimiento reportado es modesto (macro-F1 de validación de 0.365), lo que lo sitúa como una herramienta especializada más que como un clasificador de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificación de secuencias |
| Parámetros totales | 278.049.031 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso trunca a 256 tokens; XLM-RoBERTa base soporta hasta 512 posiciones) |
| Tipos de cuantización | Pesos publicados en float16; no se documentan otras cuantizaciones |
| Idiomas soportados | en (inglés) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `FacebookAI/xlm-roberta-base`, un transformer encoder multilingüe preentrenado con enmascaramiento de tokens, al que se le añade una cabeza de clasificación sobre la representación del token especial de clasificación. La salida se interpreta con una función sigmoide que genera una probabilidad por cada una de las siete etiquetas, en lugar de una softmax mutuamente excluyente. Esto permite que un mismo texto active varias emociones simultáneamente, algo coherente con la naturaleza mixta de las emociones en textos narrativos.

El fine-tuning se realizó sobre el corpus EmoTales (writer), descrito en Francisco et al. (2012), que anota cuentos populares con emociones. La model card indica que el entrenamiento se ejecutó con semilla 13 y que se ajustaron umbrales por clase (anger 0.75, disgust 0.50, fear 0.75, joy 0.85, sadness 0.30, surprise 0.10, none 0.10). No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación de emociones multi-etiqueta en inglés sobre siete categorías: anger, disgust, fear, joy, sadness, surprise y none.
- Asignación de una probabilidad independiente por emoción mediante sigmoide, con umbrales ajustados por clase.
- Fallback a la emoción más probable cuando ninguna supera su umbral.
- Procesamiento de lotes de texto con tokenización y truncamiento configurables (el ejemplo usa `max_length=256`).
- Integración con la librería `transformers` mediante `AutoModelForSequenceClassification` y `AutoTokenizer`.
- Compatibilidad con text-embeddings-inference y endpoints compatibles, según las etiquetas del repositorio.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes, audio ni modo de razonamiento explícito.

## Casos de uso

- Análisis emocional de narrativa y literatura: el modelo permite etiquetar pasajes de cuentos y relatos con emociones múltiples, aprovechando su entrenamiento específico sobre el corpus EmoTales para estudios literarios y humanidades digitales.
- Moderación de contenido en foros y comentarios: al detectar combinaciones de anger, disgust o fear con probabilidades calibradas por umbral, puede priorizar revisiones humanas en comunidades en inglés.
- Investigación en psicología y análisis del discurso: la salida multi-etiqueta facilita estudiar emociones mixtas en corpus textuales, algo que un clasificador de etiqueta única no captura.
- Enriquecimiento de metadatos en pipelines de datos: puede ejecutarse por lotes sobre grandes colecciones de textos en inglés para añadir etiquetas emocionales que alimenten sistemas de búsqueda o recomendación.
- Monitorización de opinión pública: el análisis de emociones en reseñas o redes sociales permite construir series temporales de tono emocional, con la cautela de su macro-F1 moderado.
- Componente en sistemas de análisis de sentimiento más amplios: puede combinarse con clasificadores de polaridad para desambiguar casos en los que el sentimiento positivo o negativo no refleja la emoción concreta.
- Filtrado previo en atención al cliente: la detección temprana de frustración (anger) o decepción (sadness) en mensajes en inglés puede enrutar conversaciones a agentes especializados.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Macro-F1 de validación | 0.365 |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, ni comparaciones numéricas con modelos similares. El único dato de rendimiento reportado por el autor es el macro-F1 de validación de 0.365 sobre el corpus EmoTales (writer).

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 278 millones de parámetros en float16, los pesos ocupan aproximadamente 0.56 GB; con activaciones y overhead de tokenización, el consumo típico se sitúa en torno a 1-2 GB de VRAM para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; se puede ejecutar en tarjetas de consumo como GTX 1650, RTX 3060, RTX 4090, así como en A100 o H100 para despliegues de alto throughput.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer modernas, e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: `transformers` en PyTorch, text-embeddings-inference (según las etiquetas del repositorio), y endpoints compatibles; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-emotales-writer | 278 M | no disponible (truncado a 256 en el ejemplo) | Clasificación multi-etiqueta de emociones (en) | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 | Modelo base multilingüe (encoder) | MIT | Hugging Face |
| Clasificadores GoEmotions basados en RoBERTa | no disponible | no disponible | Clasificación multi-etiqueta de emociones (en) | variable | Hugging Face |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada. El modelo comparte arquitectura y tamaño con su base XLM-RoBERTa, del que se diferencia por el fine-tuning específico sobre EmoTales y por la licencia CC BY 4.0 en lugar de MIT.

## Limitaciones y advertencias

- Rendimiento modesto: el macro-F1 de validación de 0.365 indica una capacidad limitada para discriminar emociones, especialmente en clases minoritarias o ambiguas.
- Sesgo de dominio: el entrenamiento sobre un corpus de cuentos populares puede reducir la generalización a otros géneros como redes sociales, prensa o texto técnico.
- Solo inglés: aunque el modelo base XLM-RoBERTa es multilingüe, la model card declara únicamente inglés como idioma soportado, por lo que el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación: al ser un clasificador, no genera texto libre, pero puede producir etiquetas espurias en textos con emociones sutiles o mixtas.
- Umbrales ajustados al corpus de validación: los umbrales por clase (por ejemplo, 0.85 para joy o 0.10 para surprise) pueden no transferirse bien a otros dominios y requerir recalibración.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero la model card solicita citar los papers de los corpus de entrenamiento.
- Sin datos de benchmarks estándar ni de latencia/throughput, lo que dificulta estimar su comportamiento en producción a gran escala.
- Fecha de creación del repositorio (2026-11-23) y bajo número de descargas (2) y likes (0): ecosistema de validación externa muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-emotales-writer
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Sitio del proyecto: https://www.emotionanalysis.de/
- Referencia del corpus: Francisco, Hervás, Peinado, Gervás (2012). EmoTales: Creating a Corpus of Folk Tales with Emotional Annotations. Language Resources and Evaluation 46(3).
