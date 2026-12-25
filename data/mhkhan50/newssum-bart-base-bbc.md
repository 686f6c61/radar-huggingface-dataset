# MHkhan50/newssum-bart-base-bbc

## Resumen

NewsSum V2 es un ajuste fino de BART-base sobre el conjunto de datos BBC News Summary, desarrollado por Muzammal Hussain (MHkhan50) como parte del estudio comparativo NewsSum-Bench. El modelo resuelve la tarea de resumen de articulos periodisticos en ingles, generando resumenes extractivos en el estilo editorial de la BBC a partir de articulos de noticias.

Se trata de un checkpoint con 139,47 millones de parametros, derivado de facebook/bart-base, con una ventana de entrada de hasta 1.024 tokens y salida de hasta 320 tokens. El entrenamiento se realizo sobre 1.449 articulos de la BBC de 2004 y 2005, y el modelo se distribuye bajo licencia Apache 2.0, con una copia cuantizada en ONNX para ejecucion en navegador mediante Transformers.js.

Su relevancia actual radica en que forma parte de un estudio metodologico sobre evaluacion de resumenes: el paper asociado demuestra que un baseline extractivo (TextRank) supera a este transformer ajustado en el mismo conjunto de datos, lo que lo convierte en un caso de estudio util sobre el sesgo de las referencias extractivas en benchmarks de resumen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BART (transformer encoder-decoder) |
| Parametros totales | 139.470.681 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Entrada hasta 1.024 tokens; salida hasta 320 tokens |
| Tipos de cuantizacion | fp16 (pesos almacenados); ONNX cuantizado (q8) para Transformers.js |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de facebook/bart-base, una arquitectura transformer encoder-decoder con mecanismo de atencion estandar. Se realizo un ajuste fino completo (fully fine-tuned) con AdamW, tasa de aprendizaje de 5e-5, tamano de batch 8, planificador lineal con 5% de warm-up y autocast en fp16 sobre una NVIDIA T4. Se aplico early stopping sobre la perdida de validacion, con un maximo de 8 epocas y mejor resultado en la epoca 6.

Los datos de entrenamiento provienen del BBC News Summary: 2.225 articulos originales, de los cuales se eliminaron 154 casi duplicados antes de una division fija 70/15/15 estratificada por tema (1.449 de entrenamiento, 311 de validacion, 311 de test). Los titulares se eliminaron de la entrada. Es importante destacar que las referencias del conjunto de datos son oraciones copiadas literalmente del articulo (94,8% verbatim) y tienen aproximadamente el 45% de la longitud del articulo original, por lo que el modelo aprendio a seleccionar y copiar oraciones en el estilo de la BBC, no a generar resumenes abstractivos concisos. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de texto y resumen extractivo de articulos periodisticos en ingles.
- Seleccion y copia de oraciones relevantes en el estilo editorial de la BBC.
- Capacidad de ejecucion en navegador mediante la copia ONNX cuantizada (q8) con Transformers.js.
- Generacion con decodificacion por haz (num_beams=4 en el ejemplo de uso).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento.

## Casos de uso

- Resumen de articulos de noticias en ingles: el modelo recibe un articulo de hasta 1.024 tokens y genera un resumen extractivo de hasta 320 tokens, adecuado para generar resumenes en estilo BBC en aplicaciones de agregacion de noticias.
- Demostracion en navegador: la copia ONNX cuantizada (q8) permite ejecutar el resumen directamente en el cliente con Transformers.js, sin backend, para demos interactivas o aplicaciones de privacidad por diseno.
- Benchmarking metodologico de sistemas de resumen: sirve como checkpoint de referencia en estudios sobre evaluacion con referencias extractivas, junto con el codigo de NewsSum-Bench.
- Filtrado y triaje de contenido periodistico: al seleccionar oraciones relevantes, puede usarse como primer paso para extraer los pasajes clave de un articulo antes de revision humana.
- Educacion e investigacion: util para ilustrar el comportamiento de transformers ajustados frente a baselines extractivos (TextRank) en conjuntos con referencias copiadas.
- Prototipado rapido de pipelines de resumen con la libreria transformers: el ejemplo de pipeline("summarization") permite integrarlo en scripts de procesamiento por lotes de articulos.

## Benchmarks y rendimiento

| Metrica | Valor (checkpoint seed-0, 311 articulos de test) |
|---|---|
| ROUGE-1 | 69,3 |
| ROUGE-2 | 59,7 |
| ROUGE-L | 48,4 |
| ROUGE-Lsum | 68,4 |
| BERTScore | 55,1 |
| Palabras (longitud media del resumen) | 136 |

La media de ROUGE-Lsum en tres semillas de entrenamiento es 67,8 ± 1,3. Para comparacion, segun la model card, un baseline TextRank ajustado por longitud sin entrenamiento obtiene 82,9 de ROUGE-Lsum en este mismo conjunto de datos.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 139,47 millones de parametros en fp16, lo que supone aproximadamente 0,28 GB de pesos; con overhead de activaciones y memoria del runtime, el consumo es inferior a 1 GB en GPU.
- GPU recomendadas: cualquier GPU consumer con al menos 1-2 GB de VRAM disponible es suficiente; el modelo se entreno en una NVIDIA T4. Funciona en RTX 4090, RTX 3090, RTX 3060 y GPUs integradas con ONNX.
- Cabe en GPU consumer sin problema, e incluso puede ejecutarse en CPU con ONNX/Transformers.js.
- Opciones de despliegue: transformers (pipeline de summarization), Transformers.js con la copia ONNX cuantizada (q8) para navegador. No se documenta uso con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ROUGE-Lsum | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MHkhan50/newssum-bart-base-bbc | 139,47 M | 1.024 tokens de entrada | 68,4 (seed-0) | Apache 2.0 | Hugging Face Hub |
| facebook/bart-base | ~139 M | 1.024 tokens | no disponible | MIT | Hugging Face Hub |
| Baseline TextRank (sin entrenamiento, ajustado por longitud) | 0 | No aplica | 82,9 | No aplica | Codigo en NewsSum-Bench |
| TextRank/otros baselines extractivos del estudio | No aplica | No aplica | No disponible en detalle | No aplica | Repositorio del estudio |

## Limitaciones y advertencias

- Entrenado solo con aproximadamente 1.450 articulos de la BBC de 2004 y 2005; el estilo y los temas son estrechos y no generaliza bien a otros dominios.
- Las metricas son ROUGE y BERTScore contra una unica referencia extractiva por articulo; no miden precision factual y no se realizo evaluacion humana.
- Aprende a seleccionar y copiar oraciones, no a resumir de forma abstractiva; los resumenes son extractivos por diseno.
- Sesgos conocidos: no se documentan, pero el corpus (BBC 2004-2005) puede arrastrar sesgos editoriales de esa fuente y epoca.
- Riesgo de alucinacion: bajo para la tarea extractiva, pero no evaluado; el modelo puede reproducir errores del articulo original.
- Los articulos de la BBC estan protegidos por derechos de autor; la model card indica que el modelo es para investigacion y educacion.
- Restricciones de licencia: Apache 2.0 en el modelo, pero la procedencia de los datos de entrenamiento (BBC) impone cautela en uso comercial.
- No se documenta soporte multilingue: solo ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MHkhan50/newssum-bart-base-bbc
- Codigo, resultados y notebook: https://github.com/MHKhan50/NewsSum-Bench
- Divisiones del dataset: https://github.com/MHKhan50/NewsSum-Bench/blob/main/results/splits.csv
- Paper (Zenodo): https://doi.org/10.5281/zenodo.24136873
- Software (Zenodo): https://doi.org/10.5281/zenodo.24046039
- Demo Space: https://huggingface.co/spaces/{user}/newssum-demo
- Dataset BBC News Summary: https://www.kaggle.com/datasets/pariza/bbc-news-summary
- Modelo base: https://huggingface.co/facebook/bart-base
- Perfil del autor: https://masmatixinnovations.co.uk/muzammal-hussain.html
- ORCID: https://orcid.org/0009-0001-2570-5686
