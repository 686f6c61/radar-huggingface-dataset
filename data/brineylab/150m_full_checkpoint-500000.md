# brineylab/150M_full_checkpoint-500000

## Resumen

El modelo `brineylab/150M_full_checkpoint-500000` es un modelo de lenguaje de proteinas (protein language model, pLM) especializado en secuencias de anticuerpos, desarrollado por el laboratorio brineylab. Se basa en la arquitectura ESM-2 de Meta y forma parte de un estudio sistematico sobre las leyes de escalado de los modelos de lenguaje de anticuerpos (AbLMs), publicado como preprint en bioRxiv. El objetivo del trabajo es determinar como escalan estos modelos al aumentar el tamano del modelo y el volumen de datos de secuencias de anticuerpos emparejadas de forma nativa.

Este checkpoint concreto corresponde al modelo de 150 millones de parametros entrenado sobre el conjunto de datos completo (1.648.726 secuencias de anticuerpos emparejadas cadena pesada-cadena ligera) durante 500.000 pasos de entrenamiento. Se presenta como un modelo de tipo `fill-mask` (enmascaramiento de tokens), lo que permite predecir aminoacidos enmascarados en una secuencia, tarea fundamental para modelar la distribucion de secuencias de anticuerpos y para el ajuste fino posterior en tareas de clasificacion.

El modelo es relevante porque forma parte de la primera coleccion sistematica de AbLMs que cubre cinco tamanos (8M-650M) y tres escalas de datos, ofreciendo a la comunidad de descubrimiento de farmacos y diseno de anticuerpos un recurso abierto (licencia MIT) para investigar el equilibrio entre tamano de modelo y disponibilidad de datos. Los pesos estan en formato safetensors y es compatible con la libreria transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ESM-2 (encoder, fill-mask) |
| Parametros totales | 148.346.714 (aprox. 150M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 320 tokens (longitud de entrenamiento; entradas rellenadas o truncadas a 320) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | no aplica (secuencias de aminoacidos; no es un modelo de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ESM-2 de Meta, un transformer tipo encoder con 30 capas, dimension oculta de 640 y 20 cabezas de atencion. La entrada es una secuencia de aminoacidos de la cadena pesada del anticuerpo, seguida de dos tokens separadores `<cls>` y la cadena ligera, de modo que el modelo aprende representaciones conjuntas de pares nativos pesada-ligera. El entrenamiento se realizo sobre 1.648.726 secuencias de anticuerpos emparejadas de forma nativa, con entradas rellenadas o truncadas a 320 tokens.

El estudio matriz entreno 15 modelos que combinan cinco tamanos (8M, 150M y hasta 650M parametros) con tres escalas de datos, con el fin de caracterizar las leyes de escalado de los AbLMs. El hallazgo principal es que el escalado efectivo requiere equilibrar el tamano del modelo con la disponibilidad de datos para evitar rendimientos decrecientes. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; el objetivo de preentrenamiento es el enmascaramiento de tokens (masked language modeling). El checkpoint publicado corresponde al paso 500.000 del entrenamiento.

## Capacidades

- Prediccion de aminoacidos enmascarados (fill-mask) en secuencias de anticuerpos, tanto en cadena pesada como ligera.
- Modelado de la distribucion conjunta de pares nativos cadena pesada-cadena ligera.
- Generacion de representaciones (embeddings) de secuencias de anticuerpos utiles para tareas posteriores.
- Ajuste fino para clasificacion de secuencias mediante `EsmForSequenceClassification` (por ejemplo, prediccion de especificidad o clasificacion de pares).
- Soporte de congelacion de la base (`base_model`) para ajuste fino eficiente de la cabeza de clasificacion.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje natural.
- No dispone de modo de razonamiento (thinking), vision ni audio.

## Casos de uso

- Prediccion de residuos enmascarados para analisis de repertorios: dado un par pesada-ligera con posiciones enmascaradas, el modelo estima la probabilidad de cada aminoacido, lo que permite estudiar la variabilidad natural en regiones determinantes de complementariedad (CDR).
- Ajuste fino para clasificacion de especificidad: cargando el modelo con `EsmForSequenceClassification` y congelando la base, se puede entrenar un clasificador para predecir si un anticuerpo es especifico frente a un antigeno o si un par pesada-ligera es funcional.
- Clasificacion de pares de cadenas: el formato de entrada con separador `<cls><cls>` permite entrenar modelos que distingan pares nativos correctos de emparejamientos incorrectos, util en el diseno de anticuerpos.
- Analisis de repertorios inmunitarios: los embeddings generados pueden alimentar pipelines de agrupamiento, busqueda de similitud o deteccion de clones en datos de secuenciacion de celula unica.
- Filtrado previo en descubrimiento de farmacos: el modelo puede puntuar secuencias candidatas y priorizar aquellas con mayor verosimilitud bajo la distribucion aprendida, reduciendo el numero de candidatos a validar experimentalmente.
- Base para investigacion en leyes de escalado: al ser uno de los 15 modelos de la coleccion, permite a investigadores comparar el efecto del tamano y del volumen de datos en tareas downstream de anticuerpos.
- Generacion de representaciones para modelos downstream: los embeddings de secuencia pueden usarse como caracteristicas en modelos de prediccion de propiedades biofisicas o de afinidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al preprint de bioRxiv y a la tabla S1 del articulo para los resultados del estudio de escalado, pero no se incluyen cifras concretas (MMLU, HumanEval, GSM8K u otras) en los datos proporcionados, y estas metricas no aplican a un modelo de proteinas.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,6 GB para los pesos, mas memoria para activaciones y el tokenizador; en la practica, menos de 1 GB para inferencia por lotes pequenos.
- En fp16/bf16: alrededor de 0,3 GB para los pesos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, etc.); tambien funciona en CPU para inferencia puntual.
- Cabe holgadamente en GPU consumer: si, incluso en GPUs con 4-8 GB de VRAM.
- Opciones de despliegue: transformers (carga directa con `EsmForMaskedLM`), integracion en pipelines de Python; no se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI, que estan orientados a modelos de lenguaje natural.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| brineylab/150M_full_checkpoint-500000 | 148M | 320 tokens | fill-mask de anticuerpos | MIT | Hugging Face |
| ESM-2 (Meta, 150M) | 150M aprox. | 1024 tokens (version estandar) | fill-mask de proteinas generales | MIT | Hugging Face |
| Otros modelos de la coleccion AbLMs Scaling Laws (8M-650M) | 8M-650M | 320 tokens | fill-mask de anticuerpos | MIT | Hugging Face / Zenodo |

La comparacion con ESM-2 de 150M es la mas directa, ya que este modelo deriva de dicha arquitectura pero esta especializado en pares de anticuerpos. Los demas modelos de la coleccion permiten comparar el efecto del tamano y del volumen de datos. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en secuencias de anticuerpos; no es un modelo de lenguaje natural y no debe usarse para tareas de texto general.
- La longitud de contexto esta limitada a 320 tokens, lo que restringe el analisis de secuencias mas largas o de multiples cadenas en una sola entrada.
- Riesgo de sesgo hacia la distribucion de los datos de entrenamiento (1,6 millones de secuencias emparejadas); puede infrarepresentar familias de anticuerpos poco frecuentes o secuencias no nativas.
- Al ser un modelo de enmascaramiento, las predicciones son probabilisticas y pueden producir aminoacidos poco plausibles en regiones con poca cobertura de datos; no sustituye la validacion experimental.
- No se documentan evaluaciones de sesgo, calibracion ni robustez fuera del estudio de escalado.
- Licencia MIT: permite uso comercial y modificacion, pero se recomienda citar el preprint y el repositorio de Zenodo correspondientes.
- No se documenta soporte para cuantizacion ni para despliegue en servidores de inferencia de alto rendimiento orientados a LLMs.
- El checkpoint corresponde al paso 500.000; no se especifica si es el mejor checkpoint de la run ni su rendimiento relativo frente a otros pasos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brineylab/150M_full_checkpoint-500000
- Coleccion AbLMs Scaling Laws: https://huggingface.co/collections/brineylab/ablms-scaling-laws-6824e4beaabf4b16107cac4f
- Preprint en bioRxiv: https://doi.org/10.1101/2025.09.02.673765
- Repositorio de datos y modelos en Zenodo: https://doi.org/10.5281/zenodo.15447078
- Codigo en GitHub: https://github.com/brineylab/AbLMs-scaling-laws
- Articulo ESM-2 (Science): https://www.science.org/doi/10.1126/science.ade2574
