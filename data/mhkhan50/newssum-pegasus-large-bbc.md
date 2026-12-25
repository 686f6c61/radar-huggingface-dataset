# MHkhan50/newssum-pegasus-large-bbc

## Resumen

NewsSum V2 es un modelo PEGASUS-large ajustado (fine-tuning completo) para resumir noticias en ingles sobre el conjunto de datos BBC News Summary. Lo publica Muzammal Hussain (MHkhan50) como parte del estudio NewsSum V2, una comparativa sin fuga de datos entre lineas base extractivas, transformers ajustados y un LLM pequeno. Es el checkpoint con semilla 0 del estudio y cuenta con 570,9 millones de parametros en formato safetensors.

El modelo resuelve la tarea de generacion de resumenes sobre articulos de la BBC de 2004 y 2005. Su relevancia practica es acotada: sirve como referencia reproducible de un pipeline de fine-tuning seq2seq, pero el propio autor advierte que las referencias del dataset son oraciones copiadas del articulo en un 94,8% de los casos, de modo que el modelo ha aprendido a seleccionar y copiar oraciones, no a redactar resumenes abstractivos breves. En la misma particion de test, una linea base extractiva TextRank sin entrenamiento obtiene mejores resultados (82,9 de ROUGE-Lsum frente a 73,1).

La arquitectura es PEGASUS, un encoder-decoder transformer preentrenado por Google con objetivo de prediccion de oraciones enmascaradas, y el ajuste se hizo sobre 1.449 articulos de entrenamiento con una ventana de entrada de 1.024 tokens y salida de 320 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PEGASUS (encoder-decoder transformer seq2seq) |
| Parametros totales | 570.893.159 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens de entrada; hasta 320 tokens de salida en el ajuste |
| Tipos de cuantizacion | no disponible (pesos almacenados en fp16; el ajuste se hizo en fp32) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repositorio de 1,1 GB) |

## Arquitectura y entrenamiento

PEGASUS sigue el esquema encoder-decoder estandar de transformer, con atencion completa y sin mecanismos lineales ni decodificacion especulativa. El preentrenamiento de google/pegasus-large se basa en la prediccion de oraciones enmascaradas, un objetivo especifico de resumenes. Sobre esa base se realizo un fine-tuning completo (no LoRA ni cuantizado) con el optimizador Adafactor, tasa de aprendizaje 2e-4, tamano de lote efectivo 16, planificador lineal con un 5% de warm-up y parada temprana sobre la perdida de validacion, alcanzando la mejor epoca en la sexta. El entrenamiento se ejecuto en fp32 sobre una NVIDIA T4 y los pesos finales se guardaron en fp16.

Los datos proceden del dataset BBC News Summary (articulos de 2004 y 2005, cinco tematicas, un resumen por articulo). Antes de la particion se eliminaron 154 articulos casi duplicados de 2.225; la particion fija 70/15/15 estratificada por tematica deja 1.449 articulos de entrenamiento, 311 de validacion y 311 de test, publicada en el repositorio del estudio. Los titulares se retiraron de la entrada. La decodificacion recomendada es busqueda por haces con 4 haces y `no_repeat_ngram_size=3`.

## Capacidades

- Generacion de resumenes extractivos en ingles sobre noticias al estilo de la BBC.
- Generacion de texto condicionada a un articulo de hasta 1.024 tokens con salida de hasta 320 tokens.
- Copia y seleccion de oraciones del texto fuente (comportamiento aprendido de las referencias extractivas).
- No dispone de tool calling ni function calling.
- No esta optimizado para razonamiento multi-paso ni para uso como agente.
- Capacidad multilingue limitada al ingles.
- No incorpora modalidades de vision ni de audio.

## Casos de uso

- Resumen de boletines y articulos en ingles: se le pasa el cuerpo del articulo (sin titular) con `max_length=1024` y devuelve un resumen de hasta 320 tokens, adecuado para entornos editoriales de estilo BBC.
- Evaluacion comparativa de tecnicas de resumen: sirve como referencia de un modelo ajustado frente a lineas base extractivas como TextRank en tareas de investigacion reproducibles.
- Linea base en estudios sobre fuga de datos: el estudio NewsSum V2 lo emplea para cuantificar como las referencias extractivas inflan las metricas ROUGE.
- Prototipado de pipelines seq2seq en Hugging Face: al ser compatible con `transformers` y `AutoModelForSeq2SeqLM`, permite validar rapidamente flujos de resumen antes de pasar a modelos mayores.
- Analisis de contenido periodistico historico: util para experimentar con el corpus BBC 2004-2005 en tareas de organizacion y clasificacion documental.
- Investigacion educativa sobre fine-tuning de PEGASUS: los hiperparametros, particiones y resultados estan publicados y reproducibles con el cuaderno de Kaggle del proyecto.

## Benchmarks y rendimiento

Resultados del checkpoint seed-0 sobre los 311 articulos de test:

| Metrica | Valor |
|---|---|
| ROUGE-1 | 73,8 |
| ROUGE-2 | 64,8 |
| ROUGE-L | 51,1 |
| ROUGE-Lsum | 73,1 |
| BERTScore | 59,2 |
| Palabras de salida | 145 |

Media de ROUGE-Lsum en tres semillas de entrenamiento: 72,7 ± 0,5, la mejor de los siete modelos ajustados del estudio. No se han publicado mas resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,2-1,5 GB de pesos, mas el espacio del cache de atencion para entradas de hasta 1.024 tokens; en la practica cabe en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: NVIDIA T4 fue la utilizada para el ajuste; para inferencia son suficientes RTX 3060, RTX 4090, A100 o H100 (sobredimensionadas para este tamano).
- Cabe en GPU consumer: si, en modelos como RTX 3050, RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: `transformers` con `AutoModelForSeq2SeqLM`, y exportacion a cuantizacion/servidores compatibles con modelos seq2seq; no se documentan configuraciones para vLLM, llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ROUGE-Lsum (BBC test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NewsSum V2 PEGASUS-large (este) | 570,9 M | 1.024 tokens de entrada | 73,1 (media 72,7 ± 0,5 en 3 semillas) | apache-2.0 | Hugging Face |
| TextRank sin entrenamiento (linea base del estudio) | no aplica | ajuste por longitud | 82,9 | no aplica | notebook del proyecto |
| google/pegasus-large (modelo base) | 570,9 M | 1.024 tokens | no evaluado en el estudio | apache-2.0 | Hugging Face |

El TextRank de longitud emparejada supera al modelo ajustado en ROUGE-Lsum, lo que el estudio atribuye a que las referencias del dataset son extractivas. No se dispone de resultados de otros modelos ajustados comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado sobre unas 1.450 noticias de la BBC de 2004 y 2005: estilo y tematicas muy acotados, con riesgo de generalizacion pobre a otros dominios o epocas.
- Las metricas ROUGE y BERTScore se calculan frente a una unica referencia extractiva por articulo y no miden fidelidad factual; no se realizo evaluacion humana.
- Tiende a copiar oraciones del texto fuente (94,8% de verbatim en las referencias), por lo que no produce resumenes abstractivos breves.
- La longitud de salida (145 palabras de media) es mayor que la mitad del articulo de entrada, no es un resumen condensado.
- Sin garantias multilingues: solo ingles.
- Los articulos de la BBC estan protegidos por derechos de autor; el autor restringe el uso a investigacion y educacion, pese a la licencia apache-2.0 publicada en el repositorio.
- Riesgo de alucinacion bajo en modo copia, pero pueden aparecer repeticiones si no se aplica `no_repeat_ngram_size` en la decodificacion.
- Advertencia de uso en produccion: la linea base extractiva del propio estudio obtiene mejores metricas en la misma tarea, por lo que no es recomendable como modelo de resumen periodistico general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MHkhan50/newssum-pegasus-large-bbc
- Repositorio de codigo y resultados: https://github.com/MHKhan50/NewsSum-Bench
- Particion del dataset: https://github.com/MHKhan50/NewsSum-Bench/blob/main/results/splits.csv
- Articulo (Zenodo): https://doi.org/10.5281/zenodo.24136873
- Software (Zenodo): https://doi.org/10.5281/zenodo.24046039
- Dataset original: https://www.kaggle.com/datasets/pariza/bbc-news-summary
- Modelo base: https://huggingface.co/google/pegasus-large
- ORCID del autor: https://orcid.org/0009-0001-2570-5686
