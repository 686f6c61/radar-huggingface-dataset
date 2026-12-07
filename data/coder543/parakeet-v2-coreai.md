# coder543/parakeet-v2-coreai

## Resumen

Parakeet v2 Core AI es una conversión del modelo de reconocimiento automático del habla (ASR) Parakeet TDT 0.6B V2 de NVIDIA, empaquetada por el usuario coder543 para su ejecución en el runtime Core AI de Apple sobre silicio de la serie M y chips A de iPhone. No se trata de un modelo nuevo entrenado desde cero, sino de una reexportación de pesos y configuración de ejecución que traduce la arquitectura original a grafos estáticos ejecutables en la Neural Engine (ANE) de Apple, con dos variantes de compromiso velocidad/contexto (`fast` y `quality`).

El modelo base es un sistema ASR de tipo Token-and-Duration Transducer (TDT) con aproximadamente 0,6 mil millones de parámetros, diseñado para transcripción en inglés con marcas de tiempo nativas a nivel de token y palabra. La conversión cuantiza el codificador a W8A16 (pesos de 8 bits, activaciones de 16 bits) reteniendo en FP16 algunas proyecciones sensibles, y ofrece dos perfiles: uno orientado a baja latencia con chunks fijos de 15 segundos, y otro orientado a precisión con chunks de hasta 240 segundos y atención relativa sinusoidal compartida entre formas de 576 y 3.008 posiciones.

Su relevancia actual reside en que demuestra que un modelo ASR de tamaño medio puede ejecutarse íntegramente en la Neural Engine de dispositivos Apple con velocidades superiores a 100× en tiempo real y sin uso de GPU, lo que habilita transcripción local, privada y de bajo consumo en portátiles y teléfonos. La ficha se basa únicamente en la información publicada en el repositorio de Hugging Face; los datos no presentes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Token-and-Duration Transducer (TDT) sobre encoder conformer con atención relativa; conversión a grafos Core AI para ANE |
| Parametros totales | 0,6 mil millones (según el modelo base nvidia/parakeet-tdt-0.6b-v2) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | Chunks fijos: 15 s por chunk en `fast`; 240 s por chunk en `quality` (formas de encoder de 576 y 3.008 posiciones, equivalentes a 45 s y 4 min) |
| Tipos de cuantizacion | W8A16 en el codificador con proyecciones sensibles en FP16; decodificador FP16 en ANE (`fast`) o FP32 en CPU (`quality`) |
| Idiomas soportados | Inglés (el modelo base está orientado a inglés; el repositorio no declara lista de idiomas) |
| Licencia | CC-BY-4.0 (heredada del modelo base) |
| Formato de pesos | Grafos Core AI con pesos compartidos entre funciones estáticas; metadatos y sidecars JSON (`metadata.json`, `runtime.json`); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es un transductor TDT, una variante de RNN-Transducer en la que el predictor emite conjuntamente tokens y duraciones (0, 1, 2, 3 o 4 frames por paso), lo que reduce el número de pasos de decodificación y produce alineaciones temporales nativas. El codificador es de tipo conformer con atención relativa; la conversión `fast` usa atención relativa de Fourier finita, mientras que `quality` emplea atención relativa sinusoidal completa y comparte pesos entre las formas de 576 y 3.008 posiciones de encoder. El submuestreo convolucional se implementa de forma exacta y por teselas en la variante `quality`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO; esos detalles corresponden a la model card de NVIDIA y no se reproducen en este repositorio. La innovación técnica de esta conversión es la reescritura de la atención y del submuestreo como grafos estáticos compatibles con ANE, el batching del decodificador (hasta 128 chunks independientes en `fast`, hasta 4 en `quality`) y la gestión de estado recurrente independiente por chunk. El vocabulario consta de 1.024 tokens no vacíos, ID de blank 1.024, duraciones 0/1/2/3/4 y un máximo de diez símbolos por frame, con paso de frame de 80 ms.

## Capacidades

- Transcripción de voz a texto en inglés con marcas de tiempo nativas a nivel de token y palabra, derivadas de los frames de emisión TDT y las duraciones predichas (no es alineación forzada).
- Procesamiento de audio largo mediante chunking: 74 chunks en `fast` para una grabación de 18 min 15 s, o 5 chunks en `quality` para la misma grabación.
- Dos perfiles de ejecución: `fast` prioriza latencia y throughput; `quality` prioriza precisión con contexto más largo por chunk.
- Ejecución íntegra en Neural Engine (ANE) para el codificador, con decodificador en ANE (`fast`) o CPU (`quality`); sin intervalos de GPU en las trazas registradas.
- Procesamiento por lotes de chunks independientes (hasta 128 en `fast`, hasta 4 en `quality`).
- No se declaran capacidades de tool calling, function calling, razonamiento multi-paso, visión, audio generativo ni modo thinking.
- Capacidades multilingües: no disponibles; el modelo base está orientado a inglés.

## Casos de uso

- Transcripción local en macOS: integrar el bundle `fast` en una aplicación de escritorio para dictado o notas de voz, aprovechando los 133× en tiempo real medidos en un M3 MacBook Air y la ejecución sin GPU.
- Actas de reuniones largas: usar el bundle `quality` con chunks de 240 segundos para transcribir grabaciones de hasta 18 minutos en 6,3 segundos en Mac, con marcas de tiempo por palabra para indexar el contenido.
- Subtitulado y alineación temporal: emplear las marcas de tiempo nativas (paso de 80 ms) para generar subtítulos sincronizados en pipelines de vídeo, sin necesidad de un alineador forzado adicional.
- Aplicaciones iOS de accesibilidad: desplegar el bundle `fast` en iPhone 15 Pro Max, donde transcribe 18 minutos en 2,4 segundos, para transcripción en vivo o post-proceso de grabaciones sin salir del dispositivo.
- Procesamiento por lotes en servidores Apple: encolar múltiples audios cortos y aprovechar el batching de hasta 128 chunks del decodificador `fast` para maximizar el throughput en una flota de Mac con silicio Apple.
- Archivado y búsqueda de audio corporativo: transcribir grandes volúmenes de grabaciones en local para cumplir requisitos de privacidad, dado que el modelo no requiere enviar audio a servicios externos.
- Investigación en ASR eficiente: usar la conversión como referencia para estudiar cuantización W8A16 y colocación de operadores en ANE, comparando los resultados con la fuente FP32.

## Benchmarks y rendimiento

Rendimiento medido en M3 MacBook Air (16 GB), macOS 27 build 26A428, sobre el discurso «We choose to go to the Moon» de JFK (extracto de 20 s y grabación completa de 18 min 15 s), con frontend, codificador y decodificación incluidos:

| Bundle | Audio | Transcripcion | Audio / tiempo transcurrido |
|---|---:|---:|---:|
| fast | 20 s | 0,150 s | 133,4× |
| fast | 18 min 15 s | 1,876 s | 584,0× |
| quality | 20 s | 0,153 s | 130,9× |
| quality | 18 min 15 s | 6,257 s | 175,0× |

Rendimiento medido en iPhone 15 Pro Max, iOS 27 build 24A437, runtime Release, incluyendo lectura y conversión de WAV, planificación de chunks, frontend, codificador, decodificación y entrega de salida:

| Bundle | Audio | Transcripcion | Audio / tiempo transcurrido |
|---|---:|---:|---:|
| fast | 20 s | 0,166 s | 120,7× |
| fast | 18 min 15 s | 2,418 s | 453,0× |
| quality | 20 s | 0,171 s | 117,3× |
| quality | 18 min 15 s | 7,189 s | 152,4× |

WER normalizado al estilo Whisper sobre la referencia de la grabación larga:

| Bundle / referencia | Errores de palabra | WER |
|---|---:|---:|
| fast | 79/2220 | 3,56% |
| quality | 45/2220 | 2,03% |
| Fuente FP32, mismos cortes de 4 min que quality | 46/2220 | 2,07% |

Con la normalización más simple del benchmark, `quality` obtiene 54/2219 (2,43%) y la fuente correspondiente 53/2219 (2,39%). En iPhone, `quality` sobre la grabación completa obtiene 46/2220 errores (2,07% WER normalizado Whisper). El autor advierte que se trata de una única grabación en inglés y no de un ranking general de precisión. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, LibriSpeech) en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: silicio Apple físico (Mac con chip M o iPhone) sobre macOS 27 o iOS 27; no se contempla ejecución en GPU NVIDIA ni en CPU x86.
- Memoria: pico muestreado de cliente más memoria neuronal atribuida de aproximadamente 1,07 GB en la traza de `quality`; no se especifica el pico de `fast`.
- Preparación y especialización: 47,7 s observados en iPhone para `fast` con especialización y 0,115 s con caché; en `quality`, 446,9 s para el codificador y 41,4 s para el submuestreo en cargas separadas, frente a 0,063 s con caché.
- Despliegue: runtime Core AI específico del modelo; no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Throughput: entre 117× y 584× en tiempo real según bundle y dispositivo; latencia de 0,150 a 0,171 s para 20 segundos de audio.
- No cabe en GPU de consumo convencionales porque no existen pesos en formatos estándar (safetensors/GGUF) en este repositorio; la ejecución está ligada a ANE.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Parakeet v2 Core AI (esta ficha) | 0,6 B | 15 s (`fast`) / 240 s (`quality`) | Conversión ANE para Apple | CC-BY-4.0 | Hugging Face, solo Apple |
| nvidia/parakeet-tdt-0.6b-v2 | 0,6 B | no disponible en esta ficha | Modelo ASR original de NVIDIA | CC-BY-4.0 | Hugging Face |
| Whisper large-v3 | no disponible en esta ficha | no disponible en esta ficha | ASR encoder-decoder multilingüe | no disponible en esta ficha | Amplia |
| Whisper small | no disponible en esta ficha | no disponible en esta ficha | ASR encoder-decoder | no disponible en esta ficha | Amplia |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; los datos de WER y velocidad solo permiten comparar `fast` frente a `quality` y frente a la fuente FP32 del mismo modelo.

## Limitaciones y advertencias

- La conversión no está avalada por NVIDIA; es un trabajo de terceros y cualquier problema de precisión debe atribuirse a la conversión, no al modelo original.
- Solo funciona con silicio Apple físico y versiones concretas de macOS/iOS (27); no hay soporte para otros aceleradores.
- El modelo base está orientado a inglés; no se declara soporte multilingüe y los benchmarks se limitan a una única grabación en inglés.
- El WER de `fast` (3,56%) es notablemente superior al de `quality` (2,03%); la elección de bundle afecta a la precisión, no solo a la velocidad.
- La cuantización W8A16 y el orden de las operaciones en coma flotante pueden alterar decisiones de token; el autor lo reconoce explícitamente.
- La precisión de los límites de palabra no se ha medido con evaluación humana; las marcas de tiempo son nativas, no alineación forzada verificada.
- El estado recurrente es independiente entre chunks, lo que puede introducir discontinuidades en los límites de chunk en audios largos.
- Los tiempos de preparación con especialización pueden ser elevados (hasta 446,9 s en iPhone para el codificador de `quality`) y dependen de la caché del driver, cuyo comportamiento no está caracterizado.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es necesario conservar los avisos de licencia y NOTICE del repositorio.
- Riesgo de alucinación inherente a los modelos ASR: no se documentan tasas de inserción de texto en silencios o ruido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/coder543/parakeet-v2-coreai
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Commit de referencia del modelo base: ae9ad07059c7c739ffaf932226a8fe64ae2620b0 (citado en la model card)
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código ni demos adicionales.
