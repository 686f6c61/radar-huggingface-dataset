# altslate/indic-itn-small

## Resumen

Indic ITN small es un modelo de normalización inversa de texto (inverse text normalization, ITN) desarrollado por altslate. Su función es transformar texto en forma hablada —tal y como lo produce un sistema de reconocimiento automático del habla (ASR)— en su forma escrita con dígitos: números, importes en rupias, horas, fechas, años, porcentajes, decimales, números de teléfono, rangos y marcadores de críquet. Es, por tanto, el modelo inverso de altslate/indic-tts-normalizer-small, del que deriva como modelo base.

El modelo cubre diez lenguas de la India (hindi, bengalí, tamil, telugu, marati, guyaratí, canarés, malayalam, panyabí y urdu) y emplea una arquitectura de tipo T5 con aproximadamente 300 millones de parámetros (299.637.760 según los pesos en safetensors). Se distribuye bajo licencia Apache 2.0 en formatos safetensors y ONNX, lo que facilita su integración tanto en pipelines de transformers como en despliegues ligeros en el navegador mediante transformers.js.

Su relevancia práctica radica en que resuelve un problema concreto de posprocesado en sistemas de voz: convertir transcripciones como "बिल एक हज़ार दो सौ पचास रुपये और पचास पैसे है" en "बिल ₹1,250.50 है". La revisión v4 (diciembre de 2026) mejora el rendimiento en mensajes coloquiales mediante destilación on-policy, manteniendo resultados altos en frases de estilo enciclopédico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (text2text-generation), con variante de tipo ByT5 en las etiquetas del repo |
| Parametros totales | 299.637.760 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuyen safetensors y ONNX) |
| Idiomas soportados | hi, bn, ta, te, mr, gu, kn, ml, pa, ur |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de la familia T5, con unos 300 millones de parámetros, especializado en una tarea de seq2seq acotada: reescribir formas habladas en formas escritas con dígitos. Deriva del modelo altslate/indic-tts-normalizer-small (normalizador TTS, la dirección opuesta) y se etiqueta también con la familia ByT5, lo que sugiere un tratamiento a nivel de bytes o caracteres adecuado para escrituras índicas con gran variedad de code points Unicode.

La revisión v4 se obtuvo combinando la v3 con una variante afinada para mensajes mediante destilación on-policy: el modelo genera sus propias salidas y se le empuja hacia la v3 en entradas de estilo Wikipedia y hacia la variante de mensajes en entradas de estilo conversacional. La v3 (noviembre de 2026) corrigió un problema en telugu relacionado con la representación Unicode de la vocal ై (dos code points U+0C46 U+0C56 frente al estándar NFC U+0C48), que hacía que en texto tecleado solo acertara los dígitos en el 38 % de las frases del test A. Todas las entradas de evaluación están en NFC. No se usó ninguna frase de test para entrenamiento ni para elegir ajustes.

## Capacidades

- Normalización inversa de números cardinales y ordinales (los ordinales se mantienen como palabras por diseño, p. ej. రెండవ, ஒன்றாம்).
- Conversión de importes en rupias con agrupación india y símbolo ₹ (p. ej. ₹1,23,456) y de paise a decimales (₹1,250.50).
- Normalización de horas y minutos a formato 4:30, fechas, años, porcentajes (37 %), decimales (2.5) y números de teléfono dígito a dígito.
- Manejo de rangos, marcadores de críquet y cantidades con ceros internos.
- Soporte multilingüe para diez lenguas índicas en una sola pasada.
- Integración como posprocesador de ASR (IndicConformer, Whisper, MMS, etc.).
- Ejecución en navegador mediante transformers.js (demo en Spaces).
- No dispone de tool calling, capacidades de agente, visión ni audio; es un modelo puramente texto-a-texto.

## Casos de uso

- Posprocesado de transcripciones ASR: tras un modelo como IndicConformer o Whisper, se aplica este ITN para que la salida muestre "₹1,250" y "4:30" en lugar de las palabras, mejorando la legibilidad de actas, subtítulos y notas de reuniones.
- Atención al cliente por voz: convierte importes, fechas de entrega y números de pedido dictados por el usuario en formato digital, lo que permite extraer entidades numéricas de forma fiable antes de pasarlas a un CRM o a un sistema de tickets.
- Dominio financiero y banca: normaliza cantidades habladas en rupias y paise (incluida la agrupación india lakh/crore) para registros de transacciones, conciliación o formularios asistidos por voz.
- Accesibilidad y dictado: permite que usuarios que dictan en lenguas índicas obtengan texto con cifras correctas en correos, mensajes y documentos, sin tener que teclear los números manualmente.
- Subtitulado y transcripción de medios: aplica el ITN a transcripciones de noticias, retransmisiones deportivas (marcadores de críquet) y programas de radio para publicar subtítulos con cifras estándar.
- Logística y transporte: normaliza horarios y números de plataforma dictados ("सुबह आठ बजकर पंद्रह मिनट", "प्लेटफॉर्म तीन") en sistemas de información al viajero o asistentes de voz en estaciones.
- Despliegue ligero en el navegador: al estar disponible en ONNX y con demo en transformers.js, puede integrarse en aplicaciones web que normalicen texto localmente sin enviar datos a un servidor.

## Benchmarks y rendimiento

La métrica empleada es la coincidencia de dígitos: los dígitos de la salida, en orden, deben coincidir con los de la referencia (separadores ignorados, de modo que ₹1,250 y Rs 1250 cuentan como iguales). Es una métrica estricta: un número de más o de menos invalida la frase.

| Test | Este modelo (v4) | v3 | indic-punct ITN (reglas, 2022) | Entrada sin cambios |
|---|---|---|---|---|
| A: frases de Wikipedia (568, split de validación Dakshina) | 0.923 | 0.926 | 0.389 | 0 |
| B: mensajes (263, forma hablada generada por LLM y validada por juez) | 0.513 | 0.468 | 0.281 | 0 |
| B, 189 filas con referencia confirmada por chequeo estricto | 0.646 | 0.598 | 0.381 | 0 |
| Frases programáticas reservadas, un número (2.194) | 0.985 | 0.987 | 0.554 | 0.076 |
| Frases programáticas reservadas, números con ceros internos (300) | 0.990 | 0.993 | – | – |
| Frases programáticas reservadas, varios números (1.000) | 0.969 | 0.965 | – | – |

Resultados por lengua en el test A (este modelo / indic-punct): hi .95/.82, bn .91/.63, ta .84/.23, te .89/.43, mr .93/.54, gu .93/.18, kn .94/.23, ml .97/.19, pa .96/.65, ur .90/0. En el test B: hi .59/.50, bn .61/.50, ta .65/.43, te .38/.15, mr .45/.35, gu .57/.25, kn .21/.11, ml .40/.20, pa .40/.20, ur .63/0. indic-punct no cubre urdu.

## Requisitos de hardware

- VRAM estimada para inferencia: con 300 millones de parámetros, en fp32 ocupa aproximadamente 1,2 GB de pesos; en fp16 unos 0,6 GB; en cuantizaciones de 8 bits alrededor de 0,3-0,4 GB. El repositorio completo ocupa 10,5 GB por incluir múltiples artefactos (safetensors y ONNX).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior permite inferencia en fp16 con holgura. Para lotes grandes o servicio de alta concurrencia, A100 o H100 aportan mayor throughput, aunque el modelo es pequeño y no las requiere.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 2 GB o más de VRAM, e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: transformers (pipeline text2text-generation), ONNX Runtime, transformers.js en navegador, Text Generation Inference (el repo está marcado como compatible con endpoints), y servidores de inferencia genéricos capaces de cargar modelos T5.
- Latencia y throughput: no se publican cifras concretas en la información disponible; por el tamaño del modelo se espera latencia de decenas de milisegundos por frase en GPU consumer, pero no hay datos oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Idiomas |
|---|---|---|---|---|---|
| altslate/indic-itn-small (este) | ~300 M | No disponible | Neuronal (T5), 10 lenguas índicas | Apache 2.0 | hi, bn, ta, te, mr, gu, kn, ml, pa, ur |
| altslate/indic-tts-normalizer-small | ~300 M | No disponible | Neuronal (T5), dirección inversa (texto a forma hablada) | Apache 2.0 | Lenguas índicas |
| indic-punct (ITN basado en reglas, 2022) | No aplica (reglas) | No aplica | Basado en reglas | No disponible | Sin urdu |

Frente a indic-punct, el modelo neuronal obtiene una coincidencia de dígitos notablemente superior en todos los tests publicados (0.923 frente a 0.389 en el test A; 0.513 frente a 0.281 en el test B) y cubre urdu, que la herramienta de reglas no soporta. No se dispone de datos de benchmarks frente a otros normalizadores neuronales en la información proporcionada.

## Limitaciones y advertencias

- Los ordinales se mantienen como palabras por diseño (రెండవ, ஒன்றாம்); si se necesitan cifras ordinales, el modelo no las produce.
- El rendimiento en mensajes coloquiales es moderadamente bajo (0.513 en el test B); parte de esa brecha se debe a referencias imperfectas generadas por LLM, pero los fallos en lecturas coloquiales y dígito a dígito (p. ej. bengalí "ত্রিশ দুই" para 32) y en algunos importes lakh en telugu son reales.
- El test A usa formas habladas generadas con el propio estilo de lectura del modelo, por lo que mide frases reales pero no otras maneras de decir un número.
- Riesgo de alucinación: al ser un modelo generativo seq2seq, puede introducir o alterar dígitos en entradas ambiguas o fuera de distribución; conviene validar la salida en contextos críticos (finanzas, salud).
- Cobertura limitada a diez lenguas índicas; no soporta otras lenguas ni escrituras.
- La longitud de contexto no está documentada; entradas muy largas pueden truncarse o degradar la calidad.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda conservar los avisos de atribución y verificar las condiciones de los modelos base y de los datos de entrenamiento.
- En producción, aplicar normalización Unicode NFC a la entrada, dado el problema documentado en telugu con code points no compuestos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/indic-itn-small
- Modelo base (normalizador TTS): https://huggingface.co/altslate/indic-tts-normalizer-small
- Demo en Spaces (modo "Spoken → text"): https://huggingface.co/spaces/altslate/indic-tts-normalizer
- indic-punct (herramienta de reglas comparada): https://pypi.org/project/indic-punct/
