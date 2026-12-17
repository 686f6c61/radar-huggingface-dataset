# MidoRamzy06/camelbert-astd-sentiment

## Resumen

`camelbert-astd-sentiment` es un modelo de clasificación de sentimiento en arabe egipcio desarrollado por MidoRamzy06, consistente en un fine-tuning de CAMeLBERT-Mix (BERT base) sobre el conjunto de datos ASTD (Arabic Sentiment Tweets Dataset). Clasifica cada tuit en cuatro categorias: positivo, negativo, mixto (opinion tanto positiva como negativa) y objetivo (sin opinion). El problema que resuelve es el analisis de sentimiento en arabe dialectal egipcio, un dominio donde los modelos genericos entrenados en arabe estandar rinden peor.

El modelo tiene 109 millones de parametros, una longitud de contexto de 512 tokens (limitada por la arquitectura BERT base), y se distribuye en formato safetensors y ONNX. Su relevancia radica en que ofrece una evaluacion rigurosa con intervalos de confianza bootstrap, una comparacion honesta frente a una linea base TF-IDF, y una version cuantizada en INT8 de 192 MB pensada para despliegue ligero via ONNX Runtime. El autor documenta explicitamente las limitaciones, lo que resulta util para evaluar su idoneidad en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder, 12 capas, 768 dimensiones ocultas) |
| Parametros totales | 109.084.420 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (maximo de BERT base); entrenado con max_length 64 |
| Tipos de cuantizacion | ONNX INT8 con cuantizacion solo de pesos (block size 32), 192 MB frente a 437 MB en fp32 |
| Idiomas soportados | Arabe (`ar`), con enfasis en dialecto egipcio |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (`onnx/model_int8.onnx`) |

## Arquitectura y entrenamiento

El modelo parte de `CAMeL-Lab/bert-base-arabic-camelbert-mix`, un BERT base preentrenado sobre una mezcla de variantes del arabe (arabe moderno estandar, dialectos y arabe clasico). Sobre esa base se realizo un fine-tuning supervisado de clasificacion con 4 clases sobre ASTD, con 5.997 ejemplos de entrenamiento, 1.997 de validacion y 1.999 de test tras eliminar duplicados y copias de tweets de test en train/validacion.

El entrenamiento uso entropia cruzada con pesos de clase balanceados, AdamW con learning rate 3e-5, 10% de warmup con decaimiento lineal, batch size 32, longitud maxima 64 (sin truncar ningun tuit) y fp16 sobre una GPU Colab T4. Se entrenaron hasta 5 epocas y se conservo la mejor por macro F1 en validacion (epoca 2 en esta semilla). La eleccion de CAMeLBERT-Mix frente a CAMeLBERT-DA se baso en la media de macro F1 en validacion con 3 semillas (0,549 frente a 0,541, practicamente un empate). El preprocesado aplica una limpieza ligera: eliminacion de enlaces, menciones, prefijos RT, diacriticos y tatweel, division de hashtags en palabras y reduccion de letras repetidas 3 o mas veces a 2.

## Capacidades

- Clasificacion de texto en 4 clases: `POS`, `NEG`, `NEUTRAL` (mixto) y `OBJ` (objetivo).
- Analisis de sentimiento en arabe egipcio, con soporte para texto de redes sociales (tuits).
- Salida de probabilidades por clase mediante `pipeline("text-classification", top_k=None)`.
- Inferencia ligera mediante ONNX Runtime sin dependencia de PyTorch.
- No soporta tool calling, agentes, vision, audio ni generacion de texto.
- Capacidad multilingue limitada al arabe; no se documenta rendimiento en otros idiomas.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Monitorizacion de opinion publica en redes sociales en Egipto: el modelo clasifica tuits en tiempo casi real con un coste computacional bajo (192 MB en ONNX INT8), adecuado para procesar volumenes de decenas de miles de tuits por hora en una CPU.
- Analisis de sentimiento en encuestas y comentarios en dialecto egipcio: al estar entrenado sobre ASTD, captura expresiones dialectales que modelos de arabe estandar suelen fallar.
- Filtrado de contenido objetivo frente a opinionado: la clase `OBJ` permite separar noticias y hechos de opiniones, util para sistemas de curación de contenido.
- Investigacion academica sobre analisis de sentimiento en arabe: el codigo, notebook y evaluacion completa estan publicados en GitHub, lo que permite reproducir resultados y usar el modelo como linea base.
- Clasificacion en pipelines de moderacion de foros y comentarios: la salida de probabilidades permite aplicar umbrales de confianza (por ejemplo, descartar predicciones con probabilidad superior por debajo de 0,5, donde la precision cae al 39%).
- Integracion en APIs de terceros: el autor ofrece una API publica en Render (`egyptian-arabic-sentiment.onrender.com`) que aplica el preprocesado `clean_text` automaticamente.
- Analisis de sentimiento mixto en quejas de usuarios: aunque la clase `NEUTRAL` (mixto) tiene F1 bajo (0,33), puede usarse como senal preliminar para revision humana.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test oficial desbalanceado de ASTD (1.999 tuits, evaluado una vez):

| Modelo | Macro F1 | IC 95% | Accuracy |
|---|---|---|---|
| Clase mayoritaria (siempre "objective") | 0,200 | no disponible | 0,669 |
| TF-IDF char n-grams + regresion logistica | 0,443 | 0,416-0,468 | 0,595 |
| **camelbert-astd-sentiment** | **0,538** | 0,511-0,564 | 0,656 |

Mejora de +9,5 puntos de macro F1 sobre la linea base TF-IDF (IC bootstrap pareado 95%: +6,5 a +12,6). F1 por clase: positivo 0,50, negativo 0,55, mixto 0,33, objetivo 0,77. La metrica principal es macro F1 porque las clases estan desbalanceadas (67% objetivo). La version ONNX INT8 mantiene macro F1 0,538 con predicciones identicas en el 99,8% de los tuits de test.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 437 MB de pesos mas overhead de activaciones; cabe holgadamente en cualquier GPU consumer.
- VRAM estimada en ONNX INT8: 192 MB de pesos, ejecutable en CPU sin GPU.
- GPU recomendadas: cualquier GPU consumer (GTX 1660, RTX 3060, RTX 4090) es suficiente; tambien funciona en CPU con latencias aceptables para clasificacion por lotes.
- Cabe en GPU consumer: si, en practicamente cualquier modelo con al menos 2 GB de VRAM.
- Opciones de despliegue: Transformers (PyTorch), ONNX Runtime (recomendado por el autor para la API), y potencialmente vLLM/TGI no aplican por ser un modelo de clasificacion pequeno; llama.cpp no es el formato principal aunque podria convertirse.
- Latencia y throughput: no se han publicado mediciones concretas. El autor indica que la instancia gratuita de Render puede tardar un minuto en la primera peticion tras inactividad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro F1 (ASTD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| camelbert-astd-sentiment | 109 M | 512 | 0,538 | Apache 2.0 | Hugging Face |
| CAMeL-Lab/bert-base-arabic-camelbert-mix (base sin fine-tuning) | 109 M | 512 | no disponible (requiere fine-tuning) | Apache 2.0 | Hugging Face |
| TF-IDF char n-grams + regresion logistica (linea base del autor) | no aplica | no aplica | 0,443 | no disponible | no disponible |

No se dispone de datos comparativos frente a otros modelos especificos de analisis de sentimiento en arabe egipcio en la informacion proporcionada. La comparativa mas solida es la que ofrece el propio autor frente a la linea base TF-IDF y la clase mayoritaria.

## Limitaciones y advertencias

- Dominio restringido: ASTD contiene tuits politicos y de noticias de Egipto de 2013. Resenas de productos, restaurantes o servicios quedan fuera de dominio y las predicciones son menos fiables.
- Opiniones mixtas dificiles: F1 de 0,33 en la clase `NEUTRAL` (mixto); un tercio de los tuits mixtos se predicen como negativos.
- Ruido en las etiquetas: en aproximadamente el 2% de los tuits de test tanto este modelo como la linea base TF-IDF coinciden con alta confianza contra la etiqueta gold, y la mayoria parecen mal etiquetados. La frontera objetivo/subjetivo en ASTD esta anotada de forma inconsistente, lo que limita el techo de cualquier modelo.
- Sobreprediccion de clases minoritarias: consecuencia del weighting de clases, elegido para maximizar macro F1.
- Calibracion de confianza: la precision es de aproximadamente 39% cuando la probabilidad maxima es inferior a 0,5, y de aproximadamente 79% en el rango 0,7-0,9. Las predicciones de baja confianza deben tratarse como inciertas.
- Licencia: Apache 2.0 permite uso comercial, pero el dataset ASTD se publico bajo GPL-2.0, lo que puede afectar a la redistribucion de datos derivados.
- Preprocesado obligatorio: para obtener resultados comparables a la evaluacion hay que aplicar `clean_text` de `src/text.py` del repositorio GitHub antes de la inferencia.
- Idioma: solo arabe; no se documenta rendimiento en otros idiomas ni en variantes distintas del egipcio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MidoRamzy06/camelbert-astd-sentiment
- Demo y API en vivo: https://egyptian-arabic-sentiment.onrender.com
- Codigo, notebook y evaluacion completa: https://github.com/MidoRamzy06/egyptian-arabic-sentiment
- Modelo base CAMeLBERT-Mix: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix
- Dataset ASTD: https://github.com/mahmoudnabil/ASTD
- Paper ASTD (EMNLP 2015): Mahmoud Nabil, Mohamed Aly, Amir Atiya. "ASTD: Arabic Sentiment Tweets Dataset."
- Paper CAMeLBERT (WANLP 2021): Go Inoue, Bashar Alhafni, Nurpeiis Baimukan, Houda Bouamor, Nizar Habash. "The Interplay of Variant, Size, and Task Type in Arabic Pre-trained Language Models."
