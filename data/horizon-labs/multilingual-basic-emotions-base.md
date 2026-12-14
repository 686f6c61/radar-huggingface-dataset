# Horizon-Labs/multilingual-basic-emotions-base

## Resumen

Multilingual basic emotions (base) es un modelo de clasificación de texto desarrollado por Horizon-Labs que asigna a un fragmento de texto una de las seis emociones básicas de Ekman (anger, disgust, fear, joy, sadness, surprise) más la categoría neutral. Se construye sobre el encoder jhu-clsp/mmBERT-base, un transformer de 307 millones de parámetros derivado de ModernBERT, y se distribuye con licencia Apache-2.0. Su principal valor diferencial es que traslada el esquema de siete etiquetas de los clasificadores emocionales ingleses de referencia (j-hartmann/emotion-english-distilroberta-base y michellejieli/emotion_text_classifier) a cerca de 35 idiomas, manteniendo el mismo orden de etiquetas para que pueda sustituirlos sin cambios en el código existente.

El modelo resuelve el problema de la clasificación emocional multilingüe de grano grueso: en lugar de requerir un modelo por idioma, ofrece una única cabeza softmax sobre siete clases que funciona en inglés, alemán, francés, español, portugués, italiano, neerlandés, polaco, checo, rumano, sueco, danés, finés, húngaro, griego, ruso, ucraniano, tártaro, turco, árabe, persa, urdu, hebreo, hindi, bengalí, amárico, suajili, chino, japonés, coreano, vietnamita, tailandés e indonesio, entre otros.

Es relevante ahora porque la evaluación publicada en la model card sobre el benchmark BRIGHTER (SemEval-2025 Task 11) muestra una ventaja amplia frente a los clasificadores ingleses previos en textos multilingües, y porque incluye pesos ONNX cuantizados a int8 (641 MB) que conservan la etiqueta superior del modelo fp32 en el 99,8% de los textos de referencia. Con 8k tokens de contexto y un tamaño de 3,1 GB de repositorio, se posiciona como una alternativa práctica para pipelines de moderación, análisis de opinión y monitorización de conversaciones en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder ModernBERT (mmBERT-base) para clasificación de texto |
| Parámetros totales | 307.535.623 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantización | ONNX int8 (embeddings cuantizados, 641 MB); fp32 en safetensors y ONNX |
| Idiomas soportados | Multilingüe, aproximadamente 35 idiomas (en, de, fr, es, pt, it, nl, pl, cs, ro, sv, da, fi, hu, el, ru, uk, tt, tr, ar, fa, ur, he, hi, bn, am, sw, zh, ja, ko, vi, th, id) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (incluye variante cuantizada int8) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT, concretamente una adaptación de jhu-clsp/mmBERT-base, con 307 millones de parámetros y una ventana de contexto de 8.192 tokens. Sobre el encoder se añade una cabeza de clasificación que produce una distribución softmax única sobre siete etiquetas (anger, disgust, fear, joy, neutral, sadness, surprise), de modo que un texto con emociones mixtas recibe probabilidad repartida entre varias clases y el consumidor puede usar las puntuaciones completas en lugar de solo la etiqueta superior. La arquitectura ModernBERT incorpora attention con RoPE y mecanismos de eficiencia propios de la familia, lo que permite procesar contextos largos con coste razonable en inferencia.

Los datos de entrenamiento declarados en la model card son HuggingFaceFW/fineweb-2 y HuggingFaceFW/fineweb. La model card describe un proceso de destilación desde un modelo profesor (Qwen/Qwen3.8-27B, 27B parámetros, Apache-2.0) mediante prompting, y fija un umbral de calidad previo al entrenamiento: en los 14 idiomas de entrenamiento evaluados en BRIGHTER, emotion AUC de al menos 0,836 y emotion-vs-neutral AUC de al menos 0,774, sin pérdida frente a su modelo GoEmotions sobre los 28 conjuntos. La media de dos semillas alcanzó 0,853 de emotion AUC, 0,842 de emotion-vs-neutral y 0,764 sobre los 28 conjuntos; se publicó la semilla con mejor acuerdo en validación. Una versión pequeña que obtuvo 0,834 no se liberó por quedar por debajo del umbral. No se detalla en la información disponible el número exacto de tokens de entrenamiento ni la composición porcentual del dataset, ni si se aplicaron fases de RLHF o DPO (en un clasificador discriminativo no serían el mecanismo habitual).

## Capacidades

- Clasificación de emociones en siete clases (anger, disgust, fear, joy, neutral, sadness, surprise) con distribución softmax completa, no solo etiqueta argmax.
- Etiquetas idénticas y en el mismo orden que j-hartmann/emotion-english-distilroberta-base y michellejieli/emotion_text_classifier, lo que permite sustituir estos modelos sin reescribir el código de postproceso.
- Cobertura multilingüe de aproximadamente 35 idiomas, incluidos idiomas de bajos recursos como suajili, amárico, tártaro, urdu o bengalí.
- Manejo de textos largos de hasta 8.192 tokens, útil para documentos, hilos de conversación o reseñas extensas.
- Detección de emoción frente a neutral mediante la puntuación 1 - P(neutral), útil para filtrar textos sin carga emocional.
- Capacidad de representar emociones mixtas asignando probabilidad a varias clases simultáneamente.
- Inferencia ONNX con variante int8 que mantiene la etiqueta superior en el 99,8% de los textos de referencia.
- No soporta tool calling, function calling, agentes, visión, audio ni modos de razonamiento extendido: es un clasificador de texto puro.

## Casos de uso

- Moderación de comunidades multilingües: clasificar mensajes en foros y chats en busca de anger, disgust o fear para priorizar revisiones humanas, aprovechando la cobertura de 35 idiomas con un único modelo y la distribución softmax para fijar umbrales por emoción.
- Análisis de sentimiento y emoción en reseñas de producto: procesar reseñas de hasta 8k tokens en varios idiomas y agregar las puntuaciones de joy, sadness o anger por mercado para detectar caídas de satisfacción.
- Monitorización de atención al cliente: puntuar transcripciones de conversaciones de soporte en tiempo casi real y activar alertas cuando la probabilidad de anger o disgust supera un umbral, con la ventaja de que el modelo int8 de 641 MB cabe en infraestructura modesta.
- Investigación en ciencias sociales: anotar corpus multilingües con las seis emociones de Ekman y la clase neutral, usando las puntuaciones continuas para análisis estadísticos en lugar de etiquetas discretas.
- Enrutamiento de contenido en redes sociales: detectar textos con carga emocional alta (1 - P(neutral)) para dirigirlos a colas de revisión o a sistemas de recomendación sensibles al tono.
- Análisis de opinión pública en prensa y redes: agregar la distribución emocional de menciones sobre una marca o evento por idioma y por franja temporal, sustituyendo clasificadores ingleses que pierden rendimiento fuera del inglés.
- Preprocesado para pipelines de moderación de contenido generado por usuarios: usar la salida del modelo como feature adicional en un clasificador de toxicidad o en un sistema de triaje previo a revisión humana.

## Benchmarks y rendimiento

Evaluación sobre BRIGHTER (SemEval-2025 Task 11, track A; CC-BY-4.0), solo splits de test, con métricas por idioma y promediadas. emotion AUC es el ROC AUC medio de las seis emociones; emotion vs neutral es el ROC AUC de 1 - P(neutral); hit es la proporción de textos emocionales cuya emoción superior coincide con alguna anotada.

| Modelo | Parámetros | Licencia | 14 idiomas entrenados: emotion AUC | emotion vs neutral AUC | top-emotion hit | 28 conjuntos: emotion AUC | 14 idiomas no entrenados: emotion AUC |
|---|---|---|---|---|---|---|---|
| Este modelo | 307M | Apache-2.0 | 0,853 | 0,841 | 0,727 | 0,764 | 0,675 |
| j-hartmann/emotion-english-distilroberta-base | 82M | no declarada | 0,610 | 0,564 | 0,324 | 0,579 | 0,549 |
| j-hartmann/emotion-english-roberta-large | 355M | no declarada | 0,630 | 0,598 | 0,344 | 0,589 | 0,548 |
| michellejieli/emotion_text_classifier | 82M | no declarada | 0,607 | 0,607 | 0,371 | 0,576 | 0,545 |
| MilaNLProc/xlm-emo-t | 278M | no declarada | 0,836 | 0,665 | 0,757 | 0,749 | 0,661 |
| Horizon-Labs/multilingual-emotions-base (GoEmotions agrupado) | 307M | Apache-2.0 | 0,812 | 0,764 | 0,638 | 0,733 | 0,655 |
| Qwen/Qwen3.8-27B (profesor, con prompting) | 27B | Apache-2.0 | 0,857 | 0,875 | 0,799 | 0,791 | 0,726 |

Rendimiento por idioma entrenado (emotion AUC):

| Idioma | n | Este modelo | j-hartmann distilroberta | GoEmotions base agrupado |
|---|---|---|---|---|
| Chino | 5284 | 0,864 | 0,533 | 0,817 |
| Alemán | 5208 | 0,849 | 0,600 | 0,750 |
| Inglés | 5528 | 0,806 | 0,750 | 0,752 |
| Español | 3390 | 0,897 | 0,625 | 0,868 |
| Hindi | 2020 | 0,971 | 0,554 | 0,925 |
| Indonesio | 851 | 0,784 | 0,563 | 0,743 |
| Portugués (Brasil) | 4452 | 0,841 | 0,599 | 0,793 |
| Portugués (Mozambique) | 1552 | 0,804 | 0,620 | 0,756 |
| Rumano | 2238 | 0,852 | 0,613 | 0,821 |
| Ruso | 2000 | 0,940 | 0,648 | 0,913 |
| Suajili | 3312 | 0,716 | 0,606 | 0,704 |
| Sueco | 2376 | 0,832 | 0,603 | 0,810 |
| Tártaro | no disponible | no disponible | no disponible | no disponible |

La información proporcionada trunca la tabla por idioma tras el sueco; los datos restantes no están disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,3 GB para los pesos (307M parámetros) más memoria de activaciones, que depende de la longitud de secuencia; con 8k tokens el consumo de activaciones puede superar varios GB.
- VRAM estimada con ONNX int8: alrededor de 641 MB de pesos, apto para GPU consumer de gama media y para CPU.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp32 con secuencias cortas; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para lotes grandes y secuencias de 8k. Para CPU, el modelo int8 es viable en servidores estándar.
- Cabe en GPU consumer: sí, en modelos como RTX 3060 (12 GB), RTX 4060, RTX 4070 o superiores, incluso en fp32 con secuencias moderadas; en int8 cabe en GPUs de 4 GB.
- Opciones de despliegue: transformers con pipeline de text-classification, ONNX Runtime, Text Embeddings Inference (el modelo incluye el tag text-embeddings-inference), vLLM no aplica por ser un clasificador, llama.cpp y Ollama no soportan directamente esta arquitectura de clasificación.
- Latencia y throughput: no se publican cifras concretas en la información disponible. La model card indica que la variante int8 mantiene la etiqueta superior del fp32 en el 99,8% de 476 textos de referencia, lo que sugiere una degradación mínima con un coste computacional muy inferior.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | emotion AUC (14 idiomas entrenados) |
|---|---|---|---|---|---|
| Horizon-Labs/multilingual-basic-emotions-base | 307M | 8k | ~35 | Apache-2.0 | 0,853 |
| j-hartmann/emotion-english-distilroberta-base | 82M | 512 | Inglés | no declarada | 0,610 |
| j-hartmann/emotion-english-roberta-large | 355M | 512 | Inglés | no declarada | 0,630 |
| michellejieli/emotion_text_classifier | 82M | 512 | Inglés | no declarada | 0,607 |
| MilaNLProc/xlm-emo-t | 278M | no disponible | 4 etiquetas, multilingüe | no declarada | 0,836 (4 etiquetas, no comparable directamente) |
| Horizon-Labs/multilingual-emotions-base | 307M | 8k | ~35 | Apache-2.0 | 0,812 (28 etiquetas agrupadas) |

Frente a los clasificadores ingleses de referencia, este modelo ofrece una mejora de más de 20 puntos de emotion AUC en textos multilingües y mantiene el mismo esquema de siete etiquetas. Frente a xlm-emo-t, la comparación no es directa porque este último solo cubre cuatro emociones; aun así, el modelo de Horizon-Labs supera su emotion AUC con siete clases. Frente a su hermano multilingual-emotions-base, que cubre 28 etiquetas finas de GoEmotions, este modelo gana en la tarea de grano grueso al agrupar las etiquetas, con 0,853 frente a 0,812 en los 14 idiomas entrenados.

## Limitaciones y advertencias

- El modelo clasifica emociones básicas de grano grueso; no distingue matices finos como orgullo, gratitud o remordimiento, para lo que existe la variante multilingual-emotions-base con 28 etiquetas.
- En idiomas no entrenados el rendimiento cae de forma notable: emotion AUC de 0,675 en los 14 idiomas no vistos frente a 0,853 en los entrenados. No debe asumirse cobertura efectiva fuera de la lista declarada.
- El rendimiento por idioma es desigual: suajili (0,716) e inglés (0,806) están por debajo de hindi (0,971) o ruso (0,940). En inglés el modelo no supera de forma abrumadora a los clasificadores especializados (0,806 frente a 0,750 de distilroberta), por lo que en ese idioma la ganancia es moderada.
- La evaluación se realizó exclusivamente sobre BRIGHTER; no se han publicado resultados en otros benchmarks de emoción como GoEmotions, SemEval-2007 o MELD en la información disponible.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas en textos irónicos, sarcásticos o con emoción mixta, donde la etiqueta superior puede no reflejar la emoción dominante percibida por un humano.
- Los sesgos del modelo heredan los de los corpus de entrenamiento (fineweb y fineweb-2) y los del profesor utilizado en la destilación; no se documenta en la model card una auditoría de sesgos por género, etnia o religión.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales, pero los modelos comparados de j-hartmann y michellejieli no declaran licencia, lo que debe tenerse en cuenta si se migra desde ellos.
- La información proporcionada trunca la tabla de resultados por idioma tras el sueco; los valores de tártaro y de los idiomas restantes no están disponibles.
- El repositorio ocupa 3,1 GB, lo que incluye pesos fp32 y ONNX; en entornos con almacenamiento limitado conviene descargar solo la variante necesaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/multilingual-basic-emotions-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Variante con 28 etiquetas GoEmotions: https://huggingface.co/Horizon-Labs/multilingual-emotions-base
- Demo en el navegador: https://huggingface.co/spaces/Horizon-Labs/multilingual-basic-emotions
- Clasificador inglés de referencia con las mismas etiquetas: https://huggingface.co/j-hartmann/emotion-english-distilroberta-base
- Clasificador inglés alternativo: https://huggingface.co/michellejieli/emotion_text_classifier
- Modelo comparable de cuatro emociones: https://huggingface.co/MilaNLProc/xlm-emo-t
- Dataset de evaluación BRIGHTER: https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-categories
- Dataset de entrenamiento FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset de entrenamiento FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
