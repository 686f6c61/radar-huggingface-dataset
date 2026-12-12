# AiTubuntu/ja-sentiment-130m

## Resumen

ja-sentiment-130m es un clasificador de sentimiento en japones de tres clases (negative, neutral, positive) desarrollado por AiTubuntu y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un fine-tuning del modelo base sbintuitions/modernbert-ja-130m, un transformer encoder de arquitectura ModernBERT con 132.404.739 parametros totales. Su proposito es el analisis de polaridad a nivel de frase o parrafo corto en textos japoneses como resenas, consultas de atencion al cliente, respuestas de encuestas o publicaciones en redes sociales.

El modelo destaca por su tamano reducido (aproximadamente 1,3 mil millones de parametros, ejecutable en CPU sin GPU) y por no requerir analizadores morfologicos externos como MeCab: el tokenizador incluido es autosuficiente. Ademas del formato safetensors nativo de transformers, el autor distribuye una exportacion ONNX en fp32 (530 MB) que reproduce fielmente las salidas de PyTorch, con una discrepancia maxima inferior a 1e-5 en validacion.

La relevancia actual reside en su enfoque de evaluacion transparente: el autor publica intervalos de confianza al 95% sobre un conjunto de test separado por escritor (KNB, 1.855 frases de 49 escritores no vistos en entrenamiento) y advierte explicitamente de que la mayor parte de los datos de entrenamiento provienen de traduccion automatica del ingles filtrada por un LLM, lo que condiciona la interpretacion de las metricas. Es un modelo especializado, monoidioma y de produccion ligera, no un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder bidireccional con atencion lineal y RoPE) |
| Parametros totales | 132.404.739 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens en el modelo base; entrenamiento limitado a 512 tokens |
| Tipos de cuantizacion | ONNX fp32 incluido; no se distribuye version int8 |
| Idiomas soportados | japones (ja) exclusivamente |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (fp32) |

## Arquitectura y entrenamiento

El modelo parte de sbintuitions/modernbert-ja-130m, un encoder ModernBERT adaptado al japones con 130 millones de parametros, licencia MIT y ventana nativa de 8.192 tokens. ModernBERT sustituye la atencion cuadratica clasica por mecanismos de atencion lineal y rota los embeddings posicionales (RoPE), lo que reduce el coste computacional en secuencias largas. Sobre esta base se anade una cabeza de clasificacion de tres clases (negative=0, neutral=1, positive=2) y se realiza un fine-tuning supervisado para la tarea de polaridad.

Segun la model card, la mayor parte de los datos de entrenamiento procede de traduccion automatica de corpus en ingles, filtrada mediante una comprobacion de etiquetas realizada por un LLM. El corpus KNB (frases de blogs escritas por humanos) no se incluyo en entrenamiento en ninguna linea, y el conjunto de test se separo por escritor para evitar fuga de informacion. No se documenta el uso de RLHF ni DPO, algo esperable en un encoder de clasificacion. La innovacion tecnica destacable no esta en el entrenamiento sino en la ingenieria de evaluacion: intervalos de confianza por remuestreo agrupado por escritor (1.000 remuestreos) y una validacion cruzada entre la salida ONNX y PyTorch con cero discrepancias en 3.335 filas de validacion.

## Capacidades

- Clasificacion de polaridad en tres clases (negative, neutral, positive) para frases o parrafos cortos en japones.
- Funcionamiento sin GPU: inferencia en CPU tanto en transformers como en ONNX Runtime.
- Tokenizacion autonoma sin dependencia de MeCab ni de otros analizadores morfologicos.
- Distincion de casos ambiguos segun las reglas de etiquetado del autor: precios y fechas como neutral, negaciones como "warukunai" (no esta mal) como positive, peticiones y preguntas como neutral salvo que expresen insatisfaccion.
- Soporte de inferencia por lotes mediante pipeline de transformers o sesion ONNX.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto.
- No detecta ironia ni sarcasmo; interpreta el texto de forma literal.
- No descompone la polaridad por aspectos (por ejemplo, "la comida esta bien pero el servicio es malo" recibe una sola etiqueta).
- No clasifica tipos de emocion (alegria, ira, tristeza) ni mide intensidad.

## Casos de uso

- Triaje de resenas de producto: clasificar en lote resenas de comercio electronico en japones para enrutar las negativas a un equipo de soporte y agregar la distribucion de polaridad por producto; el modelo funciona en CPU, lo que permite procesar volumenes altos sin coste de GPU.
- Analisis de encuestas de satisfaccion: procesar respuestas de texto libre de encuestas internas o de clientes, dividiendo previamente los textos largos en frases de menos de 512 tokens para respetar el regimen de entrenamiento.
- Monitorizacion de redes sociales: clasificar publicaciones y comentarios en japones sobre una marca para detectar picos de sentimiento negativo; la ventana nativa de 8.192 tokens del modelo base permite aceptar entradas largas, aunque la fiabilidad mas alla de 512 tokens no esta medida.
- Enrutamiento de tickets de atencion al cliente: etiquetar el primer mensaje del usuario como negative, neutral o positive para priorizar colas; el modelo trata las peticiones y preguntas como neutral, lo que reduce falsos positivos en mensajes puramente procedimentales.
- Analisis de informes financieros: el modelo alcanza macro-F1 de 0,834 en el corpus chabsa de frases de informes anuales japoneses, lo que lo hace util para extraer el tono de secciones de memorias anuales y comunicados.
- Preprocesado para pipelines de NLP: usar las etiquetas como caracteristica de entrada en modelos de churn, sistemas de recomendacion o dashboards de experiencia de cliente, sustituyendo clasificadores BERT japoneses mas antiguos con una mejora documentada de macro-F1.
- Despliegue en entornos sin GPU: gracias a la exportacion ONNX fp32 y a la ausencia de dependencias morfologicas, puede integrarse en funciones serverless o en dispositivos de borde para clasificacion en tiempo real de mensajes de chat.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el conjunto de test KNB (1.855 frases de 49 escritores no vistos en entrenamiento), con macro-F1 e intervalo de confianza al 95% por remuestreo agrupado por escritor:

| Modelo | Parametros | macro-F1 [IC 95%] | Exactitud | F1 (neg / neu / pos) |
|---|---|---|---|---|
| ja-sentiment-130m | ~130 M | 0,714 [0,689; 0,738] | 0,739 | 0,683 / 0,784 / 0,675 |
| koheiduck/bert-japanese-finetuned-sentiment | ~110 M | 0,625 [0,594; 0,657] | 0,646 | 0,585 / 0,691 / 0,600 |
| christian-phu/bert-finetuned-japanese-sentiment | ~110 M | 0,416 [0,388; 0,445] | 0,432 | 0,346 / 0,394 / 0,509 |
| lxyuan/distilbert-base-multilingual-cased-sentiments-student | ~140 M | 0,336 [0,310; 0,363] | 0,346 | 0,455 / 0,104 / 0,450 |

Resultados adicionales del modelo en otros conjuntos:

| Conjunto | Dominio | Filas | macro-F1 [IC 95%] | Exactitud |
|---|---|---|---|---|
| knbc (principal) | Blogs humanos (movil, turismo en Kioto, deportes, gastronomia) | 1.855 | 0,714 [0,689; 0,738] | 0,739 |
| chabsa | Informes anuales de valores (finanzas) | 768 | 0,834 [0,766; 0,909] | 0,947 |
| ds_test (referencia) | Traduccion automatica del ingles, con ironia frecuente | 683 | 0,671 [0,635; 0,704] | 0,672 |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 para los pesos safetensors (132 M de parametros); la exportacion ONNX ocupa 530 MB en disco.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) ejecuta la inferencia con latencia despreciable. En servidor, una T4 o L4 es mas que suficiente para lotes grandes.
- Cabe en cualquier GPU consumer e incluso en CPU modesta; el autor confirma explicitamente que funciona sin GPU.
- Opciones de despliegue: transformers (pipeline de text-classification), ONNX Runtime con CPUExecutionProvider, Text Embeddings Inference (tag text-embeddings-inference en el repo) y endpoints compatibles. No se documenta soporte nativo en vLLM ni llama.cpp, ya que no es un modelo generativo.
- Latencia y throughput: no se publican cifras concretas de latencia ni de throughput. La validacion ONNX frente a PyTorch muestra cero discrepancias de etiqueta y diferencias de probabilidad inferiores a 1e-5 en 3.335 filas, lo que sugiere que la ruta ONNX es una alternativa fiable para produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | macro-F1 en KNB | Licencia | Idiomas |
|---|---|---|---|---|---|
| ja-sentiment-130m | ~130 M | 8.192 (entrenado a 512) | 0,714 | Apache 2.0 | ja |
| koheiduck/bert-japanese-finetuned-sentiment | ~110 M | 512 (BERT japones) | 0,625 | no disponible en la informacion | ja |
| christian-phu/bert-finetuned-japanese-sentiment | ~110 M | 512 (BERT japones) | 0,416 | no disponible en la informacion | ja |
| lxyuan/distilbert-base-multilingual-cased-sentiments-student | ~140 M | 512 (DistilBERT multilingue) | 0,336 | no disponible en la informacion | multilingue |

El modelo supera a las tres alternativas en el conjunto KNB con una diferencia de 0,089 puntos de macro-F1 frente al siguiente mejor. Cabe senalar que el orden de etiquetas varia entre modelos (koheiduck usa NEUTRAL/NEGATIVE/POSITIVE y lxyuan usa positive/neutral/negative), por lo que cualquier sustitucion debe hacerse comparando cadenas de etiqueta en minusculas y no indices numericos.

## Limitaciones y advertencias

- La mayor parte del entrenamiento proviene de traduccion automatica del ingles filtrada por un LLM, lo que puede introducir sesgos de traduccion y artefactos ausentes en japones nativo; el propio autor advierte de leer las metricas con cautela.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de etiquetado erroneo: las probabilidades se concentran cerca de 1,0 y no deben interpretarse como medida de confianza.
- No detecta ironia ni sarcasmo; interpreta el texto literalmente.
- No separa polaridad por aspectos: frases con sentimiento mixto reciben una sola etiqueta y el resultado no es estable.
- El entrenamiento se limita a 512 tokens. Para entradas mas largas el modelo no trunca automaticamente y devuelve una respuesta, pero su fiabilidad mas alla de 512 tokens no esta medida; se recomienda dividir el texto en frases o parrafos.
- Solo japones: no se ha evaluado el rendimiento en otros idiomas.
- Los textos de animo, consuelo o consejo ("no te esfuerces demasiado") se excluyeron del entrenamiento y su etiqueta no esta garantizada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es MIT y el corpus de evaluacion KNB tiene sus propias condiciones de uso que deben respetarse si se redistribuye.
- Las etiquetas del conjunto KNB se generaron mecanicamente a partir de anotaciones de reputacion del corpus; la coincidencia con el criterio del modelo fue de 24 de 30 en muestreo manual, lo que limita la interpretacion absoluta de la metrica.
- El modelo tiene cero descargas y cero likes en el momento de la consulta, por lo que carece de validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AiTubuntu/ja-sentiment-130m
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-130m
- Alternativa comparada koheiduck/bert-japanese-finetuned-sentiment: https://huggingface.co/koheiduck/bert-japanese-finetuned-sentiment
- Alternativa comparada christian-phu/bert-finetuned-japanese-sentiment: https://huggingface.co/christian-phu/bert-finetuned-japanese-sentiment
- Alternativa comparada lxyuan/distilbert-base-multilingual-cased-sentiments-student: https://huggingface.co/lxyuan/distilbert-base-multilingual-cased-sentiments-student
- Corpus KNB (analisis de blogs, referencia [1] de la model card): no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
