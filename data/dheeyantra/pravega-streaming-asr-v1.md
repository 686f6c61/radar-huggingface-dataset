# dheeyantra/pravega-streaming-asr-v1

## Resumen

Pravega Streaming ASR v1 es un modelo de reconocimiento automático del habla (ASR) de tipo Zipformer transducer desarrollado por DheeYantra Research Labs. Su rasgo diferencial es que combina decodificación en streaming (el texto aparece en bloques de 320 ms mientras se habla) y decodificación con contexto completo usando exactamente los mismos pesos, gracias a un encoder chunk-causal. Cubre 32 idiomas, 18 de ellos indios, con salida en el alfabeto propio de cada idioma.

Con 297,6 millones de parámetros, un vocabulario SentencePiece unigram de 20.000 piezas compartido entre todos los idiomas y un tamaño de repositorio de 1,2 GB, el modelo está pensado para despliegue en producción con requisitos modestos: el autor reporta unos 700× tiempo real en batch sobre una RTX 4090 y unos 55 ms de cómputo por bloque de 320 ms en un flujo en vivo. Se distribuye como paquete PyTorch autocontenido, sin dependencias de k2, icefall ni Kaldi en inferencia.

Su relevancia actual radica en la cobertura amplia de idiomas indios (incluidos idiomas de bajos recursos como cachemir, konkani, maithili, manipuri y sánscrito) con licencia CC-BY-4.0, lo que facilita su uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 transducer (encoder chunk-causal + decoder transducer sin estado + joiner) |
| Parametros totales | 297.621.798 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Contexto izquierdo de 1,28 s en modo streaming (bloques de 320 ms); contexto completo en modo full |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 32: as, bn, gu, hi, kn, ks, kok, mai, ml, mni, mr, ne, or, pa, sa, ta, te, ur, en, de, fr, es, pt, it, ru, ja, zh, ar, ms, th, id, vi |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (model.safetensors), config.json y bpe.model |

## Arquitectura y entrenamiento

El modelo es un transducer extremo a extremo con encoder Zipformer2 de 6 stacks y dimensiones entre 256 y 1024, decoder transducer sin estado con contexto de 2 tokens y joiner. El encoder es chunk-causal, lo que permite que un único conjunto de pesos sirva tanto para decodificación en streaming (con 320 ms de bloque y 1,28 s de contexto izquierdo) como para decodificación con contexto completo, que resulta más precisa. La condicionamiento de idioma se realiza mediante un token de idioma como primer contexto del decoder, de modo que el modelo no tiene que detectar el idioma: el llamador lo indica explícitamente.

El vocabulario es un único modelo SentencePiece unigram de 20.000 piezas compartido por los 32 idiomas y sus distintos alfabetos. Se entrenó con aproximadamente 16.200 horas de datos procedentes de corpus públicos, muestreando cada idioma con el mismo número de horas por época (unas 507 h), de forma que los 18 idiomas indios concentran más de la mitad de la señal de entrenamiento. El entrenamiento se realizó en una única RTX 4090 y el checkpoint publicado es la media móvil de los pesos de las dos últimas épocas (pasos 27.000–40.400), seleccionada sobre validación. En decodificación se aplica una restricción de alfabeto: cada idioma solo puede emitir su propio alfabeto más latino, lo que garantiza salida con ortografía correcta y soporta habla con mezcla de códigos (code-mixed).

## Capacidades

- Reconocimiento automático del habla en 32 idiomas, con 18 idiomas indios y 14 adicionales (inglés, alemán, francés, español, portugués, italiano, ruso, japonés, chino, árabe, malayo, tailandés, indonesio y vietnamita).
- Decodificación en streaming con salida parcial cada 320 ms y decodificación con contexto completo sobre audio ya grabado, usando los mismos pesos.
- Salida en el alfabeto correcto de cada idioma (por ejemplo, hindi en devanagari, inglés en latino) más latino para habla con mezcla de códigos.
- Condicionamiento explícito de idioma mediante token de idioma; no realiza detección automática de idioma.
- API Python con `Recognizer`, modo `transcribe` (full y streaming) y modo `stream` con `accept`/`finish` para audio en vivo.
- Demo web local con micrófono en vivo, grabación y subida de ficheros, con opción de CPU o GPU.
- No dispone de capacidades de visión, audio aparte de ASR, tool calling ni razonamiento multi-paso: es un modelo puramente de transcripción.

## Casos de uso

- Subtitulado y transcripción en vivo de reuniones o clases: el modo streaming entrega texto parcial cada 320 ms con 1,28 s de contexto izquierdo, lo que permite mostrar subtítulos casi en tiempo real en videoconferencias y webinars.
- Atención al cliente telefónica en India: al cubrir 18 idiomas indios con salida en alfabeto nativo, permite transcribir llamadas en hindi, tamil, bengala, maratí o urdu y alimentar sistemas de análisis de calidad o búsqueda sobre las transcripciones.
- Transcripción de archivos de audio de forma batch: el modo full-context sobre una RTX 4090 decodifica aproximadamente 700× tiempo real, adecuado para procesar grandes volúmenes de grabaciones (podcasts, archivos de radio, entrevistas) con CER agregado del 11,4 % sobre el conjunto de evaluación.
- Asistentes de voz para dispositivos con recursos limitados: con 298 M de parámetros y opción de ejecución en CPU, el modelo puede integrarse en aplicaciones de dictado o asistentes locales sin depender de la nube.
- Accesibilidad y documentación para idiomas de bajos recursos: incluye cachemir, konkani, maithili, manipuri y sánscrito, lo que permite transcribir contenido en idiomas con poca oferta de ASR comercial.
- Análisis de habla con mezcla de códigos (hinglish, spanglish y similares): la restricción de alfabeto a idioma propio más latino permite transcribir correctamente enunciados que alternan entre idioma indio e inglés.
- Generación de datos para entrenamiento de modelos de lenguaje: transcripciones masivas en 32 idiomas con marcas de tiempo por bloque para construir corpus de texto o pares audio-texto.

## Benchmarks y rendimiento

CER (%) con decodificación greedy y sin modelo de lenguaje. *Full* = contexto completo; *streaming* = bloques de 320 ms con 1,28 s de contexto izquierdo. Sobre 596 horas y 347.000 enunciados de test, el CER agregado es 11,4 % en full y 13,9 % en streaming.

**FLEURS (test), CER %**

| | as | bn | gu | hi | kn | ml | mr | ne | or | pa | ta | te | ur |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| full | 8,6 | 7,3 | 7,6 | 8,6 | 7,7 | 7,1 | 8,4 | 10,2 | 8,1 | 10,1 | 11,9 | 10,1 | 8,7 |
| streaming | 10,2 | 8,7 | 9,1 | 10,0 | 9,6 | 7,9 | 10,1 | 12,2 | 9,8 | 12,2 | 13,5 | 11,4 | 10,1 |

| | en | de | fr | es | pt | it | ru | ar | ms | id | th | vi | ja | zh |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| full | 12,5 | 7,2 | 10,4 | 5,6 | 6,8 | 5,0 | 10,6 | 17,3 | 6,5 | 7,1 | 14,9 | 13,0 | 19,0 | 27,5 |
| streaming | 16,3 | 9,5 | 13,3 | 7,9 | 8,5 | 6,1 | 12,1 | 19,8 | 9,9 | 10,8 | 21,4 | 17,3 | 24,2 | 29,8 |

**Otros benchmarks (full / streaming)**

| Conjunto de test | CER | WER |
|---|---|---|
| LibriSpeech test-clean (en) | 3,3 / 4,1 | 8,7 / 10,5 |
| LibriSpeech test-other (en) | 7,6 / 9,8 | 16,7 / 20,6 |
| AISHELL-1 test (zh) | 13,7 / 14,7 | – |
| MLS test (es / it / pt), contexto completo | 3,1 / 3,4 / 4,8 | 11,2 / 16,8 / 15,7 |
| Common Voice 17 test (bn / mr / ta / ur), contexto completo | 6,4 / 5,6 / 6,7 / 8,8 | – |
| SPRING-INX test, 10 idiomas indios (conversacional), contexto completo | 15–26 | – |
| Golos crowd (ru) | 7,6 / 9,9 | – |

Nota del autor: el WER se calcula de forma estricta (minúsculas, sin puntuación, sin normalización de números ni abreviaturas); en idiomas indios aglutinantes un sufijo erróneo penaliza una palabra completa, por lo que el CER es la métrica principal.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 297,6 M de parámetros en fp32 serían unos 1,2 GB de pesos, y en fp16/bf16 aproximadamente 0,6 GB más overhead de activaciones.
- GPU recomendada: el autor reporta entrenamiento y evaluación en una única RTX 4090, con unos 700× tiempo real en batch y unos 55 ms de cómputo por bloque de 320 ms en un flujo en vivo.
- Cabe en GPU de consumo: sí, el modelo está diseñado para ejecutarse en una RTX 4090 y, por su tamaño, también en GPUs de gama media con suficiente VRAM; la demo admite `--device cpu` si no hay GPU.
- Opciones de despliegue: paquete PyTorch autocontenido (`pravega_asr`), servidor de demo (`demo/server.py` con interfaz en el puerto 7860) y ejecución directa desde Python con `Recognizer`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 55 ms de cómputo por bloque de 320 ms en streaming sobre RTX 4090; 700× tiempo real en batch. No se reportan cifras para CPU.

## Comparativa con modelos similares

No se han publicado comparativas directas con otros modelos en la información disponible. Como referencia cualitativa de la categoría, el modelo se posiciona frente a otros ASR multilingües de tamaño similar (por ejemplo, Whisper small/medium de OpenAI, aproximadamente 244 M y 769 M de parámetros respectivamente), pero no hay datos de benchmarks cruzados en la información proporcionada para establecer una comparación numérica. Tampoco se dispone de datos de otros modelos Zipformer multilingües de icefall para comparar. Por tanto, la comparativa cuantitativa se indica como no disponible.

## Limitaciones y advertencias

- El modelo no detecta el idioma: el llamador debe pasar el código de idioma correcto; un código erróneo degradará la transcripción.
- La restricción de alfabeto por idioma más latino puede limitar la transcripción de préstamos o nombres en alfabetos distintos al del idioma seleccionado.
- Riesgo de alucinación en audio ruidoso, con música o con silencios largos, propio de los transducers sin modelo de lenguaje externo; no se reportan mecanismos de detección de voz o filtrado.
- Los resultados en streaming son sistemáticamente peores que en full-context (CER agregado 13,9 % frente a 11,4 %), con degradaciones notables en chino (29,8 % frente a 27,5 %), tailandés (21,4 % frente a 14,9 %) y japonés (24,2 % frente a 19,0 %).
- Idiomas con CER alto en FLEURS: chino (27,5 % full), japonés (19,0 %) y árabe (17,3 %), lo que exige revisión humana en aplicaciones sensibles.
- No hay datos publicados de sesgos por acento, género o variedad dialectal; el conjunto de entrenamiento son corpus públicos y el modelo puede heredar sus sesgos.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es necesario citar al autor y mantener el aviso de licencia.
- El modelo se publicó con 0 descargas y 0 likes en el momento de la consulta, sin historial de uso en producción que permita validar su robustez a largo plazo.
- No se especifican tipos de cuantización soportados ni rendimiento en CPU, lo que dificulta planificar despliegues en hardware sin GPU.

## Enlaces

- Hugging Face: https://huggingface.co/dheeyantra/pravega-streaming-asr-v1
- Resultados completos de benchmarks (referenciado en la model card): benchmark/RESULTS.md dentro del repositorio
- icefall (framework de entrenamiento): https://github.com/k2-fsa/icefall
- No se han encontrado otros enlaces (paper, blog, demo público) en la información disponible.
