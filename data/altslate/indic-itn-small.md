# altslate/indic-itn-small

## Resumen

Indic ITN (Inverse Text Normalization) small es un modelo de 299,6 millones de parámetros desarrollado por altslate que convierte texto en forma hablada —tal y como lo produce un sistema de reconocimiento automático del habla (ASR)— en texto escrito con cifras. Por ejemplo, transforma expresiones como "बिल एक हज़ार दो सौ पचास रुपये और पचास पैसे है" en "बिल ₹1,250.50 है". Está diseñado para funcionar como post-procesador de modelos ASR como IndicConformer, Whisper o MMS en diez lenguas de la India (hindi, bengalí, tamil, telugu, maratí, guyaratí, canarés, malabar, panyabí y urdu).

El modelo se basa en una arquitectura T5/Byt5 de tipo text2text-generation y es la operación inversa de altslate/indic-tts-normalizer-small, su modelo base. La revisión v4 (diciembre de 2026) incorpora destilación on-policy para mejorar el rendimiento en mensajes coloquiales manteniendo la precisión en texto de estilo enciclopédico. Su relevancia radica en cubrir una carencia práctica: los ASR en lenguas índicas generan números escritos con palabras, y este modelo los convierte a dígitos con convenciones de formato locales (agrupación india de cifras, símbolo de rupia, formatos de hora y porcentaje).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5/Byt5 (text2text-generation) |
| Parametros totales | 299.637.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se ofrecen pesos safetensors y ONNX) |
| Idiomas soportados | hi, bn, ta, te, mr, gu, kn, ml, pa, ur |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura T5/Byt5 de tipo encoder-decoder orientada a text2text-generation, con 299,6 millones de parámetros totales. Está entrenado para una tarea muy específica: la normalización inversa de texto (ITN), es decir, reescribir números, importes, horas, fechas, años, porcentajes, decimales, números de teléfono, rangos y marcadores de críquet desde su forma hablada a su forma escrita con dígitos.

La revisión v4 (11 de diciembre de 2026) se obtuvo mediante destilación on-policy: el modelo genera sus propias salidas y se le empuja hacia la versión v3 en entradas de estilo Wikipedia y hacia una variante ajustada a mensajes en entradas de estilo mensaje. La versión v3 (23 de noviembre de 2026) corrigió un problema en telugu relacionado con la normalización Unicode (NFC) del carácter U+0C48 frente a su representación en dos puntos de código. No se utilizó ninguna frase de test para entrenamiento ni para elegir ajustes. Los formularios hablados del conjunto de test A se generaron mediante reglas con el propio estilo de lectura del modelo, mientras que los del conjunto B fueron escritos por un LLM (Qwen3.8-27B) y filtrados por un juez.

## Capacidades

- Normalización inversa de texto (ITN) en diez lenguas índicas: convierte números hablados a dígitos ASCII.
- Conversión de importes en rupias con formato indio de agrupación (₹1,23,456) y paise como decimales (₹1,250.50).
- Conversión de porcentajes (37%), decimales (2.5), horas (4:30), fechas, años, números de teléfono, rangos y marcadores de críquet.
- Post-procesamiento de salidas de ASR (IndicConformer, Whisper, MMS).
- Función de normalización directa complementaria a indic-tts-normalizer-small (operación inversa).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene modo de pensamiento (thinking), visión ni audio.
- Capacidades multilingües limitadas a las diez lenguas índicas listadas.

## Casos de uso

- Post-procesamiento de transcripciones ASR: tras ejecutar IndicConformer, Whisper o MMS sobre audio en hindi, bengalí o tamil, el modelo reescribe los números hablados a dígitos para producir transcripciones legibles con cifras ("₹1,250", "4:30").
- Generación de subtítulos y transcripciones para medios: convierte automáticamente horas, fechas y cantidades en noticias o entrevistas a formato escrito estándar antes de publicar.
- Atención al cliente por voz: los sistemas de IVR que transcriben llamadas pueden usar el modelo para normalizar importes de facturas, números de teléfono y fechas antes de almacenar o mostrar la información en un panel.
- Procesamiento de documentos financieros dictados: convierte importes en rupias y porcentajes hablados en cifras con agrupación india, útil para sistemas de registro contable por voz.
- Accesibilidad y dictado: aplicaciones de dictado en lenguas índicas que necesitan que el texto final contenga cifras en lugar de palabras para búsqueda, indexación o cálculo posterior.
- Normalización de datos para entrenamiento: limpiar corpus de texto ASR antes de usarlos como datos de entrenamiento o evaluación de otros modelos.
- Extracción de entidades numéricas: preparar texto para pipelines de NLP que requieren números en dígitos (por ejemplo, extracción de fechas o importes con expresiones regulares).

## Benchmarks y rendimiento

| test | este modelo (v4) | v3 | indic-punct ITN (reglas, 2022) | entrada sin cambios |
|---|---|---|---|---|
| A: frases de Wikipedia (568, split validation de Dakshina) | 0.923 | 0.926 | 0.389 | 0 |
| B: mensajes (263, forma hablada por Qwen3.8-27B y aceptada por juez) | 0.513 | 0.468 | 0.281 | 0 |
| B, 189 filas con referencia confirmada por chequeo estricto | 0.646 | 0.598 | 0.381 | 0 |
| frases programáticas held-out, un número (2.194) | 0.985 | 0.987 | 0.554 | 0.076 |
| frases programáticas held-out, números con ceros internos (300) | 0.990 | 0.993 | – | – |
| frases programáticas held-out, varios números (1.000) | 0.969 | 0.965 | – | – |

Rendimiento por lengua (este modelo / indic-punct):

| | hi | bn | ta | te | mr | gu | kn | ml | pa | ur |
|---|---|---|---|---|---|---|---|---|---|---|
| A | .95/.82 | .91/.63 | .84/.23 | .89/.43 | .93/.54 | .93/.18 | .94/.23 | .97/.19 | .96/.65 | .90/0 |
| B | .59/.50 | .61/.50 | .65/.43 | .38/.15 | .45/.35 | .57/.25 | .21/.11 | .40/.20 | .40/.20 | .63/0 |

La métrica es la coincidencia de dígitos: los dígitos de la salida, en orden, deben igualar a los de la referencia (ignorando separadores). Es estricta: un número de más o de menos invalida la frase.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 299,6 millones de parámetros, en fp16 rondaría los 600 MB de pesos, y en cuantizaciones de 8 o 4 bits sería inferior.
- GPU recomendadas: no disponible; por tamaño, el modelo cabe en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM en fp16 (dato no confirmado en la información disponible).
- Opciones de despliegue: transformers, text-generation-inference (el repo incluye el tag endpoints_compatible), ONNX Runtime (se ofrecen pesos ONNX) y transformers.js (la demo del Space funciona localmente con transformers.js).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (test A / test B) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Indic ITN small (este modelo) | 299,6 M | no disponible | 0.923 / 0.513 | apache-2.0 | Hugging Face |
| indic-punct ITN (reglas, 2022) | basado en reglas | no aplica | 0.389 / 0.281 | no disponible | PyPI |
| indic-tts-normalizer-small (modelo base, operación inversa) | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- En mensajes coloquiales (test B) el rendimiento es notablemente inferior (0.513) que en texto de Wikipedia (0.923); parte de la brecha se debe a referencias erróneas del propio conjunto de test.
- Los ordinales se mantienen como palabras por diseño (por ejemplo, రెండవ o ஒன்றாம்), lo que cuenta como fallo en la métrica estricta de dígitos.
- Algunos fallos persisten en lecturas coloquiales y dígito a dígito (por ejemplo, bengalí "ত্রিশ দুই" para 32) y en importes en lakhs en telugu.
- En test B, el rendimiento en canarés es especialmente bajo (0.21).
- indic-punct no soporta urdu, por lo que la comparación en esa lengua carece de referencia.
- En la revisión v4 el rendimiento en bengalí bajó de .95 a .91 respecto a v3 en test A, y bajó .02 en canarés, tamil y telugu.
- Riesgo de alucinación: no evaluado explícitamente en la información disponible; al ser un modelo de reescritura, el riesgo principal es la omisión o alteración de números.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; no se indican restricciones adicionales.
- Caveat para producción: el modelo solo cubre diez lenguas índicas y la tarea concreta de ITN; no debe usarse como modelo generativo general.

## Enlaces

- Hugging Face: https://huggingface.co/altslate/indic-itn-small
- Modelo base (operación inversa): https://huggingface.co/altslate/indic-tts-normalizer-small
- Demo en el navegador (Space): https://huggingface.co/spaces/altslate/indic-tts-normalizer
- indic-punct (PyPI): https://pypi.org/project/indic-punct/
