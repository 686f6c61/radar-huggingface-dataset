# MidoRamzy06/camelbert-astd-sentiment

## Resumen

camelbert-astd-sentiment es un modelo de clasificación de sentimiento en arabe egipcio, obtenido mediante fine-tuning de CAMeLBERT-Mix sobre el conjunto de datos ASTD (Arabic Sentiment Tweets Dataset). Lo desarrolla MidoRamzy06 y resuelve una tarea concreta: clasificar un tuit en arabe en cuatro categorias (positivo, negativo, mixto y objetivo). Su relevancia radica en que aborda el arabe dialectal egipcio, un registro infrarepresentado en los modelos genericos, y lo hace con un modelo encoder compacto de 109 millones de parametros, desplegable en hardware modesto.

Arquitectonicamente es un transformer encoder tipo BERT (familia CAMeLBERT), con 109.084.420 parametros totales y una longitud de contexto de 64 tokens, suficiente para tuits. El modelo se publica bajo licencia Apache 2.0 y se distribuye en formato safetensors. No es un modelo generativo: es un clasificador de texto, por lo que no soporta generacion, tool calling ni razonamiento multi-paso.

El modelo resulta interesante para desarrolladores que necesiten analisis de sentimiento en redes sociales en arabe egipcio con un coste computacional bajo y una linea base reproducible. Sus resultados son modestos (macro F1 de 0,538 y exactitud de 0,656 en el test oficial de ASTD), pero superan de forma clara a las alternativas triviales y estan documentados con intervalos de confianza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (CAMeLBERT-Mix) |
| Parametros totales | 109.084.420 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estandar de transformers, no documentada por el autor) |
| Idiomas soportados | arabe (con enfasis en arabe egipcio) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tarea | Clasificacion de texto (4 clases) |
| Etiquetas | POS, NEG, NEUTRAL (mixto), OBJ |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo parte de CAMeLBERT-Mix, un encoder transformer BERT-base preentrenado sobre una mezcla de variantes del arabe (arabe moderno estandar, dialectal y clasico). Sobre esa base se anade una cabeza de clasificacion de 4 clases y se hace fine-tuning supervisado con entropia cruzada y pesos de clase balanceados. La eleccion de CAMeLBERT-Mix frente a CAMeLBERT-DA se justifico por una diferencia minima en macro F1 de validacion (0,549 frente a 0,541 en media de 3 semillas).

El entrenamiento uso el split oficial desbalanceado de ASTD: 5.997 ejemplos de entrenamiento, 1.997 de validacion y 1.999 de test, tras eliminar duplicados y copias de tuits de test en train y validacion. Se empleo AdamW con learning rate 3e-5, 10% de warmup con decaimiento lineal, batch de 32, longitud maxima de 64 (sin truncar ningun tuit) y fp16 en una GPU Colab T4. Se entrenaron hasta 5 epocas, conservando la de mejor macro F1 de validacion (epoca 2 para esta semilla). El preprocesado incluyo limpieza ligera: eliminacion de enlaces, menciones, prefijos RT, diacriticos y tatweel, division de hashtags en palabras y reduccion de letras repetidas 3 o mas veces a 2.

## Capacidades

- Clasificacion de sentimiento en arabe egipcio en cuatro categorias: positivo, negativo, mixto y objetivo.
- Manejo de texto informal de redes sociales tras la limpieza recomendada (enlaces, menciones, hashtags, diacriticos).
- Deteccion de opiniones mixtas (etiqueta NEUTRAL de ASTD), aunque con rendimiento limitado.
- Salida de probabilidades por clase, util para umbrales de confianza en produccion.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso.
- No soporta vision ni audio.
- Capacidad multilingue limitada al arabe; no se documenta soporte para otros idiomas.

## Casos de uso

- Monitorizacion de sentimiento en redes sociales: el modelo clasifica tuits en arabe egipcio en tiempo casi real gracias a su tamano reducido (109 M de parametros) y contexto de 64 tokens, adecuado para publicaciones cortas.
- Analisis de opinion politica y de actualidad: ASTD proviene de tuits politicos y de noticias de 2013, por lo que el modelo es especialmente adecuado para este dominio concreto.
- Filtrado y priorizacion de menciones: en un panel de atencion al cliente en arabe, se puede usar para separar quejas (NEG) de comentarios neutros u objetivos (OBJ) antes de la revision humana.
- Investigacion academica en PLN arabe: sirve como linea base reproducible con intervalos de confianza documentados para comparar nuevos enfoques sobre ASTD.
- Etiquetado asistido de datos: el modelo puede preetiquetar grandes volumenes de tuits egipcios para su posterior revision humana, reduciendo el coste de anotacion.
- Clasificacion por lotes en CPU: al ser un encoder compacto, puede ejecutarse en pipelines de procesamiento por lotes sin GPU dedicada, integrable con la libreria transformers.
- Deteccion de contenido objetivo frente a opinativo: util para separar noticias o hechos de opiniones en flujos de datos sociales.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test oficial desbalanceado de ASTD (1.999 tuits, evaluado una vez). No verificados de forma independiente.

| Modelo | Macro F1 | IC 95% | Exactitud |
|---|---|---|---|
| Clase mayoritaria (siempre "objective") | 0,200 | no disponible | 0,669 |
| TF-IDF char n-grams + regresion logistica | 0,443 | 0,416-0,468 | 0,595 |
| camelbert-astd-sentiment | 0,538 | 0,511-0,564 | 0,656 |

F1 por clase: positivo 0,50; negativo 0,55; mixto 0,33; objetivo 0,77. La mejora frente a la linea base TF-IDF es de +9,5 puntos de macro F1 (IC bootstrap pareado del 95%: +6,5 a +12,6).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (109 M de parametros, aproximadamente 0,44 GB de pesos); en fp16 alrededor de 0,22 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; T4, RTX 3060, RTX 4090, A100 o H100 funcionan sin problema. Tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: libreria transformers (pipeline de text-classification), integracion en Hugging Face Spaces (el autor ofrece demo y API), exportacion a ONNX no documentada pero factible; no se documenta soporte especifico para vLLM o llama.cpp (no aplica a un encoder de clasificacion).
- Latencia y throughput: no disponibles. El autor indica entrenamiento en una Colab T4 con fp16, pero no publica cifras de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Macro F1 en ASTD | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| camelbert-astd-sentiment | 109 M | 64 | Clasificacion de sentimiento (4 clases) | 0,538 | Apache 2.0 | Hugging Face |
| CAMeLBERT-Mix (base) | 109 M | 512 (BERT-base) | Modelo base sin fine-tuning | no disponible | Apache 2.0 | Hugging Face |
| TF-IDF char n-grams + regresion logistica | no aplica | no aplica | Clasificacion de sentimiento | 0,443 | no aplica | Linea base del autor |
| Clase mayoritaria | no aplica | no aplica | Clasificacion de sentimiento | 0,200 | no aplica | Linea base del autor |

No se dispone de datos de otros modelos de sentimiento en arabe egipcio evaluados sobre el mismo split en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio restringido: ASTD son tuits politicos y de noticias egipcios de 2013. Resenas de productos, restaurantes o servicios quedan fuera de dominio y producen predicciones menos fiables.
- Las opiniones mixtas son dificiles: F1 de 0,33 y un tercio de los tuits mixtos se predicen como negativos.
- Ruido en las etiquetas: en aproximadamente el 2% de los tuits de test, tanto este modelo como la linea base TF-IDF coinciden con alta confianza contra la etiqueta dorada, y la mayoria parecen mal etiquetados. La frontera objetivo/subjetivo en ASTD esta anotada de forma inconsistente, lo que limita el techo de cualquier modelo.
- Sobre-prediccion de clases minoritarias como consecuencia del balanceo de clases, elegido para maximizar macro F1.
- Calibracion de confianza: la exactitud es de aproximadamente 39% cuando la probabilidad maxima es inferior a 0,5, y de aproximadamente 79% en el rango 0,7-0,9. Las predicciones de baja confianza deben tratarse como inciertas.
- Contexto limitado a 64 tokens: aunque suficiente para tuits, no admite documentos largos.
- Solo arabe: no se documenta soporte para otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero el dataset ASTD original se distribuye bajo GPL-2.0, lo que conviene revisar si se redistribuyen los datos.
- Resultados no verificados de forma independiente: los benchmarks son declarados por el autor y marcados como no verificados en el model-index.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MidoRamzy06/camelbert-astd-sentiment
- Demo y API en Hugging Face Spaces: https://huggingface.co/spaces/MidoRamzy06/egyptian-arabic-sentiment
- Codigo, notebook y evaluacion completa: https://github.com/MidoRamzy06/egyptian-arabic-sentiment
- Script de limpieza de texto: https://github.com/MidoRamzy06/egyptian-arabic-sentiment/blob/main/src/text.py
- Modelo base CAMeLBERT-Mix: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix
- Dataset ASTD: https://github.com/mahmoudnabil/ASTD
- Paper de ASTD (Nabil, Aly, Atiya, EMNLP 2015): no disponible enlace directo en la informacion proporcionada
- Paper de CAMeLBERT (Inoue et al., WANLP 2021): no disponible enlace directo en la informacion proporcionada
