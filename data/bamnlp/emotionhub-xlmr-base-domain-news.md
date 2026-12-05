# bamnlp/emotionhub-xlmr-base-domain-news

## Resumen

EmotionHub XLM-R Base (dominio noticias) es un clasificador multietiqueta de emociones desarrollado por BamNLP, el grupo de investigación en procesamiento del lenguaje natural de la Universidad de Bamberg, en el marco de la plataforma emotionanalysis.de. El modelo parte de FacebookAI/xlm-roberta-base y se ha ajustado de forma específica sobre titulares de noticias en alemán e inglés, dos dominios en los que la detección de emociones resulta especialmente difícil por la brevedad del texto y la densidad informativa.

El modelo resuelve la tarea de asignar, a un texto corto, una o varias de nueve categorías emocionales (anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust y none) mediante una cabeza de clasificación con activación sigmoide, lo que permite que varias emociones coexistan en una misma frase. Cada etiqueta tiene un umbral calibrado de forma independiente, lo que ajusta el equilibrio entre precisión y cobertura según la emoción.

Con 278 millones de parámetros, pesos en float16 y una longitud de entrada de 256 tokens, es un modelo compacto pensado para inferencia de bajo coste en pipelines de análisis de noticias, monitorización mediática y moderación de contenido. Su relevancia actual radica en que ofrece una alternativa ligera y multilingüe (de/en) a clasificadores monolingües, con pesos abiertos bajo licencia CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificación multietiqueta |
| Parametros totales | 278.050.569 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (truncación indicada en el ejemplo de uso; máximo del backbone XLM-R: 512) |
| Tipos de cuantizacion | Pesos publicados en float16; cuantización a int8/int4 no documentada por el autor |
| Idiomas soportados | de, en |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (repo de 1,1 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (fine-tuning) supervisado de XLM-RoBERTa base, un transformer encoder de 12 capas y 278 millones de parámetros con tokenizador SentencePiece multilingüe. La cabeza de clasificación emite nueve logits, uno por emoción, y la inferencia aplica una sigmoide independiente a cada uno de ellos; se predice una emoción cuando su probabilidad supera el umbral ajustado definido en `card.json` (anger 0.40, disgust 0.35, fear 0.45, joy 0.90, sadness 0.60, surprise 0.25, shame_guilt 0.65, trust 0.25, none 0.20). Si ninguna supera su umbral, se devuelve la más probable.

El entrenamiento se realizó con semilla 13 sobre dos corpus de titulares de noticias en formato unificado: GoodNewsEveryone (Bostan, Kim y Klinger, 2020, LREC), con anotación de experimentador, y GerSti (Doan Dang, Oberländer y Klinger, 2021, KONVENS), centrado en la detección de estímulos emocionales en titulares alemanes. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente en clasificación). Los pesos se publican en float16.

## Capacidades

- Clasificación multietiqueta de emociones en textos cortos, con nueve categorías y umbrales calibrados por etiqueta.
- Detección simultánea de varias emociones en un mismo texto (por ejemplo, joy y trust, o fear y sadness).
- Procesamiento bilingüe alemán-inglés gracias al tokenizador y los embeddings multilingües de XLM-R.
- Especialización en el dominio de noticias: titulares y frases breves de carácter informativo.
- Salida de probabilidades por emoción, lo que permite umbrales personalizados en producción.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Monitorización mediática: clasificar en tiempo real titulares de agencias y medios en alemán e inglés para detectar la carga emocional de la cobertura y generar series temporales de tono por tema o medio.
- Análisis de reputación de marca: procesar menciones y titulares que citan a una empresa y agregar las probabilidades de anger, fear o trust para alertar de crisis reputacionales incipientes.
- Moderación de comentarios y titulares: usar las probabilidades por emoción como señal auxiliar para priorizar la revisión humana de contenido potencialmente hostil (anger, disgust) en foros y secciones de comentarios.
- Investigación en ciencias sociales y comunicación: etiquetar corpus de noticias a gran escala con emociones para estudios de framing, polarización o evolución del discurso público, aprovechando los umbrales ajustados y la salida probabilística.
- Enriquecimiento de pipelines de búsqueda y recomendación: añadir metadatos emocionales a artículos para filtrar o recomendar contenido según el tono deseado por el usuario.
- Análisis de sentimiento fino en atención al cliente: complementar clasificadores binarios positivo/negativo con categorías como shame_guilt o surprise en transcripciones cortas de tickets, siempre que el texto esté en alemán o inglés.
- Filtrado previo en datasets de entrenamiento: descartar o etiquetar titulares con alta carga emocional antes de usarlos en el entrenamiento de otros modelos, reduciendo sesgos de tono.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 en validación | 0.488 |

No se han publicado en la información disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) ni desgloses por emoción o por idioma. El único dato de rendimiento reportado por el autor es el macro-F1 de validación de 0.488.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: en torno a 0,6 GB para los pesos, más overhead de activaciones y tokenizador; en la práctica, menos de 1,5 GB para lotes pequeños.
- VRAM estimada en float32: aproximadamente 1,1 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060, RTX 4060 o superior es suficiente. Para alto throughput, A10G, L4 o A100.
- Cabe holgadamente en GPU de consumo (GTX 1650, RTX 3050 en adelante) e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: transformers con PyTorch, Text Embeddings Inference (el repo incluye la etiqueta `text-embeddings-inference`), endpoints compatibles de Hugging Face, ONNX Runtime y exportación a GGUF para llama.cpp aunque no está documentada por el autor.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU (miles de textos cortos por segundo en lote), pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Tarea | Licencia |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-domain-news | 278 M | 256 tokens | de, en | Clasificación multietiqueta de emociones (9 clases) | CC BY 4.0 |
| FacebookAI/xlm-roberta-base | 278 M | 512 tokens | 100 idiomas | Modelo base (representaciones) | MIT |
| Clasificadores de emociones monolingües basados en RoBERTa o BERT | ~110-125 M | 512 tokens | 1 idioma | Clasificación de emociones | variable |

No se dispone en la información proporcionada de resultados de benchmarks comparativos con alternativas de la misma categoría, por lo que la comparación se limita a parámetros, contexto, idiomas y licencia.

## Limitaciones y advertencias

- El macro-F1 de validación de 0.488 es moderado; el rendimiento real puede variar notablemente según la emoción y el dominio, y no se han publicado métricas por clase.
- El modelo está entrenado exclusivamente con titulares de noticias en alemán e inglés; su uso en textos largos, conversacionales o de otros dominios puede degradarse.
- La ventana de 256 tokens trunca textos largos; no es adecuado para documentos completos sin segmentación previa.
- Riesgo de falsos positivos y negativos por los umbrales ajustados: joy tiene un umbral muy alto (0.90) y surprise muy bajo (0.25), lo que desequilibra la sensibilidad entre emociones.
- Puede heredar sesgos de los corpus de origen (GoodNewsEveryone y GerSti) en cuanto a temas, géneros periodísticos y distribución cultural.
- Es un clasificador, no un generador: no produce explicaciones ni razonamiento, solo probabilidades por etiqueta.
- Licencia CC BY 4.0: permite uso comercial con atribución; es obligatorio citar los papers de los corpus de entrenamiento (GoodNewsEveryone y GerSti) además del modelo.
- No hay información sobre calibración fuera del conjunto de validación ni sobre robustez ante texto adversarial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-domain-news
- Plataforma Emotion Analysis (Universidad de Bamberg): https://www.emotionanalysis.de/
- Datasets en formato unificado: https://www.emotionanalysis.de/datasets/
- Paper GoodNewsEveryone (LREC 2020): https://aclanthology.org/2020.lrec-1.194/
- Paper GerSti (KONVENS 2021): https://aclanthology.org/2021.konvens-1.7/
- Modelo base XLM-RoBERTa: https://huggingface.co/FacebookAI/xlm-roberta-base
