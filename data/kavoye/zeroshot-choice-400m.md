# kavoye/zeroshot-choice-400m

## Resumen

zeroshot-choice-400m es un codificador (encoder) de aproximadamente 396 millones de parámetros desarrollado por el usuario kavoye, publicado bajo licencia Apache 2.0. Resuelve una tarea concreta: dado un texto y un conjunto de opciones (etiquetas, respuestas sí/no, acciones o alternativas de elección múltiple), el modelo selecciona la opción correcta puntuando todas las candidatas en una sola pasada sobre el texto. Está afinado a partir de cross-encoder/ettin-reranker-400m-v1, un modelo de la familia Ettin basado en la arquitectura ModernBERT.

El modelo se distribuye a través de la librería transformers con pipeline `zero-shot-classification`, aunque su comportamiento difiere del estándar: no usa plantilla de hipótesis, acepta una pregunta opcional y calcula un único softmax sobre las etiquetas, de modo que el orden de las opciones no altera la respuesta. Requiere `trust_remote_code=True` por incluir código personalizado.

Su relevancia radica en ofrecer clasificación zero-shot determinista y eficiente en un tamaño contenido (396M parámetros, repo de 1,6 GB), lo que permite desplegarlo en hardware modesto. El autor declara resultados de precisión en doce conjuntos de datos no vistos durante el entrenamiento, con valores que oscilan entre el 47,3 % y el 89,7 % según la tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder, familia Ettin) |
| Parametros totales | 395.832.321 (~396M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, construido mediante fine-tuning del reranker cross-encoder/ettin-reranker-400m-v1. La innovación principal es el mecanismo de puntuación: todas las opciones candidatas se evalúan conjuntamente en una única pasada sobre el texto, y la salida es un softmax sobre las etiquetas, garantizando que el orden de presentación de las opciones no modifique la respuesta. El pipeline ignora la plantilla de hipótesis tradicional y admite una pregunta opcional que contextualiza las etiquetas.

El entrenamiento combina una mezcla amplia de conjuntos de datos, entre ellos tasksource/tasksource-jev-typed-decisions, MoritzLaurer/synthetic_zeroshot_mixtral_v0.1, btzsc/btzsc, tasksource/procedural-typed-decisions, ZefanCai/Open-Jev, el dataset de atención al cliente de Bitext, facebook/anli, Rowan/hellaswag, tasksource/bigbench, gfissore/arxiv-abstracts-2021, tals/vitaminc, google/civil_comments, BEE-spoke-data/consumer-finance-complaints, caiovicentino1/eikos-decisions y Tobi-Bueck/customer-support-tickets. No se documenta el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO; al tratarse de un encoder de clasificación, estas técnicas no resultan habituales.

## Capacidades

- Clasificación zero-shot de texto mediante etiquetas arbitrarias proporcionadas en tiempo de inferencia.
- Respuestas sí/no y preguntas de elección múltiple.
- Inferencia de lenguaje natural (NLI) y entailment.
- Clasificación de intención (intent classification) en dominios de atención al cliente.
- Análisis de sentimiento y clasificación de temática (topic classification).
- Puntuación conjunta de todas las opciones en una sola pasada, con invariancia al orden de las etiquetas.
- Soporte de una pregunta opcional que orienta la clasificación.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un encoder de clasificación, no un modelo generativo.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Clasificación de sentimiento en atención al cliente: dado un mensaje de un cliente, el modelo elige entre etiquetas como "satisfecho", "neutro" o "enfadado", con una pregunta que contextualiza la decisión. Es adecuado por su bajo coste y su capacidad de funcionar sin datos etiquetados del dominio.
- Enrutamiento de tickets de soporte: clasificar cada ticket entrante en categorías (facturación, envío, producto) para dirigirlo al equipo correcto, aprovechando los datos de Bitext y Tobi-Bueck presentes en el entrenamiento.
- Moderación de comentarios: clasificar comentarios de plataformas (por ejemplo, civil_comments) en categorías de toxicidad o temática sin necesidad de reentrenar.
- Verificación de afirmaciones (fact-checking): decidir si un texto requiere verificación, usando la tarea de "fact-check need" con etiquetas sí/no.
- Clasificación de documentos legales: responder preguntas de sí/no sobre contratos o determinar si un estatuto implica una condición, con resultados declarados del 87,7 % y 61,8 % respectivamente.
- Etiquetado de resúmenes científicos o médicos: asignar temáticas a abstracts de arXiv o de medicina, útil para pipelines de indexación documental.
- Clasificación de temática de páginas web: asignar una categoría a documentos web para sistemas de recomendación o filtrado.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre conjuntos no vistos durante el entrenamiento:

| Conjunto de datos | Tarea | Precision |
|---|---|---|
| AIcademic/iam-stance | Argument stance | 89,7 % |
| nguha/legalbench (contract yes/no) | Contrato sí/no | 87,7 % |
| allenai/sciriff-yesno | Ciencia sí/no | 85,0 % |
| agentlans/en-document-topic-classification | Temática web | 79,3 % |
| kalyan-ks/fact-check-need-classification | Necesidad de verificación | 75,0 % |
| climatebert/climate_sentiment | Divulgación climática | 72,0 % |
| TimSchopf/medical_abstracts | Temática médica | 63,0 % |
| nguha/legalbench (statute entailment) | Implicación legal | 61,8 % |
| tasksource/ConTRoL-nli | Pasajes largos | 61,7 % |
| fastino/fast-decisions | Decisiones de negocio | 60,8 % |
| fastino/fast-decisions (long threads) | Hilos largos de negocio | 55,3 % |
| LocalLLaMA/typed-decisions | Registros de negocio | 50,3 % |
| LocalLLaMA/typed-decisions (long records) | Registros largos | 47,3 % |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 1,6 GB; en fp16, alrededor de 0,8 GB. Cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100). Para lotes grandes, una A100 o H100 mejora el throughput.
- Cabe en GPU consumer: sí, en modelos como RTX 3060, RTX 4060, RTX 4090 y superiores.
- Opciones de despliegue: pipeline de transformers con `trust_remote_code=True`; también es posible servirlo con TGI o vLLM si se adapta el código personalizado, aunque no se documenta soporte nativo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| kavoye/zeroshot-choice-400m | ~396M | No disponible | Apache 2.0 | Encoder ModernBERT, clasificación zero-shot con invariancia al orden |
| cross-encoder/ettin-reranker-400m-v1 | ~400M | No disponible | No disponible | Modelo base; reranker, no clasificador zero-shot |
| Modelos de clasificación zero-shot tipo NLI (p. ej. basados en DeBERTa) | 100M-400M | No disponible | Variable | Requieren plantilla de hipótesis; el orden de etiquetas puede influir |

No se dispone de datos de rendimiento comparativo con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; el rendimiento en otros idiomas no está garantizado.
- Es un encoder de clasificación: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.
- El rendimiento cae en tareas de documentos largos o registros de negocio (47-55 % de precisión), lo que limita su uso en contextos extensos.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor; conviene auditar el repositorio antes de usarlo en producción.
- No se documenta la longitud máxima de contexto, un dato crítico para planificar el despliegue.
- Riesgo de sesgos heredados de los conjuntos de datos de entrenamiento (civil_comments, consumer-finance-complaints, entre otros).
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y atribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kavoye/zeroshot-choice-400m
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-400m-v1
- Cuaderno Colab: https://huggingface.co/kavoye/zeroshot-choice-400m/colab
