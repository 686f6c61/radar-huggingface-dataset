# altslate/indic-itn-small

## Resumen

Indic ITN Small es un modelo seq2seq de 300 millones de parámetros desarrollado por altslate que resuelve un problema muy concreto en pipelines de reconocimiento automático del habla (ASR): convertir texto en forma hablada, tal y como lo transcribe un ASR, a forma escrita con dígitos. Por ejemplo, transforma "बिल एक हज़ार दो सौ पचास रुपये और पचास पैसे है" en "बिल ₹1,250.50 है". Es el inverso exacto de altslate/indic-tts-normalizer-small, del que deriva como modelo base.

El modelo cubre diez lenguas de la India (hindi, bengalí, tamil, telugu, marathi, gujarati, kannada, malayalam, panyabí y urdu) y está pensado para colocarse como post-procesador de sistemas como IndicConformer, Whisper o MMS, donde la salida del ASR contiene números escritos con palabras y el usuario final espera cifras, importes en rupias, horas, fechas y porcentajes legibles.

La revisión v3 (23 de noviembre de 2026) corrigió un problema de normalización Unicode en telugu: la revisión anterior se entrenó con la vocal ై descompuesta en dos puntos de código (U+0C46 U+0C56), mientras que el texto tecleado usa la forma NFC estándar (U+0C48), lo que hacía caer la precisión en telugu tecleado al 38 %. La v3 se reentrenó brevemente sobre los mismos datos en forma NFC y alcanza un 0,926 de coincidencia de dígitos en el test de frases de Wikipedia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo T5 (text2text), linaje ByT5 según los tags del repo |
| Parámetros totales | 299.637.760 (aproximadamente 300 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la model card; el repo incluye pesos ONNX y safetensors, lo que permite cuantización posterior con herramientas estándar |
| Idiomas soportados | hi, bn, ta, te, mr, gu, kn, ml, pa, ur (10 lenguas de la India) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de la familia T5, con 300 millones de parámetros y etiquetado en el repositorio como derivado de ByT5, lo que sugiere un tokenizador a nivel de byte o de carácter, adecuado para escrituras índicas con gran variedad de grafemas y combinaciones. La tarea es de normalización inversa de texto (ITN): recibe una frase en forma hablada y devuelve la misma frase con los números, horas, fechas, importes y porcentajes convertidos a dígitos ASCII, manteniendo el resto del texto intacto.

El entrenamiento se apoya en datos programáticos generados por reglas (frases con un solo número) y en el split de validación de Dakshina para las frases de Wikipedia, con las formas habladas producidas por reglas. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO; el modelo base es altslate/indic-tts-normalizer-small, del que hereda la mayor parte del conocimiento lingüístico. La revisión v3 se obtuvo mediante un ajuste fino breve sobre datos en forma Unicode NFC, corrigiendo el desajuste que afectaba al telugu.

## Capacidades

- Conversión de números escritos con palabras a dígitos ASCII, sin agrupación de millares (por ejemplo, 12951).
- Conversión de importes en rupias con símbolo ₹ y agrupación india (₹1,23,456); los paise se convierten en decimales (₹1,250.50).
- Conversión de porcentajes y decimales (दो पूर्णांक पाच a 2.5, दो दशमलव पाँच प्रतिशत a 2.5%).
- Normalización de horas (चार बजकर तीस मिनट a 4:30) conservando marcadores como सुबह o दोपहर.
- Normalización de fechas y años (19 एप्रिल 2003, 1971), manteniendo el nombre del mes como palabra.
- Unión de secuencias de dígitos sueltos en un único número, útil para números de teléfono y de tren.
- Conservación de unidades y frases de críquet alrededor de los dígitos (145 किलोमीटर, 6 विकेट पर 245 रन).
- Conservación deliberada de ordinales como palabras (రెండవ, ஒன்றாம்).
- Procesamiento de entradas con o sin puntuación, pensado para salidas de ASR que no incluyen signos.
- Soporte multilingüe en diez lenguas índicas mediante prefijo de idioma en la entrada (`<código>-itn: <texto>`).
- No se documentan capacidades de tool calling, agentes, visión ni audio; el modelo es exclusivamente de normalización de texto.

## Casos de uso

- Post-procesado de ASR en atención al cliente: tras un motor como IndicConformer o Whisper, el modelo convierte "दो हज़ार पाँच सौ रुपये" en "₹2,500" en la transcripción, de modo que el agente o el sistema de tickets recibe cifras utilizables directamente.
- Subtitulado y transcripción de reuniones: las actas generadas a partir de audio en hindi, tamil o bengalí quedan con horas, fechas y cantidades legibles, sin necesidad de revisión manual de cada número.
- Extracción de entidades numéricas en pipelines de datos: al normalizar previamente los números, los extractores posteriores (regex, NER, parsers de importes) funcionan sobre texto con dígitos y reducen errores.
- Dominio financiero y banca por voz: los importes en rupias y los decimales de paise se convierten con el formato indio correcto (₹1,23,456), lo que facilita el registro contable y la validación automática.
- Accesibilidad y lectura de documentos: transcripciones de audiolibros, noticias o avisos leídos en voz alta se transforman en texto escrito con cifras, más fácil de recorrer visualmente.
- Localización de contenidos de críquet y deportes: frases como "6 विकेट पर 245 रन" conservan la estructura y solo convierten las cifras, lo que permite publicar marcadores y estadísticas sin retoques manuales.
- Preprocesado para TTS: al ser el inverso del normalizador TTS del mismo autor, permite ida y vuelta entre forma hablada y escrita para pruebas, evaluación o generación de datasets alineados.

## Benchmarks y rendimiento

La métrica empleada es la coincidencia de dígitos: los dígitos de la salida, en orden, deben coincidir con los de la referencia (se ignoran separadores, de modo que ₹1,250 y Rs 1250 cuentan como iguales). Es una métrica estricta: un número de más o de menos invalida la frase.

| Test | Este modelo (v3) | indic-punct ITN (reglas, 2022) | Entrada sin cambios |
|---|---|---|---|
| A: frases de Wikipedia (568, split de validación de Dakshina) | 0,926 | 0,389 | 0 |
| B: mensajes (263, forma hablada generada por LLM y validada por juez) | 0,468 | 0,281 | 0 |
| Frases programáticas reservadas, un número (2.194) | 0,987 | 0,554 | 0,076 |
| Frases programáticas reservadas, números con ceros internos (300) | 0,993 | no disponible | no disponible |

Resultados por idioma (este modelo / indic-punct):

| Test | hi | bn | ta | te | mr | gu | kn | ml | pa | ur |
|---|---|---|---|---|---|---|---|---|---|---|
| A | 0,93/0,82 | 0,95/0,63 | 0,86/0,23 | 0,91/0,43 | 0,91/0,54 | 0,91/0,18 | 0,96/0,23 | 0,97/0,19 | 0,96/0,65 | 0,90/0 |
| B | 0,50/0,50 | 0,61/0,50 | 0,61/0,43 | 0,35/0,15 | 0,40/0,35 | 0,57/0,25 | 0,21/0,11 | 0,30/0,20 | 0,35/0,20 | 0,57/0 |

El autor advierte que el test B debe leerse con cautela: el 56 % de las formas habladas generadas por LLM se descartaron por leer mal el número y algunas aceptadas siguen siendo incorrectas, de modo que parte de la distancia hasta 1,0 está en las referencias. Excluyendo los ordinales, que el modelo conserva como palabras por diseño, la puntuación en B sube a 0,520. Los fallos reales en B son lecturas coloquiales o dígito a dígito (bengalí "ত্রিশ দুই" para 32), cadenas largas leídas una a una (un número de tren "एक दो तीन चार पाँच" salió como 123445) y algunos importes en lakh en telugu. El test A usa el propio estilo de lectura del modelo, por lo que mide frases reales pero no otras formas de decir un número.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,6 GB de pesos, más overhead de activaciones y del runtime; en la práctica cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- En cuantización de 8 bits o 4 bits, el modelo ocupa del orden de 300 MB o 150 MB respectivamente, apto para CPU y dispositivos de borde.
- GPU recomendadas: cualquier GPU moderna sirve; para lotes grandes en producción, una A100 o H100 permiten alto throughput, aunque el modelo es lo bastante pequeño para no necesitarlas. Una RTX 4090 o una RTX 3060 son suficientes para servicio interactivo.
- Cabe en GPU consumer: sí, en todas las gamas actuales, e incluso en CPU con latencias aceptables para post-procesado por frase.
- Opciones de despliegue: transformers (librería nativa), ONNX Runtime (el repo incluye pesos ONNX), text-generation-inference (el tag endpoints_compatible lo indica), y exportación a llama.cpp u Ollama si se convierte a GGUF. También se puede ejecutar en el navegador con transformers.js, como hace la demo del autor.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño (300 M) se espera un coste por frase bajo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Indic ITN Small (este) | 300 M | no disponible | Seq2seq neuronal, 10 lenguas índicas | Apache 2.0 | Hugging Face, ONNX, transformers.js |
| indic-punct ITN | Basado en reglas | no aplica | Reglas deterministas, 2022 | no disponible | Paquete de PyPI |
| Indic TTS Normalizer Small (modelo base) | 300 M | no disponible | Seq2seq inverso (texto a forma hablada) | Apache 2.0 | Hugging Face |

Frente a indic-punct, el modelo neuronal obtiene una coincidencia de dígitos claramente superior en todos los tests (0,926 frente a 0,389 en el test A; 0,468 frente a 0,281 en el B) y cubre urdu, que la herramienta de reglas no soporta. Frente a su modelo base, la diferencia es de dirección: uno normaliza de escrito a hablado y este de hablado a escrito.

## Limitaciones y advertencias

- Riesgo de alucinación numérica: el modelo puede producir dígitos incorrectos en cadenas largas leídas dígito a dígito; el autor documenta un caso en el que "एक दो तीन चार पाँच" se convirtió en 123445.
- Los ordinales se conservan como palabras por diseño; si el pipeline necesita ordinales en dígitos, habrá que post-procesarlos aparte.
- El rendimiento en mensajes informales (test B) es sensiblemente inferior al de frases de Wikipedia (0,468 frente a 0,926), con especial debilidad en canarés (0,21) y malayalo (0,30).
- El test B tiene referencias parcialmente erróneas por construcción, pero eso no elimina el riesgo real de fallos en registros coloquiales.
- Dependencia de la forma Unicode: la revisión anterior fallaba en telugu tecleado en NFC; aunque la v3 lo corrige, conviene verificar la normalización Unicode del texto de entrada en producción.
- Cobertura limitada a diez lenguas índicas; no soporta otras lenguas ni escrituras fuera de ese conjunto.
- No se documentan sesgos específicos, pero al derivar de un modelo base entrenado con datos índicos puede heredar sesgos de representación entre lenguas y registros.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre exactitud en dominios críticos; en contextos financieros o médicos conviene validar la salida.
- No se dispone de información sobre longitud máxima de contexto, por lo que frases muy largas podrían truncarse sin aviso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/indic-itn-small
- Modelo base (normalizador TTS): https://huggingface.co/altslate/indic-tts-normalizer-small
- Demo en el navegador (modo "Spoken → text"): https://huggingface.co/spaces/altslate/indic-tts-normalizer
- indic-punct en PyPI: https://pypi.org/project/indic-punct/
