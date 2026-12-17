# BuilderHelm/Parakeet-CTC-110M-CoreML

## Resumen

Parakeet-CTC-110M-CoreML es la conversion a CoreML de la cabeza CTC del modelo hibrido Parakeet-TDT-CTC-110M de NVIDIA, manteniendo el encoder FastConformer compartido y descartando el decodificador TDT. Lo publica BuilderHelm, un proyecto centrado en audio on-device para el ecosistema Apple, y esta pensado para ejecucion local en Apple Silicon aprovechando el Neural Engine. El resultado es un paquete de 118 MB que transcribe audio en ingles y expone log-probabilidades cada 80 ms, lo que habilita keyword spotting, vocabulario personalizado y alineamiento temporal.

El modelo resuelve un problema concreto: llevar un ASR de calidad competitiva (2,95 % WER en LibriSpeech clean y 5,88 % en other) a macOS e iOS sin depender de la nube ni de GPUs dedicadas. Frente a otras conversiones CoreML del mismo modelo base, el autor reporta mejoras muy notables de velocidad y precision: 1.071x tiempo real en clips cortos y 998x en audio largo, con 8,25 % y 2,63 % de WER respectivamente, segun sus propias mediciones en un Apple M5.

Es relevante ahora porque el despliegue on-device de ASR en portatiles y moviles Apple se ha vuelto viable con el Neural Engine, y este tipo de conversiones permiten integrar transcripcion en tiempo real en aplicaciones nativas con latencias de ~11 ms por clip corto y un consumo de memoria de 208 MB en pico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + cabeza CTC; preprocesador log-mel |
| Parametros totales | ~110 M (heredados del modelo base NVIDIA) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio por ventanas; politica de audio largo en config.json) |
| Tipos de cuantizacion | Encoder en int8 (Neural Engine); preprocesador en float32 (CPU) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | CoreML (.mlpackage), con vocab.json y config.json |
| Tamano del paquete | 118 MB (preprocesador 5,7 MB, encoder 112,7 MB) |
| Vocabulario | 1.024 tokens (vocab.json) |
| Resolucion temporal de salida | log-probabilidades cada 80 ms |
| Libreria | coreml |
| Modelo base | nvidia/parakeet-tdt_ctc-110m |

## Arquitectura y entrenamiento

La arquitectura es la mitad CTC del modelo hibrido de NVIDIA: un encoder FastConformer (variante eficiente de Conformer con atencion por bloques y convoluciones depthwise) seguido de una cabeza CTC. En esta conversion CoreML, el encoder se cuantiza a int8 y se ejecuta en el Apple Neural Engine, mientras que el preprocesador de audio (log-mel spectrogram) corre en float32 sobre la CPU. El decodificador TDT del modelo original no se incluye; para transcripcion con TDT el autor remite a BuilderHelm/Parakeet-TDT-CTC-110M-CoreML. La decodificacion es greedy en una sola pasada, y la salida de log-probabilidades cada 80 ms permite reutilizar el modelo para tareas auxiliares como keyword spotting o alineamiento.

El entrenamiento no se ha realizado aqui: los pesos provienen del modelo base nvidia/parakeet-tdt_ctc-110m, entrenado por NVIDIA sobre un corpus que, segun los datasets declarados en la model card, incluye LibriSpeech, Fisher Corpus, Common Voice 8.0, National Singapore Corpus Part 1, VCTK, VoxPopuli, Europarl y Multilingual LibriSpeech (todos ellos en ingles o con porciones en ingles). No se dispone de informacion detallada sobre numero de tokens de entrenamiento, composicion exacta ni si hubo etapas de RLHF/DPO (no aplica habitualmente a ASR). La innovacion tecnica destacable de esta ficha es la propia conversion: cuantizacion int8 del encoder para el ANE, preprocesado en CPU y una politica de ventana para audio largo descrita en config.json.

## Capacidades

- Transcripcion automatica de voz (ASR) en ingles, con decodificacion greedy CTC en una sola pasada.
- Salida de log-probabilidades cada 80 ms, util para alineamiento temporal y para tareas derivadas.
- Keyword spotting (deteccion de palabras clave) usando las log-probabilidades del modelo.
- Vocabulario personalizado (custom vocabulary) mediante post-procesado sobre las log-probabilidades.
- Audio largo: el modelo incluye una politica de ventana y union de fragmentos (window join) documentada en config.json.
- Ejecucion on-device en Apple Silicon (Neural Engine) con latencias muy bajas.
- No soporta tool calling, agentes, ni razonamiento multi-paso: es un modelo puramente de reconocimiento de voz.
- Capacidades multilingues: no; solo ingles.

## Casos de uso

- Dictado en aplicaciones nativas de macOS/iOS: integrar el paquete CoreML en una app Swift permite transcripcion en tiempo real con latencias de ~11 ms por clip corto, sin salida a la nube y con memoria pico de 208 MB.
- Reuniones y notas de voz: la politica de audio largo y la velocidad de ~1.000x tiempo real permiten procesar grabaciones de decenas de minutos en segundos en un portatil Apple Silicon.
- Keyword spotting en asistentes locales: usar las log-probabilidades cada 80 ms para detectar palabras de activacion (con una tasa de falsos positivos controlada; el autor reporta 89,8 % de recall en Earnings22 a 1 falsa alarma por clip).
- Subtitulado y transcripcion offline de contenido en ingles: procesar ficheros de audio en lote en un Mac sin GPU dedicada, aprovechando el rendimiento reportado (998x en audio largo).
- Alineamiento y busqueda en archivos de audio: las log-probabilidades por token permiten localizar palabras concretas en grabaciones largas para indexacion o busqueda.
- Aplicaciones de accesibilidad: transcripcion en vivo en dispositivos Apple sin conexion, con consumo de memoria reducido y sin dependencias de red.
- Vocabulario de dominio personalizado: adaptar la salida CTC a jerga tecnica o nombres propios mediante un diccionario de sustitucion sobre las log-probabilidades, sin reentrenar.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por terceros), segun el model-index y la model card:

| Dataset | Metrica | Valor |
|---|---|---|
| LibriSpeech clean (test) | WER (CTC) | 2,95 % |
| LibriSpeech other (test) | WER (CTC) | 5,88 % |
| Earnings22 contextual subset (772 clips) | WER (CTC) | 17,62 % |

Rendimiento adicional reportado por el autor en Apple M5 con macOS 27.2 (mediana de 3 ejecuciones):

| Metrica | Valor |
|---|---|
| Keyword recall (Earnings22, 1 falsa alarma/clip) | 89,8 % |
| WER Common Voice | 8,25 % |
| WER audio largo | 2,63 % |
| RTFx clips cortos / audio largo | 1.071x / 998x tiempo real |
| Latencia por clip corto (mediana / p95) | 11,2 / 25,3 ms |
| Memoria pico clips cortos / audio largo | 208 / 109 MB |

Comparativa declarada por el autor frente a FluidInference/parakeet-ctc-110m-coreml en el mismo Mac:

| Carga | Este modelo (RTFx · WER) | FluidInference (RTFx · WER) | FluidInference, CPU mel (RTFx · WER) |
|---|---|---|---|
| Clips cortos (262 Common Voice) | 1.071x · 8,25 % | 96x · 94,86 % | 96x · 27,90 % |
| Audio largo (20 ficheros, 79 min) | 998x · 2,63 % | 123x · 96,93 % | 129x · 19,43 % |
| Audio largo held-out (18 ficheros, 27 min) | 1.023x · 6,70 % | 125x · 95,93 % | 126x · 31,89 % |

El autor indica que FluidInference devuelve texto vacio en 149 de los 262 clips cortos en ese Mac, y que ejecutar solo su paso mel en CPU recupera la mayoria.

## Requisitos de hardware

- Requiere Apple Silicon (probado en M5 y en iPhone 13); no funciona en Intel ni en GPUs NVIDIA.
- Sistema operativo: macOS 15+ (Sequoia o posterior) o iOS 18+ mediante BuilderHelmAudio.
- Toolchain: Swift 6 (Xcode 16 o posterior).
- Paquete de 118 MB en disco; memoria pico reportada de 208 MB en clips cortos y 109 MB en audio largo.
- Ejecucion en el Apple Neural Engine (encoder int8) con preprocesado log-mel en CPU (float32).
- No cabe ni esta pensado para GPUs consumer tipo RTX 4090, A100 o H100: es un modelo CoreML especifico de Apple Silicon.
- Opciones de despliegue: integracion nativa via CoreML en apps Swift, o el repositorio BuilderHelmAudio para iOS. No es compatible con vLLM, llama.cpp, Ollama ni TGI (son runtimes para LLM, no para CoreML de ASR).
- Latencia reportada: 11,2 ms mediana y 25,3 ms p95 por clip corto en Apple M5; throughput de ~1.000x tiempo real en clips cortos y audio largo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / formato | Rendimiento (WER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BuilderHelm/Parakeet-CTC-110M-CoreML (este) | ~110 M | CoreML, ventanas para audio largo | LibriSpeech clean 2,95 %, other 5,88 %; Earnings22 17,62 % | CC BY 4.0 | Hugging Face, CoreML |
| BuilderHelm/Parakeet-TDT-CTC-110M-CoreML | ~110 M (+ decodificador TDT) | CoreML | no disponible en la informacion | CC BY 4.0 (heredada) | Hugging Face |
| FluidInference/parakeet-ctc-110m-coreml | ~110 M | CoreML | Segun mediciones del autor: WER 19,43-96,93 % en sus cargas (peor que este modelo) | no disponible | Hugging Face |
| nvidia/parakeet-tdt_ctc-110m (modelo base) | ~110 M | PyTorch/NeMo | no disponible en la informacion | CC BY 4.0 | Hugging Face (NVIDIA) |

La comparativa se limita a variantes del mismo modelo base y a la conversion alternativa de FluidInference. No se dispone de datos de otros ASR comparables (por ejemplo Whisper small o distil-whisper) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues.
- El WER en dominios dificiles es alto: 17,62 % en Earnings22, lo que limita su uso en audio financiero o con jerga sin adaptacion.
- Los resultados de benchmarks son declarados por el autor y estan marcados como no verificados en el model-index; las cifras comparativas frente a FluidInference provienen de la misma fuente y no han sido replicadas por terceros.
- Dependencia estricta de Apple Silicon y macOS 15+/iOS 18+: no es portable a Linux, Windows ni GPUs NVIDIA/AMD.
- La cuantizacion int8 del encoder puede introducir pequenas perdidas de precision frente al modelo base en PyTorch; no se publican comparativas directas contra el modelo original de NVIDIA.
- La decodificacion CTC greedy no aprovecha un modelo de lenguaje externo; para dominios con vocabulario especifico conviene anadir post-procesado o rescoring.
- La politica de audio largo (ventana y union) esta descrita en config.json pero no se detallan sus parametros exactos en la informacion disponible; conviene validar el comportamiento en grabaciones muy largas antes de produccion.
- Licencia CC BY 4.0: permite uso comercial con atribucion; hay que conservar la atribucion a NVIDIA (modelo base) y a BuilderHelm (conversion).
- No incluye el decodificador TDT del modelo original, por lo que no se puede usar como sustituto directo en pipelines que esperen salida TDT.

## Enlaces

- Hugging Face: https://huggingface.co/BuilderHelm/Parakeet-CTC-110M-CoreML
- Variante con decodificador TDT: https://huggingface.co/BuilderHelm/Parakeet-TDT-CTC-110M-CoreML
- Modelo base NVIDIA: https://huggingface.co/nvidia/parakeet-tdt_ctc-110m
- Conversion alternativa de referencia: https://huggingface.co/FluidInference/parakeet-ctc-110m-coreml
- Repositorio BuilderHelmAudio (iOS): https://github.com/BuilderHelm/BuilderHelmAudio
- Perfil del autor en Hugging Face: https://huggingface.co/BuilderHelm
- Aplicacion ZenVoice (uso comercial de la conversion): https://getzenvoice.com
- Descarga ZenVoice para Mac: https://getzenvoice.com/download
- Benchmark completo del autor (referenciado en la model card): evaluation/BENCHMARK.md dentro del repositorio del modelo
