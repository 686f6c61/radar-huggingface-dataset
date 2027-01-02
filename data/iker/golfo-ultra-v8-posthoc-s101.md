# Iker/golfo-ultra-v8-posthoc-s101

## Resumen

GolfoUltra v8 (corte `s101`, checkpoint final `ck_100`) es un modelo de lenguaje causal de arquitectura Mixture-of-Experts desarrollado por Iker García (@ikergarcia1996) dentro del proyecto Minigolfo de CervantesLabs, alojado en el repositorio `Iker/golfo-ultra-v8-posthoc-s101`. Está especializado en puntuar secuencias causales de hasta 1.000 tokens en cuatro lenguas peninsulares (español, catalán, gallego y euskera) y, según su model card, **no está ajustado para conversar**.

La red combina 16 capas de ancho 576 con atención local de ventana deslizante de 256 tokens y una capa global cada cuatro, más un MoE que activa 10 de 768 expertos de ancho 96 y un experto compartido. El checkpoint final tiene 1.726.420.989 parámetros aprendidos y ocupa 2.887.926.150 elementos en safetensors (unos 53,1 GB de repositorio), con 51.073.672 parámetros de matrices activos por token.

Su relevancia reside en ser una propuesta experimental de modelado lingüístico para lenguas minorizadas del Estado español con evaluación pública en BPB (`spanislm_bpb_heldout` v1.2), entrenada desde cero con 786.176.000 tokens y una innovación poco habitual: tablas léxicas de n-gramas y frases limitadas al prefijo ya visto, punteros y una mezcla de salida de seis rutas en probabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal Mixture-of-Experts con atención local SWA-256 y capa global cada 4 capas, más tablas léxicas de n-gramas y punteros |
| Parametros totales | 1.726.420.989 parámetros aprendidos (2.887.926.150 elementos en safetensors con índices y búferes) |
| Parametros activos | 51.073.672 parámetros de matrices activos por token durante entrenamiento |
| Longitud de contexto | 1.000 tokens |
| Tipos de cuantizacion | No disponible (la model card solo documenta ejecución en `dtype=float32`) |
| Idiomas soportados | Español (es), catalán (ca), gallego (gl), euskera (eu) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (cortes `ck_010`, `ck_025`, `ck_050`, `ck_075`, `ck_100` del repositorio) |

Otros datos técnicos relevantes: 16 capas de ancho 576, 768 expertos de ancho 96 con 10 activos por capa más un experto compartido, biblioteca `transformers` con `custom_code` (requiere `trust_remote_code=True`), y semilla de entrenamiento 101.

## Arquitectura y entrenamiento

La red tiene 16 capas de ancho 576. La atención es local con ventana deslizante de 256 tokens (SWA-256), con una capa de atención global cada cuatro capas. Cada capa activa 10 de 768 expertos de ancho 96, además de un experto compartido. Sobre esa base se añaden tablas léxicas, punteros y una mezcla de salida: cada índice de n-gramas y frases se limita al prefijo ya visto y respeta los límites de documento, y se corrigen pares incompatibles con el BPE. El último corte (`ck_100`) interpola las medias móviles final y del 75 % con pesos 0,8/0,2, ajusta dos compuertas y promedia seis rutas en probabilidad; las seis pasadas y los índices aumentan el tiempo y la memoria de inferencia.

El entrenamiento se hizo desde cero con semilla 101 sobre las primeras 500.000 filas de la revisión oficial del dataset `rubenfb23/parametro-golfo-train`. Al repetir desde la primera fila, la red procesó 284.128 filas más y las compuertas las 2.048 siguientes. En total, 786.176.000 tokens y 298.396.133.621.036.076 FLOPs, incluidos nueve productos por par de atención ejecutados y el ajuste posterior. El conjunto de examen se reservó para evaluación y no se usó en entrenamiento.

Un detalle de implementación importante: el modelo **no incluye el tensor con las filas del corpus**. En la primera llamada descarga mediante Hugging Face Hub el primer fichero público del dataset en la revisión indicada (unos 830 MB, reutilizable desde caché), comprueba su SHA-256 y lo mantiene en memoria; requiere PyArrow. Las contribuciones de Iznardo, Neorichi, pablosanchezcontento-afk, CalvoSeko, VictorUceda y FranciscoAndreo aparecen acreditadas en las PR #193, #212, #267, #283, #304, #321 y #325 de Parámetro golfo, y el optimizador adapta código MIT de nanochat de Andrej Karpathy.

## Capacidades

- Puntuación de secuencias causales (language modeling y cálculo de BPB) en español, catalán, gallego y euskera, con contexto de hasta 1.000 tokens.
- Modelado léxico asistido con índices de n-gramas y frases que se limitan al prefijo ya visto y respetan los límites de documento, con corrección de pares incompatibles con el BPE.
- Estimación de probabilidad de secuencias (scoring) utilizable en tareas de evaluación tipo perplexity y BPB; la model card no declara ajuste para generación conversacional.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento con etiquetas think.
- Capacidad multilingüe limitada a los cuatro idiomas declarados; no consta cobertura de inglés ni de otras lenguas.

## Casos de uso

- Evaluación de modelos lingüísticos en lenguas peninsulares: uso como referencia de BPB sobre `spanislm_bpb_heldout` v1.2 con la tarea `spanislm_bpb_heldout` de `lm_eval`, gracias a la ventana de 1.000 tokens y a un protocolo reproducible con revisión fijada.
- Investigación sobre modelización de bajo recurso: el tamaño medio (1.726 millones de parámetros aprendidos) y el entrenamiento desde cero con 786 millones de tokens lo hacen adecuado para experimentos comparativos de arquitecturas MoE en catalán, gallego y euskera.
- Scoring de textos para filtrado de corpus: calcular log-probabilidades de documentos de hasta 1.000 tokens para depurar o priorizar datos en pipelines de pretraining en las cuatro lenguas.
- Detección de anomalías lingüísticas en documentos: comparar la probabilidad asignada por el modelo a textos correctos frente a versiones manipuladas o mal decodificadas, usando el puntuado causal por token.
- Estudio de memorización y contaminación de datos: el modelo permite analizar qué fragmentos del corpus reproducen los índices léxicos y las rutas, con advertencia explícita de que la memoria puede reproducir fragmentos de entrenamiento.
- Comparación de arquitecturas de atención local frente a global: la combinación SWA-256 más capa global cada cuatro capas sirve como experimento controlado frente a transformadores densos equivalentes en número de parámetros.
- Validación de longitudes efectivas en cuatro lenguas: medir la degradación de BPB al variar el largo de secuencia entre 256 y 1.000 tokens con los distintos cortes `ck_010` a `ck_100`.

## Benchmarks y rendimiento

La model card publica BPB por lengua y promedio ponderado (40 % español, 20 % cada una de las otras tres lenguas) sobre los 600 documentos de `spanislm_bpb_heldout` v1.2. Menos es mejor. No se han incluido comparaciones con modelos similares en la información disponible.

| Corte | ES | CA | GL | EU | Ponderado |
|---|---:|---:|---:|---:|---:|
| `ck_010` | 1,073316 | 1,211337 | 1,262898 | 1,372551 | 1,198684 |
| `ck_025` | 0,946895 | 1,044366 | 1,102696 | 1,196707 | 1,047512 |
| `ck_050` | 0,892672 | 0,978507 | 1,034794 | 1,119444 | 0,983618 |
| `ck_075` | 0,867405 | 0,944796 | 1,000051 | 1,079387 | 0,951808 |
| `ck_100` | 0,850854 | 0,922285 | 0,977919 | 1,054942 | 0,931371 |

El resultado final de 0,931371 de BPB ponderado es coherente con un modelo de 1,726 millones de parámetros entrenado con 786 millones de tokens. No hay datos publicados de MMLU, HumanEval, GSM8K ni de benchmarks de tarea.

## Requisitos de hardware

- VRAM estimada: con 2.887.926.150 elementos en safetensors y ejecución documentada en `float32`, el peso ocupa aproximadamente 11,6 GB; en `bf16` serían unos 5,8 GB. Además, la primera llamada descarga y mantiene en memoria el primer fichero público del dataset (unos 830 MB), que debe sumarse a la memoria disponible.
- GPU recomendadas: no disponible de forma explícita en la model card. Por tamaño de pesos, una GPU con 16 GB de VRAM en `float32` o 8-10 GB en `bf16` sería suficiente en términos de capacidad, pero el coste de inferencia se eleva por las seis pasadas y los índices léxicos.
- Cabe en GPU de consumo: en `float32` ocuparía unos 11,6 GB, compatible con tarjetas de 12 GB o superiores en el límite justo; en `bf16` cabría con holgura en GPUs de 8-10 GB. No obstante, no se publican mediciones de VRAM efectiva durante la inferencia.
- Opciones de despliegue: el flujo documentado usa `transformers==4.57.6` con `trust_remote_code=True`, `datasets==3.6.0`, `lm_eval[hf]==0.4.13` y `batch_size 4` con `dtype=float32` y `max_length=1000`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; al requerir `custom_code` y los índices léxicos, la compatibilidad con esos motores no está garantizada.
- Latencia y throughput: no disponible. La model card solo advierte de que las seis pasadas de la mezcla de salida y los índices aumentan el tiempo y la memoria de inferencia.
- Nota de operación: para trabajar sin red hay que preparar previamente la caché del dataset indicado y fijar la revisión del repositorio antes de descargar.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La model card no publica comparativas frente a transformadores densos de tamaño equivalente ni frente a otros modelos de las mismas lenguas, y no se han encontrado parámetros, contexto, rendimiento, licencia ni disponibilidad de alternativas en el material disponible.

| Modelo | Parametros | Contexto | BPB ponderado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GolfoUltra v8 `ck_100` (Iker) | 1.726.420.989 aprendidos | 1.000 tokens | 0,931371 | Apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No está ajustado para conversar: es un modelo de puntuación causal, no un asistente instruccional; no debe esperarse calidad de chat, instrucciones ni respuestas estructuradas.
- Ventana de contexto reducida: 1.000 tokens como máximo, y atención local con ventana de 256 tokens, con solo una capa global cada cuatro.
- Coste de inferencia elevado: seis pasadas en probabilidad para la mezcla de salida más los índices léxicos, aunque solo se activan 51.073.672 parámetros de matrices por token.
- Riesgo de alucinación y de reproducción literal: los índices de n-gramas y frases y la memoria del modelo pueden reproducir fragmentos de entrenamiento, por lo que no deben usarse para filtrar datos si se necesita garantía de originalidad.
- Sesgos conocidos: no disponibles. No se documenta análisis de sesgos por lengua, registro ni dominio.
- Cobertura de lenguas limitada: solo es, ca, gl y eu, con resultados marcadamente peores en euskera (1,054942 frente a 0,850854 en español en el corte final), lo que anticipa un rendimiento desigual entre lenguas.
- Datos externos obligatorios para la primera llamada con red, con descarga de unos 830 MB del dataset y comprobación de SHA-256; también requiere PyArrow. El proceso debe planificarse en entornos sin salida a internet.
- Código personalizado: hay que revisar los dos módulos Python del corte antes de habilitar `trust_remote_code`, tal como recomienda el autor.
- Repositorio sin métricas de adopción (0 descargas, 0 likes en el momento de la consulta) y con fecha de creación el 1 de enero de 2027; el último corte es el único que incorpora la interpolación de medias móviles y las seis rutas.
- Licencias del dataset: aunque los pesos y el código propio son Apache-2.0, el dataset `rubenfb23/parametro-golfo-train` conserva las condiciones de origen, entre ellas ODC-BY para FineWeb-2 y CC BY-SA 4.0 para los textos de Wikipedia.
- Diferencias de versión: la receta fija `transformers==4.57.6`, `datasets==3.6.0` y `lm_eval[hf]==0.4.13`; otras versiones pueden romper la carga del código personalizado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Iker/golfo-ultra-v8-posthoc-s101
- Dataset de entrenamiento: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train
- Revisión oficial del dataset: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train/tree/afaac338583a34e7437504a26f2bfb12f7424285
- Proyecto Parámetro golfo (CervantesLabs): https://github.com/cervanteslabs/parametro-golfo
- PR #193: https://github.com/cervanteslabs/parametro-golfo/pull/193
- PR #212: https://github.com/cervanteslabs/parametro-golfo/pull/212
- PR #267: https://github.com/cervanteslabs/parametro-golfo/pull/267
- PR #283: https://github.com/cervanteslabs/parametro-golfo/pull/283
- PR #304: https://github.com/cervanteslabs/parametro-golfo/pull/304
- PR #321: https://github.com/cervanteslabs/parametro-golfo/pull/321
- PR #325: https://github.com/cervanteslabs/parametro-golfo/pull/325
