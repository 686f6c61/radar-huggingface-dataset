# MHkhan50/newssum-pegasus-large-bbc

## Resumen

NewsSum V2 es un ajuste fino de google/pegasus-large sobre el conjunto BBC News Summary, orientado a la generacion de resumenes de noticias en ingles. Lo desarrolla Muzammal Hussain (usuario MHkhan50) como parte de un estudio comparativo sin fuga de datos entre lineas base extractivas, transformers ajustados y un LLM pequeno. El checkpoint publicado corresponde a la semilla 0 del estudio y cuenta con 570.893.159 parametros en formato safetensors.

El modelo resuelve una tarea concreta: dado el cuerpo de una noticia de la BBC (sin titular), producir un resumen que imite el estilo de la casa. Es relevante por su valor metodologico: el autor documenta de forma explicita que las referencias del dataset son en un 94,8 % extractivas y que una linea base TextRank sin entrenamiento supera al modelo en ROUGE-Lsum (82,9 frente a 72,7 de media en tres semillas). Esto convierte al checkpoint en una pieza util para estudiar como se inflan las metricas cuando la referencia es copia literal del articulo.

Arquitectonicamente es un transformer encoder-decoder de tipo PEGASUS, con contexto de entrada de 1024 tokens y salida de hasta 320. Entrenado sobre articulos de 2004 y 2005 de cinco tematicas, su dominio y estilo son estrechos, y su uso previsto es la investigacion y la docencia mas que la produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (PEGASUS) |
| Parametros totales | 570.893.159 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens de entrada, 320 tokens de salida |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16; compatible con cuantizacion estandar de transformers, no documentada por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se parte de google/pegasus-large, un transformer encoder-decoder preentrenado con un objetivo de prediccion de frases enmascaradas (gap-sentence generation) disenado especificamente para resumen abstractivo. El ajuste fino es completo, con Adafactor, tasa de aprendizaje 2e-4, batch efectivo 16, schedule lineal con 5 % de warm-up y parada temprana sobre la perdida de validacion (6 epocas, mejor en la sexta). Se entreno en fp32 sobre una NVIDIA T4 y los pesos se almacenan en fp16.

Los datos proceden de BBC News Summary (articulos de 2004 y 2005, cinco tematicas, un resumen por articulo). Se eliminaron 154 articulos casi duplicados de los 2225 originales y se aplico una particion fija 70/15/15 estratificada por tematica: 1449 de entrenamiento, 311 de validacion y 311 de test. Los titulares se retiraron de la entrada. La innovacion metodologica principal no esta en el modelo sino en el diseno experimental: la particion sin duplicados y el analisis de la naturaleza extractiva de las referencias permiten medir cuanto del rendimiento se debe a copia de frases. La decodificacion recomendada es busqueda por haces con 4 haces y no_repeat_ngram_size=3.

## Capacidades

- Generacion de resumenes extractivo-estilisticos de noticias en ingles.
- Seleccion y copia de frases en el estilo editorial de la BBC.
- Manejo de entradas de hasta 1024 tokens, suficiente para articulos de extension media.
- Salidas de hasta 320 tokens, coherentes con la longitud de referencia del dataset (unas 145 palabras).
- Generacion condicionada mediante beam search configurable.
- No soporta tool calling ni function calling.
- No dispone de modo de razonamiento multi-paso ni capacidades de agente.
- Sin capacidades de vision ni audio.
- Multilingue: no, solo ingles.

## Casos de uso

- Investigacion sobre metricas de resumen: sirve como punto de comparacion controlado frente a lineas base extractivas como TextRank, ya que el autor publica la particion y los resultados de tres semillas, lo que permite reproducir el experimento de fuga de datos.
- Docencia en NLP: ejemplo didactico de como una referencia extractiva infla ROUGE y de por que hace falta evaluacion humana y de fidelidad factual.
- Prototipado de resumen de noticias en ingles: para articulos de estilo informativo similar al de la BBC, el modelo produce resumenes de longitud y tono consistentes con la referencia.
- Generacion de resumenes de boletines internos o notas de prensa en ingles: con entradas por debajo de 1024 tokens y un estilo editorial cercano, puede servir como primer borrador que un editor revise.
- Benchmark de referencia para modelos pequenos: al tener 570 M de parametros y pesos fp16 en un repositorio de 1,1 GB, es adecuado como baseline ligero en comparaciones de eficiencia.
- Analisis de sesgo y estilo periodistico: permite estudiar que frases tiende a seleccionar un modelo ajustado sobre un corpus de una unica casa editorial y con una ventana temporal concreta.
- Filtrado y triaje de articulos: para clasificar o resumir grandes volumenes de texto en ingles en un pipeline de bajo coste, dado su tamano reducido.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre los 311 articulos de test de este checkpoint (semilla 0):

| Metrica | Valor |
|---|---|
| ROUGE-1 | 73,8 |
| ROUGE-2 | 64,8 |
| ROUGE-L | 51,1 |
| ROUGE-Lsum | 73,1 |
| BERTScore | 59,2 |
| Longitud media (palabras) | 145 |

Media en tres semillas de entrenamiento: ROUGE-Lsum 72,7 ± 0,5, el mejor de los siete modelos ajustados del estudio. Linea base TextRank con longitud equiparada: 82,9 ROUGE-Lsum, superior al modelo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 1,2-1,5 GB para los pesos mas activaciones y cache de atencion con entradas de 1024 tokens; en fp32, aproximadamente 2,3-2,8 GB.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y cualquier GPU con 4 GB o mas de VRAM.
- GPU de datacenter (A100, H100) no necesarias; el modelo se entreno en una unica NVIDIA T4.
- Despliegue mediante transformers (AutoModelForSeq2SeqLM), con soporte de vLLM y TGI para modelos encoder-decoder, y conversion a GGUF para llama.cpp u Ollama si se desea.
- Latencia y throughput: no disponibles en la informacion proporcionada; con 570 M de parametros y beam search de 4 haces se espera un coste bajo en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NewsSum V2 (este) | 570,9 M | 1024 entrada / 320 salida | PEGASUS ajustado en BBC News Summary | apache-2.0 | Hugging Face |
| google/pegasus-large | 568 M aprox. | 1024 | Preentrenado generalista para resumen | apache-2.0 | Hugging Face |
| google/pegasus-cnn_dailymail | 568 M aprox. | 1024 | Ajustado en CNN/DailyMail | apache-2.0 | Hugging Face |
| TextRank (linea base) | 0 (sin entrenamiento) | sin limite fijo | Extractivo no supervisado | no aplica | Codigo abierto |

La comparacion directa con TextRank en el mismo test da 82,9 ROUGE-Lsum frente a 72,7 de media del modelo, lo que situa a la linea base por delante en esta metrica concreta. Frente a google/pegasus-large, el ajuste aporta especializacion en estilo BBC a costa de generalidad. Los datos de rendimiento de pegasus-cnn_dailymail no se incluyen aqui porque no forman parte de la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado sobre unas 1450 noticias de la BBC de 2004 y 2005: estilo, tematicas y vocabulario muy estrechos; generalizara mal a otros dominios o a prensa actual.
- Las referencias del dataset son en un 94,8 % frases copiadas del articulo y ocupan cerca del 45 % de su longitud; el modelo aprende a seleccionar y copiar, no a abstraer.
- Las metricas ROUGE y BERTScore se calculan contra una unica referencia extractiva por articulo y no miden exactitud factual; no se realizo evaluacion humana.
- Riesgo de alucinacion no cuantificado: al ser un modelo extractivo, el riesgo de inventar hechos es menor, pero puede reproducir frases fuera de contexto o distorsionar el sentido al recortar.
- Solo ingles; no hay soporte multilingue.
- Ventana de entrada limitada a 1024 tokens: articulos largos se truncan y parte del contenido se pierde.
- Los articulos de la BBC estan protegidos por derechos de autor; el autor indica que el modelo es para investigacion y educacion, aunque la licencia declarada sea apache-2.0.
- El rendimiento inferior a una linea base sin entrenamiento en ROUGE-Lsum obliga a cuestionar el uso de este checkpoint como solucion de produccion y a preferirlo como objeto de estudio.
- Sin datos publicados de latencia, throughput ni evaluacion de sesgos; no hay garantias para despliegue en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MHkhan50/newssum-pegasus-large-bbc
- Repositorio del estudio (codigo, resultados, notebook de Kaggle): https://github.com/MHKhan50/NewsSum-Bench
- Particion de datos publicada: https://github.com/MHKhan50/NewsSum-Bench/blob/main/results/splits.csv
- Paper en Zenodo: https://doi.org/10.5281/zenodo.24136873
- Software del estudio en Zenodo: https://doi.org/10.5281/zenodo.24046039
- Dataset BBC News Summary: https://www.kaggle.com/datasets/pariza/bbc-news-summary
- Modelo base: https://huggingface.co/google/pegasus-large
