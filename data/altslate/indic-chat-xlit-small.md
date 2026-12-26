# altslate/indic-chat-xlit-small

## Resumen

Indic Chat XLit Small es un modelo seq2seq de 299,6 millones de parametros desarrollado por el usuario altslate, especializado en transliteracion inversa: convertir texto romanizado (por ejemplo, "kal meeting cancel ho gayi") de vuelta a su escritura nativa (कल मीटिंग कैंसल हो गई). Cubre 12 idiomas del sur de Asia (hindi, bengali, tamil, telugu, marathi, gujarati, kannada, malayo, punyabi, urdu, sindhi y cingales) y esta afinado a partir de google/byt5-small, un modelo basado en bytes que elimina el problema de vocabularios cerrados.

El modelo esta disenado para chat informal con code-mixing, incluyendo la opcion `+en` para preservar palabras inglesas en alfabeto latino. Se publica bajo licencia Apache 2.0, con pesos en safetensors y ONNX (fp32 e int8), y se integra en el ecosistema transformers, text-generation-inference y transformers.js. Su relevancia actual radica en resolver un caso de uso muy concreto en la India y la diaspora: la entrada de texto romanizado en aplicaciones de mensajeria y teclados, donde la transliteracion automatica de calidad sigue siendo un problema abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 encoder-decoder basado en bytes (ByT5-small) |
| Parametros totales | 299.637.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo basado en bytes, sin ventana declarada) |
| Tipos de cuantizacion | ONNX fp32 y ONNX int8 dinamico per-channel; compatibilidad con cuantizacion estandar de transformers |
| Idiomas soportados | hi, bn, ta, te, mr, gu, kn, ml, pa, ur, sd, si (cada uno tambien con variante `+en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX (encoder/decoder con y sin past, fusionados, fp32 e int8) |

## Arquitectura y entrenamiento

El modelo parte de google/byt5-small, un transformer encoder-decoder que opera a nivel de bytes UTF-8 (cada byte se desplaza con +3 y la secuencia se cierra con `</s>` = 1). Esto permite representar cualquier idioma y mezcla de scripts sin vocabulario y sin tokens fuera de vocabulario. El modelo base tiene 299,6 millones de parametros y fue afinado para la tarea concreta de transliteracion romanizado-a-nativo.

Segun la model card, el entrenamiento combina chat informal y texto de estilo Wikipedia, con 12 idiomas y la opcion de preservar palabras inglesas en latin. No se detallan en la informacion disponible el volumen de tokens, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF/DPO. El resultado se evalua con CER (character error rate) macro-promediado sobre dos conjuntos de test no usados en entrenamiento ni en seleccion de hiperparametros.

## Capacidades

- Transliteracion inversa de texto romanizado a escritura nativa para 12 idiomas del sur de Asia (hi, bn, ta, te, mr, gu, kn, ml, pa, ur, sd, si).
- Procesamiento a nivel de frase completa, lo que aprovecha el contexto para desambiguar ortografias romanizadas.
- Modo `+en` para mantener palabras inglesas en alfabeto latino (por ejemplo, `hi+en:` produce "कल meeting cancel हो गई").
- Manejo de code-mixing y chat informal (hinglish, roman-urdu y variantes similares).
- Entrada y salida sin vocabulario fijo gracias a la tokenizacion por bytes de ByT5.
- Compatibilidad con ONNX Runtime y transformers.js para ejecucion en navegador.
- Pipeline de inferencia en transformers (`AutoModelForSeq2SeqLM`) y text-generation-inference.
- No soporta tool calling, vision, audio ni razonamiento agéntico; es un modelo especializado en una unica tarea.

## Casos de uso

- Teclados e input methods en movil: convertir automaticamente lo que el usuario escribe en romanizado a la escritura nativa antes de enviar el mensaje, sin cerro vocabulario y sin dependencias de diccionarios.
- Atencion al cliente en India: normalizar mensajes romanizados (hinglish, roman-urdu) antes de pasarlos a un clasificador o a un modelo de LLM que opera mejor en escritura nativa.
- Moderacion de contenido: traduccion a escritura canonica para que los filtros basados en lexicos en hindi, urdu o tamil detecten terminos que de otro modo estarian escritos en latin.
- Pipeline de busqueda y recuperacion: indexar y consultar documentos en escritura nativa a partir de queries romanizadas de usuarios.
- Localizacion de UI y datos de entrenamiento: convertir anotaciones informales romanizadas a escritura nativa para construir datasets de calidad en idiomas poco representados.
- Mensajeria sin teclado nativo: usuarios de la diaspora que escriben en romanizado pero quieren que el destinatario reciba el mensaje en escritura nativa (por ejemplo, sindhi o cingales, con muy poca oferta de herramientas).
- Aplicaciones web en el navegador: gracias a los modelos ONNX y a transformers.js, la transliteracion puede ejecutarse en cliente sin enviar texto a un servidor.

## Benchmarks y rendimiento

Metrica: CER (character error rate) frente al texto nativo de referencia, macro-promediado por idioma. Test A = 100 frases por idioma del split test de Dakshina (1.200 frases, romanizacion humana de frases de Wikipedia). Test B = 696 mensajes de chat informal generados por Qwen3.8-27B (no usado en el entrenamiento del modelo) y filtrados con GlotLID.

| Sistema | Test A (Dakshina) | Test B (chat) |
|---|---|---|
| Copia de la entrada | 1.004 | 0.964 |
| AI4Bharat IndicXlit (palabra por palabra, beam 4) | 0.097 | 0.160 |
| Version anterior v0 (20 nov) | 0.070 | 0.123 |
| Version v1 (21 nov, ya no descargable) | 0.063 | 0.117 |
| **Este modelo (v2, greedy)** | **0.057** | **0.116** |

CER por idioma (Test A / Test B):

| Sistema | bn | gu | hi | kn | ml | mr | pa | sd | si | ta | te | ur |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IndicXlit | .105 / .147 | .089 / .166 | .103 / .089 | **.048** / .144 | .064 / .163 | .078 / .138 | .158 / .212 | .198 / .243 | .090 / .195 | .060 / .176 | .049 / .116 | .117 / .128 |
| Version anterior v0 | .091 / .106 | .041 / .107 | .062 / .039 | .074 / .124 | .087 / .171 | .079 / .123 | .065 / .120 | .092 / .173 | .079 / .166 | no disponible | no disponible | no disponible |

El autor no proporciona en la informacion disponible la tabla completa por idioma para la version actual (v2) ni datos de los idiomas restantes de la fila v0.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 299,6 millones de parametros (aproximadamente 1,2 GB en fp32 y unos 600 MB en bf16/fp16, mas overhead de activaciones). Cabe con holgura en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU moderna; funciona en RTX 3060, RTX 4090, A10, L4, A100 o H100 sin limitaciones de memoria. Para produccion de bajo coste, una T4 o incluso CPU es viable para lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 4 GB de VRAM; tambien en Apple Silicon y en CPU con cuantizacion ONNX int8 (unos 300 MB en total).
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, transformers.js (navegador), text-generation-inference; compatible con endpoints de Hugging Face.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. El autor aconseja fijar `max_new_tokens` a unas 4 veces la longitud en caracteres de la entrada, ya que las escrituras nativas ocupan de 2 a 3 bytes por caracter.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Contexto/frase | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Indic Chat XLit Small (este modelo) | 299,6 M | ByT5 a nivel de bytes, transliteracion frase completa | Contexto de frase completa | Apache 2.0 | Hugging Face (safetensors + ONNX) |
| AI4Bharat IndicXlit | no disponible | Transliteracion palabra por palabra para idiomas indios | Palabra individual | no disponible en la informacion | GitHub (AI4Bharat) |
| google/byt5-small | 300 M | ByT5 base, sin afinado especifico | Frase | Apache 2.0 | Hugging Face |

No se han identificado en la informacion proporcionada otros modelos comparables especializados en transliteracion inversa de romanizado a escritura nativa para los 12 idiomas cubiertos.

## Limitaciones y advertencias

- El modelo comete errores propios de la transliteracion: en la model card se citan casos como *pore* en bengali (que puede significar "despues" o "leer") y la sustitucion de formas de chat por formas estandar (por ejemplo, *pe* -> पर).
- El modo `+en` es nuevo en esta version y no tiene conjunto de test propio; su calidad no esta validada de forma independiente.
- El conjunto de test B tiene ruido de referencia: las romanizaciones generadas por Qwen3.8-27B no siempre son fieles, por lo que sus cifras deben leerse como comparativas.
- La cuantizacion ONNX int8 empeora la calidad: CER de 0,070 frente a 0,052 de PyTorch en bf16 sobre 60 mensajes, con solo el 62 % de salidas identicas. Para produccion con exigencia de calidad, usar fp32.
- En transformers.js no existe `tokenizer.json`: hay que codificar los bytes manualmente (byte UTF-8 + 3, con `</s>` = 1).
- No es un modelo generativo generalista: no soporta tool calling, razonamiento, vision ni agentes; solo transliteracion.
- La longitud de contexto no esta declarada; el comportamiento en frases muy largas no esta documentado.
- Licencia Apache 2.0: permite uso comercial con atribucion, sin restricciones adicionales conocidas.
- La revision `v1` fue eliminada del repositorio; solo estan disponibles `v0` y la version actual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/indic-chat-xlit-small
- Space de demostracion: https://huggingface.co/spaces/altslate/indic-chat-xlit
- Modelo de deteccion de idioma complementario: https://huggingface.co/altslate/indic-chat-lid-small
- Modelo base ByT5-small: https://huggingface.co/google/byt5-small
- Repositorio AI4Bharat IndicXlit: https://github.com/AI4Bharat/IndicXlit
