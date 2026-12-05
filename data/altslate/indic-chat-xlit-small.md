# altslate/indic-chat-xlit-small

## Resumen

Indic Chat Transliteration (small) es un modelo de 300 millones de parámetros desarrollado por altslate que convierte texto romanizado (chats escritos con caracteres latinos, tipo "kal meeting cancel ho gayi") de vuelta a su escritura nativa (देवनागरी, tamil, bengalí, etc.). Cubre 12 lenguas del sur de Asia: hindi, bengalí, tamil, telugu, marathi, gujarati, kannada, malayu, punyabí, urdu, sindhi y cingalés. El problema que resuelve es muy concreto: en la mensajería informal india es habitual escribir en la lengua propia usando el alfabeto latino, y ese texto resulta ilegible para hablantes que no dominan esa romanización o para sistemas que esperan la escritura nativa.

Técnicamente es un fine-tuning de google/byt5-small, un transformer encoder-decoder que opera sobre bytes en lugar de tokens, de modo que no tiene vocabulario cerrado y puede representar cualquier cadena UTF-8 sin tokens desconocidos. Trabaja a nivel de frase completa, lo que permite desambiguar romanizaciones ambiguas por contexto, y se ha entrenado tanto con texto informal de chat como con texto tipo Wikipedia. Incluye un modo opcional "keep-English" que deja las palabras inglesas en alfabeto latino dentro de la salida en escritura nativa.

Su relevancia práctica está en que ofrece una alternativa neurálgica a los transliteradores palabra por palabra (como IndicXlit de AI4Bharat) con una tasa de error de caracteres claramente inferior, y con un tamaño lo bastante pequeño como para ejecutarse en CPU o en el navegador vía ONNX/transformers.js. El repositorio ocupa 10,5 GB e incluye pesos PyTorch en safetensors y exportaciones ONNX en fp32 e int8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (ByT5, operación sobre bytes) |
| Parametros totales | 299.637.760 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada por frase; se recomienda `max_new_tokens` ≈ 4× la longitud en caracteres de la entrada) |
| Tipos de cuantizacion | fp32 y int8 dinámico por canal (exportaciones ONNX); pesos PyTorch en bf16 según la model card |
| Idiomas soportados | hi, bn, ta, te, mr, gu, kn, ml, pa, ur, sd, si (cada uno con modo `+en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |

## Arquitectura y entrenamiento

El modelo parte de ByT5-small, una variante de T5 que tokeniza a nivel de byte en lugar de usar un vocabulario de subpalabras. Esto implica que la entrada se codifica como bytes UTF-8 desplazados (cada byte + 3, con `</s>` = 1), lo que elimina por completo el problema de tokens fuera de vocabulario y permite representar cualquier romanización, incluidas mezclas de inglés y lenguas índicas. La arquitectura es un encoder-decoder estándar de tipo transformer, con alrededor de 300M de parámetros totales.

El entrenamiento se realizó mediante fine-tuning supervisado sobre pares romanizado → escritura nativa, con una mezcla de texto informal de chat y texto enciclopédico tipo Wikipedia. La model card no detalla el número exacto de tokens de entrenamiento ni la composición precisa del dataset, ni menciona fases de RLHF o DPO; se trata, por tanto, de un ajuste supervisado. La innovación destacable no está en la arquitectura sino en el enfoque: transliteración a nivel de frase completa (no palabra por palabra) para aprovechar el contexto en romanizaciones ambiguas, más un modo opcional que preserva las palabras inglesas en latín. La model card reporta además una comparación entre versiones (v0, v1, v2) con mejoras incrementales de CER.

## Capacidades

- Transliteración de frase completa de texto romanizado a escritura nativa en 12 lenguas del sur de Asia.
- Modo "keep-English": con el prefijo `<código>+en:` conserva las palabras inglesas en alfabeto latino dentro de la salida nativa.
- Manejo de code-mixing hindi-inglés y de otras mezclas lengua local + inglés, habituales en el chat indio.
- Procesamiento a nivel de bytes: no hay tokens desconocidos ni fallos por caracteres raros o emojis en la entrada.
- Detección de lengua no integrada: se recomienda usar el modelo complementario altslate/indic-chat-lid-small y pasar la etiqueta antes del guion.
- Ejecución en navegador y en CPU mediante exportaciones ONNX (onnxruntime y transformers.js).
- No es un modelo de chat ni de razonamiento: no soporta tool calling, agentes ni generación libre de texto; su tarea es la transliteración.

## Casos de uso

- Normalización de mensajes de usuario en aplicaciones de mensajería: convertir el texto romanizado que llega de chats informales a escritura nativa antes de pasarlo a un motor de búsqueda o a un sistema de moderación que espera la escritura estándar.
- Teclados y métodos de entrada (input methods): integrado en un teclado móvil, permite que el usuario escriba en latín y obtenga la salida en su escritura nativa, aprovechando que el modelo corre en el dispositivo vía ONNX int8.
- Preparación de datos para NLP en lenguas índicas: normalizar corpus de redes sociales romanizados a escritura nativa para alimentar modelos de análisis de sentimiento, clasificación o traducción que solo trabajan con la escritura estándar.
- Accesibilidad y lectura: convertir mensajes romanizados a escritura nativa para usuarios que leen con fluidez su lengua pero no están familiarizados con las convenciones de romanización informal.
- Búsqueda y recuperación: indexar documentos en escritura nativa y transliterar las consultas romanizadas del usuario para mejorar el recall en motores de búsqueda internos.
- Preservación y publicación de contenido: transformar transcripciones de chat o entrevistas romanizadas a escritura nativa para publicaciones, subtítulos o archivos con formato estándar.
- Preprocesado en pipelines de traducción: si el sistema de traducción solo acepta escritura nativa, este modelo actúa como paso previo para consultas en hinglish u otras mezclas.

## Benchmarks y rendimiento

La model card reporta CER (character error rate, menor es mejor), promediado macro sobre lenguas. Test A: split de test de Dakshina, 100 frases por lengua (1.200), romanizaciones humanas de frases de Wikipedia. Test B: 696 mensajes de chat informal generados y romanizados por Qwen3.8-27B, con filtrado por acuerdo de GlotLID (contiene algo de ruido de referencia).

| Sistema | A (Dakshina) | B (chat) |
|---|---|---|
| Copia de la entrada (sin transliterar) | 1.004 | 0.964 |
| AI4Bharat IndicXlit (palabra a palabra, beam 4) | 0.097 | 0.160 |
| Versión anterior v0 | 0.070 | 0.123 |
| v1 | 0.063 | 0.117 |
| Este modelo (v2, greedy) | 0.057 | 0.116 |

CER por lengua (A / B), en negrita el mejor entre IndicXlit y este modelo:

| | bn | gu | hi | kn | ml | mr | pa | sd | si | ta | te | ur |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IndicXlit | .105 / .147 | .089 / .166 | .103 / .089 | **.048** / .144 | .064 / .163 | .078 / .138 | .158 / .212 | .198 / .243 | .090 / .195 | .060 / .176 | .049 / .116 | .117 / .128 |
| v0 | .091 / .106 | .041 / .107 | .062 / .039 | .074 / .124 | .087 / .171 | .079 / .123 | .065 / .120 | .092 / .173 | .079 / .166 | .058 / .162 | .057 / .119 | .054 / .065 |
| v1 | .070 / .097 | .039 / .106 | .054 / .033 | .097 / .119 | .069 / .153 | .068 / .111 | .058 / .113 | .082 / .172 | .071 / .158 | .053 / .170 | .051 / .111 | .045 / .060 |
| este modelo (v2) | no disponible en el extracto | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: el extracto de la model card se corta en la fila de v2 de la tabla por lengua; solo se dispone del agregado (0.057 en A, 0.116 en B). En ONNX, la model card indica que fp32 iguala a PyTorch (CER 0.053 frente a 0.052 en bf16 sobre 60 mensajes de chat, 97 % de salidas idénticas), mientras que int8 empeora (CER 0.070, 62 % de salidas idénticas).

## Requisitos de hardware

- VRAM estimada para inferencia: con 300M de parámetros, en bf16/fp32 ocupa del orden de 0,6-1,2 GB de pesos; la exportación ONNX int8 ronda los 300 MB en total (encoder y decoder).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona bien en RTX 3060/4060 y superiores. Para lotes grandes, A100 o H100 aportan margen pero no son necesarias.
- Cabe en GPU de consumo y también en CPU: el caso de uso declarado incluye ejecución local en el navegador con transformers.js y ONNX.
- Opciones de despliegue: transformers (PyTorch), onnxruntime, transformers.js; la model card etiqueta el modelo como compatible con text-generation-inference y endpoints, aunque su tarea real es seq2seq.
- Latencia y throughput: no disponibles como cifras publicadas; al ser un modelo de 300M y generar secuencias cortas (aprox. 4× la longitud de entrada en caracteres), la latencia esperada es baja, pero no hay mediciones en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | Contexto | CER (A / B) | Licencia |
|---|---|---|---|---|---|
| altslate/indic-chat-xlit-small (este) | 300M | ByT5, frase completa, 12 lenguas | por frase | 0.057 / 0.116 | Apache 2.0 |
| AI4Bharat IndicXlit | no disponible | palabra a palabra, beam 4, sin rescoring | por palabra | 0.097 / 0.160 | no disponible en la información |
| google/byt5-small (base) | 300M | ByT5 sin ajuste para transliteración | por frase | no aplica (no entrenado para la tarea) | Apache 2.0 |
| altslate/indic-chat-lid-small | no disponible | detección de lengua (complementario, no comparable en tarea) | no disponible | no aplica | no disponible |

## Limitaciones y advertencias

- El modo "keep-English" (`+en:`) es nuevo en esta versión y no tiene conjunto de test propio; su calidad no está medida de forma independiente.
- La exportación int8 pierde calidad de forma apreciable (CER 0.070 frente a 0.053 en fp32 sobre el conjunto de 60 mensajes); para producción con requisitos de calidad conviene usar fp32.
- El conjunto de test B (chat) contiene ruido de referencia porque las romanizaciones fueron generadas por otro modelo; los números de B deben leerse como comparación, no como medida absoluta.
- El modelo a veces escribe la forma estándar en lugar de la grafía exacta del chat (por ejemplo, "pe" convertido a पर), y puede cometer errores de desambiguación como interpretar "pore" como "leer" en lugar de "después" en bengalí.
- No es un modelo generativo ni conversacional: no soporta tool calling, agentes ni razonamiento multi-paso; usarlo fuera de la transliteración dará resultados pobres.
- Requiere indicar el código de lengua en la entrada; la detección automática no está integrada y depende de un modelo separado.
- La model card no documenta sesgos específicos por lengua ni evaluación de robustez ante ruido, abreviaturas extremas o errores ortográficos graves.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base google/byt5-small y de los datos de entrenamiento (Dakshina y datos sintéticos) si se redistribuye.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/indic-chat-xlit-small
- Space de demostración: https://huggingface.co/spaces/altslate/indic-chat-xlit
- Modelo de detección de lengua complementario: https://huggingface.co/altslate/indic-chat-lid-small
- Modelo base: https://huggingface.co/google/byt5-small
- Repositorio de IndicXlit (AI4Bharat): https://github.com/AI4Bharat/IndicXlit
