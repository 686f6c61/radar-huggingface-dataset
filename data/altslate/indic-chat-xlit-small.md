# altslate/indic-chat-xlit-small

## Resumen

Indic Chat Transliteration (small) es un modelo de traducción inversa de transliteración desarrollado por altslate. Su función es convertir texto romanizado informal ("kal meeting cancel ho gayi") de vuelta a la escritura nativa ("कल मीटिंग कैंसल हो गई") para 12 lenguas del sur de Asia: hindi, bengalí, tamil, telugu, marathi, guyaratí, canarés, malayalam, panyabí, urdu, sindhi y cingalés. Resuelve un problema muy concreto de los teclados móviles y de los chats informales: millones de usuarios escriben en alfabeto latino aunque su lengua se escriba en otro sistema, y la conversión automática a escritura nativa es propensa a errores por la ambigüedad de la romanización.

El modelo es un ajuste fino de google/byt5-small, un transformer encoder-decoder que opera sobre bytes UTF-8 en lugar de tokens, por lo que no tiene vocabulario limitado y puede representar cualquier cadena de entrada. Cuenta con 299.637.760 parámetros y una ventana de contexto efectiva limitada por la arquitectura ByT5 (típicamente 1.024 bytes de entrada). Trabaja a nivel de frase completa, lo que le permite desambiguar grafías usando el contexto, y admite un modo opcional "keep-English" que conserva las palabras inglesas en alfabeto latino.

Su relevancia actual radica en que cubre un nicho poco atendido por los grandes modelos multilingües: la transliteración inversa de chat informal con mezcla de código (hinglish, tanglish, etc.) a nivel de frase, con un tamaño reducido que permite ejecución en navegador vía ONNX y transformers.js. El modelo se publicó en noviembre de 2026 con dos revisiones posteriores (v1 y v2) que mejoran progresivamente la tasa de error de caracteres.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (ByT5, operación sobre bytes) |
| Parámetros totales | 299.637.760 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; ByT5-small admite típicamente 1.024 bytes de entrada |
| Tipos de cuantización | fp32, int8 dinámico por canal (ONNX); bf16 en PyTorch |
| Idiomas soportados | hi, bn, ta, te, mr, gu, kn, ml, pa, ur, sd, si |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |

## Arquitectura y entrenamiento

El modelo parte de google/byt5-small, un transformer encoder-decoder que tokeniza la entrada como bytes UTF-8 (cada byte se mapea a un ID sumando 3, con `</s>` = 1). Esta decisión elimina el vocabulario cerrado y permite manejar cualquier mezcla de alfabetos sin tokens desconocidos. La entrada sigue el formato `<código de idioma>: <texto romanizado>`, y el modo opcional `<código>+en:` preserva las palabras inglesas en latín.

Los datos de entrenamiento combinan frases de estilo Wikipedia (procedentes de Dakshina) con mensajes de chat informal, según indica la model card. No se especifica el número exacto de tokens de entrenamiento ni si hubo RLHF o DPO. La model card menciona que el conjunto de test B se generó con Qwen3.8-27B (que no participó en los datos de entrenamiento) para crear pares nativo-romanizado, filtrados por acuerdo de idioma con GlotLID. La innovación principal es el enfoque a nivel de frase completa frente a la transliteración palabra por palabra de IndicXlit, lo que mejora la desambiguación de grafías ambiguas.

## Capacidades

- Transliteración inversa de texto romanizado a escritura nativa para 12 lenguas del sur de Asia.
- Procesamiento a nivel de frase completa, usando contexto para desambiguar romanizaciones ambiguas.
- Modo "keep-English" (`+en`) que conserva palabras inglesas en alfabeto latino dentro del texto nativo.
- Manejo de mezcla de código (code-mixing) típica de chats informales (hinglish, tanglish, etc.).
- Entrada y salida sobre bytes UTF-8, sin vocabulario cerrado ni tokens desconocidos.
- Ejecución en navegador mediante ONNX Runtime y transformers.js.
- Integración con la librería transformers (AutoModelForSeq2SeqLM, AutoTokenizer).
- Detección de idioma delegada a un modelo complementario (altslate/indic-chat-lid-small).
- No soporta tool calling, function calling ni razonamiento multi-paso; es un modelo especializado en una única tarea.

## Casos de uso

- Teclados móviles e input methods: el modelo convierte en tiempo real lo que el usuario escribe en alfabeto latino a la escritura nativa, mejorando la experiencia de usuarios que escriben hindi o tamil en romanización informal. Su tamaño de 300M permite ejecución local en dispositivos o en el navegador vía ONNX.
- Normalización de chats y moderación de contenido: plataformas que reciben mensajes en romanización pueden normalizar el texto a escritura nativa antes de aplicar filtros, búsqueda o análisis de sentimiento, aprovechando el procesamiento a nivel de frase para reducir ambigüedades.
- Accesibilidad y lectura en escritura nativa: usuarios que leen con dificultad la romanización pueden convertir mensajes recibidos a su escritura habitual, con el modo `+en` para mantener los términos ingleses técnicos o de marca.
- Preparación de datos para PLN: pipelines que necesitan texto en escritura nativa para entrenar modelos de análisis sintáctico, traducción automática o reconocimiento de entidades pueden usar el modelo para limpiar corpus de redes sociales romanizados.
- Búsqueda y recuperación de información multilingüe: indexar documentos en escritura nativa y permitir consultas en romanización informal, transliterando la consulta antes de buscar; el contexto de frase ayuda con nombres propios y préstamos.
- Transcripción de audio romanizado: sistemas de reconocimiento de voz que producen salidas en alfabeto latino para lenguas índicas pueden pasar la transcripción por este modelo para obtener la escritura nativa correcta.
- Localización de contenido generado por usuarios: foros y redes sociales pueden mostrar los mensajes en escritura nativa de forma automática, con la opción de preservar términos ingleses para no degradar la legibilidad técnica.

## Benchmarks y rendimiento

La model card reporta CER (character error rate) macro-promediado sobre dos conjuntos de test: Test A (Dakshina test, 100 frases por lengua, romanizaciones humanas de frases de Wikipedia) y Test B (696 mensajes de chat informal generados con Qwen3.8-27B y filtrados por GlotLID).

| Modelo | CER Test A (Dakshina) | CER Test B (chat) |
|---|---|---|
| Copia de la entrada (sin transliterar) | 1,004 | 0,964 |
| AI4Bharat IndicXlit (palabra por palabra, beam 4) | 0,097 | 0,160 |
| Versión anterior (v0, 20 nov) | 0,070 | 0,123 |
| v1 (21 nov) | 0,063 | 0,117 |
| Este modelo (v2, greedy) | 0,057 | 0,116 |

Resultados por lengua (CER A / B), en negrita el mejor entre IndicXlit y este modelo:

| | bn | gu | hi | kn | ml | mr | pa | sd | si | ta | te | ur |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IndicXlit | .105/.147 | .089/.166 | .103/.089 | **.048**/.144 | .064/.163 | .078/.138 | .158/.212 | .198/.243 | .090/.195 | .060/.176 | .049/.116 | .117/.128 |
| v0 | .091/.106 | .041/.107 | .062/.039 | .074/.124 | .087/.171 | .079/.123 | .065/.120 | .092/.173 | .079/.166 | .058/.162 | .057/.119 | .054/.065 |
| v1 | .070/.097 | .039/.106 | .054/.033 | .097/.119 | .069/.153 | .068/.111 | .058/.113 | .082/.172 | .071/.158 | .053/.170 | .051/.111 | .045/.060 |
| este modelo (v2) | no disponible en el fragmento | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card indica además que la versión ONNX fp32 iguala a PyTorch (CER 0,053 frente a 0,052 en bf16 sobre 60 mensajes de chat, con 97 % de salidas idénticas), mientras que int8 empeora el CER a 0,070 y solo el 62 % de salidas coinciden con PyTorch.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en fp32 (300M parámetros × 4 bytes) y unos 600 MB en bf16/fp16; la versión ONNX int8 ocupa alrededor de 300 MB en disco.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. El modelo cabe holgadamente en GPUs integradas y en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM; también en CPU con latencia aceptable para uso interactivo.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, transformers.js en navegador, text-generation-inference (según los tags del repo), y potencialmente llama.cpp si se convierte a GGUF (no se confirma en la model card).
- Latencia y throughput: no disponibles de forma explícita; el tamaño de 300M y la operación sobre bytes sugieren latencias de decenas de milisegundos por frase en GPU y de cientos de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | CER (Dakshina) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (v2) | 299,6M | no disponible (ByT5-small) | Frase completa, 12 lenguas | 0,057 | Apache 2.0 | Hugging Face |
| AI4Bharat IndicXlit | no disponible | palabra por palabra | Transliteración palabra a palabra | 0,097 | no disponible en la información | GitHub / Hugging Face |
| google/byt5-small (base) | 299,6M | no disponible | Texto a texto sobre bytes | no aplica (no entrenado para esta tarea) | Apache 2.0 | Hugging Face |
| altslate/indic-chat-lid-small | no disponible | no disponible | Detección de idioma complementaria | no aplica | no disponible en la información | Hugging Face |

## Limitaciones y advertencias

- El modo "keep-English" (`+en`) es nuevo en esta versión y no dispone de conjunto de test propio, según reconoce la model card; su calidad no está validada de forma independiente.
- El modelo comete errores típicos documentados: en bengalí, "pore" se interpreta como "más tarde" (পরে) en lugar de "leer" (পড়ে); en algunos casos escribe la forma estándar en lugar de la grafía exacta del chat.
- El Test B tiene ruido de referencia porque las romanizaciones de Qwen3.8-27B no siempre son fieles; los resultados deben leerse como comparación, no como medida absoluta.
- La cuantización int8 degrada la calidad de forma notable (CER 0,070 frente a 0,053 en fp32 sobre 60 mensajes); se recomienda fp32 si la calidad es prioritaria.
- El contexto está limitado por la arquitectura ByT5-small (típicamente 1.024 bytes); frases muy largas pueden truncarse.
- No soporta tool calling, agentes ni razonamiento multi-paso; es un modelo de tarea única.
- La detección de idioma no es nativa: requiere un modelo complementario (altslate/indic-chat-lid-small) o proporcionar el código de idioma manualmente.
- Riesgo de alucinación en la forma nativa cuando la romanización es muy ambigua o contiene errores ortográficos graves.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantías ni sesgos específicos por lengua o comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/indic-chat-xlit-small
- Demo en Spaces: https://huggingface.co/spaces/altslate/indic-chat-xlit
- Modelo base: https://huggingface.co/google/byt5-small
- Modelo de detección de idioma complementario: https://huggingface.co/altslate/indic-chat-lid-small
- Repositorio de AI4Bharat IndicXlit (comparativa): https://github.com/AI4Bharat/IndicXlit
