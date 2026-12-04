# bamnlp/emotionhub-xlmr-base-dims-emotales-writer

## Resumen

EmoTales (writer) es un modelo de clasificación de texto especializado en el análisis de emociones, desarrollado por el grupo bamnlp y publicado en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo base FacebookAI/xlm-roberta-base, orientado a la predicción multi-etiqueta de categorías emocionales y de las dimensiones afectivas valencia, arousal y dominancia (modelo VAD). El modelo forma parte del ecosistema EmotionHub, accesible a través de emotionanalysis.de.

El modelo resuelve la tarea de inferir el estado emocional expresado en un texto en inglés, combinando dos tipos de salida: por un lado, siete categorías emocionales discretas (anger, disgust, fear, joy, sadness, surprise y none) con umbrales de decisión definidos en un fichero `card.json`; por otro, tres dimensiones continuas de valencia, arousal y dominancia, originalmente en escala 1-9 y reescaladas al rango 0-1.

Es relevante en el contexto de la investigación en análisis emocional porque se publica como parte de una familia de modelos comparables bajo una misma arquitectura y metodología, con semillas y corpus documentados, lo que facilita la reproducibilidad. Su tamaño (278 millones de parámetros) y su licencia permisiva (CC BY 4.0) lo hacen adecuado para experimentación académica y prototipado. No obstante, el propio autor advierte que se entrenó con un único corpus y que su rendimiento de validación es bajo (Pearson r de 0,157 para las dimensiones valoradas), por lo que debe considerarse un modelo de investigación más que una herramienta de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabezas de clasificación lineales |
| Parametros totales | 278.049.031 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (máximo de XLM-RoBERTa base; el ejemplo de uso trunca a 256) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones GGUF publicadas) |
| Idiomas soportados | en (inglés) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (modelo) y `heads.pt` (cabezas auxiliares en PyTorch) |

## Arquitectura y entrenamiento

El modelo se construye sobre XLM-RoBERTa base, un transformer encoder de tipo RoBERTa multilingüe con 278 millones de parámetros. Sobre la representación del primer token (CLS) de la última capa oculta se aplican cabezas de salida independientes: una para las categorías emocionales y otra para las dimensiones VAD. Cada cabeza es un pequeño perceptrón multicapa (dropout, capa lineal de tamaño oculto, activación tanh, dropout y capa lineal final) que produce logits sobre los que se aplica sigmoid, quedando todas las salidas en el rango 0-1. Las cabezas se distribuyen por separado en el fichero `heads.pt` y se cargan dinámicamente según la configuración de `card.json`.

El ajuste fino se realizó exclusivamente sobre el corpus EmoTales (writer), un conjunto de cuentos populares con anotaciones emocionales descrito en Francisco, Hervás, Peinado y Gervás (2012). El autor indica que se entrenó con una sola semilla (seed 13) y sobre un único corpus, lo que limita la generalización. No se documentan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de técnicas de RLHF o DPO, que en un modelo encoder de clasificación no resultan de aplicación habitual.

## Capacidades

- Clasificación multi-etiqueta de emociones discretas: anger, disgust, fear, joy, sadness, surprise y none, con umbrales configurables en `card.json`.
- Predicción de dimensiones afectivas continuas: valencia, arousal y dominancia, en rango 0-1 (reescaladas desde la escala original 1-9).
- Procesamiento de texto en inglés con contexto de hasta 512 tokens.
- Salidas numéricas interpretables por categoría y por dimensión, aptas para análisis agregado o visualización.
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- No dispone de capacidades de visión, audio ni modo de razonamiento explícito (thinking mode).
- Capacidad multilingüe limitada: aunque el modelo base es multilingüe, el ajuste fino se realizó solo con datos en inglés y la model card declara únicamente inglés.

## Casos de uso

- Análisis de sentimiento emocional en reseñas y redes sociales: el modelo permite etiquetar textos cortos en inglés con categorías emocionales y puntuaciones VAD, útil para monitorización de opinión pública o estudios de mercado.
- Investigación en psicolingüística y análisis literario: al estar entrenado sobre un corpus de cuentos populares, es adecuado para analizar la carga emocional de narrativas y comparar arcos emocionales entre relatos.
- Moderación de contenido asistida: las puntuaciones de arousal y valencia pueden emplearse como señal complementaria para priorizar la revisión humana de mensajes potencialmente conflictivos.
- Enriquecimiento de datasets: generación de anotaciones automáticas de emoción y VAD sobre grandes volúmenes de texto en inglés para su posterior revisión o uso como preetiquetado.
- Sistemas de recomendación sensibles al tono: incorporar la dimensión emocional de reseñas o descripciones para ajustar recomendaciones de contenido (libros, películas, artículos).
- Análisis de conversaciones de atención al cliente: detectar el estado emocional del usuario en transcripciones en inglés para derivar casos con alta carga de frustración o enfado.
- Prototipado rápido en entornos de investigación: su tamaño moderado permite ejecutarlo en CPU o GPU de gama media para experimentos exploratorios sin infraestructura dedicada.

## Benchmarks y rendimiento

| Tarea | Métrica | Resultado |
|---|---|---|
| Dimensiones valoradas (valencia, arousal, dominancia) | Pearson r | 0,157 |
| Categorías sí/no (emociones discretas) | Macro-F1 | no disponible en la información proporcionada |

El autor solo reporta el valor agregado de validación (Pearson r = 0,157 para las dimensiones valoradas). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni comparativas numéricas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,1 GB (278 M parámetros × 4 bytes), más el overhead de activaciones y tokenización.
- VRAM estimada en FP16/BF16: aproximadamente 0,6 GB, holgada en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, T4). En CPU también es viable para volúmenes moderados.
- Cabe en GPU consumer sin problemas, incluidas las integradas de gama media-alta.
- Opciones de despliegue: transformers (biblioteca nativa), text-embeddings-inference (etiqueta `text-embeddings-inference` en el repo) y endpoints compatibles (etiqueta `endpoints_compatible`). No se han publicado pesos GGUF, por lo que llama.cpp y Ollama no son opciones directas sin conversión manual.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU y aceptable en CPU para lotes pequeños.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-dims-emotales-writer | 278 M | 512 | Emoción + VAD (inglés) | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 | Modelo base multilingüe | MIT | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | ~82 M | 512 | Emoción (7 clases, inglés) | MIT | Hugging Face |
| cardiffnlp/twitter-roberta-base-emotion | ~125 M | 512 | Emoción (4 clases, inglés) | MIT | Hugging Face |

La comparativa se ofrece a título orientativo: no se dispone de resultados de benchmarks comparables en la información proporcionada, por lo que no es posible establecer una jerarquía de rendimiento entre estos modelos. La principal diferencia de este modelo frente a las alternativas es la salida conjunta de categorías emocionales y dimensiones VAD, así como su origen en un corpus literario concreto (EmoTales).

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo se entrenó con un único corpus (EmoTales), lo que restringe su generalización a otros dominios.
- El rendimiento de validación es bajo: Pearson r de 0,157 para las dimensiones valoradas, lo que indica una correlación débil con las anotaciones humanas.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre cuentos populares, puede reflejar sesgos culturales y de género presentes en ese material.
- Riesgo de alucinación: al ser un modelo de clasificación, no genera texto libre, pero puede producir puntuaciones fuera de rango o poco fiables en textos atípicos o muy alejados del dominio de entrenamiento.
- Limitación de idioma: solo se declara inglés; aunque el modelo base es multilingüe, el ajuste fino no cubre otros idiomas.
- Limitación de contexto: máximo de 512 tokens; textos más largos deben truncarse, lo que puede perder información emocional relevante.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución; además, el autor pide citar los papers del corpus de entrenamiento, lo que conviene verificar antes de un despliegue en producción.
- Caveat para producción: dado el bajo rendimiento reportado y la falta de benchmarks estándar, no se recomienda su uso en sistemas críticos sin una evaluación previa sobre datos propios y una revisión humana de las salidas.
- Requiere cargar manualmente las cabezas desde `heads.pt` y aplicar los umbrales de `card.json`; un uso incorrecto de estos ficheros produce salidas mal calibradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-dims-emotales-writer
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Sitio del proyecto: https://emotionanalysis.de
- Paper del corpus EmoTales: Francisco, V., Hervás, R., Peinado, F., Gervás, P. (2012). EmoTales: Creating a Corpus of Folk Tales with Emotional Annotations. Language Resources and Evaluation 46(3).
