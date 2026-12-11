# altslate/indic-punctuation-base

## Resumen

Indic Punctuation Base es un modelo de clasificación de tokens desarrollado por altslate que restaura la puntuación en texto sin puntuar de 12 lenguas de la India y del inglés. Parte del modelo jhu-clsp/mmBERT-base y se distribuye como un checkpoint de 307,5 millones de parámetros afinado para predecir, para cada palabra, qué signo la sigue: nada, coma, fin de oración o signo de interrogación. No modifica las palabras del texto, solo inserta marcas.

El modelo resuelve un problema muy concreto de los pipelines de reconocimiento automático del habla: muchos sistemas ASR (IndicConformer, buena parte de los ajustes finos de Whisper) generan transcripciones sin puntuación, lo que dificulta la lectura y el procesamiento posterior. Indic Punctuation Base se coloca justo después del ASR y antes de la normalización inversa de texto (por ejemplo, con altslate/indic-itn-small), de modo que convierte números hablados en dígitos una vez el texto ya está segmentado.

Es relevante ahora porque cubre lenguas habitualmente desatendidas (urdu, sindhi y sinhala no aparecen en muchos modelos comparables) y porque respeta las convenciones tipográficas propias de cada escritura: el signo `।` en hindi, bengalí y punjabi, o `۔ ، ؟` en urdu. Además, ofrece pesos en safetensors y ONNX, lo que permite desplegarlo tanto en servidor como en el navegador con transformers.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, derivado de jhu-clsp/mmBERT-base) |
| Parametros totales | 307.533.316 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens de entrada (recomendado alimentar en ventanas de unas 100 palabras) |
| Tipos de cuantizacion | fp32 y fp16 en ONNX; pesos PyTorch en safetensors (cuantizaciones adicionales no disponibles) |
| Idiomas soportados | hi, bn, ta, te, mr, gu, kn, ml, pa, ur, sd, si, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (model.onnx fp32 y model_fp16.onnx) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT (familia mmBERT) adaptado a clasificación de tokens con cuatro etiquetas: sin marca, coma, fin de oración y signo de interrogación. La predicción se asigna por palabra tomando la etiqueta del primer sub-token, y el texto de salida conserva exactamente las palabras de entrada. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del corpus, pero sí indica que parte de los datos de entrenamiento son mensajes de chat generados por un modelo (Qwen3.8-27B) y que se reservaron conjuntos de test independientes (Dakshina, mensajes generados y chat en dominio) para no contaminar la evaluación.

No se documenta el uso de RLHF ni DPO, algo esperable en una tarea de etiquetado secuencial. La innovación principal es el tratamiento de las convenciones de puntuación por escritura y la publicación de variantes ONNX cuantizadas para inferencia en navegador. La model card advierte que el modelo nunca altera las palabras, a diferencia de otros restauradores que reescriben el texto (el comparador XLM-R cambió el número de palabras en un 12 % de las filas de Wikipedia).

## Capacidades

- Restauración de puntuación en texto sin puntuar para 12 lenguas indias y el inglés.
- Predicción por palabra de cuatro clases: sin marca, coma, fin de oración y signo de interrogación.
- Respeto de las convenciones tipográficas por escritura (`।`, `۔ ، ؟`, `. , ?`).
- Integración como post-proceso de pipelines ASR (IndicConformer, ajustes finos de Whisper).
- Encadenamiento con normalización inversa de texto (altslate/indic-itn-small).
- Inferencia en Python con transformers y en navegador mediante ONNX Runtime o transformers.js.
- No soporta tool calling, agentes, visión ni audio: es un modelo puramente de clasificación de tokens.

## Casos de uso

- Post-proceso de transcripciones ASR: tras un modelo de reconocimiento del habla que no emite puntuación, se aplica este modelo para segmentar el texto en oraciones y comas antes de mostrarlo al usuario o almacenarlo.
- Subtitulado automático de vídeo y audio: las transcripciones sin puntuar se procesan por ventanas de unas 100 palabras para generar subtítulos legibles con fines de oración correctos.
- Preparación de corpus para TTS: el texto puntuado sirve de entrada a sistemas de síntesis de voz que necesitan pausas y entonación marcadas por comas y puntos.
- Normalización de texto hablado en asistentes de voz: se encadena con altslate/indic-itn-small para convertir números hablados en dígitos después de haber restaurado la puntuación.
- Procesamiento de mensajes de chat y atención al cliente: el modelo mantiene un rendimiento alto en mensajes cortos (F1 0,783 en el conjunto de mensajes), útil para limpiar conversaciones antes de analizarlas.
- Indexación y búsqueda de documentos en lenguas indias: la puntuación restaurada mejora la segmentación en oraciones para motores de búsqueda y sistemas de recuperación.
- Despliegue en el navegador: la variante ONNX fp16 (615 MB) permite puntuar texto en cliente sin enviar datos a un servidor, útil en aplicaciones de dictado.

## Benchmarks y rendimiento

Puntuación F1 por clase, promediada por macro sobre las clases presentes en el test. Comparación con 1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase y con los modelos de Horizon Labs.

| Modelo | Wikipedia (3.151 filas) | Mensajes (578) | Chat en dominio (1.597) |
|---|---|---|---|
| 1-800-BAD-CODE xlm-roberta | 0,610 | 0,809 | 0,562 |
| Indic Punctuation Base (este modelo) | 0,667 | 0,783 | 0,750 |
| Horizon-Labs/punctuation-restoration-base | 0,666 | 0,570 | 0,476 |
| Horizon-Labs/punctuation-restoration-small (140M) | 0,661 | 0,587 | 0,476 |

Por lengua en Wikipedia (este modelo / 1-800-BAD-CODE): bn 0,75/0,72; gu 0,72/0,71; hi 0,70/0,72; kn 0,47/0,50; ml 0,77/0,77; mr 0,74/0,67; pa 0,73/0,69; ta 0,73/0,80; te 0,73/0,77; ur 0,52/0,45; sd 0,53/0,43; si 0,66/0,63. En las 10 lenguas comunes a ambos modelos las medias son equivalentes (0,704 frente a 0,705).

Por clase en Wikipedia (3.600 filas): fin de oración 0,94, coma 0,58, interrogación 0,44.

Variantes ONNX: model.onnx fp32 (1,2 GB) obtiene F1 0,775 en mensajes; model_fp16.onnx (615 MB) obtiene 0,765.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1,2-1,5 GB para los pesos (307,5 M de parámetros) más el overhead de activaciones.
- VRAM estimada en fp16: aproximadamente 0,6-0,8 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; A100, H100, L4 o RTX 4090 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, GTX 1660 y superiores; también en CPU para volúmenes moderados.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, transformers.js para navegador, y servidores de inferencia compatibles con endpoints (el tag endpoints_compatible está presente).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Wikipedia F1 | Licencia | Cobertura |
|---|---|---|---|---|---|
| Indic Punctuation Base | 307,5 M | 512 tokens | 0,667 | Apache-2.0 | 12 lenguas indias + inglés |
| 1-800-BAD-CODE xlm-roberta | no disponible | no disponible | 0,610 | Apache-2.0 | 47 lenguas (10 de las aquí cubiertas) |
| Horizon-Labs/punctuation-restoration-base | mismo tamano que este | no disponible | 0,666 | Apache-2.0 | no disponible |
| Horizon-Labs/punctuation-restoration-small | 140 M | no disponible | 0,661 | Apache-2.0 | no disponible |

## Limitaciones y advertencias

- El rendimiento en kannada es bajo (F1 0,47 en Wikipedia), muy por debajo del resto de lenguas.
- La clase interrogación obtiene un F1 de 0,44 en Wikipedia, donde hay pocas preguntas; en texto conversacional la detección de preguntas es más fiable.
- El modelo nunca modifica las palabras, por lo que no corrige errores del ASR ni normaliza mayúsculas o dígitos.
- La comparación con 1-800-BAD-CODE se hizo solo sobre las filas en que este no alteró el texto, lo que favorece al comparador.
- El conjunto de chat en dominio procede del mismo generador que parte del entrenamiento, lo que infla los resultados de esa columna.
- La longitud de entrada está limitada a 512 tokens; es necesario dividir textos largos en ventanas de unas 100 palabras.
- En urdu y sindhi se usan convenciones tipográficas propias; el comparador XLM-R escribe `,` y `?` latinos en urdu, lo que puede afectar a la integración.
- No se documentan sesgos específicos ni riesgos de alucinación más allá de los propios de un clasificador de tokens.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base mmBERT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/indic-punctuation-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Normalizador ITN asociado: https://huggingface.co/altslate/indic-itn-small
- Demo en navegador: https://huggingface.co/spaces/altslate/indic-tts-normalizer
- Comparador XLM-R: https://huggingface.co/1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase
- Modelo comparable de Horizon Labs (base): https://huggingface.co/Horizon-Labs/punctuation-restoration-base
- Modelo comparable de Horizon Labs (small): https://huggingface.co/Horizon-Labs/punctuation-restoration-small
