# Horizon-Labs/multilingual-basic-emotions-base

## Resumen

Multilingual basic emotions (base) es un modelo de clasificación de texto desarrollado por Horizon-Labs que asigna a un texto una de las seis emociones básicas de Ekman (anger, disgust, fear, joy, sadness, surprise) más la categoría neutral. Se construye sobre el encoder jhu-clsp/mmBERT-base, un transformer de tipo ModernBERT de 307 millones de parámetros con ventana de contexto de 8.000 tokens, y se distribuye con licencia Apache-2.0. La motivación principal es sustituir al popular j-hartmann/emotion-english-distilroberta-base en código existente sin cambiar el orden ni la semántica de las etiquetas, pero ampliando la cobertura a unas 35 lenguas.

El modelo resuelve el problema de la clasificación de emociones multilingüe con un único clasificador: devuelve una distribución softmax sobre las siete etiquetas, de modo que textos con emociones mixtas reciben probabilidad en varias clases y el consumidor puede usar las puntuaciones completas en lugar de solo la etiqueta top-1. Incluye pesos en safetensors y una variante ONNX cuantizada a int8 (641 MB) que conserva la etiqueta top-1 en el 99,8 % de los textos de referencia.

Es relevante ahora porque la evaluación se ha realizado sobre BRIGHTER (SemEval-2025 Task 11, track A), un conjunto anotado por humanos en 28 lenguas, y porque el modelo se publica con un umbral de rendimiento fijado antes del entrenamiento y con resultados desglosados por lengua. La versión base se acompaña de una variante con las 28 etiquetas finas de GoEmotions (multilingual-emotions-base), lo que permite elegir entre granularidad gruesa y fina con la misma arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder ModernBERT (mmBERT-base) |
| Parametros totales | 307.535.623 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.000 tokens |
| Tipos de cuantizacion | fp32; ONNX int8 (embeddings cuantizados, 641 MB) |
| Idiomas soportados | multilingue; 35 lenguas declaradas, entre ellas en, de, fr, es, pt, it, nl, pl, cs, ro, sv, da, fi, hu, el, ru, uk, tt, tr, ar, fa, ur, he, hi, bn, am, sw, zh, ja, ko, vi, th, id |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, concretamente una inicialización desde jhu-clsp/mmBERT-base, con 307 millones de parámetros y atención con ventana de 8.000 tokens. La cabeza de clasificación produce siete logits correspondientes a las seis emociones de Ekman más neutral, en el mismo orden que el modelo inglés de j-hartmann, lo que facilita la sustitución directa en pipelines existentes. El modelo se distribuye también en formato ONNX con cuantización int8 de la capa de embeddings.

El entrenamiento parte de los datasets HuggingFaceFW/fineweb-2 y HuggingFaceFW/fineweb, según los metadatos del repositorio, y la model card menciona un modelo profesor Qwen/Qwen3.8-27B consultado mediante prompting, lo que sugiere una etapa de destilación o generación de etiquetas pseudo-anotadas. No se detalla en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La evaluación se realizó exclusivamente sobre los splits de test de BRIGHTER, sin usar train ni development, y con un umbral de aceptación fijado antes del entrenamiento: AUC de emoción de al menos 0,836 en las 14 lenguas entrenadas, AUC emoción-vs-neutral de al menos 0,774 y ninguna pérdida frente al modelo GoEmotions en el conjunto de 28 lenguas.

## Capacidades

- Clasificación de emociones en siete clases: anger, disgust, fear, joy, neutral, sadness y surprise.
- Salida de distribución softmax completa sobre las siete etiquetas, útil para detectar emociones mixtas.
- Cobertura multilingüe de aproximadamente 35 lenguas, incluidas lenguas con pocos recursos como tatar, amárico o swahili.
- Manejo de textos largos gracias a la ventana de contexto de 8.000 tokens.
- Compatibilidad con la API de `transformers` mediante `pipeline("text-classification")` y con `top_k=None` para obtener todas las puntuaciones.
- Exportación ONNX con cuantización int8 para despliegue en entornos con recursos limitados.
- Compatibilidad declarada con Text Embeddings Inference y endpoints de Hugging Face.
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni generación de código.

## Casos de uso

- Moderación de comunidades y redes sociales: clasificar mensajes en las siete categorías para priorizar revisiones humanas de contenido con carga emocional negativa (anger, disgust, fear) en foros multilingües, aprovechando la cobertura de 35 lenguas sin desplegar un modelo por idioma.
- Análisis de opiniones de clientes: procesar reseñas y tickets de soporte en varios idiomas y agregar la distribución de emociones por producto o región; la salida softmax permite ponderar la intensidad y no solo contar la etiqueta dominante.
- Enrutamiento de tickets de atención al cliente: usar la emoción detectada para derivar casos de anger o fear a agentes especializados o a colas prioritarias, con la ventaja de que el modelo cabe en una GPU de consumo y responde con baja latencia.
- Monitorización de salud mental en textos de apoyo: detectar señales de sadness o fear en mensajes de usuarios de plataformas de acompañamiento, siempre como señal de triaje y nunca como diagnóstico, dado el riesgo de alucinación y sesgo del clasificador.
- Investigación en ciencias sociales y lingüística computacional: anotar corpus multilingües con emociones básicas de forma reproducible, ya que el modelo es Apache-2.0 y su evaluación sobre BRIGHTER es pública y desglosada por lengua.
- Análisis de sentimiento con granularidad emocional: sustituir clasificadores binarios positivo/negativo por un clasificador de siete clases en pipelines existentes que ya usaban j-hartmann/emotion-english-distilroberta-base, sin cambiar el código de integración.
- Procesamiento de documentos largos: analizar hilos de conversación o artículos de hasta 8.000 tokens en una sola pasada para obtener la emoción global del documento.
- Despliegue en el borde: usar la variante ONNX int8 de 641 MB en entornos con CPU o GPU de gama baja para clasificación en tiempo real de flujos de texto.

## Benchmarks y rendimiento

Evaluación sobre BRIGHTER (SemEval-2025 Task 11, track A; CC-BY-4.0), solo splits de test. Métricas: AUC de emoción (media de las seis ROC AUC), AUC emoción-vs-neutral (ROC AUC de 1 - P(neutral)) y acierto de emoción top-1.

| Modelo | Parametros | Licencia | AUC emocion (14 lenguas entrenadas) | AUC emocion vs neutral | Acierto top-1 | AUC emocion (28 lenguas) | AUC emocion (14 lenguas no entrenadas) |
|---|---|---|---|---|---|---|---|
| Este modelo | 307M | Apache-2.0 | 0,853 | 0,841 | 0,727 | 0,764 | 0,675 |
| j-hartmann/emotion-english-distilroberta-base | 82M | no declarada | 0,610 | 0,564 | 0,324 | 0,579 | 0,549 |
| j-hartmann/emotion-english-roberta-large | 355M | no declarada | 0,630 | 0,598 | 0,344 | 0,589 | 0,548 |
| MilaNLProc/xlm-emo-t | 278M | no declarada | 0,836 | 0,665 | 0,757 | 0,749 | 0,661 |
| Horizon-Labs/multilingual-emotions-base | 307M | Apache-2.0 | 0,812 | 0,764 | 0,638 | 0,733 | 0,655 |
| Qwen/Qwen3.8-27B (profesor, con prompting) | 27B | Apache-2.0 | 0,857 | 0,875 | 0,799 | 0,791 | 0,726 |

Rendimiento por lengua entrenada (AUC de emoción):

| Lengua | n | Este modelo | Emocion vs neutral | j-hartmann distilroberta | GoEmotions base agrupado |
|---|---|---|---|---|---|
| Chino | 5284 | 0,864 | 0,871 | 0,533 | 0,817 |
| Aleman | 5208 | 0,849 | 0,874 | 0,600 | 0,750 |
| Ingles | 5528 | 0,806 | 0,773 | 0,750 | 0,752 |
| Espanol | 3390 | 0,897 | no definido | 0,625 | 0,868 |
| Hindi | 2020 | 0,971 | 0,987 | 0,554 | 0,925 |
| Indonesio | 851 | 0,784 | 0,841 | 0,563 | 0,743 |
| Portugues (Brasil) | 4452 | 0,841 | 0,846 | 0,599 | 0,793 |
| Portugues (Mozambique) | 1552 | 0,804 | 0,639 | 0,620 | 0,756 |
| Rumano | 2238 | 0,852 | 0,908 | 0,613 | 0,821 |
| Ruso | 2000 | 0,940 | 0,985 | 0,648 | 0,913 |
| Swahili | 3312 | 0,716 | 0,649 | 0,606 | 0,704 |
| Sueco | 2376 | 0,832 | 0,853 | 0,603 | 0,810 |
| Tatar | 2000 | 0,881 | 0,866 | 0,647 | 0,834 |
| Ucraniano | 4468 | 0,899 | 0,836 | 0,576 | 0,879 |

Rendimiento medio por emoción en las 14 lenguas entrenadas: anger 0,864; disgust 0,843; fear 0,871; joy 0,907; sadness 0,855; surprise no disponible en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,3 GB solo para pesos, más activaciones; en la práctica cabe en cualquier GPU con 4 GB o más.
- Variante ONNX int8: 641 MB, apta para CPU y para GPU de gama baja.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para lotes grandes o alto throughput se recomienda A100 o H100.
- Cabe en GPU de consumo: sí, en todas las GPU con al menos 4 GB de VRAM para fp32 y con mucha holgura para la variante int8.
- Opciones de despliegue: `transformers` con `pipeline`, ONNX Runtime, Text Embeddings Inference (declarado compatible), endpoints de Hugging Face y servidores de inferencia compatibles con modelos de clasificación.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | AUC emocion (14 lenguas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo | 307M | 8.000 | ~35 | 0,853 | Apache-2.0 | Hugging Face, ONNX |
| j-hartmann/emotion-english-distilroberta-base | 82M | 512 | ingles | 0,610 | no declarada | Hugging Face |
| MilaNLProc/xlm-emo-t | 278M | 512 | multilingue | 0,836 (4 etiquetas) | no declarada | Hugging Face |
| Horizon-Labs/multilingual-emotions-base | 307M | 8.000 | ~35 | 0,812 (28 etiquetas agrupadas) | Apache-2.0 | Hugging Face |

Frente a j-hartmann, este modelo multiplica por casi cuatro los parámetros y amplía el contexto de 512 a 8.000 tokens, con una mejora sustancial en AUC multilingüe. Frente a xlm-emo-t, la comparación no es directa porque aquel solo cubre cuatro emociones, pero el modelo de Horizon-Labs obtiene mejor AUC emoción-vs-neutral (0,841 frente a 0,665) y mejor cobertura de etiquetas. Frente a la variante GoEmotions del mismo autor, la versión base sacrifica granularidad (7 frente a 28 etiquetas) a cambio de mayor AUC de emoción agrupada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no razona y no soporta tool calling ni agentes.
- Riesgo de alucinación en el sentido de clasificaciones erróneas con alta confianza; las puntuaciones softmax no están calibradas de forma explícita en la información disponible.
- Diferencias notables por lengua: el AUC cae a 0,716 en swahili y 0,804 en portugués de Mozambique, frente a 0,971 en hindi o 0,940 en ruso; conviene validar por lengua antes de producción.
- En las 14 lenguas no entrenadas (mayoritariamente africanas, maratí y árabe argelino y marroquí) el AUC baja a 0,675, por lo que su uso en esas lenguas requiere cautela.
- El rendimiento en inglés (0,806) es inferior al de otras lenguas entrenadas y solo ligeramente superior al del modelo específico en inglés en ese conjunto, lo que sugiere que el modelo no está optimizado para inglés.
- La evaluación se ha hecho solo sobre BRIGHTER; no hay resultados publicados en otros conjuntos como GoEmotions completo, SemEval-2018 o MELD en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base mmBERT-base debe verificarse por separado si se redistribuye.
- No se documentan sesgos demográficos ni culturales; la definición de emociones de Ekman es culturalmente específica y puede no ajustarse a todas las comunidades lingüísticas.
- El modelo profesor Qwen/Qwen3.8-27B aparece en la model card como referencia; su uso para generar etiquetas de entrenamiento puede introducir sesgos del profesor en el alumno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Horizon-Labs/multilingual-basic-emotions-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Modelo GoEmotions del mismo autor: https://huggingface.co/Horizon-Labs/multilingual-emotions-base
- Modelo inglés de referencia: https://huggingface.co/j-hartmann/emotion-english-distilroberta-base
- Modelo inglés roberta-large: https://huggingface.co/j-hartmann/emotion-english-roberta-large
- Modelo xlm-emo-t: https://huggingface.co/MilaNLProc/xlm-emo-t
- Demo en el navegador: https://huggingface.co/spaces/Horizon-Labs/multilingual-basic-emotions
- Dataset BRIGHTER: https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-categories
- Dataset fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset fineweb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
