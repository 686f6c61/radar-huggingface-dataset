# ddrg/ChronosBERT-256

## Resumen

ChronosBERT-256 es un modelo encoder-only de tipo BERT-Small, desarrollado por el usuario ddrg (con repositorio asociado de JuliusHanusch), orientado al aprendizaje de representaciones de series temporales. Combina el tokenizador de Chronos —que normaliza y discretiza series temporales en tokens mediante MeanScaleUniformBins— con una arquitectura BERT bidireccional entrenada con el objetivo de masked language modeling (MLM). El modelo no genera texto ni series: produce representaciones que se transfieren a tareas posteriores mediante fine-tuning.

La variante -256 se distingue del modelo por defecto por haberse preentrenado con un batch size de 256 en lugar de 32. Cuenta con aproximadamente 17,3 millones de parámetros (17.335.808 según los pesos en safetensors) y un tamaño de repositorio de 0,1 GB, lo que lo convierte en un modelo muy ligero, apto para entrenamiento e inferencia en hardware modesto.

Su relevancia radica en trasladar el paradigma de los encoders bidireccionales preentrenados al dominio de las series temporales, permitiendo fine-tuning para clasificación, y potencialmente otras tareas, sobre datasets como el UCR Time Series Classification Archive. La licencia MIT facilita su uso comercial y su integración en pipelines de investigación y producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Small (encoder-only, transformer bidireccional) |
| Parametros totales | 17.335.808 (aprox. 17,3 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo sin capacidades linguisticas; opera sobre tokens de series temporales) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tokenizador | Chronos MeanScaleUniformBins |
| Objetivo de preentrenamiento | Masked language modeling (MLM) |
| Libreria | transformers |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

ChronosBERT emplea una arquitectura transformer encoder-only de tipo BERT-Small, con atención bidireccional. La entrada no es texto: las series temporales se normalizan y discretizan en tokens mediante el tokenizador Chronos MeanScaleUniformBins, y esos tokens se procesan por el encoder, que se entrena para reconstruir tokens enmascarados aleatoriamente. Este esquema de MLM sobre tokens de series permite aprender representaciones generales transferibles a tareas posteriores.

Esta versión concreta se preentrenó con un batch size de 256, frente al 32 del modelo por defecto. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables en un encoder de este tipo). Tampoco se documentan innovaciones como decodificación especulativa o atención lineal. El flujo de uso previsto es el fine-tuning supervisado, con un ejemplo completo de clasificación sobre el dataset ArrowHead del UCR Time Series Classification Archive, incluyendo la cabeza de clasificación configurable (`num_labels`, `dropout_head`) y la opción `TrainInnerModel`.

## Capacidades

- Aprendizaje de representaciones de series temporales mediante un encoder bidireccional preentrenado con MLM.
- Fine-tuning para clasificación de series temporales (ejemplo documentado sobre UCR ArrowHead).
- Extracción de embeddings de series temporales para tareas posteriores (clasificación, y potencialmente regresión u otras, aunque solo la clasificación está documentada).
- Procesamiento de series mediante el tokenizador Chronos MeanScaleUniformBins, con normalización y discretización integradas.
- No soporta generación de texto, tool calling, function calling, agentes, razonamiento multi-step, visión, audio ni capacidades multilingües.
- No es un modelo de lenguaje: no tiene modo thinking ni etiquetas think.

## Casos de uso

- Clasificación de series temporales en investigación: fine-tuning sobre datasets del UCR Archive (como ArrowHead) para reproducir o extender experimentos de clasificación con un encoder ligero de 17,3 M de parámetros.
- Extracción de embeddings para clustering: usar las representaciones del encoder como features para agrupar series temporales similares en análisis exploratorio de datos de sensores.
- Detección de anomalías en series industriales: fine-tuning con una cabeza de clasificación binaria sobre ventanas de series de sensores para distinguir comportamiento normal de anómalo, aprovechando que el modelo cabe en hardware modesto.
- Clasificación de señales biomédicas: adaptación a series de ECG o EEG para tareas de clasificación supervisada, dado el bajo coste computacional del fine-tuning.
- Prototipado rápido en entornos con recursos limitados: al ocupar 0,1 GB y 17,3 M de parámetros, permite iterar experimentos en una única GPU consumer o incluso en CPU para pruebas.
- Baseline para comparativas de representaciones temporales: servir como referencia ligera frente a modelos de series temporales de mayor tamaño en estudios comparativos.
- Predicción de etiquetas sobre series financieras o de demanda: fine-tuning para clasificar patrones (por ejemplo, regímenes de volatilidad) a partir de ventanas históricas, siempre que se valide el rendimiento en el dominio concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 17,3 M de parámetros en fp32 los pesos ocupan aproximadamente 70 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para inferencia; para fine-tuning se recomienda una GPU con 8 GB o más (por ejemplo, RTX 3060, RTX 4090) según el tamaño de batch y la longitud de las series.
- Cabe en GPU consumer: sí, en prácticamente cualquier modelo actual (GTX 1060 en adelante), y en CPU para inferencia.
- Opciones de despliegue: la model card documenta el uso mediante `ChronosPipeline` del repositorio ChronosBERT y la librería transformers. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no disponibles para este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChronosBERT-256 | 17,3 M | no disponible | Representaciones de series temporales (encoder) | MIT | Hugging Face (ddrg/ChronosBERT-256) |
| ChronosBERT (batch 32) | aprox. 17,3 M | no disponible | Representaciones de series temporales (encoder) | no disponible en la informacion | Referenciado en la model card como modelo por defecto |
| Chronos (modelo base de tokenizacion/prediccion) | no disponible | no disponible | Prediccion de series temporales | no disponible en la informacion | Referenciado a traves del tokenizador Chronos |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde a prompts conversacionales y no soporta tool calling ni agentes.
- Solo se documenta el fine-tuning para clasificación; el rendimiento en otras tareas (regresión, forecasting) no está validado en la información disponible.
- No se especifican los datos de preentrenamiento ni su composición, por lo que no se puede evaluar el sesgo de dominio de las representaciones aprendidas.
- Riesgo de alucinación no aplicable en el sentido habitual, pero sí riesgo de predicciones erróneas al transferir a dominios alejados de los datos de preentrenamiento.
- La longitud de contexto y el número máximo de pasos temporales soportados no están documentados; series muy largas pueden requerir truncamiento o segmentación.
- El modelo depende del paquete Chronos y de un repositorio externo (JuliusHanusch/ChronosBERT) para el pipeline de tokenización y fine-tuning, lo que añade una dependencia de código no incluida en el repositorio de Hugging Face.
- Licencia MIT: permite uso comercial, pero conviene revisar las licencias de las dependencias (Chronos, transformers) en producción.
- Sin descargas ni likes relevantes (429 descargas, 0 likes) y sin validación comunitaria documentada; tratar como modelo de investigación.

## Enlaces

- Hugging Face: https://huggingface.co/ddrg/ChronosBERT-256
- Repositorio GitHub: https://github.com/JuliusHanusch/ChronosBERT
- UCR Time Series Classification Archive: https://www.timeseriesclassification.com/
