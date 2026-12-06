# Assaoka/Tucano2-qwen-0.5B-DARE-Linear-0.7

## Resumen

Tucano2-qwen-0.5B-DARE-Linear-0.7 es un modelo de lenguaje fusionado (merged model) desarrollado por Assaoka, construido a partir de cinco especialistas de dominio derivados de la familia Tucano2 sobre la base de Qwen3-0.5B. El modelo está diseñado específicamente para tareas de análisis de sentimiento y clasificación de emociones en portugués de Brasil (PT-BR), y forma parte del trabajo de investigación presentado en el congreso ENIAC 2026 bajo el título "United Experts: Efficient Multi-Task Sentiment Analysis in Portuguese via Model Merging".

La relevancia técnica del modelo radica en su método de construcción: no se trata de un entrenamiento convencional, sino de una fusión de pesos mediante la técnica DARE-Linear con densidad 0,7, aplicada sobre cinco modelos especializados (FinBERT, ReLiSA, Brighter, Phrasebank y GoEmotions). Con 490.799.104 parámetros totales y un tamaño de repositorio de 3,9 GB, el modelo busca demostrar que es posible consolidar múltiples capacidades de clasificación afectiva en un único modelo compacto sin sacrificar el rendimiento en cada tarea individual.

El modelo se distribuye bajo licencia Apache 2.0, emplea la librería transformers y está etiquetado para text-generation, aunque su evaluación se centra en tareas de clasificación. Es un ejemplo de "small language model" (SLM) orientado a producción en entornos con recursos limitados, y su interés actual reside en la reproducibilidad del pipeline de merging y en los resultados comparativos frente a baselines zero-shot y modelos entrenados conjuntamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-0.5B) |
| Parámetros totales | 490.799.104 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Portugués (PT-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo es el resultado de una fusión de pesos, no de un entrenamiento desde cero. Se parte de cinco especialistas, cada uno de ellos un ajuste fino de Tucano2-qwen-0.5B sobre un corpus concreto: FinBERT (noticias financieras), ReLiSA (reseñas de libros), Brighter (seis emociones multi-etiqueta), Phrasebank (frases financieras) y GoEmotions (28 emociones, con un 50 % de split de entrenamiento aleatorio). Sobre estos cinco modelos se aplica la técnica DARE-Linear con densidad 0,7, que poda los deltas de pesos menos relevantes antes de la fusión y reescala los restantes, asignando pesos iguales de 0,20 a cada especialista mediante mergekit.

La innovación principal es metodológica: el experimento forma parte de una ablación de densidad de poda, y el modelo resultante se evalúa con decodificación guiada (Guided Decoding) implementada con vLLM y Pydantic, lo que permite forzar la salida a las etiquetas válidas de cada tarea de clasificación. No se documentan en la información disponible detalles sobre el número de tokens de entrenamiento de los especialistas, la composición exacta de los datasets más allá de su nombre, ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto en portugués de Brasil, heredada de la base Qwen3-0.5B y de los especialistas.
- Clasificación de sentimiento (positivo, negativo, neutro) en dominios financiero y de reseñas.
- Clasificación de emociones multi-etiqueta (BRIGHTER con 6 emociones; GoEmotions con 28 emociones).
- Análisis de sentimiento en textos financieros (Sentiments-FinBERT-PT-BR y Financial Phrasebank PT-BR).
- Soporte de decodificación guiada para restringir la salida a un conjunto cerrado de etiquetas.
- Capacidad conversacional declarada en las etiquetas del modelo (conversational).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Análisis de sentimiento en noticias financieras: el modelo puede clasificar titulares y cuerpos de noticia en positivo, negativo o neutro, aprovechando el especialista FinBERT y los resultados de 75,05 % de Macro F1 en Sentiments-FinBERT-PT-BR para monitorizar el tono de medios económicos en tiempo real.
- Clasificación de emociones en redes sociales: con el especialista GoEmotions, permite etiquetar comentarios en 28 categorías emocionales, útil para moderación de comunidades y estudios de opinión a escala.
- Análisis de reseñas de productos y libros: el especialista ReLiSA permite procesar reseñas largas y determinar su polaridad, integrándose en pipelines de reputación online o sistemas de recomendación.
- Monitorización de satisfacción en atención al cliente: clasificación de transcripciones de chats y correos en portugués para detectar emociones negativas y priorizar escalados, con un modelo de 0,5 B que cabe en infraestructura modesta.
- Investigación académica en procesamiento de lenguaje afectivo: el modelo sirve como referencia reproducible para estudiar técnicas de model merging (DARE-Linear) y comparar frente a baselines zero-shot y entrenamiento multi-tarea conjunto.
- Clasificación de frases financieras para compliance: análisis de comunicaciones internas o informes en PT-BR para detectar tono negativo o riesgo reputacional, usando decodificación guiada para garantizar etiquetas válidas.
- Despliegue en entornos con recursos limitados: al tratarse de un SLM de 0,5 B, puede ejecutarse en CPU o GPU de gama baja para tareas de clasificación por lotes, reduciendo costes frente a modelos de mayor tamaño.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el model-index, evaluados con decodificación guiada mediante vLLM y Pydantic. La tabla compara el modelo fusionado con el baseline zero-shot (Polygl0t/Tucano2-qwen-0.5B-Instruct) y el baseline Joint (entrenamiento multi-tarea conjunto); los datos completos de Joint solo están disponibles parcialmente en la información proporcionada.

| Dataset / tarea | Métrica | Modelo | Baseline zero-shot | Joint |
|---|---|---|---|---|
| ReLi-SA (sentimiento) | Macro F1 | 46,42 % | 30,66 % | 59,51 % |
| ReLi-SA (sentimiento) | Micro F1 | 69,01 % | 37,07 % | 74,51 % |
| ReLi-SA (sentimiento) | Accuracy | 69,01 % | 37,07 % | 74,51 % |
| ReLi-SA (sentimiento) | Hamming Loss | 0,3099 | 0,6293 | No disponible |
| BRIGHTER ptbr (emoción) | Macro F1 | 38,99 % | No disponible | No disponible |
| Sentiments-FinBERT-PT-BR (sentimiento) | Macro F1 | 75,05 % | No disponible | No disponible |
| Financial Phrasebank PT-BR (sentimiento) | Macro F1 | 73,56 % | No disponible | No disponible |
| GoEmotions PT-BR (emoción) | Macro F1 | 14,62 % | No disponible | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: en precisión completa (fp32) el modelo de 0,49 B requiere aproximadamente 2 GB; en fp16 unos 1 GB; en cuantización de 8 bits unos 0,5 GB y en 4 bits aproximadamente 0,3 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior puede ejecutar el modelo con holgura. Para despliegues por lotes a gran escala se recomienda A100 o H100, aunque el tamaño del modelo no las hace imprescindibles.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: transformers (librería declarada), vLLM (usado por el autor para la evaluación con decodificación guiada), text-generation-inference (etiqueta endpoints_compatible). No se documenta soporte explícito de llama.cpp u Ollama, aunque la conversión a GGUF sería viable por el tamaño.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro F1 ReLi-SA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tucano2-qwen-0.5B-DARE-Linear-0.7 | 490,8 M | No disponible | 46,42 % | Apache 2.0 | Hugging Face |
| Polygl0t/Tucano2-qwen-0.5B-Instruct (baseline zero-shot) | ~0,5 B | No disponible | 30,66 % | No disponible | Hugging Face |
| Baseline Joint (entrenamiento multi-tarea) | ~0,5 B | No disponible | 59,51 % | No disponible | No disponible como modelo público |

La comparativa se limita a los baselines reportados por el propio autor. El modelo fusionado supera al baseline zero-shot en todas las métricas de ReLi-SA, pero queda por debajo del baseline Joint entrenado específicamente, lo que sugiere que la fusión de pesos no alcanza el rendimiento de un entrenamiento multi-tarea dedicado en esta tarea concreta.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en portugués de Brasil; su rendimiento en otros idiomas o variantes del portugués no está documentado.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (verified: false en el model-index).
- El rendimiento en GoEmotions PT-BR es bajo (14,62 % de Macro F1), lo que indica una capacidad limitada para la clasificación fina de 28 emociones.
- El modelo se presenta como text-generation, pero su evaluación se centra en clasificación; su calidad como generador de texto libre no está documentada.
- No se dispone de información sobre la longitud de contexto soportada, lo que limita la planificación de despliegues con entradas largas.
- Riesgo de alucinación inherente a los modelos generativos, especialmente si se usa fuera de las tareas de clasificación para las que fue evaluado.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios no cubiertos por los datasets de entrenamiento.
- La retención del modelo está garantizada durante al menos un año tras la finalización de la tesis (diciembre de 2026), según declara el autor.
- No se documentan sesgos específicos, pero los datasets financieros y de redes sociales pueden introducir sesgos de dominio y de anotación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-DARE-Linear-0.7
- Paper ENIAC 2026 (SBC OpenLib): https://sol.sbc.org.br/index.php/eniac/article/view/47030
- DOI del paper: https://doi.org/10.5753/eniac.2026.31064
- Colección de Hugging Face: https://huggingface.co/collections/Assaoka/united-experts-merging-slms-for-multi-task-sentiment-analys-6a2007d3f6756e7f369c899f
- Modelo base FinBERT: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-FinBERT
- Modelo base ReLiSA: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-ReLiSA
- Modelo base Brighter: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-Brighter
- Modelo base Phrasebank: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-Phrasebank
- Modelo base GoEmotions: https://huggingface.co/Assaoka/Tucano2-qwen-0.5B-GoEmotions
- Dataset ReLi-SA: https://github.com/ruanchaves/reli
- Dataset BRIGHTER: https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-categories
- Dataset Sentiments-FinBERT-PT-BR: https://huggingface.co/datasets/lucas-leme/Sentiments-FinBERT-PT-BR
- Dataset GoEmotions PT-BR: https://huggingface.co/datasets/antoniomenezes/go_emotions_ptbr
- Dataset Financial Phrasebank PT-BR: https://www.kaggle.com/datasets/mateuspicanco/financial-phrase-bank-portuguese-translation
