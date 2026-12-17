# deepSTRF/icnet-ac1-asari-a1

## Resumen

ICNet (linear output) · CRCNS-AC1 (Asari, A1) es un modelo de codificación neuronal preentrenado, publicado por el proyecto deepSTRF, que predice la respuesta eléctrica de 39 neuronas de la corteza auditiva primaria (A1) de rata ante sonidos naturales. No es un modelo de lenguaje: es un modelo de encoding auditivo, es decir, un mapeo estímulo-respuesta que transforma la forma de onda del sonido en la evolución temporal del potencial de membrana de cada neurona registrada.

Se basa en la arquitectura ICNet propuesta por Drakopoulos et al. (2025) en *Nature Machine Intelligence*, adaptada en deepSTRF con salida lineal, normalización causal tras cada convolución y kernels dimensionados para un campo receptivo de 250 ms. El checkpoint contiene 1.074.215 parámetros (tier S) y es estrictamente causal: la predicción en el instante t depende solo del sonido hasta t.

Su relevancia radica en que sirve como referencia reproducible en el benchmark de deepSTRF: en el conjunto de test queda estadísticamente empatado con la mejor arquitectura del benchmark (WingertCNN) según un test de Wilcoxon corregido por Holm con alfa 0,05, con una correlación mediana de 0,304 frente a 0,324 ± 0,075 del benchmark sobre 5 semillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ICNet (CNN con capas SincNet, encoder de 5 capas y cuello de botella), salida lineal |
| Parametros totales | 1.074.215 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; campo receptivo de 250 ms y entrada de forma de onda a 96.000 Hz |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | CC BY 4.0 (pesos); los datos CRCNS tienen sus propios términos |
| Formato de pesos | safetensors |
| Libreria | deepSTRF (>= 0.1.2) |
| Tamano del repositorio | 0,0 GB (metadatos del Hub) |
| Tarea | encoding neuronal auditivo (predicción de respuesta de neuronas de A1) |
| Resolución temporal de salida | bins de 10 ms |
| Frecuencia de muestreo de entrada | 96.000 Hz |

## Arquitectura y entrenamiento

El modelo es una red convolucional ICNet con un front-end de filtros SincNet seguido de cinco capas de encoder y un cuello de botella. Respecto a la arquitectura original, deepSTRF introduce varias adaptaciones: salida lineal (`non_negative_output=False`) porque el objetivo son potenciales de membrana con signo, eliminando la softplus final; entrada en forma de onda a la frecuencia de muestreo nativa del dataset; strides del encoder que reparten los samples por bin de respuesta lo más uniformemente posible entre las cinco capas; una layer norm causal después de cada convolución del encoder y del cuello de botella; y kernels dimensionados para un campo receptivo de 250 ms (frente a los kernels de 64 taps del original). Los anchos se fijan por el tier de tamaño del dataset, con el cuello de botella 4 veces más ancho en cada tier.

El entrenamiento se realizó sobre CRCNS-AC1 (Asari, A1), con 39 neuronas de A1 de rata registradas mediante whole-cell en potencial de membrana y estimuladas con sonidos naturales. La pérdida es error cuadrático medio sobre la respuesta promediada por ensayos, con optimizador AdamW (lr 0,0004, weight decay 0,0001, batch size 1). El early stopping se aplica sobre la correlación cruda de validación: tras 25 épocas sin mejora se reduce la tasa de aprendizaje una vez (× 0,2) y 25 épocas adicionales sin mejora terminan el entrenamiento, conservando los mejores pesos en validación. El split contiene 33 sonidos de entrenamiento, 5 de validación y 7 de test, definidos por nombre de estímulo en `split.json`.

## Capacidades

- Predicción causal de la respuesta temporal de neuronas de A1 de rata a partir de la forma de onda del sonido.
- Salida por neurona: el modelo devuelve una predicción por neurona y por bin temporal de 10 ms, con forma `(1, N, 1, T)`.
- Modelado de potenciales de membrana con signo (whole-cell), no solo tasas de disparo.
- Integración con el ecosistema deepSTRF: carga mediante `ICNet.from_pretrained`, dataset `CRCNSAC1Dataset` y `neural_collate`.
- Reproducción exacta de las puntuaciones por neurona del benchmark al cargarse con deepSTRF 0.1.2 y alimentarse con el loader documentado.
- No dispone de tool calling, capacidades de agente, multilingües ni generación de texto: su ámbito es exclusivamente el modelado auditivo.

## Casos de uso

- Evaluación de modelos de codificación auditiva: usar el checkpoint como línea base reproducible en el benchmark de deepSTRF para comparar arquitecturas nuevas bajo el mismo split y la misma métrica cc_norm.
- Investigación en neurociencia auditiva: predecir la respuesta de neuronas de A1 a sonidos nuevos para estudiar qué características acústicas explican la respuesta observada, gracias al campo receptivo de 250 ms y a la resolución de 10 ms.
- Diseño de experimentos: simular respuestas neuronales esperadas ante estímulos candidatos antes de realizar registros, reduciendo el número de animales y sesiones necesarios.
- Análisis de causalidad en el procesamiento auditivo: al ser un modelo estrictamente causal, permite estudiar cuánta información del pasado reciente del sonido basta para explicar la respuesta en cada instante.
- Validación de pipelines de deepSTRF: el checkpoint sirve como test de integración para verificar que la instalación de deepSTRF >= 0.1.2, el loader de CRCNS-AC1 y el collate producen las puntuaciones documentadas.
- Comparación con modelos de tasa de disparo: al predecir potencial de membrana con signo, permite contrastar hasta qué punto los modelos clásicos de tasa capturan la dinámica subumbral registrada en whole-cell.
- Docencia y reproducción científica: ejemplo completo y ligero (1,07 M de parámetros) de un flujo de trabajo de encoding model, desde la descarga del dataset hasta la evaluación en sonidos de test.

## Benchmarks y rendimiento

Mediana sobre neuronas de la correlación corregida por ruido cc_norm (Schoppe et al. 2016; correlación cruda donde no se puede estimar el techo de ruido), evaluada en los 7 sonidos de test no vistos.

| Neuronas | n | Este checkpoint (semilla 0) | Benchmark (media ± sd sobre semillas) |
|---|---|---|---|
| Todas las neuronas | 38 | 0,304 | 0,324 ± 0,075 (5 semillas) |

Las puntuaciones por neurona están en `neurons.json`. En el benchmark de deepSTRF, este modelo queda estadísticamente empatado con la mejor arquitectura (WingertCNN) según un test de Wilcoxon bilateral entre neuronas contra cada arquitectura, con corrección de Holm y alfa 0,05.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 1.074.215 parámetros en fp32 los pesos ocupan aproximadamente 4,3 MB, por lo que cabe holgadamente en cualquier GPU consumer y también en CPU.
- GPU recomendadas: no se requiere GPU dedicada; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente. No hay datos de rendimiento específicos para A100, H100 o RTX 4090.
- Cabe en GPU consumer: sí, en cualquier modelo con al menos unos pocos cientos de MB libres, incluidas iGPU.
- Opciones de despliegue: la librería deepSTRF (>= 0.1.2) con PyTorch; no se documentan exportaciones a ONNX, GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. El coste dominante en la práctica es la carga del dataset CRCNS-AC1 (descarga en el primer uso) y el remuestreo de audio a 96.000 Hz, no la inferencia del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / campo receptivo | Rendimiento (cc_norm mediana) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ICNet linear output (este checkpoint) | 1.074.215 | 250 ms | 0,304 (semilla 0) | CC BY 4.0 | Hugging Face, via deepSTRF |
| WingertCNN (benchmark deepSTRF) | no disponible | no disponible | 0,324 ± 0,075 (media ± sd, 5 semillas) | no disponible | benchmark deepSTRF |
| ICNet original (Drakopoulos et al. 2025) | no disponible | kernels de 64 taps, salida softplus | no disponible | no disponible | paper y código del autor |

El único comparable con datos cuantitativos en la información disponible es WingertCNN, con el que este checkpoint empata estadísticamente. No se han publicado en la información disponible resultados de otros modelos sobre el mismo split.

## Limitaciones y advertencias

- Ámbito muy restringido: el modelo solo predice respuestas de las 39 neuronas de A1 de rata del dataset CRCNS-AC1 (Asari) y no debe interpretarse como un modelo general de audición.
- Evaluación condicionada al split: solo los 7 sonidos de test están reservados; cualquier evaluación sobre sonidos de entrenamiento o validación dará resultados inflados.
- El rendimiento por neurona es variable: la mediana de 0,304 convive con una desviación del benchmark de ± 0,075 entre semillas, y algunas neuronas pueden tener correlaciones bajas o no finitas.
- Sesgos de los datos: los registros provienen de un único experimentador y preparación experimental (whole-cell en A1 de rata), por lo que el modelo puede no transferir a otras especies, áreas auditivas o modalidades de registro.
- Licencia de los pesos: CC BY 4.0 permite uso comercial con atribución, pero los datos CRCNS-AC1 tienen términos propios (uso científico, sin redistribución, citar a los contribuyentes y a CRCNS.org), lo que limita la redistribución del dataset.
- Dependencia de versión: la reproducción exacta de las puntuaciones requiere deepSTRF >= 0.1.2; versiones distintas pueden alterar la carga o el preprocesado.
- No es un modelo de propósito general: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades multilingües.
- La información disponible no incluye datos de cuantización ni de despliegue en entornos de producción de baja latencia.

## Enlaces

- Hugging Face: https://huggingface.co/deepSTRF/icnet-ac1-asari-a1
- Documentación de la API de ICNet en deepSTRF: https://deepstrf.readthedocs.io/en/latest/_source/deepSTRF.models.audio.html#deepSTRF.models.audio.icnet.ICNet
- Página del dataset CRCNS-AC1 en deepSTRF: https://deepstrf.readthedocs.io/en/latest/_source/md/README_CRCNS_AC1.html
- Dataset CRCNS-AC1 (Asari, A1): http://dx.doi.org/10.6080/K0KW5CXR
- Términos de CRCNS: https://crcns.org/terms
- Paper de la arquitectura ICNet: Drakopoulos F., Pellatt L., Sabesan S., Xia Y., Fragner T., Lesica N.A. (2025). Modelling neural coding in the auditory midbrain with high resolution and accuracy. Nature Machine Intelligence 7:1478-1493. https://doi.org/10.1038/s42256-025-01104-9
- Paper del dataset: Asari H., Zador A.M. (2009). Long-lasting context dependence constrains neural encoding models in rodent auditory cortex. J Neurophysiol 102(5): 2638-2656. https://doi.org/10.1152/jn.00577.2009
