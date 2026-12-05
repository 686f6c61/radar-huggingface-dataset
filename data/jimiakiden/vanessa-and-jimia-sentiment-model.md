# jimiakiden/Vanessa-and-Jimia-sentiment-model

## Resumen

Vanessa-and-Jimia-sentiment-model es un clasificador de sentimiento binario (positivo / negativo) obtenido mediante fine-tuning de `distilbert-base-uncased`. Lo desarrollan Namukwaya Vanessa y Jimia Kideni como proyecto academico, segun se desprende de la model card, y resuelve la tarea concreta de asignar una polaridad a un texto corto en ingles, principalmente resenas de peliculas.

El modelo es una destilacion de BERT (DistilBERT) con 66.955.010 parametros totales, lo que lo situa en el rango de los 66 millones de parametros propios de la familia DistilBERT. Es, por tanto, un modelo encoder-only de proposito especifico, no un modelo generativo: su salida es una etiqueta de clasificacion, no texto libre.

Su relevancia practica es limitada pero clara: es un ejemplo de clasificador ligero, rapido y desplegable en CPU, util para filtrar o enrutar grandes volumenes de texto antes de pasarlos a un modelo mayor. El repositorio ocupa 1,6 GB y acumula 145 descargas, con fecha de creacion en noviembre de 2026 segun los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (DistilBERT, destilacion de BERT) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (DistilBERT base admite 512 tokens como maximo posicional) |
| Tipos de cuantizacion | no disponible; pesos en safetensors, compatible con cuantizacion dinamica a int8 mediante PyTorch |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder-only de 6 capas, derivado de `distilbert-base-uncased` mediante destilacion de conocimiento desde BERT-base. El modelo original de partida tiene 66 millones de parametros y un vocabulario WordPiece de 30.522 tokens, con embedding de 768 dimensiones y 12 cabezas de atencion. Sobre esa base se ha anadido una cabeza de clasificacion para dos etiquetas (positivo / negativo).

El fine-tuning se realizo sobre un dataset propio denominado en la model card como "Vanessa-and-Jimia-sentiment-mode", presumiblemente resenas de peliculas en ingles, aunque la model card no detalla el numero de ejemplos, la composicion exacta ni si hubo balanceo de clases. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un clasificador de este tipo. Tampoco se especifican hiperparametros de entrenamiento (learning rate, epochs, batch size) ni la semilla utilizada.

## Capacidades

- Clasificacion de sentimiento binaria: asigna una de dos etiquetas (positivo o negativo) a un texto corto en ingles.
- Procesamiento de resenas y opiniones: el caso de uso declarado son resenas de peliculas.
- Inferencia rapida en CPU: al tratarse de un modelo de 66 millones de parametros, el coste computacional por inferencia es bajo.
- Compatible con la pipeline `text-classification` de Hugging Face Transformers.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision.
- No dispone de tool calling ni function calling.
- No esta disenado para razonamiento multi-paso ni para uso como agente.
- Capacidad multilingue: limitada al ingles; no se documenta soporte de otros idiomas.

## Casos de uso

- Filtrado de resenas en plataformas de contenido: el modelo puede etiquetar en lote resenas de peliculas o series como positivas o negativas para construir rankings, medias ponderadas o sistemas de moderacion. Su tamano reducido permite procesar miles de textos por minuto en CPU.
- Enrutamiento previo en pipelines de NLP: usar el clasificador como primera etapa para separar comentarios positivos de negativos y dirigir solo los negativos a un modelo mayor de analisis de causa raiz o a un agente de atencion al cliente.
- Monitorizacion de reputacion de marca: analisis de menciones y comentarios en redes o foros en ingles para calcular un indice de sentimiento agregado por producto o campana.
- Etiquetado asistido para anotacion humana: pre-etiquetar grandes volumenes de resenas y que los anotadores solo revisen los casos dudosos, reduciendo el coste de construccion de datasets.
- Analisis de encuestas de satisfaccion (NPS): clasificar respuestas abiertas cortas en ingles como promotoras o detractoras para complementar la puntuacion numerica.
- Experimentacion academica y docencia: servir de linea base ligera en trabajos de analisis de sentimiento o como ejemplo de fine-tuning de DistilBERT en cursos de NLP.
- Clasificacion en dispositivos con recursos limitados: al caber en pocos cientos de MB en fp32 y menos de 100 MB en int8, puede ejecutarse en entornos edge o en contenedores pequenos sin GPU.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor en la model card son los del conjunto de test propio:

| Metrica | Valor |
|---|---|
| Accuracy | 0,862 |
| F1 | 0,8639 |

No se han publicado resultados en benchmarks estandar (GLUE, SST-2, MMLU, etc.) en la informacion disponible. No se dispone de comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 270 MB en fp32 (66,9 M de parametros x 4 bytes), unos 135 MB en fp16 y unos 70 MB en int8. El repositorio ocupa 1,6 GB, probablemente por incluir checkpoints intermedios del entrenamiento.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria es suficiente; no requiere GPU dedicada. Funciona correctamente en CPU.
- Cabe en cualquier GPU de consumo: GTX 1050, RTX 2060, RTX 3060, RTX 4090, asi como en Apple Silicon y en Raspberry Pi para inferencia por lotes pequenos.
- Opciones de despliegue: Hugging Face Transformers (pipeline `text-classification`), Optimum para exportacion a ONNX, TorchScript, y servidores de inferencia ligeros como FastAPI + Uvicorn. No es un modelo generativo, por lo que vLLM, TGI o llama.cpp no aplican directamente; si se puede servir con ONNX Runtime o con Triton.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. En la practica, un DistilBERT de este tamano suele procesar cientos de textos cortos por segundo en CPU moderna, pero es una estimacion general, no un dato medido para este modelo.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparables publicados para este modelo en benchmarks estandar, por lo que la comparacion se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vanessa-and-Jimia-sentiment-model | 66,9 M | no disponible (heredado de DistilBERT, 512 tokens) | Clasificacion de sentimiento binaria (en) | no disponible | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | 66,9 M | 512 tokens | Clasificacion de sentimiento binaria (en) | Apache 2.0 | Hugging Face |
| roberta-base | 125 M | 512 tokens | Base para clasificacion (en) | MIT | Hugging Face |
| cardiffnlp/twitter-roberta-base-sentiment | 125 M | 512 tokens | Sentimiento en tres clases (en, redes sociales) | MIT | Hugging Face |

La ventaja de este modelo frente a las alternativas es su tamano reducido y su entrenamiento especifico sobre resenas de peliculas; la desventaja es la ausencia de licencia declarada y la falta de evaluacion en benchmarks publicos, que impide comparar su calidad con las alternativas de referencia.

## Limitaciones y advertencias

- El propio autor reconoce en la model card que el modelo se entrena solo con resenas de peliculas positivas y negativas, y que probablemente tenga dificultades con resenas neutrales o mixtas (la seccion de limitaciones aparece como TODO sin completar).
- No se ha publicado la licencia, lo que impide determinar si el uso comercial esta permitido. Antes de usarlo en produccion hay que contactar con el autor o asumir que no hay permiso explicito.
- El modelo solo procesa ingles; textos en otros idiomas produciran predicciones sin sentido.
- Riesgo de alucinacion no aplica en sentido estricto (no genera texto), pero si de clasificaciones erroneas y de sobreconfianza en textos fuera de dominio (por ejemplo, sarcasmo, negaciones complejas o resenas muy largas que excedan el maximo de tokens).
- No se documenta el dataset de entrenamiento (tamano, procedencia, balance de clases), lo que impide evaluar sesgos de dominio o de composicion.
- No se han publicado evaluaciones en benchmarks estandar, por lo que el 0,862 de accuracy solo es valido para el conjunto de test propio del autor.
- El repositorio de 1,6 GB para un modelo de 67 millones de parametros sugiere que contiene checkpoints intermedios o artefactos de entrenamiento; conviene revisar los archivos antes de descargarlo en produccion.
- No es adecuado para generacion, razonamiento, codigo ni tareas multilingues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jimiakiden/Vanessa-and-Jimia-sentiment-model
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Documentacion de DistilBERT (paper): https://arxiv.org/abs/1910.01108
- Documentacion de la pipeline text-classification: https://huggingface.co/docs/transformers/main/en/main_classes/pipelines#transformers.TextClassificationPipeline
