# altslate/indic-punctuation-base

## Resumen

Indic Punctuation Base es un modelo de restauración de puntuación desarrollado por altslate, diseñado para añadir signos de puntuación a texto sin puntuar en 12 lenguas de la India y en inglés. Se trata de un modelo de clasificación de tokens (token-classification) construido sobre jhu-clsp/mmBERT-base, un encoder multilingüe de la familia ModernBERT con 307.533.316 parámetros totales. Su función principal es servir como post-procesador de sistemas de reconocimiento automático del habla (ASR) que generan transcripciones sin puntuación, como IndicConformer o muchos fine-tunes de Whisper.

El modelo predice, para cada palabra, qué signo la sigue: nada, coma, fin de frase o signo de interrogación. No modifica las palabras en sí, solo inserta marcas, y respeta la convención tipográfica de cada idioma (danda `।` para hindi, bengalí y panyabí; signos árabes `۔ ، ؟` para urdu; combinaciones específicas para sindhi y puntuación latina para el resto). Esta especialización por convención lingüística es una de sus diferencias frente a alternativas multilingües genéricas.

Es relevante ahora porque cubre lenguas habitualmente desatendidas por los modelos de puntuación comerciales (urdu, sindhi, sinhala, kannada, malayalam entre otras), se distribuye con licencia Apache-2.0, incluye variantes ONNX para despliegue en navegador mediante transformers.js y está pensado para encadenarse con otras herramientas del mismo autor, como el normalizador de números hablados indic-itn-small, dentro de un pipeline completo de post-procesado de ASR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), clasificación de tokens |
| Parametros totales | 307.533.316 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max_length en el código de uso; se recomienda alimentar ventanas de ~100 palabras) |
| Tipos de cuantizacion | fp32, fp16 (ONNX), int8 (ONNX cuantizado); safetensors en el repo |
| Idiomas soportados | hi, bn, ta, te, mr, gu, kn, ml, pa, ur, sd, si, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32, fp16, int8) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, inicializado desde jhu-clsp/mmBERT-base, adaptado a clasificación de tokens con cuatro etiquetas (O, COMMA, PERIOD, QUESTION). La predicción se realiza palabra a palabra: se tokeniza el texto con `is_split_into_words=True` y se toma la etiqueta del primer sub-token de cada palabra, de modo que la salida nunca altera el contenido léxico del texto original.

La model card indica que el conjunto de entrenamiento incluyó mensajes de chat generados sintéticamente, y que la evaluación se realizó sobre tres conjuntos: 3.600 filas de Wikipedia procedentes del split de test de Dakshina (todas las lenguas), 600 mensajes cortos escritos por Qwen3.8-27B que no participaron en el entrenamiento y 1.779 mensajes de chat retenidos del mismo generador que parte de los datos de entrenamiento (este último conjunto favorece al modelo según el propio autor). No se detallan en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO, que en un modelo de clasificación de tokens no resultan de aplicación habitual.

## Capacidades

- Restauración de puntuación: inserta comas, puntos de fin de frase y signos de interrogación tras cada palabra, sin modificar el texto original.
- Soporte multilingüe para 12 lenguas índicas (hindi, bengalí, tamil, telugu, marathi, gujarati, kannada, malayalam, panyabí, urdu, sindhi, sinhala) e inglés.
- Convenciones tipográficas nativas por idioma: danda `।` en hindi, bengalí y panyabí; `۔ ، ؟` en urdu; `، ؟` junto con `.` en sindhi; puntuación latina en el resto.
- Integración como post-procesador de ASR: pensado para encadenarse tras IndicConformer o fine-tunes de Whisper que no generan puntuación.
- Encadenamiento con normalización de números hablados (indic-itn-small) para pipelines de texto hablado a texto escrito.
- Despliegue en navegador mediante ONNX y transformers.js (variantes fp32, fp16 e int8).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo especializado de etiquetado, no un modelo generativo.

## Casos de uso

- Post-procesado de transcripciones ASR: tras un modelo de reconocimiento del habla que escribe sin puntuación, el modelo inserta comas y finales de frase para producir transcripciones legibles; su ventana de 512 tokens permite procesar fragmentos de unas 100 palabras por pasada.
- Subtitulado automático: en la generación de subtítulos a partir de audio en lenguas índicas, el modelo añade puntuación a cada segmento antes de exportar a SRT o VTT, mejorando la legibilidad sin alterar el texto reconocido.
- Preparación de datos para TTS: antes de sintetizar voz, el texto de entrada necesita puntuación para que el motor TTS module las pausas; el modelo restaura esa puntuación en el pipeline previo a la síntesis.
- Normalización de chats y mensajes de usuario: en aplicaciones de mensajería o atención al cliente donde los usuarios escriben sin puntuar, el modelo puede preprocesar el texto antes de pasarlo a un modelo de comprensión o a un índice de búsqueda.
- Indexación y búsqueda documental: añadir puntuación a corpus de transcripciones o textos crudos facilita la segmentación en frases para motores de búsqueda, resúmenes extractivos o sistemas de recuperación aumentada.
- Limpieza de corpus para entrenamiento: en la curación de datasets multilingües de lenguas índicas, el modelo puede puntuar texto plano de forma masiva y consistente antes de usarlo en el entrenamiento de otros modelos.
- Despliegue ligero en el navegador: con la variante int8 de 309 MB y transformers.js, aplicaciones web pueden puntuar texto localmente sin enviar datos a un servidor, útil por privacidad.

## Benchmarks y rendimiento

La model card reporta F1 por clase (coma, fin de frase, interrogación) promediado macro sobre las clases presentes, comparando con 1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase:

| Conjunto | 1-800-BAD-CODE xlm-roberta | Este modelo |
|---|---|---|
| Wikipedia (3.151 filas) | 0.610 | 0.667 |
| Mensajes (578) | 0.809 | 0.783 |
| Chat en dominio (1.597) | 0.562 | 0.750 |

Por idioma en Wikipedia (este modelo / 1-800-BAD-CODE): bn .75/.72, gu .72/.71, hi .70/.72, kn .47/.50, ml .77/.77, mr .74/.67, pa .73/.69, ta .73/.80, te .73/.77, ur .52/.45, sd .53/.43, si .66/.63. En las 10 lenguas que ambos cubren, las medias son prácticamente iguales (0.704 frente a 0.705).

Por clase en Wikipedia (3.600 filas): fin de frase 0.94, coma 0.58, interrogación 0.44 (hay pocas preguntas en Wikipedia).

Rendimiento de las variantes ONNX sobre el conjunto de mensajes: fp32 0.775, fp16 0.765, int8 0.623 (la coma cae a F1 0.29 frente a 0.59 en el modelo completo; los finales de frase se mantienen).

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,2 GB de pesos más overhead de activaciones; en fp16 alrededor de 615 MB; en int8 alrededor de 309 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp32; A100, H100, RTX 4090, RTX 3090 o superiores para lotes grandes y alto throughput.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060 en adelante, e incluso GPUs integradas para la variante int8).
- Opciones de despliegue: transformers (PyTorch), onnxruntime en Python, transformers.js en navegador o Node con las variantes ONNX; también puede servirse con TGI o vLLM adaptado a token-classification, aunque el uso típico es inferencia por lotes con transformers.
- Latencia y throughput: no se han publicado cifras concretas en la información disponible; al ser un encoder de 307 millones de parámetros, la latencia por ventana de 512 tokens es del orden de milisegundos en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | F1 Wikipedia | Licencia |
|---|---|---|---|---|---|
| altslate/indic-punctuation-base | 307 M | 12 índicas + en | 512 | 0.667 | Apache-2.0 |
| 1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase | ~278 M (XLM-R base) | 47 (incluye 10 de las nuestras) | 512 | 0.610 | Apache-2.0 |
| Modelos de puntuación multilingües genéricos (p. ej. basados en mBERT) | ~178 M | variable, rara vez urdu/sindhi/sinhala | 512 | no disponible | variable |

La comparativa principal es con el modelo de 1-800-BAD-CODE: este modelo gana en Wikipedia y en chat en dominio, pierde ligeramente en mensajes, y cubre urdu, sindhi y sinhala, que la alternativa no lista. Además, el modelo de 1-800-BAD-CODE a veces altera el texto (el 12 % de las filas de Wikipedia volvieron con un número distinto de palabras), mientras que este modelo nunca cambia las palabras.

## Limitaciones y advertencias

- La F1 de comas es moderada (0.58 en Wikipedia) y la de interrogaciones baja (0.44), en parte por la escasez de preguntas en el corpus de evaluación; en dominios con muchas preguntas el rendimiento puede degradarse.
- El rendimiento por idioma es desigual: kannada obtiene 0.47 y urdu 0.52 en Wikipedia, frente a malayali 0.77 o bengalí 0.75.
- En urdu escribe `,` y `?` latinos en lugar de `،` y `؟` según la model card, lo que puede requerir post-procesado adicional.
- La ventana de 512 tokens obliga a trocear textos largos en ventanas de unas 100 palabras; la puntuación en los límites entre ventanas puede quedar incompleta.
- La variante int8 pierde mucha precisión en comas (F1 0.29 frente a 0.59); la variante fp16 ONNX produce salidas incorrectas en transformers.js 4.3.2 y solo debe usarse desde Python.
- El conjunto de evaluación "chat en dominio" procede del mismo generador que parte del entrenamiento y favorece al modelo; no debe tomarse como estimación neutral.
- Riesgo de alucinación bajo en el sentido generativo (no crea texto), pero puede insertar puntuación incorrecta en textos ambiguos o con errores de ASR.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base mmBERT-base y de los datos de entrenamiento (Dakshina) si se redistribuye.
- No es un modelo generativo: no sirve para resumir, traducir ni responder preguntas; su uso está limitado a etiquetado de tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/indic-punctuation-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Normalizador ITN asociado: https://huggingface.co/altslate/indic-itn-small
- Modelo de identificación de palabras asociado: https://huggingface.co/altslate/indic-chat-wordlid-small
- Demo en el navegador: https://huggingface.co/spaces/altslate/indic-tts-normalizer
- Modelo de comparación: https://huggingface.co/1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase
- Código de entrenamiento y evaluación: https://github.com/AltSl (repositorio del autor, ruta completa no disponible en la información proporcionada)
