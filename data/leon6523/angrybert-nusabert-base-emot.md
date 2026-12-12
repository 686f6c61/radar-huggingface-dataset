# leon6523/angrybert-nusabert-base-emot

## Resumen

AngryBERT-NusaBERT-base-emot es un modelo de clasificación de texto obtenido mediante fine-tuning de un BERT base con la librería TextAttack. Lo publica el usuario leon6523 en Hugging Face y, por el nombre, parte de NusaBERT (un BERT base orientado a indonesio) y se ha ajustado para una tarea de clasificación de emociones, presumiblemente con etiquetas relacionadas con la ira o el enfado. El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que se trata de una publicación de bajo perfil, probablemente un experimento académico o personal.

El modelo cuenta con 110.645.765 parámetros, lo que encaja con un BERT base estándar (12 capas, 768 de dimensión oculta). El entrenamiento se realizó durante 10 épocas con batch size 16, longitud máxima de secuencia 128 y learning rate inicial 2e-05, usando entropía cruzada como función de pérdida. La mejor accuracy en el conjunto de evaluación fue de 0,7455, alcanzada tras 9 épocas.

La relevancia de esta ficha es limitada pero ilustrativa: muestra el flujo típico de fine-tuning con TextAttack para clasificación de emociones sobre un encoder BERT, y sirve como referencia para quien quiera reproducir o adaptar el pipeline. No hay información publicada sobre idiomas, licencia ni pipeline declarado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder, 12 capas, 768 de dimensión oculta, 12 cabezas de atención) |
| Parametros totales | 110.645.765 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima de secuencia usada en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el nombre sugiere indonesio por NusaBERT, sin confirmación) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder tipo BERT base, con 110,6 millones de parámetros, 12 capas, 768 dimensiones ocultas y 12 cabezas de atención. Se trata de un modelo de clasificación con una cabeza sobre el token [CLS], no de un modelo generativo. El fine-tuning se realizó con TextAttack, una librería orientada a ataques adversarios y entrenamiento de modelos de NLP, durante 10 épocas, batch size 16, longitud máxima de secuencia 128 y learning rate inicial 2e-05, con pérdida de entropía cruzada.

No se especifica en la model card el dataset de entrenamiento, el número de ejemplos, la composición del corpus ni si hubo etapas de preentrenamiento adicionales o ajuste con RLHF/DPO (no aplicable en clasificación). Tampoco se detalla el esquema de etiquetas de emoción ni el número de clases. La mejor accuracy en evaluación fue de 0,7455 tras 9 épocas, lo que sugiere que la décima época no mejoró el resultado. No se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación de texto: el modelo está diseñado para asignar una etiqueta de emoción a una secuencia de entrada, presumiblemente relacionada con enfado o ira.
- Entrada limitada a 128 tokens: secuencias más largas requieren truncamiento o segmentación previa.
- No es un modelo generativo: no produce texto libre, solo logits de clasificación.
- No soporta tool calling ni function calling de forma nativa.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el nombre sugiere indonesio, pero no se confirma en la model card.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Moderación de comentarios en indonesio: clasificar mensajes de foros o redes sociales como airados o no airados para priorizar revisión humana, usando el modelo como filtro de primera pasada sobre secuencias de hasta 128 tokens.
- Análisis de sentimiento en atención al cliente: etiquetar tickets o mensajes de chat para enrutar clientes enfadados a agentes senior, aprovechando la cabeza de clasificación sobre el token [CLS].
- Monitorización de reputación de marca: procesar menciones en redes sociales y agregar la proporción de mensajes airados por día o por producto, con truncamiento a 128 tokens por mención.
- Investigación en NLP: servir como baseline reproducible de fine-tuning con TextAttack para comparar con otros encoders en tareas de emoción.
- Detección de toxicidad en comunidades online: combinar la señal de enfado con reglas adicionales para priorizar contenido que requiera moderación.
- Anotación asistida: preetiquetar un corpus de emociones para que anotadores humanos revisen y corrijan, reduciendo el coste de anotación manual.
- Evaluación de robustez adversarial: al haberse entrenado con TextAttack, puede usarse como punto de partida para estudiar ataques de perturbación de texto sobre clasificadores de emoción.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy en eval set | 0,7455 (mejor resultado, tras 9 épocas) |
| Épocas de entrenamiento | 10 |
| Batch size | 16 |
| Longitud máxima de secuencia | 128 |
| Learning rate inicial | 2e-05 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de rendimiento es la accuracy de evaluación de 0,7455 reportada en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB solo para pesos (110,6 M de parámetros × 4 bytes), más overhead de activaciones y batch.
- VRAM estimada en fp16: aproximadamente 0,22 GB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna sirve; una RTX 3060, RTX 4090 o incluso una GTX 1650 son suficientes para inferencia en fp16 o fp32.
- Cabe en GPU consumer: sí, con amplio margen; también puede ejecutarse en CPU para lotes pequeños.
- Opciones de despliegue: Hugging Face Transformers (pipeline de text-classification), TextAttack para evaluación adversarial, ONNX Runtime para optimización, y servidores tipo FastAPI o TorchServe.
- Latencia y throughput: no disponibles; para un BERT base en una GPU moderna se espera un throughput de cientos a miles de secuencias por segundo con batch moderado, pero no hay mediciones publicadas para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| angrybert-nusabert-base-emot | 110,6 M | 128 | Clasificación de emoción | no disponible | Hugging Face, 0 descargas |
| Indobert-base-p2 | ~124 M | 512 | Modelo base indonesio | no disponible | Hugging Face, ampliamente usado |
| NusaBERT base | no disponible | no disponible | Modelo base indonesio | no disponible | Hugging Face |
| BERT-base-multilingual-cased | ~178 M | 512 | Modelo base multilingüe | Apache 2.0 | Hugging Face, muy usado |

La comparativa es aproximada: no hay datos públicos de rendimiento de este modelo frente a alternativas en el mismo conjunto de evaluación. La principal diferencia es la ventana de contexto de 128 tokens, inferior a los 512 típicos de BERT base, y la ausencia de licencia declarada, lo que complica su uso comercial.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor; el repositorio no especifica términos.
- Contexto limitado a 128 tokens: secuencias más largas se truncan y pueden perder la señal de emoción.
- Idiomas no confirmados: aunque el nombre sugiere indonesio, la model card no lo declara; el rendimiento en castellano es incierto.
- Accuracy de evaluación de 0,7455: deja un margen de error del 25 % aproximadamente, insuficiente para decisiones automatizadas sin revisión humana.
- Riesgo de sesgos: al no documentarse el dataset, se desconocen los sesgos de dominio, género o registro del corpus de entrenamiento.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí puede producir clasificaciones erróneas con alta confianza en entradas fuera de distribución.
- Sin pipeline declarado en Hugging Face: la integración con `pipeline("text-classification")` puede requerir configuración manual de `id2label`.
- Modelo de bajo perfil (0 descargas, 1 like): no hay validación comunitaria ni informes independientes de calidad.
- Entrenado con TextAttack: puede estar optimizado para robustez adversarial concreta, lo que no garantiza buen rendimiento en texto natural general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leon6523/angrybert-nusabert-base-emot
- TextAttack en GitHub: https://github.com/QData/TextAttack
- Documentación de TextAttack: https://textattack.readthedocs.io/
