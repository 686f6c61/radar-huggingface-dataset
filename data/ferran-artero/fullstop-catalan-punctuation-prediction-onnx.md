# ferran-artero/fullstop-catalan-punctuation-prediction-onnx

## Resumen

`fullstop-catalan-punctuation-prediction-onnx` es la conversión a formato ONNX del modelo de restauración de puntuación en catalán desarrollado por Jordi Mas (Softcatalà). Su tarea es insertar signos de puntuación (punto, coma, interrogante, guion y dos puntos) en textos que carecen de ellos, un escenario típico de las salidas de sistemas de reconocimiento automático del habla (ASR), donde la transcripción llega sin puntuar.

El modelo se basa en la arquitectura RoBERTa y se distribuye como un clasificador de tokens (`token-classification`) con seis etiquetas de salida. La conversión, realizada por Ferran Artero Merino en el marco de una beca ValgrAI (VRAIN, Universitat Politècnica de València), está optimizada para ejecutarse directamente en el navegador mediante `onnxruntime-web`, lo que permite procesar texto en cliente sin enviar datos a un servidor. El repositorio ocupa 0,6 GB e incluye una versión cuantizada a int8 de 127 MB y una versión float32 de 479 MB.

Su relevancia radica en que demuestra un flujo completo de despliegue de un modelo de NLP en el navegador con calidad equivalente al original en PyTorch (F1 de 0,76 sobre 38 frases en valenciano y balear), con licencia MIT y atribución al autor original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (transformer encoder) para clasificación de tokens |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (en la aplicación Subtitula't se procesan ventanas de 120 palabras con 20 de solapamiento) |
| Tipos de cuantizacion | int8 dinámico por canal (incluida la tabla de embeddings) y float32 |
| Idiomas soportados | catalán (ca) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model_q8pc.onnx` de 127 MB y `model.onnx` de 479 MB) |

## Arquitectura y entrenamiento

El modelo original es un RoBERTa adaptado a clasificación de tokens, derivado del proyecto `fullstop-deep-punctuation-prediction` de Oliver Guhr. Cada token recibe una etiqueta entre seis posibles: punto, coma, interrogante, guion, dos puntos y la etiqueta de "sin puntuación". La etiqueta de una palabra se determina a partir de su primer token e indica el signo que va detrás de ella. Las entradas son `input_ids` y `attention_mask` en int64 con forma `[1, L]`, y la salida son logits de forma `[1, L, 6]`.

La conversión a ONNX mantiene la semántica del modelo original y añade una versión cuantizada a int8 dinámico por canal, que reduce el tamaño de 479 MB a 127 MB. Según la model card, los logits varían ligeramente entre plataformas (navegador y Python), pero la calidad se mantiene. No se detallan en la información disponible los datos de entrenamiento (número de tokens, composición del dataset ni si hubo ajuste con RLHF o DPO).

## Capacidades

- Restauración de puntuación en catalán: inserta punto, coma, interrogante, guion y dos puntos en texto sin puntuar.
- Clasificación de tokens a nivel de palabra, usando el primer token de cada palabra para asignar la etiqueta.
- Ejecución en navegador mediante `onnxruntime-web`, sin dependencias de servidor.
- Procesamiento por ventanas deslizantes: la aplicación de referencia usa ventanas de 120 palabras con 20 de solapamiento.
- Integración con pipelines de transcripción ASR para generar subtítulos puntuados.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes; es un modelo especializado exclusivamente en puntuación.

## Casos de uso

- Subtitulado automático de vídeo y audio: el modelo inserta puntuación en las transcripciones generadas por un ASR, mejorando la legibilidad de los subtítulos. Es el caso de uso principal, implementado en la herramienta Subtitula't con ventanas de 120 palabras y 20 de solapamiento.
- Edición de transcripciones en el navegador: al ejecutarse con `onnxruntime-web`, permite puntuar texto directamente en cliente sin enviar contenido a un servidor, útil para aplicaciones de privacidad o de edición web.
- Puntuación de actas y notas de reuniones: transcripciones de reuniones en catalán generadas por ASR pueden puntuarse antes de archivarse o compartirse.
- Preprocesado para otros modelos de NLP: textos sin puntuar (por ejemplo, de fuentes de voz) se normalizan antes de pasarlos a un modelo de resumen o de análisis.
- Accesibilidad: generación de subtítulos puntuados para contenido en catalán dirigido a personas con discapacidad auditiva.
- Aplicaciones educativas y de corrección: ayuda a puntuar borradores o transcripciones de estudiantes en catalán, con la versión int8 de 127 MB como opción ligera.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| F1 de puntuación | 0,76 | 38 frases en valenciano y balear |
| F1 de puntuación (modelo original en PyTorch) | 0,76 | Misma métrica, calidad equivalente |

La model card indica que la versión cuantizada a int8 dinámico produce logits con ligeras variaciones entre plataformas (navegador y Python), pero mantiene la misma calidad que el modelo original. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño de los pesos es de 127 MB (int8) y 479 MB (float32), por lo que el consumo de memoria es reducido.
- GPU recomendadas: no disponible. El modelo está pensado para ejecutarse en CPU, incluido el navegador con `onnxruntime-web`.
- Cabe en GPU de consumo: sí, con amplio margen, dado el tamaño de los pesos; también en CPU.
- Opciones de despliegue: `onnxruntime-web` (navegador), ONNX Runtime en Python, y cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ferran-artero/fullstop-catalan-punctuation-prediction-onnx` | RoBERTa (ONNX, int8/float32) | no disponible | F1 0,76 (38 frases) | MIT | Hugging Face, ejecución en navegador |
| `softcatala/fullstop-catalan-punctuation-prediction` | RoBERTa (PyTorch) | no disponible | F1 0,76 (38 frases) | MIT | Hugging Face |
| `fullstop-deep-punctuation-prediction` (Oliver Guhr) | Modelo base de puntuación multilingüe | no disponible | no disponible | no disponible | GitHub |

El modelo ONNX mantiene la misma calidad que el original en PyTorch y añade la ventaja de la ejecución en navegador y el menor tamaño gracias a la cuantización int8.

## Limitaciones y advertencias

- Solo soporta catalán; no está entrenado para otros idiomas.
- Es un modelo especializado en puntuación: no genera texto ni realiza otras tareas de NLP.
- El conjunto de evaluación es reducido (38 frases en valenciano y balear), por lo que el F1 de 0,76 debe interpretarse con cautela.
- La cuantización int8 dinámica introduce variaciones en los logits entre plataformas (navegador y Python), aunque la model card afirma que la calidad se mantiene.
- El procesamiento por ventanas (120 palabras con 20 de solapamiento en la aplicación de referencia) puede afectar a la puntuación en los límites entre ventanas.
- Riesgo de errores en textos con estructuras atípicas, listas o puntuación no convencional; no se documentan sesgos específicos.
- Licencia MIT: permite uso comercial con atribución a Jordi Mas (Softcatalà) y a la conversión de Ferran Artero Merino.

## Enlaces

- Hugging Face: https://huggingface.co/ferran-artero/fullstop-catalan-punctuation-prediction-onnx
- Modelo original: https://huggingface.co/softcatala/fullstop-catalan-punctuation-prediction
- Proyecto base: https://github.com/oliverguhr/fullstop-deep-punctuation-prediction
- Aplicación Subtitula't: https://github.com/ferran-artero/subtitula-t
