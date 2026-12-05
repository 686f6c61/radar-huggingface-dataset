# bamnlp/emotionhub-xlmr-base-general

## Resumen

EmotionHub XLM-R Base General es un clasificador de emociones multietiqueta desarrollado por BamNLP (Universidad de Bamberg) y publicado bajo el paraguas del proyecto emotionanalysis.de. Se construye mediante ajuste fino del modelo multilingüe FacebookAI/xlm-roberta-base y resuelve la tarea de asignar una o varias emociones a un texto corto, con un total de nueve etiquetas posibles: anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust y none.

El modelo se distribuye como un clasificador de secuencias de 278.050.569 parámetros totales, con pesos en float16 y un repositorio de 1,7 GB. A diferencia de los clasificadores de sentimiento binarios, emplea una activación sigmoide sobre los logits para producir una probabilidad independiente por emoción, lo que permite detectar emociones coexistentes en un mismo texto. El umbral de decisión de cada etiqueta está calibrado individualmente y se publica en un fichero card.json junto con los pesos.

Su relevancia actual radica en que unifica diez corpus distintos de anotación emocional (tanto en inglés como en alemán) bajo un formato común y una única cabecera de clasificación, algo poco habitual en la literatura. Está pensado para investigadores y desarrolladores que necesiten análisis emocional fino en textos de redes sociales, titulares de noticias o narrativas personales, con soporte de despliegue vía transformers y text-embeddings-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabecera de clasificación multietiqueta |
| Parametros totales | 278.050.569 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de XLM-RoBERTa base); en el ejemplo de uso se trunca a 256 |
| Tipos de cuantizacion | no disponible (pesos publicados en float16) |
| Idiomas soportados | aleman (de), ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de XLM-RoBERTa base, un encoder transformer de 12 capas y 768 dimensiones ocultas entrenado originalmente sobre corpus multilingües. Sobre esa base se añade una cabeza de clasificación de tipo `AutoModelForSequenceClassification` con nueve salidas, una por emoción. La inferencia aplica una sigmoide sobre los logits para obtener probabilidades independientes por etiqueta, en lugar del softmax típico de la clasificación multiclase.

El ajuste fino se realizó con semilla 13 sobre diez corpus anotados manualmente y unificados en el formato común de emotionanalysis.de: enISEAR, deISEAR, crowd-enVent, x-enVENT, SSEC, REMAN, GoodNewsEveryone, GerSti, MMEmo y ContArgA. Estos corpus cubren distintos roles anotativos (writer, experiencer, reader, not-specified) y géneros que van de descripciones de eventos personales a titulares de noticias y argumentos. La model card no detalla el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; tampoco se documenta ninguna innovación arquitectónica adicional más allá del ajuste fino estándar. Los umbrales por etiqueta (anger 0.40, disgust 0.50, fear 0.55, joy 0.65, sadness 0.45, surprise 0.30, shame_guilt 0.60, trust 0.25, none 0.50) fueron ajustados y se distribuyen en `card.json`.

## Capacidades

- Clasificación multietiqueta de emociones en textos cortos, con probabilidad independiente por cada una de las nueve etiquetas.
- Detección de emociones coexistentes: un mismo texto puede activar varias etiquetas si superan su umbral específico.
- Etiqueta `none` para textos sin carga emocional detectable, evitando forzar una emoción cuando ninguna alcanza su umbral.
- Procesamiento bilingüe alemán-inglés, heredado del preentrenamiento multilingüe de XLM-R.
- Clasificación a nivel de fragmento (truncamiento a 256 tokens en el ejemplo oficial), adecuada para frases, titulares y publicaciones breves.
- Integración con la librería transformers y con text-embeddings-inference para servir el modelo como endpoint compatible.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión ni audio: es un clasificador discriminativo, no un modelo generativo.

## Casos de uso

- Monitorización de redes sociales: clasificar publicaciones y comentarios en alemán e inglés para detectar emociones dominantes (ira, miedo, alegría) y activar alertas de moderación cuando la probabilidad de anger o fear supere el umbral calibrado.
- Análisis de opinión de clientes: procesar reseñas y tickets de soporte para etiquetar la carga emocional (frustración, satisfacción, confianza) y priorizar los casos con mayor probabilidad de sadness o anger.
- Investigación en psicología y lingüística computacional: anotar corpus de eventos personales con las nueve emociones y comparar la distribución emocional entre distintos géneros textuales, aprovechando que el modelo unifica diez corpus anotados.
- Análisis de titulares de noticias: detectar el tono emocional de titulares en alemán e inglés (por ejemplo, surprise o fear en coberturas de crisis) para estudios de framing mediático.
- Filtrado previo en pipelines de moderación de contenido: usar la salida multietiqueta como señal de entrada para sistemas de revisión humana, reduciendo el volumen de textos a inspeccionar.
- Enriquecimiento de datasets para entrenamiento de modelos generativos: etiquetar automáticamente grandes volúmenes de texto con emociones para construir corpus de instrucciones o de evaluación con anotación emocional débil.
- Análisis de argumentación: aprovechar el corpus ContArgA incluido en el entrenamiento para clasificar la carga emocional de argumentos y apoyar estudios sobre persuasión.

## Benchmarks y rendimiento

La única métrica publicada en la información disponible es la validación macro-F1, que alcanza 0,567. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, y no procede extrapolar cifras.

| Metrica | Valor |
|---|---|
| Validacion macro-F1 | 0,567 |

## Requisitos de hardware

- VRAM estimada para inferencia: en float16 los 278 millones de parámetros ocupan aproximadamente 556 MB de pesos; con overhead de activaciones y tokenizador, el consumo típico ronda 1-2 GB en GPU.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o superior funciona sin problemas. Para lotes grandes se recomienda A10G, L4 o A100.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1660, RTX 2060 en adelante) e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference (el repo incluye el tag `text-embeddings-inference` y `endpoints_compatible`), y exportación a ONNX no documentada en la información disponible. No se menciona soporte de llama.cpp ni Ollama, al no ser un modelo generativo.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo y la longitud de secuencia truncada a 256 tokens, se espera un throughput alto en GPU, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Tarea | Licencia |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-general | 278 M | 512 | de, en | Clasificacion multietiqueta de 9 emociones | CC BY 4.0 |
| FacebookAI/xlm-roberta-base | 278 M | 512 | 100 | Modelo base (no clasificador) | MIT |
| Modelos de sentimiento tipo cardiffnlp/twitter-roberta-base-sentiment | ~125 M | 512 | en | Sentimiento (positivo/negativo/neutro) | MIT |
| Modelos de emociones tipo j-hartmann/emotion-english-distilroberta-base | ~82 M | 512 | en | Clasificacion de 7 emociones (multiclase) | MIT |

La comparación con alternativas concretas de clasificación emocional bilingüe alemán-inglés no está disponible en la información proporcionada; los modelos citados se incluyen como referencia de categoría, no como evaluación directa.

## Limitaciones y advertencias

- El rendimiento es moderado: un macro-F1 de validación de 0,567 indica que la clasificación es útil como señal débil, pero no fiable para decisiones automáticas de alto riesgo sin revisión humana.
- Los umbrales por etiqueta están calibrados sobre el conjunto de validación del autor; pueden no transferirse bien a dominios distintos de los corpus de entrenamiento (redes sociales, noticias, narrativa personal).
- Solo cubre alemán e inglés; textos en otras lenguas pueden producir predicciones sin sentido.
- La ventana efectiva de 256 tokens en el ejemplo oficial limita el análisis a fragmentos cortos; textos largos requieren troceado previo.
- Riesgo de falsos positivos y negativos en emociones con umbral bajo (trust 0,25, surprise 0,30) y de infradetección en las de umbral alto (joy 0,65, shame_guilt 0,60).
- No se documentan análisis de sesgos por género, origen o registro lingüístico; los corpus de origen (noticias, redes sociales, narrativa) pueden introducir sesgos de dominio.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero obliga a citar los papers de los corpus de entrenamiento listados en la model card.
- No es un modelo generativo: no admite instrucciones en lenguaje natural, tool calling ni razonamiento; su uso está restringido a clasificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-general
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Plataforma emotionanalysis.de: https://www.emotionanalysis.de/
- Datasets en formato unificado: https://www.emotionanalysis.de/datasets/
- Troiano, Padó, Klinger (2019), enISEAR y deISEAR: https://aclanthology.org/P19-1391/
- Troiano, Oberländer, Klinger (2023), crowd-enVent: https://doi.org/10.1162/coli_a_00461
- Troiano, Oberländer, Wegge, Klinger (2022), x-enVENT: https://aclanthology.org/2022.lrec-1.146/
- Schuff et al. (2017), SSEC: https://aclanthology.org/W17-5203/
- Kim, Klinger (2018), REMAN: https://aclanthology.org/C18-1114/
- Bostan, Kim, Klinger (2020), GoodNewsEveryone: https://aclanthology.org/2020.lrec-1.194/
- Doan Dang, Oberländer, Klinger (2021), GerSti: https://aclanthology.org/2021.konvens-1.7/
- Khlyzova, Silberer, Klinger (2022), MMEmo: https://aclanthology.org/2022.wassa-1.1/
- Greschner, Weber, Klinger (2026), ContArgA: https://aclanthology.org/2026.lrec-main.659/
