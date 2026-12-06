# brineylab/35M_quarter_checkpoint-240000

## Resumen

El modelo `brineylab/35M_quarter_checkpoint-240000` es un modelo de lenguaje de proteinas de tipo ESM-2 especializado en secuencias de anticuerpos (AbLM, *antibody language model*), desarrollado por el laboratorio brineylab. Forma parte de un estudio sistematico sobre las leyes de escalado de los modelos de lenguaje de anticuerpos, en el que se entrenaron 15 variantes de entre 8M y 650M parametros sobre tres conjuntos de datos apareados de distinto tamano. Este checkpoint concreto corresponde al modelo de 35M de parametros entrenado sobre el conjunto "quarter" (412.182 secuencias de anticuerpos apareadas) y detenido en el paso 240.000.

La arquitectura es la del transformer ESM-2 (12 capas, dimension oculta 480, 20 cabezas de atencion) con una cabeza de enmascaramiento de tokens (*fill-mask*). El modelo toma como entrada la secuencia de aminoacidos de la cadena pesada y la cadena ligera de un anticuerpo, separadas por dos tokens `cls`, y aprende representaciones contextuales de la secuencia completa. Esto lo hace util como base para tareas de prediccion estructural, clasificacion de especificidad y analisis de repertorios inmunitarios.

Su relevancia actual radica en que el estudio del que forma parte aborda una pregunta practica: como repartir los recursos entre tamano de modelo y volumen de datos para obtener el mejor rendimiento en el dominio de los anticuerpos. El modelo se distribuye con licencia MIT y pesos en safetensors, lo que facilita su uso comercial y su integracion en pipelines de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ESM-2 (encoder, masked language modeling) |
| Parametros totales | 33.656.098 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 320 tokens (longitud de entrenamiento; el tokenizador ESM-2 admite secuencias mas largas pero el modelo se entreno con relleno/truncado a 320) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estandar de transformers, no documentada por el autor) |
| Idiomas soportados | no disponible (el modelo opera sobre secuencias de aminoacidos, no sobre lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ESM-2, un transformer encoder con 12 capas, dimension oculta de 480 y 20 cabezas de atencion, entrenado con el objetivo de *masked language modeling* sobre secuencias de aminoacidos. La entrada combina la cadena pesada y la cadena ligera de un anticuerpo apareado, separadas por dos tokens `cls`, y el modelo aprende a reconstruir los residuos enmascarados a partir del contexto de ambas cadenas. Durante el entrenamiento las entradas se rellenaron o truncaron a 320 tokens.

El entrenamiento se realizo sobre el conjunto "quarter", compuesto por 412.182 secuencias de anticuerpos apareadas, y el checkpoint publicado corresponde al paso 240.000. El estudio completo entrena cinco tamanos de modelo (8M a 650M) sobre tres escalas de datos, con un total de aproximadamente 1,6 millones de secuencias. Los detalles metodologicos, incluidos hiperparametros y composicion del dataset, se describen en el preprint de bioRxiv y en el material suplementario (Tabla S1). No se documenta en la model card el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, algo esperable en un modelo de enmascaramiento de proteinas.

## Capacidades

- Representacion contextual de secuencias de anticuerpos apareadas (cadena pesada + cadena ligera).
- Prediccion de tokens enmascarados (*fill-mask*) sobre residuos de aminoacidos.
- Generacion de *embeddings* por residuo y por secuencia, utiles como caracteristicas para modelos posteriores.
- *Fine-tuning* para tareas de clasificacion de secuencias (por ejemplo, especificidad o clasificacion de pares) mediante `EsmForSequenceClassification`.
- Capacidad de congelar el cuerpo base y entrenar solo la cabeza de clasificacion, segun indica la model card.
- No soporta *tool calling*, agentes, razonamiento multi-paso ni capacidades multilingues en el sentido de lenguaje natural: es un modelo de dominio biologico.
- No dispone de modo de razonamiento explicito ni de vision o audio.

## Casos de uso

- Prediccion de estructura y plegamiento de anticuerpos: los *embeddings* por residuo sirven como entrada a modelos de prediccion estructural o para refinar modelos tipo AlphaFold en el dominio de inmunoglobulinas.
- Clasificacion de especificidad de anticuerpos: mediante *fine-tuning* con `EsmForSequenceClassification` y el cuerpo base congelado, se puede entrenar un clasificador que distinga anticuerpos con distinta diana o especificidad.
- Clasificacion de pares pesada-ligera: el formato de entrada con doble `cls` permite modelar la compatibilidad entre cadenas, util para filtrar pares mal emparejados en repertorios.
- Análisis de repertorios inmunitarios: el modelo puede puntuar secuencias de repertorios masivos para detectar patrones de maduracion o anomalias, aunque su ventana de 320 tokens limita el analisis a anticuerpos de longitud tipica.
- Filtrado en pipelines de descubrimiento de farmacos: como primer filtro barato (33M de parametros) para descartar secuencias improbables antes de pasar a modelos mayores o a validacion experimental.
- Generacion de caracteristicas para modelos *downstream*: extraccion de *embeddings* de secuencia para alimentar clasificadores ligeros, modelos de regresion de afinidad o clustering de repertorios.
- Investigacion sobre escalado de modelos biologicos: como punto de comparacion reproducible dentro del estudio de leyes de escalado, para estudiar el equilibrio entre tamano y datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al preprint de bioRxiv y a la Tabla S1 del material suplementario para los resultados comparativos del estudio de escalado, pero no incluye cifras concretas en la ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 33,6M de parametros; en FP32 ocupa aproximadamente 135 MB y en FP16 unos 67 MB, sin contar activaciones ni el tokenizador.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia por lotes pequenos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; para *fine-tuning* se recomienda al menos 8-12 GB para permitir lotes mayores.
- Opciones de despliegue: transformers (carga directa con `EsmForMaskedLM`), y potencialmente exportacion a ONNX o uso con librerias de inferencia estandar; no se documenta soporte especifico para vLLM, llama.cpp u Ollama, que estan orientados a modelos generativos de lenguaje natural.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia muy baja en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| brineylab/35M_quarter_checkpoint-240000 | 33,6M | 320 tokens | Anticuerpos (ESM-2) | MIT | Hugging Face |
| ESM-2 (8M / 35M / 650M) | 8M-650M | hasta 1024 tokens (segun variante) | Proteinas generales | MIT (segun version) | Hugging Face (facebook/esm2) |
| Otros AbLMs del estudio brineylab | 8M-650M | 320 tokens | Anticuerpos | MIT | Coleccion AbLMs Scaling Laws |

La comparacion directa con ESM-2 original es la mas relevante: este modelo es una adaptacion de ESM-2 al dominio de anticuerpos apareados, con la diferencia clave de que acepta pares pesada-ligera mediante el separador doble `cls`. El resto de modelos del estudio (8M, 35M con otros datasets, 150M, 650M) son alternativas directas dentro de la misma coleccion. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de dominio muy especifico: solo procesa secuencias de aminoacidos de anticuerpos; no es util para lenguaje natural ni para proteinas fuera de ese contexto sin reentrenamiento.
- Ventana de contexto de 320 tokens: secuencias mas largas se truncan, lo que puede perder informacion en cadenas especialmente largas o en construcciones con regiones adicionales.
- Riesgo de sesgo de dataset: entrenado sobre 412.182 secuencias apareadas; la distribucion de repertorios puede no representar especies, subtipos o anticuerpos sinteticos poco frecuentes.
- Riesgo de alucinacion en el sentido de predicciones de residuos poco fiables en regiones con baja cobertura de entrenamiento (por ejemplo, regiones hipervariables).
- No es un modelo generativo de secuencias completas en el sentido estricto: la tarea es *fill-mask*, por lo que la generacion de nuevas secuencias requiere procedimientos adicionales.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del dataset original y del preprint para atribucion adecuada.
- No se documentan evaluaciones de robustez, calibracion ni sesgos en la model card; para produccion en entornos regulados (farmacia, diagnostico) se requiere validacion independiente.
- El checkpoint corresponde a un paso intermedio (240.000) de un estudio de escalado; no necesariamente es el mejor checkpoint para una tarea concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brineylab/35M_quarter_checkpoint-240000
- Coleccion AbLMs Scaling Laws: https://huggingface.co/collections/brineylab/ablms-scaling-laws-6824e4beaabf4b16107cac4f
- Preprint en bioRxiv: https://doi.org/10.1101/2025.09.02.673765
- Datasets y modelos en Zenodo: https://doi.org/10.5281/zenodo.15447078
- Codigo en GitHub: https://github.com/brineylab/AbLMs-scaling-laws
- Paper de ESM-2: https://www.science.org/doi/10.1126/science.ade2574
