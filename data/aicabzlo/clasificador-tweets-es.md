# aicabzlo/clasificador-tweets-es

## Resumen

clasificador-tweets-es es un modelo de clasificación de texto en castellano obtenido mediante fine-tuning supervisado del checkpoint mrm8488/electricidad-base-discriminator, un ELECTRA base preentrenado especificamente para espanol. Lo desarrolla el usuario aicabzlo y esta publicado en Hugging Face bajo la libreria transformers con pesos en safetensors. El problema que aborda es la clasificacion de sentimiento en publicaciones cortas de redes sociales (tweets), tarea para la que se entreno sobre el dataset cardiffnlp/tweet_sentiment_multilingual.

Se trata de un modelo pequeno, de 109.853.187 parametros (aproximadamente 110 millones), con arquitectura transformer de tipo ELECTRA discriminador. El entrenamiento consistio en tres epocas con un learning rate de 5e-05 y batch de 64, alcanzando una precision de validacion de 0,6286 y una perdida de 0,8661. Es relevante como ejemplo de adaptacion de un encoder monolingue espanol a una tarea concreta de clasificacion, aunque sus resultados son moderados y la documentacion publicada es muy escasa.

La model card esta generada automaticamente por el Trainer de Hugging Face y no incluye descripcion funcional, limitaciones ni datos sobre composicion del corpus de entrenamiento, por lo que buena parte de las especificaciones habituales no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo ELECTRA (discriminador) |
| Parametros totales | 109.853.187 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base ELECTRA suele usar 512 tokens, pero no se confirma en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion a int8/int4 posible via herramientas genericas, no documentada por el autor) |
| Idiomas soportados | no disponible (modelo base orientado a espanol; la model card no lo declara) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de mrm8488/electricidad-base-discriminator, un ELECTRA base entrenado para espanol. ELECTRA emplea un esquema de preentrenamiento con deteccion de tokens reemplazados (replaced token detection), en el que un generador produce sustituciones y un discriminador aprende a identificar que tokens han sido alterados. El checkpoint resultante es un encoder transformer bidireccional adecuado para tareas de comprension y clasificacion, no para generacion autoregresiva.

El fine-tuning se realizo sobre el dataset cardiffnlp/tweet_sentiment_multilingual, segun declara el autor, con los siguientes hiperparametros: learning rate 5e-05, batch de entrenamiento y evaluacion de 64, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal y 3 epocas completas (87 pasos totales). No se documenta el numero de tokens de entrenamiento, la composicion exacta del subconjunto utilizado ni si hubo tecnicas adicionales como RLHF, DPO o aumentado de datos. Las versiones de framework declaradas son Transformers 5.27.1, PyTorch 2.14.1+cu130, Datasets 5.2.0 y Tokenizers 0.23.3.

## Capacidades

- Clasificacion de texto: asigna una etiqueta de sentimiento a una publicacion corta en espanol.
- Clasificacion de sentimiento en tweets: entrenado especificamente sobre el dataset tweet_sentiment_multilingual.
- Inferencia por encoder bidireccional: procesa la secuencia completa de entrada, adecuado para tareas de comprension.
- Compatible con la pipeline text-classification de transformers y con endpoints de Hugging Face (tag endpoints_compatible).
- No soporta generacion de texto, razonamiento multi-paso, tool calling ni function calling.
- No soporta agentes ni planificacion.
- No dispone de capacidades de vision, audio ni modo de razonamiento extendido.
- Cobertura multilingue: no declarada; el modelo base es monolingue en espanol.

## Casos de uso

- Monitorizacion de sentimiento en redes sociales: el modelo puede clasificar tweets y publicaciones cortas en espanol para alimentar paneles de reputacion de marca, aprovechando que fue entrenado sobre un corpus especifico de tweets.
- Moderacion de comunidades: clasificar mensajes de foros o comentarios para detectar polaridad negativa y priorizar revision humana, con la ventaja de su bajo coste computacional (110 M de parametros).
- Analisis de opinion de producto: procesar resenas cortas de usuarios en espanol y agregar la polaridad por producto o categoria.
- Enriquecimiento de datasets: etiquetar automaticamente grandes volumenes de texto en espanol como paso previo a analisis estadistico o entrenamiento de modelos mayores.
- Filtrado previo en pipelines de NLP: usar el clasificador como primera etapa para descartar o priorizar documentos antes de pasarlos a un LLM mas costoso.
- Investigacion academica en PLN espanol: servir como baseline ELECTRA afinado para comparar con otros encoders (BERTin, MarIA, RoBERTuito) en tareas de sentimiento.
- Clasificacion en entornos con recursos limitados: su tamano reducido permite desplegarlo en CPU o GPU de gama baja para inferencia por lotes.

## Benchmarks y rendimiento

El model-index oficial no contiene resultados. Los unicos datos disponibles son los de validacion reportados en la model card durante el entrenamiento:

| Metrica | Valor |
|---|---|
| Loss (validacion, epoca 3) | 0,8661 |
| Accuracy (validacion, epoca 3) | 0,6286 |
| Loss (validacion, epoca 1) | 0,9458 |
| Accuracy (validacion, epoca 1) | 0,5758 |
| Loss (validacion, epoca 2) | 0,8816 |
| Accuracy (validacion, epoca 2) | 0,5912 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,44 GB solo para pesos, con overhead adicional de activaciones y tokenizador; en la practica cabe holgadamente en cualquier GPU consumer.
- VRAM estimada en fp16: alrededor de 0,22 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tambien funciona en CPU para inferencia por lotes.
- Cabe en GPU consumer: si, incluidas GTX 1050, RTX 2060, RTX 3060, RTX 4090 y similares; incluso en Raspberry Pi o entornos sin GPU con latencia aceptable para volumenes moderados.
- Opciones de despliegue: pipeline de transformers, Text Generation Inference (TGI) para clasificacion, ONNX Runtime, o exportacion a GGUF mediante herramientas de conversion (no documentada por el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU y aceptable en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clasificador-tweets-es | 109,85 M | no disponible | Clasificacion de sentimiento en tweets | no disponible | Hugging Face |
| mrm8488/electricidad-base-discriminator | ~110 M | 512 tokens (tipico en ELECTRA) | Modelo base espanol (encoder) | no disponible en la informacion | Hugging Face |
| cardiffnlp/twitter-xlm-roberta-base-sentiment | ~278 M | 512 tokens | Sentimiento multilingue en tweets | no disponible en la informacion | Hugging Face |
| pysentimiento/robertuito-sentiment-analysis | ~110 M | 128 tokens | Sentimiento en espanol (tweets) | no disponible en la informacion | Hugging Face |

La comparacion se limita a modelos de la misma categoria (clasificacion de sentimiento en espanol o multilingue sobre tweets). No se dispone de datos de rendimiento comparables de clasificador-tweets-es frente a estas alternativas, por lo que no es posible establecer una jerarquia cuantitativa.

## Limitaciones y advertencias

- Documentacion insuficiente: la model card esta autogenerada y no describe usos previstos, limitaciones ni composicion del dataset.
- Precision moderada: 0,6286 de accuracy en validacion, lo que indica un margen amplio de mejora y riesgo de errores en produccion.
- Licencia no declarada: no se especifica la licencia, lo que impide confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de desplegarlo.
- Sesgos desconocidos: al no documentarse el corpus de entrenamiento ni el proceso de filtrado, no se pueden evaluar sesgos de genero, origen o ideologia.
- Riesgo de sobreajuste al dominio de tweets: el modelo se entreno sobre un dataset de redes sociales; su comportamiento en textos formales, legales o tecnicos puede degradarse.
- Cobertura idiomatica no declarada: aunque el modelo base es espanol, no se confirma el rendimiento en variantes dialectales ni en textos con code-switching.
- Sin soporte para secuencias largas: al ser un encoder ELECTRA, la ventana efectiva es limitada (tipicamente 512 tokens) y no se documenta el maximo configurado.
- Sin garantias de calibracion: no se publican curvas de calibracion ni matrices de confusion, por lo que las probabilidades de salida no deben interpretarse como fiables sin validacion propia.
- Fecha de creacion futura en los metadatos del Hub (2026-12-13), lo que sugiere posibles inconsistencias en el registro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aicabzlo/clasificador-tweets-es
- Modelo base: https://huggingface.co/mrm8488/electricidad-base-discriminator
- Dataset de entrenamiento: https://huggingface.co/datasets/cardiffnlp/tweet_sentiment_multilingual
