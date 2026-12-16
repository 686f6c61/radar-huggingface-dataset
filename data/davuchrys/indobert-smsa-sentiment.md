# davuchrys/indobert-smsa-sentiment

## Resumen

IndoBERT SmSA Sentiment es un modelo de clasificación de sentimiento en indonesio obtenido mediante ajuste fino de `indobenchmark/indobert-base-p1` sobre la tarea SmSA del benchmark IndoNLU. Lo publica el usuario davuchrys y clasifica textos en tres etiquetas: `positive`, `neutral` y `negative`. Con 124,4 millones de parámetros, es un modelo BERT base de tamano medio pensado para inferencia ligera en produccion.

El modelo resuelve un problema acotado pero frecuente: analizar opiniones y comentarios en indonesio (reseñas de productos, atencion al cliente, redes sociales) sin depender de APIs externas. Su relevancia practica esta en que supera con claridad a las lineas base clasicas: alcanza un 88,9 % de macro-F1 y un 91,6 % de exactitud en el conjunto de test de SmSA, frente al 71,7 % de macro-F1 de una regresion logistica con TF-IDF.

Se distribuye bajo licencia MIT, con pesos en safetensors y una version ONNX int8 de 126 MB para Transformers.js, lo que facilita su despliegue tanto en servidor como en navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder-only) |
| Parametros totales | 124.443.651 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 word pieces (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | ONNX int8 (126 MB); pesos fp32 en safetensors |
| Idiomas soportados | indonesio (id) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (`onnx/model_quantized.onnx`) |

## Arquitectura y entrenamiento

El modelo parte de `indobenchmark/indobert-base-p1`, un BERT base preentrenado en indonesio, y se ajusta para clasificacion de secuencias con tres clases. El ajuste fino se realizo sobre las particiones oficiales de SmSA (IndoNLU): 11.000 textos de entrenamiento, 1.260 de validacion y 500 de test. La distribucion de clases es desigual: en entrenamiento hay un 58,3 % de positivos, un 10,4 % de neutros y un 31,2 % de negativos; en test cambia a 41,6 % positivos, 17,6 % neutros y 40,8 % negativos.

Hiperparametros: AdamW con weight decay 0,01 (sin aplicar a sesgos ni LayerNorm), learning rate 2e-5 seleccionado entre 1e-5, 2e-5 y 4e-5 segun macro-F1 de validacion, decaimiento lineal con 10 % de warmup, batch size 32, 4 epocas quedandose con la mejor en validacion, longitud maxima de 128 word pieces, gradient clipping 1,0 y entropia cruzada sin pesos de clase. El entrenamiento se hizo en precision mixta (fp16) sobre una RTX 4050 Laptop GPU. Se entrenaron cinco semillas (42, 7, 13, 21, 100); el modelo publicado corresponde a la semilla 42. El conjunto de test no se uso para elegir hiperparametros, epocas ni semilla.

El repositorio incluye un `temperature.json` con una temperatura de 1,125 ajustada en validacion. Aplicandola (dividiendo los logits antes del softmax) el error de calibracion esperado en test baja de 0,032 a 0,021. El pipeline estandar de Transformers no la aplica por defecto.

## Capacidades

- Clasificacion de texto en tres clases de sentimiento (`positive`, `neutral`, `negative`) para indonesio.
- Clasificacion de reseñas, comentarios y opiniones de dominio general similar al de SmSA.
- Inferencia en navegador mediante Transformers.js con la version ONNX int8 (126 MB), con el mismo etiquetado que fp32 en los 500 textos de test medidos en Chrome.
- Inferencia en Python con Transformers, ONNX Runtime, Text Embeddings Inference y endpoints compatibles.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un clasificador encoder-only.
- No hay modo de razonamiento ni etiquetas think.

## Casos de uso

- Analisis de reseñas de comercio electronico: clasificar opiniones de productos en indonesio para calcular puntuaciones de satisfaccion agregadas y detectar reseñas negativas que requieran atencion. El modelo esta entrenado exactamente sobre reseñas y comentarios, por lo que el dominio encaja.
- Monitorizacion de redes sociales: procesar comentarios y publicaciones en indonesio para medir el sentimiento de marca a lo largo del tiempo. Con 128 word pieces por texto es adecuado para mensajes cortos.
- Enrutamiento de tickets de atencion al cliente: etiquetar mensajes entrantes como positivos, neutros o negativos para priorizar quejas y escalar casos criticos. La clase negativa tiene un recall del 99 %, lo que reduce los falsos negativos en deteccion de quejas.
- Clasificacion en el navegador: usar la version ONNX int8 con Transformers.js para analizar formularios o comentarios directamente en el cliente, sin enviar texto a un servidor, con un modelo de 126 MB.
- Filtrado de opiniones en pipelines de datos: etiquetar a gran escala corpus de reseñas en indonesio antes de entrenar otros modelos o de construir informes de calidad.
- Deteccion de sentimiento en encuestas abiertas: procesar respuestas de texto libre en indonesio y agregar resultados por segmento, usando la temperatura calibrada para obtener confianza mas fiable.

## Benchmarks y rendimiento

Resultados publicados en el conjunto de test de SmSA (500 textos):

| Modelo | Macro-F1 | Exactitud |
|---|---|---|
| Clase mayoritaria | 19,6 % | 41,6 % |
| TF-IDF + regresion logistica (ajustada) | 71,7 % | 79,4 % |
| TF-IDF + SVM lineal (ajustado) | 73,2 % | 80,2 % |
| Este modelo (semilla 42) | 88,9 % | 91,6 % |
| Misma receta, media de 5 semillas | 89,1 % ± 1,0 | 91,7 % ± 0,8 |

Rendimiento por clase (modelo publicado):

| Clase | Precision | Recall | F1 | F1 regresion logistica | Textos |
|---|---|---|---|---|---|
| Positive | 93,3 % | 94,2 % | 93,8 % | 83,8 % | 208 |
| Neutral | 93,8 % | 68,2 % | 78,9 % | 47,2 % | 88 |
| Negative | 89,4 % | 99,0 % | 94,0 % | 84,0 % | 204 |

Matriz de confusion:

| Verdadero \ Predicho | Positive | Neutral | Negative |
|---|---|---|---|
| Positive | 196 | 4 | 8 |
| Neutral | 12 | 60 | 16 |
| Negative | 2 | 0 | 202 |

La mejora sobre la regresion logistica ajustada es de 17,2 puntos de macro-F1 (intervalo bootstrap pareado al 95 %: 12,9 a 21,9). La version ONNX int8 evaluada en ONNX Runtime para Python cambia 2 etiquetas respecto a fp32 (89,6 % de macro-F1).

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,5 GB en fp32 para los pesos (124,4 millones de parametros), mas el overhead de activaciones; cabe con holgura en cualquier GPU con 1-2 GB o incluso en CPU.
- GPU recomendadas: el modelo se entreno en una RTX 4050 Laptop; para inferencia basta cualquier GPU consumer (RTX 3060, 4060, etc.) o CPU. En servidores, A100 o H100 son innecesarias pero validas para alto throughput.
- Cabe en GPU consumer y en CPU: si, sin restricciones practicas.
- Opciones de despliegue: Transformers (pipeline), ONNX Runtime, Transformers.js (navegador), Text Embeddings Inference y endpoints compatibles.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en SmSA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (IndoBERT SmSA) | 124,4 M | 128 word pieces | 88,9 % macro-F1 / 91,6 % exactitud | MIT | Hugging Face, ONNX int8, demo en Spaces |
| TF-IDF + regresion logistica (linea base del autor) | no aplica | no aplica | 71,7 % macro-F1 / 79,4 % exactitud | no disponible | receta propia del autor |
| TF-IDF + SVM lineal (linea base del autor) | no aplica | no aplica | 73,2 % macro-F1 / 80,2 % exactitud | no disponible | receta propia del autor |
| `indobenchmark/indobert-base-p1` (modelo base sin ajustar) | 124,4 M | 512 tokens tipicos de BERT base | no disponible (no es clasificador) | no disponible en la informacion | Hugging Face |

No se han publicado en la informacion disponible comparaciones con otros modelos de sentimiento en indonesio ajustados sobre SmSA.

## Limitaciones y advertencias

- La clase neutra es la mas debil: recall del 68,2 %. Los textos neutros sobre eventos tristes o que contienen la palabra "tidak" se etiquetan a menudo como negativos (16 de 88 neutros acaban en negativo).
- La confianza puede ser excesivamente alta en textos alejados de la distribucion de entrenamiento: la frase cotidiana "aku ngantuk" (tengo sueno) recibe un 99 % de probabilidad de negativa.
- Los datos de entrenamiento son reseñas y comentarios de alrededor de 2018; el rendimiento con jerga nueva u otros dominios no esta evaluado.
- El desequilibrio de clases entre entrenamiento (10,4 % neutros) y test (17,6 % neutros) afecta especialmente a la clase neutra.
- La temperatura de calibracion (1,125) no se aplica por defecto en el pipeline de Transformers; sin ella las probabilidades estan peor calibradas.
- No debe usarse como unica base para tomar decisiones sobre personas individuales.
- Licencia MIT: permite uso comercial sin restricciones adicionales conocidas; no obstante, la informacion sobre la licencia del modelo base `indobenchmark/indobert-base-p1` no esta detallada en la ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davuchrys/indobert-smsa-sentiment
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/davuchrys/sentimen-bahasa-indonesia
- Repositorio con notebook de entrenamiento, informe y API: https://github.com/davuchrys/sentimen-indonesia
- Dataset SmSA (IndoNLU): https://huggingface.co/datasets/indonlp/indonlu
- Modelo base: https://huggingface.co/indobenchmark/indobert-base-p1
- Cita del benchmark: Wilie et al., "IndoNLU: Benchmark and Resources for Evaluating Indonesian Natural Language Understanding", AACL-IJCNLP 2020
- Cita del dataset: Purwarianti y Crisdayanti, ICAICTA 2019
