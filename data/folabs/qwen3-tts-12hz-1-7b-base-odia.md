# folabs/Qwen3-TTS-12Hz-1.7B-Base-Odia

## Resumen

Qwen3-TTS-12Hz-1.7B-Base-Odia es un modelo de síntesis de voz (text-to-speech) obtenido por ajuste fino (fine-tuning) del modelo base Qwen/Qwen3-TTS-12Hz-1.7B-Base, publicado por el usuario folabs. Su objetivo es dotar al modelo base de capacidad para hablar odia (oriya), un idioma que no estaba en el mapa de lenguas original de Qwen3-TTS. El ajuste añade el odia como nueva entrada en el mapa de lenguas del modelo, bajo el nombre `odia` y en la fila 2158 de control del códec, manteniendo intactas las diez lenguas originales del modelo base.

El modelo tiene 1.928.677.440 parámetros totales (aproximadamente 1,93 mil millones) y se distribuye en formato safetensors, con un tamaño de repositorio de 8,4 GB. Está pensado para generar voz en odia a partir de texto escrito en caracteres devanagari, con soporte de clonación de voz mediante audio de referencia. La ficha corresponde a la segunda versión del ajuste, que corrige los problemas de la primera versión (`v1`), en la que el ajuste degradaba el hindi y el inglés del modelo base.

Su relevancia radica en que demuestra un flujo de trabajo de extensión de lenguas sobre un modelo TTS multilingüe de código abierto con licencia Apache 2.0, y en que publica una evaluación detallada con métricas objetivas (clasificador de idioma, ASR y comparación de duración) frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de text-to-speech basado en Qwen3-TTS (arquitectura del modelo base Qwen/Qwen3-TTS-12Hz-1.7B-Base; detalles internos de capas no disponibles en la información proporcionada) |
| Parametros totales | 1.928.677.440 (aproximadamente 1,93 mil millones) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el ejemplo de uso emplea bfloat16) |
| Idiomas soportados | Odia (`odia`), hindi (`hi`), inglés (`en`); el modelo base conserva además sus diez lenguas originales |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | qwen-tts (probado con qwen-tts 0.1.1) |
| Pipeline | text-to-speech |
| Modelo base | Qwen/Qwen3-TTS-12Hz-1.7B-Base (relación: finetune) |
| Tamano del repositorio | 8,4 GB |
| Datasets de entrenamiento | ai4bharat/indicvoices_r, mythicinfinity/libritts_r |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del modelo Qwen3-TTS-12Hz-1.7B-Base, un sistema de síntesis de voz de 1,7 mil millones de parámetros con representación de audio a 12 Hz. El ajuste añade el odia como nueva entrada en el mapa de lenguas del modelo, denominada `odia`, en la fila 2158 de control del códec; las diez lenguas originales del modelo base conservan sus nombres y filas. El modelo se entrena sobre texto en odia transcrito a caracteres devanagari, que es la forma en que se alimenta al modelo, y requiere indicar explícitamente la lengua `odia` en la generación.

Los datos de entrenamiento provienen de IndicVoices-R Odia, con 59,2 horas de audio de 401 hablantes procedentes de los siete distritos que cubre el corpus (Khordha, Nayagarh, Kandhamal, Dhenkanal, Jajpur, Boudh y Bhadrak), combinados con datos de LibriTTS-R para hindi e inglés. En esta segunda versión, los ejemplos de hindi e inglés mezclados en el entrenamiento son la propia voz del modelo base (generada antes del entrenamiento) en lugar de grabaciones de personas, y constituyen el 30 % de los ejemplos frente al 15 % de la primera versión. Además, cada checkpoint se validó en hindi e inglés durante el entrenamiento. No se dispone de información sobre el número total de tokens de entrenamiento, la composición completa del dataset ni el uso de RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) en odia a partir de texto en caracteres devanagari.
- Clonación de voz mediante audio de referencia y su transcripción (`generate_voice_clone` con `ref_audio` y `ref_text`).
- Generación con embeddings de hablante predefinidos (voces de mujer y hombre en la evaluación).
- Soporte de las lenguas del modelo base (hindi e inglés evaluados explícitamente; el modelo base conserva sus diez lenguas originales).
- Control explícito de la lengua de salida mediante el parámetro `language` (`odia`, `english`, etc.).
- Modo no streaming obligatorio para odia (`non_streaming_mode=True`), ya que el odia necesita más tokens de texto por segundo de habla de los que aporta la alimentación en streaming.
- No se mencionan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada más allá de la clonación de voz.

## Casos de uso

- Audiolibros y lectura de noticias en odia: el modelo puede narrar texto en odia escrito en devanagari, con la salvedad de que en frases de estilo informativo o de lectura misread más palabras que las personas, especialmente nombres propios y préstamos del inglés.
- Clonación de voz con consentimiento: a partir de unos segundos de audio de referencia y su transcripción, se puede generar voz en odia con el timbre de un hablante concreto; es adecuado para doblaje o locuciones personalizadas siempre que el propietario de la voz lo autorice.
- Accesibilidad y lectura en voz alta: integración en aplicaciones de lectura de pantalla o asistentes para usuarios de odia, aprovechando que el modelo reconoce el odia como tal en el 98,0 % de los clips de prueba.
- Generación de contenido multilingüe hindi-inglés-odia: el modelo conserva el rendimiento del base en hindi (100 % de clips reconocidos como hindi, error de caracteres del 1,7 %) y mantiene el error de caracteres en inglés (0,9 %), aunque con peor acento inglés.
- Investigación en TTS de bajos recursos: sirve como referencia reproducible para extender un modelo TTS multilingüe a una lengua nueva mediante fine-tuning, con evaluación publicada y código de conversión de escritura (`odia_text.py`).
- Prototipado de voces para productos locales: útil para pruebas internas de locuciones en odia; no obstante, las voces de los contribuyentes del corpus no deben ofrecerse como voces de producto.
- Evaluación comparativa de sistemas TTS: el modelo publica métricas con clasificador de idioma y ASR que permiten comparar frente al modelo base y frente a grabaciones humanas.

## Benchmarks y rendimiento

Evaluación en odia: 100 frases del conjunto de test de FLEURS en odia (ninguna usada en entrenamiento), en tres voces (embedding de mujer, la misma mujer clonada desde un clip de 10 segundos y embedding de hombre), 300 clips por fila. Las palabras se puntúan con Omnilingual ASR 7B (decodificador LLM, con la lengua indicada); "oído como odia" proviene del clasificador de lengua VoxLingua107 ECAPA con una clase de odia añadida; "longitud" es la duración del clip frente a la grabación humana de la misma frase.

| Habla | Oído como odia | Error de caracteres | Error de palabras | Longitud | Nunca paró |
|---|---|---|---|---|---|
| Grabaciones de personas | 91,0 % | 6,0 % | 23,7 % | 1,00x | |
| Grabaciones de personas, por el códec del modelo | 82,0 % | 10,6 % | 33,2 % | | |
| Modelo base, letras devanagari | 1,3 % | 9,6 % | 43,3 % | 0,97x | 0,0 % |
| Este modelo, `odia` | 98,0 % | 16,5 % | 61,4 % | 1,05x | 0,0 % |
| Este modelo, sin lengua indicada | 15,0 % | 7,7 % | 40,6 % | 0,99x | 0,0 % |

El códec marca un techo: las grabaciones humanas codificadas y decodificadas por el códec del modelo ya obtienen un 10,6 % de error de caracteres bajo este juez, aunque suenan bien a un oyente nativo.

Lenguas del modelo base: 50 frases de FLEURS por lengua, en dos de las voces de odia.

| Medida | Modelo base | Este modelo | Grabaciones de personas |
|---|---|---|---|
| Hindi oído como hindi (sin lengua indicada) | 98,0 % | 100 % | 94,0 % |
| Error de caracteres en hindi | 3,0 % | 1,7 % | 4,1 % |
| Inglés oído como inglés (`english`) | 70,0 % | 47,0 % | 100 % |
| Error de caracteres en inglés | 0,9 % | 0,9 % | 2,5 % |

El error en hindi del modelo base varió entre dos ejecuciones de esta prueba hasta en la diferencia observada (1,0 % y 3,0 %), por lo que las filas de hindi deben leerse como sin cambios.

Cambios frente a la primera versión (`v1`), con la misma prueba:

| Medida | Primera versión (`v1`) | Esta versión |
|---|---|---|
| Odia oído como odia (`odia`) | 98,7 % | 98,0 % |
| Error de caracteres en odia (`odia`) | 14,4 % | 16,5 % |
| Error de caracteres en hindi | 6,6 % | 1,7 % |
| Error de caracteres en inglés | 1,7 % | 0,9 % |
| Inglés oído como inglés (`english`) | 36,0 % | 47,0 % |
| Letras devanagari sin lengua indicada, oídas como odia | 51,7 % | 15,0 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1,93 mil millones de parámetros en bfloat16 el peso del modelo ronda los 3,9 GB, a lo que hay que sumar el códec de audio y las cachés de activación (el repositorio ocupa 8,4 GB).
- GPU recomendadas: no se especifican en la información disponible; el ejemplo de la model card usa `device_map="cuda:0"` con `dtype=torch.bfloat16`.
- Encaje en GPU de consumo: no confirmado en la información proporcionada; por tamaño de parámetros es plausible en GPU de consumo con suficiente VRAM en bfloat16, pero no hay dato oficial.
- Opciones de despliegue: librería `qwen-tts` (probado con la versión 0.1.1); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; sí se indica que el modo streaming de texto no es compatible con odia y debe desactivarse (`non_streaming_mode=True`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| folabs/Qwen3-TTS-12Hz-1.7B-Base-Odia | 1,93 mil millones | No disponible | Odia, hindi, inglés (más las diez lenguas del base) | Apache 2.0 | Hugging Face, 48 descargas, 0 likes |
| Qwen/Qwen3-TTS-12Hz-1.7B-Base | 1,7 mil millones (según nombre) | No disponible | Diez lenguas originales; sin odia | Apache 2.0 (según el modelo derivado) | Hugging Face (modelo base) |
| Primera versión (`v1`) del ajuste | 1,93 mil millones | No disponible | Odia, hindi, inglés | Apache 2.0 | Tag `v1` en el mismo repositorio |

Frente al modelo base, este ajuste añade odia (98,0 % de clips oídos como odia frente a 1,3 % del base) a costa de un mayor error de caracteres en odia (16,5 % frente a 9,6 %) y de un peor acento inglés (47 % frente a 70 % oído como inglés). Frente a `v1`, sacrifica algo de precisión en odia (16,5 % frente a 14,4 % de error de caracteres) para recuperar el hindi y el inglés del modelo base. No se dispone de comparación con otros sistemas TTS en odia.

## Limitaciones y advertencias

- Fluidez en odia: un oyente nativo juzgó el acento bueno, pero el habla lenta, con algunas palabras entrecortadas o alargadas; en las frases de prueba los clips duran un 5 % más que las grabaciones humanas.
- Palabras: misread más palabras en odia que las personas en frases de lectura de estilo informativo, que contienen nombres propios y préstamos del inglés ausentes del habla conversacional de entrenamiento.
- Acento inglés: el inglés hablado con estas voces suena menos inglés que en el modelo base (47 % de clips oídos como inglés frente al 70 %).
- Sin streaming de texto: el odia necesita más tokens de texto por segundo de habla de los que aporta la alimentación en streaming; hay que usar `non_streaming_mode=True`.
- Formato de entrada obligatorio: el texto en odia debe escribirse en caracteres devanagari (la utilidad `odia_text.py` del repositorio hace la conversión) y debe indicarse la lengua `odia`; sin ella, el modelo lee las letras devanagari como hindi.
- Voces: el habla de entrenamiento proviene de contribuyentes de crowdsourcing; sus voces no deben ofrecerse como voces de producto y solo debe clonarse una voz con el consentimiento de su propietario.
- Licencia Apache 2.0: permite uso comercial, pero las restricciones anteriores sobre las voces de los contribuyentes siguen aplicando.
- Riesgo de alucinación y sesgos: no se documentan sesgos específicos ni tasas de alucinación en la información disponible; la evaluación se limita a 100 frases de FLEURS en odia y 50 por lengua en hindi e inglés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/folabs/Qwen3-TTS-12Hz-1.7B-Base-Odia
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Dataset IndicVoices-R: https://huggingface.co/datasets/ai4bharat/indicvoices_r
- Dataset LibriTTS-R (mythicinfinity): https://huggingface.co/datasets/mythicinfinity/libritts_r
