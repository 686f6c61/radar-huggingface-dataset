# chkaushik621/airline-sentiment

## Resumen
airline-sentiment es un modelo de clasificacion de texto obtenido mediante fine-tuning de google-bert/bert-base-uncased sobre un corpus de opiniones de aerolineas. Lo publica el usuario chkaushik621 en Hugging Face y esta generado con AutoTrain, la herramienta de entrenamiento automatico de Hugging Face. Su proposito es asignar una etiqueta de sentimiento (presumiblemente positiva o negativa) a resenas de pasajeros, un caso clasico de analisis de voz del cliente en el sector aereo.

Tecnicamente es un BERT base encoder-only, con 109.484.547 parametros totales y pesos en formato safetensors. El repositorio ocupa 1,3 GB, lo que incluye el checkpoint de entrenamiento ademas de los pesos finales. No es un modelo generativo: no produce texto libre ni soporta tool calling, sino una cabeza de clasificacion sobre el token [CLS].

Su relevancia es acotada: se trata de un artefacto de fine-tuning con metricas de validacion modestas (accuracy 0,78 y F1 macro 0,779) y sin documentacion sobre el dataset, los idiomas o la licencia. Resulta util como ejemplo reproducible de un pipeline AutoTrain para clasificacion de sentimiento, pero no como componente listo para produccion sin una evaluacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (BERT base) |
| Parametros totales | 109.484.547 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de bert-base-uncased; no confirmada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base es predominantemente ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de google-bert/bert-base-uncased, un transformer encoder-only de 12 capas, 768 dimensiones ocultas y 12 cabezas de atencion, con aproximadamente 110 millones de parametros. Sobre esa base se anade una cabeza de clasificacion para la tarea de text-classification y se ajusta mediante AutoTrain, la utilidad de Hugging Face que automatiza la seleccion de hiperparametros y el entrenamiento.

No se detalla en la model card el numero de tokens de entrenamiento, la composicion del dataset, el numero de clases ni si se aplicaron tecnicas de aumento de datos o desbalanceo. Tampoco se menciona RLHF, DPO ni ninguna innovacion arquitectonica: es un fine-tuning estandar de BERT sin decodificacion especulativa, atencion lineal ni mecanismos de razonamiento extendido. Las unicas metricas publicadas son las de validacion: loss 0,605, accuracy 0,78, F1 macro 0,779, F1 micro 0,78 y F1 weighted 0,779, con precision y recall en torno a 0,78.

## Capacidades
- Clasificacion de texto: asigna una etiqueta de sentimiento a resenas o comentarios de aerolineas.
- Analisis de voz del cliente: procesa texto corto o medio en una unica pasada de inferencia.
- Inferencia por lotes: al ser un encoder pequeno, permite clasificar grandes volumenes de resenas con bajo coste computacional.
- Compatibilidad con text-embeddings-inference y endpoints de Hugging Face, segun los tags del repositorio.
- No soporta generacion de texto, razonamiento multi-paso, tool calling ni function calling.
- No tiene capacidades multimodales (vision, audio) ni modo de pensamiento.
- Capacidades multilingues: no declaradas; el modelo base es de vocabulario ingles.

## Casos de uso
- Monitorizacion de resenas de aerolineas: clasificar en tiempo casi real las opiniones publicadas en portales de viajes para detectar picos de sentimiento negativo y activar alertas al equipo de experiencia de cliente.
- Enrutado de tickets de atencion al cliente: etiquetar los mensajes entrantes como positivos o negativos para priorizar las quejas y derivarlas al equipo adecuado.
- Analisis de encuestas post-vuelo: procesar respuestas abiertas de NPS y CSAT y agregar el sentimiento por ruta, clase tarifaria o aeropuerto.
- Cuadros de mando de reputacion de marca: alimentar dashboards con la evolucion del sentimiento a lo largo del tiempo y comparar frente a competidores.
- Filtrado previo en pipelines de datos: descartar o marcar resenas neutras o irrelevantes antes de pasarlas a un modelo mayor o a un analisis manual.
- Prototipado rapido con AutoTrain: servir como referencia para equipos que quieran replicar el flujo de fine-tuning de BERT sobre sus propios datos etiquetados de dominio aereo.
- Clasificacion por lotes en entornos con recursos limitados: al tratarse de un modelo de ~110M de parametros, cabe en una sola GPU de gama media o incluso en CPU para volumenes moderados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible. Las unicas metricas publicadas son las de validacion del propio entrenamiento:

| Metrica | Valor |
|---|---|
| Loss | 0,6054 |
| Accuracy | 0,78 |
| F1 macro | 0,7790 |
| F1 micro | 0,78 |
| F1 weighted | 0,7790 |
| Precision macro | 0,7793 |
| Precision micro | 0,78 |
| Precision weighted | 0,7793 |
| Recall macro | 0,78 |
| Recall micro | 0,78 |
| Recall weighted | 0,78 |

No se dispone de comparaciones con otros modelos en la informacion proporcionada.

## Requisitos de hardware
- VRAM estimada para inferencia en fp32: aproximadamente 0,44 GB solo para pesos; con activaciones y overhead, alrededor de 1-2 GB.
- VRAM estimada en fp16: aproximadamente 0,22 GB para pesos; en int8, unos 0,11 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior permite inferencia por lotes con holgura. Para entrenamiento o fine-tuning, se recomienda al menos 8-12 GB de VRAM (RTX 3080/4070, A10, L4).
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas, e incluso en CPU para lotes pequenos.
- Opciones de despliegue: transformers con pipeline de text-classification, Text Embeddings Inference (TEI) para servir clasificacion a escala, endpoints de Hugging Face, ONNX Runtime y TorchScript.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera un throughput alto en GPU y aceptable en CPU para lotes moderados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| airline-sentiment (este modelo) | 109,5 M | 512 (heredado) | Clasificacion de sentimiento aereo | no disponible | Hugging Face |
| google-bert/bert-base-uncased | 110 M | 512 | Modelo base encoder | Apache 2.0 | Hugging Face |
| distilbert-base-uncased | 66 M | 512 | Modelo base encoder destilado | Apache 2.0 | Hugging Face |
| roberta-base | 125 M | 512 | Modelo base encoder | MIT | Hugging Face |

La comparacion es estructural: los tres alternativos son modelos base sin fine-tuning para esta tarea concreta, por lo que no son directamente intercambiables sin reentrenar. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados; al derivar de bert-base-uncased, puede heredar sesgos del corpus original de Wikipedia y BooksCorpus.
- Riesgo de alucinacion: no aplica en sentido generativo, pero puede producir clasificaciones erroneas con confianza alta, especialmente en resenas neutras o sarcasticas.
- Limitaciones de contexto: la ventana de 512 tokens limita el analisis a resenas cortas o medias; textos mas largos requieren truncado o segmentacion.
- Limitaciones de idioma: no se declaran idiomas soportados; el modelo base esta entrenado principalmente en ingles, por lo que el rendimiento en castellano es incierto.
- Restricciones de licencia: la licencia no esta disponible, lo que impide confirmar si se permite uso comercial. Es un riesgo relevante para produccion.
- Metricas modestas: accuracy y F1 en torno a 0,78 indican un margen de error considerable; conviene validar sobre el dominio concreto antes de desplegar.
- Documentacion insuficiente: no se especifican las clases, el dataset, el numero de ejemplos ni el proceso de etiquetado, lo que dificulta la reproducibilidad.
- Sin garantias de mantenimiento: el repositorio tiene 0 descargas y fue creado y actualizado el mismo dia, sin historial de uso.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/chkaushik621/airline-sentiment
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- AutoTrain de Hugging Face: https://huggingface.co/autotrain
- Documentacion de BERT en transformers: https://huggingface.co/docs/transformers/model_doc/bert
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
