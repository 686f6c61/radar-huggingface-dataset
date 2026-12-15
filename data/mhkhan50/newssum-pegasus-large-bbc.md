# MHkhan50/newssum-pegasus-large-bbc

## Resumen

NewsSum V2 es un ajuste fino de PEGASUS-large sobre el conjunto de datos BBC News Summary, desarrollado por Muzammal Hussain (MHkhan50) como parte de un estudio comparativo denominado NewsSum Bench. El modelo resuelve la tarea de resumen extractivo de noticias en inglés: dado el cuerpo de un artículo periodístico, devuelve un resumen compuesto por frases seleccionadas y copiadas del propio texto, siguiendo el estilo editorial de la BBC. Cuenta con 570,9 millones de parámetros en arquitectura encoder-decoder de tipo transformer (PEGASUS), con una ventana de entrada de hasta 1.024 tokens y salida de hasta 320 tokens.

Su relevancia radica en que forma parte de una comparación metodológicamente rigurosa y libre de fugas de datos entre líneas base extractivas, transformers ajustados y un LLM pequeño. El propio autor documenta que una línea base TextRank sin entrenamiento supera al modelo en ROUGE-Lsum (82,9 frente a 73,1), lo que convierte a este checkpoint en una referencia útil para investigar los sesgos de evaluación en resumen extractivo. Es un modelo de investigación, no un producto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (PEGASUS) |
| Parametros totales | 570.893.159 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrada hasta 1.024 tokens; salida hasta 320 tokens |
| Tipos de cuantizacion | no disponible (pesos almacenados en fp16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | google/pegasus-large |
| Dataset de entrenamiento | pariza/bbc-news-summary |
| Pipeline | summarization |
| Tamano del repositorio | 1,1 GB |
| Descargas | 139 |
| Likes | 2 |

## Arquitectura y entrenamiento

El modelo parte de google/pegasus-large, un transformer encoder-decoder preentrenado con objetivos de predicción de frases enmascaradas (gap-sentence generation) específicamente diseñados para resumen. Sobre esa base se realizó un ajuste fino completo con Adafactor (tasa de aprendizaje 2e-4, batch efectivo de 16, planificador lineal con 5% de warm-up), parada temprana sobre la pérdida de validación (6 épocas, mejor en la época 6) y precisión fp32 sobre una NVIDIA T4. La decodificación emplea búsqueda por haces con 4 haces y restricción de no repetir trigramas.

Los datos de entrenamiento proceden del conjunto BBC News Summary (artículos de la BBC de 2004 y 2005, cinco temáticas, un resumen por artículo). Se eliminaron 154 artículos casi duplicados de 2.225 antes de aplicar una partición fija 70/15/15 estratificada por temática: 1.449 artículos de entrenamiento, 311 de validación y 311 de test. Las titulares se eliminaron de la entrada. Un detalle crítico es que los resúmenes de referencia del conjunto son frases copiadas literalmente del artículo en un 94,8% de los casos y miden aproximadamente el 45% de la longitud del artículo; por tanto, el modelo aprendió a seleccionar y copiar frases en el estilo de la BBC, no a generar resúmenes abstractivos breves.

## Capacidades

- Generación de resúmenes extractivos de artículos de noticias en inglés, con frases seleccionadas y copiadas del texto original.
- Ajuste al estilo editorial de la BBC (house style) en la selección de frases.
- Entrada de hasta 1.024 tokens, suficiente para artículos periodísticos de longitud media.
- Salida controlada mediante búsqueda por haces, con restricción de trigramas repetidos.
- No dispone de soporte de tool calling ni function calling.
- No dispone de soporte de agentes ni razonamiento multi-paso.
- No dispone de modo de pensamiento ni capacidades de visión o audio.
- Capacidad multilingüe limitada al inglés; no se documenta soporte para otros idiomas.

## Casos de uso

- Resumen de artículos de noticias en inglés para investigación académica: el modelo permite reproducir experimentos de resumen extractivo sobre el conjunto BBC News Summary con la partición publicada, útil para comparar metodologías de evaluación.
- Estudio de sesgos en métricas de evaluación: al conocerse que los resúmenes de referencia son extractivos en un 94,8%, este checkpoint sirve para analizar por qué ROUGE y BERTScore favorecen enfoques extractivos frente a abstractivos.
- Línea base en experimentos de resumen: el modelo puede emplearse como referencia ajustada frente a líneas base sin entrenamiento (TextRank) o frente a LLMs pequeños, tal como se hace en el estudio NewsSum Bench.
- Demostración educativa de ajuste fino de PEGASUS: el código y los resultados publicados permiten reproducir el proceso completo de ajuste, desde la partición de datos hasta la evaluación con ROUGE y BERTScore.
- Clasificación y filtrado de noticias por temática: aunque no es su tarea principal, el estilo aprendido sobre cinco temáticas de la BBC permite experimentar con resúmenes de artículos de temática similar (política, negocios, deportes, tecnología, entretenimiento).
- Prototipado de pipelines de resumen en entornos de investigación: con 570,9 millones de parámetros y pesos en fp16, el modelo cabe en una GPU de gama media (por ejemplo, una T4) para pruebas de concepto, aunque no está pensado para producción.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre los 311 artículos de test del conjunto BBC News Summary (este checkpoint, semilla 0):

| Metrica | Valor |
|---|---|
| ROUGE-1 | 73,8 |
| ROUGE-2 | 64,8 |
| ROUGE-L | 51,1 |
| ROUGE-Lsum | 73,1 |
| BERTScore | 59,2 |
| Palabras por resumen | 145 |

A lo largo de tres semillas de entrenamiento, la media de ROUGE-Lsum es de 72,7 ± 0,5, el mejor resultado de los siete modelos ajustados del estudio. Sin embargo, una línea base TextRank sin entrenamiento con longitud equivalente alcanza 82,9 de ROUGE-Lsum en el mismo conjunto, superando al modelo ajustado. No se realizó evaluación humana y las métricas no miden exactitud factual.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en fp16 ocupan aproximadamente 1,1 GB; con activaciones y tokens intermedios, se estima un consumo de entre 2 y 4 GB en GPU para entradas de hasta 1.024 tokens.
- GPU recomendadas: el modelo se entrenó en una NVIDIA T4; para inferencia son suficientes GPUs consumer de gama media como RTX 3060 (12 GB), RTX 4060 Ti o superiores.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4 GB de VRAM en fp16; en cuantización de 8 bits o inferior el consumo sería aún menor, aunque no se documentan cuantizaciones publicadas.
- Opciones de despliegue: transformers (AutoTokenizer y AutoModelForSeq2SeqLM, tal como indica la model card); también es compatible con endpoints de Hugging Face (etiqueta endpoints_compatible). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ROUGE-Lsum en BBC News Summary | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MHkhan50/newssum-pegasus-large-bbc | 570,9 M | 1.024 tokens de entrada | 73,1 (semilla 0); 72,7 ± 0,5 en 3 semillas | Apache 2.0 | Hugging Face |
| google/pegasus-large (base sin ajustar) | 570,9 M | 1.024 tokens | no disponible | Apache 2.0 | Hugging Face |
| TextRank (línea base extractiva sin entrenamiento) | no aplica | no aplica | 82,9 | no aplica | Implementación propia |
| LLM pequeño del estudio NewsSum Bench | no disponible | no disponible | no disponible (el estudio lo compara, pero no se detalla en la información proporcionada) | no disponible | no disponible |

El dato más relevante de la comparativa es que la línea base TextRank supera al modelo ajustado en ROUGE-Lsum, lo que el autor atribuye a que las referencias del conjunto son extractivas. No se dispone de resultados de otros modelos ajustados en la información proporcionada.

## Limitaciones y advertencias

- Entrenado sobre aproximadamente 1.450 artículos de la BBC de 2004 y 2005; el estilo y las temáticas son estrechos y el modelo puede degradarse con noticias de otras épocas, medios o géneros.
- Las métricas ROUGE y BERTScore se calculan contra una única referencia extractiva por artículo y no miden exactitud factual; no se realizó evaluación humana.
- Una línea base TextRank sin entrenamiento obtiene mejor ROUGE-Lsum (82,9 frente a 73,1), lo que cuestiona la utilidad del ajuste fino en este conjunto.
- El modelo aprende a copiar frases del artículo en estilo BBC, no a generar resúmenes abstractivos breves; no debe esperarse síntesis ni paráfrasis.
- Los artículos de la BBC están protegidos por derechos de autor; el modelo está destinado a investigación y educación, aunque la licencia declarada sea Apache 2.0.
- Riesgo de alucinación bajo en la práctica, ya que el modelo tiende a copiar texto, pero puede seleccionar frases poco representativas o perder información clave del artículo.
- Soporte limitado al inglés; no se documentan capacidades multilingües.
- No se documentan cuantizaciones ni compatibilidad con motores de inferencia optimizados (vLLM, llama.cpp, Ollama, TGI), lo que limita su despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/MHkhan50/newssum-pegasus-large-bbc
- Repositorio del estudio (código, resultados y notebook de Kaggle): https://github.com/MHKhan50/NewsSum-Bench
- Partición de datos: https://github.com/MHKhan50/NewsSum-Bench/blob/main/results/splits.csv
- Paper (Zenodo): https://doi.org/10.5281/zenodo.24136873
- Software (Zenodo): https://doi.org/10.5281/zenodo.24046039
- Dataset BBC News Summary (Kaggle): https://www.kaggle.com/datasets/pariza/bbc-news-summary
- Modelo base: https://huggingface.co/google/pegasus-large
- ORCID del autor: https://orcid.org/0009-0001-2570-5686
- Página del autor: https://masmatixinnovations.co.uk/muzammal-hussain.html
