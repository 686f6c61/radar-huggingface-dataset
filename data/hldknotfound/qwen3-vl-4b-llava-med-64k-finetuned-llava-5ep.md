# HLDKNotFound/qwen3-vl-4b-llava-med-64k-finetuned-llava-5ep

## Resumen

Qwen3-VL-4B LLaVA-Med 64k (2-Phase Finetuned on LLaVA-Med 60k) es un modelo multimodal image-text-to-text derivado del modelo base `HLDKNotFound/qwen3-vl-4b-llava-med-64k-glove-initialized`, a su vez construido sobre la arquitectura Qwen3-VL de 4.000 millones de parametros. Lo publica el usuario HLDKNotFound en Hugging Face y se distribuye con licencia Apache 2.0. El modelo ha sido sometido a un ajuste fino en dos fases sobre el conjunto de datos medico multimodal `llava_med_60k` (parte de `HLDKNotFound/SMART-Med-Data`), con el objetivo de mejorar su capacidad para tareas de vision y lenguaje en el dominio biomedico.

La particularidad tecnica del ajuste reside en la estrategia de congelacion progresiva: la fase 1 actualiza unicamente la capa de embeddings de entrada y la cabeza de salida, mientras que la fase 2 descongela todo el modelo excepto el codificador visual (`model.visual.*`). El resultado es un checkpoint de 9,1 GB en formato safetensors, compatible con la libreria transformers y con el pipeline `image-text-to-text`, que puede servir como base para aplicaciones de analisis de imagenes medicas con instrucciones en lenguaje natural.

La relevancia de esta publicacion es limitada pero concreta: se trata de un experimento de ajuste fino documentado con hiperparametros y metricas parciales de validacion, publicado el 30 de diciembre de 2026 con 0 descargas y 0 likes. Es util para quienes quieran reproducir un pipeline de adaptacion de Qwen3-VL al dominio medico con un presupuesto computacional moderado, pero no cuenta con evaluaciones exhaustivas ni con una model card completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL) con torre visual y RoPE no aprendible; la model card no detalla mas |
| Parametros totales | ~4.000 millones (deducido del identificador "4b"); no disponible el desglose exacto |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64k tokens (segun el identificador del modelo); no confirmado en la model card |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors sin cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Tamano del repositorio | 9,1 GB |
| Pipeline | image-text-to-text |
| Modelo base | HLDKNotFound/qwen3-vl-4b-llava-med-64k-glove-initialized |
| Dataset de ajuste | HLDKNotFound/SMART-Med-Data / llava_med_60k (revision e5682dd6d36e2d43fe129dbe4fcdbc9d0784d476) |
| Fecha de creacion | 2026-12-30 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3-VL, un transformer multimodal que combina un codificador visual con un backbone de lenguaje y utiliza embeddings posicionales rotatorios (RoPE) no aprendibles, segun indica la propia model card. El ajuste se realiza en dos fases sobre el conjunto `llava_med_60k`, con subconjuntos de validacion y test final disjuntos a nivel de articulo, lo que reduce el riesgo de fuga de datos entre particiones.

La fase 1 congela todo el modelo salvo la capa de embeddings de entrada de texto (y cualquier embedding posicional aprendible, aunque en Qwen3-VL el RoPE no es aprendible) y la cabeza de salida; se entrena durante 2 epochs con learning rate 0,0005 y batch efectivo de 48 (6 x 8). La fase 2 descongela el modelo completo excepto la torre visual (`model.visual.*`), durante 3 epochs con learning rate 2e-05 y batch efectivo de 32 (8 x 4). No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales, ni el numero total de tokens de entrenamiento.

La model card solo reporta una metrica de validacion parcial: en la fase 1, epoch 1, al 25 % de progreso (step 281, 1413 muestras), se obtiene una eval loss de 8,1188, una perplejidad de 3356,97 y una precision de token del 14,17 %. El autor remite a `validation_results.json`, `training_summary.json` y `checkpoint/latest.json` para el resto de metricas, que no estan incluidas en la informacion disponible.

## Capacidades

- Generacion de texto condicionada a imagen (pipeline `image-text-to-text`).
- Respuesta a instrucciones multimodales en el dominio medico, dado el dataset de ajuste `llava_med_60k`.
- Razonamiento visual basico y descripcion de imagenes, heredado del backbone Qwen3-VL.
- Procesamiento de contextos largos de hasta 64k tokens (segun el identificador del modelo, no confirmado en la model card).
- No se documenta soporte de tool calling, function calling ni modo agente.
- No se documenta modo de razonamiento explicito ni etiquetas think.
- Capacidades multilingues: no disponibles.
- Capacidades de audio o video: no disponibles.

## Casos de uso

- Asistente de apoyo a la lectura de radiografias e imagenes clinicas: el modelo puede recibir una imagen y una pregunta en lenguaje natural y devolver una descripcion estructurada; el ajuste sobre LLaVA-Med 60k lo orienta a vocabulario y tareas del dominio biomedico.
- Generacion de informes preliminares a partir de imagenes medicas: integrado en un pipeline de transformadores, permite producir borradores de hallazgos que un profesional revisa antes de validar.
- Etiquetado y anotacion asistida de datasets medicos: el modelo puede proponer descripciones para imagenes de un corpus, acelerando la creacion de conjuntos de entrenamiento para otros modelos.
- Educacion y simulacion clinica: permite plantear preguntas sobre imagenes de atlas medicos y obtener respuestas contextualizadas para material formativo.
- Investigacion en adaptacion de dominio: sirve como punto de partida reproducible para experimentar con estrategias de congelacion progresiva (solo embeddings y cabeza, luego todo menos la torre visual) sobre Qwen3-VL.
- Procesamiento por lotes de imagenes con contexto largo: con hasta 64k tokens de ventana (segun el identificador), puede manejar conversaciones multi-turno o varios documentos e imagenes en una misma sesion.
- Evaluacion comparativa de ajustes finos: al publicarse hiperparametros y metricas parciales, es util como referencia en estudios sobre fine-tuning multimodal con presupuesto limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la evaluacion de validacion de la fase 1, epoch 1, al 25 % de progreso:

| Fase | Epoch | Progreso | Step | Eval loss | Eval PPL | Precision de token | Muestras |
|---|---:|---:|---:|---:|---:|---:|---:|
| phase1 | 1 | 25% | 281 | 8,1188 | 3356,97 | 14,17% | 1413 |

No hay datos de MMLU, HumanEval, GSM8K, VQA ni de benchmarks medicos como VQA-RAD, SLAKE o PathVQA.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa para un modelo multimodal de ~4.000 millones de parametros en bf16, el peso ronda los 8 GB, por lo que se necesitarian aproximadamente 10-12 GB de VRAM incluyendo cache de atencion; esta cifra es una estimacion general y no procede de la model card.
- GPU recomendadas: no disponibles. Por tamano, un modelo de ~4B en bf16 cabe en GPU de 24 GB como RTX 4090 o A5000, y en GPUs de datacenter como A100 o H100 con margen amplio.
- Compatibilidad con GPU de consumo: previsiblemente si en tarjetas de 12 GB o mas en bf16, y en tarjetas de 8 GB si se cuantiza; no confirmado por el autor.
- Opciones de despliegue: el modelo se publica con libreria transformers y pipeline `image-text-to-text`; no se mencionan versiones GGUF, vLLM, TGI, Ollama ni llama.cpp. El tag `endpoints_compatible` sugiere compatibilidad con Inference Endpoints de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Estado |
|---|---|---|---|---|---|
| HLDKNotFound/qwen3-vl-4b-llava-med-64k-finetuned-llava-5ep | ~4B | 64k (segun identificador) | Imagen + texto | Apache 2.0 | Publicado, 0 descargas |
| HLDKNotFound/qwen3-vl-4b-llava-med-64k-glove-initialized | ~4B | 64k (segun identificador) | Imagen + texto | No disponible | Modelo base declarado |
| Qwen3-VL (familia original) | No disponible en la informacion | No disponible en la informacion | Imagen + texto | No disponible en la informacion | No evaluado aqui |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre un corpus medico concreto (`llava_med_60k`), puede heredar los sesgos de dicho dataset y de la distribucion de imagenes y textos clinicos que contiene.
- Riesgo de alucinacion: elevado en el dominio medico, donde las descripciones erroneas de imagenes pueden tener consecuencias graves; no se reportan evaluaciones de fiabilidad ni de calibracion.
- Limitaciones de contexto e idioma: no se especifican idiomas soportados; el contexto de 64k proviene del identificador y no esta confirmado en la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion, pero el modelo base y el dataset de entrenamiento pueden tener sus propias condiciones que conviene verificar.
- Caveats para produccion: el modelo no ha sido evaluado con benchmarks publicos; solo se reporta una metrica parcial de validacion en la fase 1 (precision de token del 14,17 % al 25 % de progreso), lo que impide valorar su calidad final. El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso en produccion. Los pesos ocupan 9,1 GB y no se ofrecen versiones cuantizadas.
- Aviso adicional: no debe usarse como herramienta diagnostica ni como sustituto del criterio profesional; cualquier uso clinico requiere validacion externa y supervision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HLDKNotFound/qwen3-vl-4b-llava-med-64k-finetuned-llava-5ep
- Modelo base: https://huggingface.co/HLDKNotFound/qwen3-vl-4b-llava-med-64k-glove-initialized
- Dataset de entrenamiento (referenciado en la model card): HLDKNotFound/SMART-Med-Data, revision e5682dd6d36e2d43fe129dbe4fcdbc9d0784d476 (no se proporciona URL directa)
- Ficheros de metricas referenciados en la model card: `validation_results.json`, `training_summary.json`, `checkpoint/latest.json` (no se proporcionan URL directas)
