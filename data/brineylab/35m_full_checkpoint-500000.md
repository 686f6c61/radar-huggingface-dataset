# brineylab/35M_full_checkpoint-500000

## Resumen

El modelo `brineylab/35M_full_checkpoint-500000` es un modelo de lenguaje de proteinas basado en la arquitectura ESM-2, desarrollado por el laboratorio Briney (brineylab) como parte de un estudio sobre leyes de escalado en modelos de lenguaje de anticuerpos (AbLMs). Concretamente, es uno de los 15 modelos que componen el estudio "AbLMs scaling laws", que entrena modelos ESM-2 de cinco tamanos distintos (de 8M a 650M parametros) sobre tres escalas de datasets de secuencias de anticuerpos emparejadas.

Este checkpoint concreto tiene 33.656.098 parametros y fue entrenado sobre el dataset completo de 1.648.726 secuencias de anticuerpos emparejadas (cadena pesada y cadena ligera), hasta el paso de entrenamiento 500.000. Su proposito es servir como modelo de representacion de secuencias de anticuerpos para tareas de descubrimiento terapeutico: prediccion de especificidad, clasificacion de pares cadena pesada-ligera y enmascaramiento de aminoacidos (fill-mask).

Es relevante ahora porque forma parte de un esfuerzo sistematico por entender como escalar modelos de lenguaje especializados en anticuerpos, un area con aplicaciones directas en inmunologia y desarrollo de farmacos. El estudio concluye que el escalado efectivo requiere equilibrar el tamano del modelo con la disponibilidad de datos para evitar rendimientos decrecientes. El modelo se distribuye bajo licencia MIT y esta disponible en Hugging Face con pesos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ESM-2 (transformer encoder, fill-mask) |
| Parametros totales | 33.656.098 (aproximadamente 35M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 320 tokens (padding/truncado durante entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (secuencias de aminoacidos, no lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Capas transformer | 12 |
| Dimension oculta | 480 |
| Cabezas de atencion | 20 |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ESM-2 (Evolutionary Scale Modeling v2), un transformer encoder disenado originalmente para proteinas. En esta adaptacion cuenta con 12 capas transformer, dimension oculta de 480 y 20 cabezas de atencion, lo que resulta en aproximadamente 33,6 millones de parametros. La tarea de preentrenamiento es fill-mask (enmascaramiento de aminoacidos), el objetivo estandar de los modelos ESM. El tokenizador es el ESM-2 estandar.

El entrenamiento se realizo sobre el dataset completo del estudio, compuesto por 1.648.726 secuencias de anticuerpos emparejadas de forma nativa (cadena pesada y cadena ligera). El formato de entrada es: secuencia de cadena pesada, dos tokens `<cls>` como separador y secuencia de cadena ligera, con padding o truncado a 320 tokens. El checkpoint corresponde al paso de entrenamiento 500.000, tal como se documenta en la Tabla S1 del preprint. El estudio entrena 15 modelos en total (cinco tamanos por tres escalas de datos) y concluye que el escalado efectivo de AbLMs requiere equilibrar el tamano del modelo con la disponibilidad de datos para evitar rendimientos decrecientes.

## Capacidades

- Enmascaramiento y prediccion de aminoacidos en secuencias de anticuerpos (fill-mask).
- Generacion de representaciones (embeddings) de secuencias de cadena pesada y ligera de anticuerpos.
- Procesamiento de secuencias de anticuerpos emparejadas de forma nativa mediante el formato con separador de doble token `<cls>`.
- Fine-tuning para tareas de clasificacion de secuencias, como prediccion de especificidad y clasificacion de pares cadena pesada-ligera (mediante `EsmForSequenceClassification`).
- Capacidad de congelar los pesos base para fine-tuning con cabezas de clasificacion.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues en el sentido de lenguaje natural; opera exclusivamente sobre secuencias de aminoacidos.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Prediccion de especificidad de anticuerpos: mediante fine-tuning con `EsmForSequenceClassification` y congelacion de los pesos base, el modelo puede clasificar si un anticuerpo es especifico frente a un antigeno determinado, aprovechando las representaciones aprendidas sobre 1,6 millones de secuencias emparejadas.
- Clasificacion de pares cadena pesada-ligera: el formato de entrada con doble token `<cls>` como separador permite al modelo aprender relaciones entre ambas cadenas, util para predecir si un par pesada-ligera es funcional o compatible.
- Filtrado de repertorios inmunitarios: el modelo puede puntuar secuencias de anticuerpos de repertorios masivos (por ejemplo, de secuenciacion de celula unica) para priorizar candidatos antes de sintesis o validacion experimental.
- Anotacion de aminoacidos enmascarados: dado que es un modelo fill-mask, puede predecir aminoacidos faltantes o mutados en regiones de anticuerpos, util en tareas de imputacion de secuencias o analisis de variantes.
- Generacion de embeddings para busqueda de similitud: las representaciones internas del modelo pueden usarse para agrupar o recuperar anticuerpos con propiedades similares en espacios latentes, alimentando pipelines de descubrimiento.
- Punto de partida para modelos mayores del estudio: al ser el checkpoint de 35M sobre el dataset completo, sirve como referencia para comparar el efecto del escalado de parametros frente al de datos en tareas downstream de anticuerpos.
- Investigacion en leyes de escalado: util para reproducir o extender los experimentos del preprint sobre como el tamano del modelo y la cantidad de datos interactuan en el rendimiento de AbLMs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al preprint en bioRxiv y a la Tabla S1 del paper para los resultados del estudio, pero no se incluyen cifras concretas de MMLU, HumanEval, GSM8K ni metricas equivalentes en la informacion proporcionada. Tampoco se detallan metricas especificas de tareas de anticuerpos (como AUROC en prediccion de especificidad) en el material disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (33,6M parametros en fp32 ocupan aproximadamente 135 MB; en fp16, unos 67 MB), mas el overhead del tokenizador y del framework.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere hardware de datacenter. Una RTX 3060, RTX 4090 o incluso una GPU integrada pueden ejecutar el modelo.
- Cabe en cualquier GPU consumer y tambien en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers (libreria nativa, con `EsmForMaskedLM` y `EsmTokenizer`), y potencialmente ONNX u otras rutas de exportacion no documentadas en la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dado el tamano reducido, se espera baja latencia en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| brineylab/35M_full_checkpoint-500000 | 33,6M | 320 tokens | Fill-mask de anticuerpos | MIT | Hugging Face |
| Otros modelos de la coleccion AbLMs Scaling Laws (8M–650M) | 8M–650M | 320 tokens | Fill-mask de anticuerpos | MIT (segun coleccion) | Hugging Face (coleccion brineylab) |
| ESM-2 base (modelo original de proteinas) | ~650M (version grande) | variable | Fill-mask de proteinas generales | MIT | Hugging Face (facebook/esm2) |

La comparacion mas directa es con los otros 14 modelos del mismo estudio (coleccion AbLMs Scaling Laws), que varian en tamano (8M a 650M) y escala de datos. Frente al ESM-2 original de Meta, este modelo esta especializado en anticuerpos emparejados y entrenado sobre un corpus especifico de 1,6 millones de secuencias, mientras que ESM-2 se entrena sobre proteinas generales. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse sobre un corpus concreto de anticuerpos, puede reflejar sesgos de composicion de ese dataset (por ejemplo, sobrerrepresentacion de ciertos repertorios o especies).
- Riesgo de alucinacion: en el contexto de fill-mask, puede predecir aminoacidos plausibles pero incorrectos biologicamente; no debe usarse como sustituto de validacion experimental.
- Limitaciones de contexto: la ventana es de 320 tokens, con padding o truncado; secuencias de anticuerpos mas largas que ese limite se truncan, lo que puede degradar las representaciones.
- Limitaciones de idioma: no aplica a lenguaje natural; opera exclusivamente sobre secuencias de aminoacidos y no procesa texto.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribucion; no obstante, conviene revisar los terminos del estudio y del dataset original en Zenodo para el uso de los datos subyacentes.
- Caveat para produccion: es un checkpoint de investigacion (paso 500.000) dentro de un estudio de escalado; no se documentan procesos de validacion en produccion ni garantias de robustez fuera de las tareas del paper.
- No soporta tool calling, agentes ni razonamiento multi-paso, por lo que no es adecuado para pipelines de agentes.
- El modelo esta pensado para fine-tuning en tareas downstream; su uso directo como fill-mask es limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brineylab/35M_full_checkpoint-500000
- Coleccion AbLMs Scaling Laws: https://huggingface.co/collections/brineylab/ablms-scaling-laws-6824e4beaabf4b16107cac4f
- Preprint en bioRxiv: https://doi.org/10.1101/2025.09.02.673765
- Datasets y modelos en Zenodo: https://doi.org/10.5281/zenodo.15447078
- Codigo en GitHub: https://github.com/brineylab/AbLMs-scaling-laws
- Paper de ESM-2 (referencia): https://www.science.org/doi/10.1126/science.ade2574
