# ArKt026/distilbert-tweet-emotion-robust

## Resumen

`distilbert-tweet-emotion-robust` es un clasificador de emociones en tweets en ingles entrenado por el usuario ArKt026 sobre `distilbert-base-uncased`. Clasifica cada texto en una de cuatro categorias: anger, joy, optimism o sadness. El modelo parte del conjunto de datos TweetEval (tarea emotion), derivado de SemEval-2018 Task 1, y anade copias ruidosas de las tweets de entrenamiento (truncadas, con erratas, errores de teclado o caracteres repetidos) para intentar mejorar la robustez frente a texto degradado.

El problema que aborda es concreto: los clasificadores de emociones entrenados con texto limpio pierden precision cuando la entrada llega truncada o con ruido tipico de redes sociales (por ejemplo, cuando un pipeline de scrapeo corta el texto o cuando el usuario escribe con erratas). El autor mide ese deterioro y evalua cuanto se recupera con entrenamiento aumentado. La conclusion es que se recupera poco: la precision limpia cae de 78,2 % a 62,6 % con truncamiento del 29 % final, y la receta ruidosa solo recupera unos 1,3 puntos frente a un modelo entrenado con texto limpio.

Es relevante ahora por su caracter de estudio empirico reproducible y porque incluye pesos ONNX cuantizados a 8 bits (68 MB) para ejecucion en navegador con transformers.js, ademas de un Space de demostracion. No obstante, el checkpoint publicado es una unica semilla (seed 46) elegida por validacion, con la precision limpia mas baja de las cinco semillas evaluadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, destilado de BERT-base) |
| Parametros totales | 66.956.548 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base DistilBERT admite 512 tokens) |
| Tipos de cuantizacion | ONNX cuantizado a 8 bits (`onnx/model_quantized.onnx`, 68 MB) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

Se trata de un ajuste fino completo (full fine-tune) de `distilbert-base-uncased`, un transformer encoder destilado de 6 capas y unos 67 millones de parametros, con cabeza de clasificacion de 4 clases. No hay innovaciones arquitectonicas propias: el trabajo experimental esta en la receta de datos.

Los datos de partida son las 3.257 tweets de entrenamiento de TweetEval (tarea emotion). Cada tweet se usa tres veces: sin cambios, con el ultimo 10-60 % de las palabras eliminado, y con ruido de caracteres (erratas, errores de teclado o caracteres repetidos) a intensidad 0,1-0,3. El entrenamiento usa AdamW con learning rate 2e-5, batch size 16, weight decay 0,01 y un 10 % de warm-up, con early stopping (paciencia 3) sobre el macro-F1 medio de los conjuntos de validacion limpio y truncado. Los pesos publicados corresponden a la epoca 7. No se menciona RLHF, DPO ni ajuste por preferencias; es un entrenamiento supervisado clasico. El autor tambien compara con alternativas de LoRA (unos 0,9 M de parametros entrenables) y TF-IDF + regresion logistica.

## Capacidades

- Clasificacion de texto en ingles en cuatro etiquetas de emocion: anger, joy, optimism, sadness.
- Devuelve puntuaciones de probabilidad por clase (`top_k=None` en el pipeline de transformers).
- Robustez parcial frente a truncamiento del final del texto, corte a mitad de palabra, erratas, errores de teclado, caracteres repetidos, sustitucion por sinonimos y emojis insertados.
- Ejecucion en navegador mediante transformers.js con el archivo ONNX cuantizado a 8 bits.
- Compatible con Text Embeddings Inference y endpoints, segun las etiquetas del Hub.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento: es exclusivamente un clasificador de emociones.

## Casos de uso

- Moderacion y analisis de sentimiento en redes sociales: clasificar respuestas de usuarios en tiempo real para enrutar menciones negativas a soporte. La ventana de 512 tokens del modelo base cubre de sobra un tweet, y la version ONNX de 68 MB permite ejecutarlo en el navegador o en el edge sin GPU.
- Monitorizacion de marca en streaming: procesar lotes de tweets recogidos por scraping donde el texto llega a menudo truncado; el modelo esta entrenado para tolerar ese ruido, aunque el autor advierte de que la mejora es limitada.
- Filtrado de datos para investigacion social: etiquetar corpus de tweets en estudios de opinion o salud mental, siempre como capa de preprocesado y no como decision individual.
- Demo interactiva en web: el Space asociado y el archivo ONNX permiten ofrecer un clasificador de emociones directamente en el navegador con transformers.js.
- Linea base en experimentos de robustez: util como referencia reproducible para comparar tecnicas de aumento de datos (LoRA frente a full fine-tune, TF-IDF frente a transformer) en tareas de NLP ruidoso.
- Enrutado de quejas en atencion al cliente: deteccion preliminar de emociones negativas en mensajes cortos de usuarios para priorizar tickets, siempre con revision humana dado el riesgo de alta confianza en clasificaciones erroneas.

## Benchmarks y rendimiento

Resultados del checkpoint publicado sobre el conjunto de test de TweetEval emotion (1.421 tweets), tal como los reporta el autor:

| Condicion de test | Accuracy | Macro-F1 |
|---|---|---|
| Limpio | 78,2 | 74,0 |
| Truncamiento (ultimo 29 % de palabras eliminado) | 62,6 | no disponible |
| Ultimo 50 % de palabras eliminado | 57,9 | no disponible |
| Primer 29 % de palabras eliminado | 72,1 | no disponible |
| Corte a mitad de palabra (60-80 % de caracteres conservados) | 64,4 | no disponible |
| Erratas | 72,8 | no disponible |
| Errores de teclado (teclas vecinas) | 67,7 | no disponible |
| Caracteres repetidos | 75,0 | no disponible |
| Sustitucion por sinonimos | 74,7 | no disponible |
| Emoji insertado | 76,4 | no disponible |

El archivo ONNX cuantizado a 8 bits obtiene 78,3 % limpio y 62,5 % truncado, practicamente identico al modelo en precision completa.

Comparativa de recetas (media ± desviacion estandar sobre 5 semillas, accuracy en porcentaje):

| Modelo | Datos de entrenamiento | Limpio | Truncado |
|---|---|---|---|
| TF-IDF + regresion logistica | Limpio | 69,2 ± 0,0 | 56,2 ± 0,0 |
| TF-IDF + regresion logistica | Truncamiento + ruido de caracteres | 68,5 ± 0,6 | 54,9 ± 0,4 |
| DistilBERT + LoRA | Limpio | 80,5 ± 0,7 | 62,4 ± 1,3 |
| DistilBERT + LoRA | Truncamiento + ruido de caracteres | 79,7 ± 0,6 | 62,6 ± 1,2 |
| DistilBERT full fine-tune | Limpio | 80,3 ± 0,3 | 61,8 ± 0,7 |
| DistilBERT full fine-tune | Truncamiento + ruido de caracteres | 79,6 ± 0,9 | 63,1 ± 0,8 |
| DistilBERT full fine-tune | Solo texto truncado (referencia) | 77,9 ± 1,1 | 63,8 ± 0,8 |

Puntos clave que reporta el autor: LoRA y full fine-tune empatan practicamente; la receta con ruido recupera 2,0 puntos de los 19,4 puntos de caida por truncamiento (un 11 % del deterioro), y frente a un modelo entrenado con texto limpio la ganancia neta es de 1,3 puntos. El checkpoint publicado (seed 46) rinde por debajo de la media de cinco semillas, con 78,2 % limpio.

## Requisitos de hardware

- Inferencia en CPU: viable y rapida para un modelo de 67 M de parametros; el ONNX a 8 bits ocupa 68 MB y el repo completo 0,6 GB.
- VRAM estimada: menos de 1 GB en fp32 (unos 268 MB de pesos mas activaciones), en torno a 100 MB con el ONNX cuantizado a 8 bits.
- GPU: no requiere GPU dedicada. Cabe en cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) y tambien en Raspberry Pi o incluso navegador.
- Despliegue: transformers.js (via ONNX), Hugging Face Inference Endpoints, Text Embeddings Inference, pipeline de transformers en Python; para despliegue server-side tambien es apto vLLM o TGI si se necesita batching masivo, aunque no se reportan cifras de latencia ni throughput.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Limpio | Truncado | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (full fine-tune con ruido) | 67 M | 78,2 (checkpoint) / 79,6 (media 5 semillas) | 62,6 / 63,1 | apache-2.0 | Incluye ONNX 8 bits y demo web |
| DistilBERT full fine-tune sin ruido | 67 M | 80,3 | 61,8 | apache-2.0 | Mejor en texto limpio, peor en truncado |
| DistilBERT + LoRA con ruido | ~67 M (0,9 M entrenables) | 79,7 | 62,6 | apache-2.0 | Practicamente empatado con el full fine-tune |
| TF-IDF + regresion logistica | no aplica | 69,2 | 56,2 | no disponible | Linea base clasica, 11 puntos por debajo |

No hay datos de comparacion con modelos de emociones distintos a DistilBERT en la informacion proporcionada.

## Limitaciones y advertencias

- No existe clase neutral: cualquier texto recibe una de las cuatro etiquetas, a menudo con confianza alta, aunque no exprese emocion.
- Optimism es la clase mas debil: F1 de 0,58 en texto limpio y 0,42 en truncado (123 tweets de test); el resto se mueve entre 0,76 y 0,83 en limpio.
- El conjunto de test es pequeno (1.421 tweets), por lo que diferencias de alrededor de 1 punto estan dentro del ruido estadistico.
- La ganancia de robustez es modesta: apenas recupera el 11 % de la caida por truncamiento; si el texto no se degrada nunca, un modelo entrenado con datos limpios rinde mejor.
- El truncamiento de entrenamiento elimina palabras del final, igual que el test principal; los demas tipos de ruido evaluados no se reproducen exactamente en el entrenamiento.
- Entrenado solo con tweets en ingles; no usar para decisiones sobre individuos.
- El checkpoint publicado es una unica semilla (seed 46) con la peor precision limpia de las cinco evaluadas; la media de cinco semillas es superior.
- Licencia Apache 2.0 permite uso comercial, pero el dataset de origen (TweetEval / SemEval-2018) tiene sus propias condiciones que conviene revisar antes de reutilizar los datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArKt026/distilbert-tweet-emotion-robust
- Demo en Space: https://huggingface.co/spaces/ArKt026/tweet-emotion-classifier
- Dataset TweetEval: https://huggingface.co/datasets/cardiffnlp/tweet_eval
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Referencia SemEval-2018 Task 1 (Mohammad et al., 2018), "Affect in Tweets": no disponible como enlace en la informacion proporcionada
- Referencia TweetEval (Barbieri et al., 2020): no disponible como enlace en la informacion proporcionada
