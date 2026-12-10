# Hrt-freeman/whisper-large-v3-turbo-persian-ggml

## Resumen

Whisper large-v3 turbo Persian (v5) en formato GGML cuantizado a 8 bits es una distribucion del modelo de reconocimiento automatico del habla (ASR) `givia/whisper-large-v3-turbo-persian`, adaptado al persa (farsi) y empaquetado especificamente para su uso con whisper.cpp en iPhone y Mac. El autor de esta ficha, Hrt-freeman, no ha reentrenado los pesos: se limita a convertir el fichero original de 16 bits a la cuantizacion `q8_0` mediante la herramienta `whisper-quantize` de whisper.cpp 1.9.6, reduciendo el peso del fichero a 874.188.075 bytes (unos 0,87 GB) frente a los aproximadamente 1,6 GB del original en 16 bits.

El modelo resuelve el problema de transcribir audio en persa con un Whisper large-v3 turbo afinado, en un entorno de ejecucion ligero y sin dependencias de Python (whisper.cpp). Su relevancia practica radica en que permite desplegar ASR en persa en dispositivos Apple (iOS y macOS) con una carga de modelo de aproximadamente 0,2 segundos y una penalizacion minima de precision respecto al original de 16 bits (3,2 % de palabras erroneas frente a 3,1 % en una prueba sintetica de 8,3 minutos).

La arquitectura subyacente es la de Whisper large-v3 turbo (transformer encoder-decoder con atencion, version turbo de OpenAI), aunque esta ficha no dispone de los detalles exactos de parametros ni de contexto del modelo base. La licencia es CC-BY-4.0, la misma que el modelo original, y el unico idioma declarado es el persa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3 turbo (encoder-decoder transformer), distribuido en formato GGML para whisper.cpp |
| Parametros totales | no disponible (el modelo base es whisper-large-v3-turbo; el autor no indica el recuento) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper; el autor no la especifica) |
| Tipos de cuantizacion | q8_0 (8 bits) |
| Idiomas soportados | Persa (farsi, `fa`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGML (`.bin`), fichero `ggml-persian-v3-turbo-q8_0.bin` de 874.188.075 bytes |
| SHA-256 del fichero | b1879cc1cd86450efdad2dafdafc6190f2520b9b490474d34a2d338edf75af86 |
| Modelo base | givia/whisper-large-v3-turbo-persian (v5, commit 3cec3f6a) |
| Libreria | whisper.cpp (probado con 1.9.6) |
| Tarea | automatic-speech-recognition (ASR) |

## Arquitectura y entrenamiento

El modelo original es un Whisper large-v3 turbo afinado para persa por el autor `givia`. Whisper es una arquitectura encoder-decoder basada en transformer que procesa espectrogramas de audio y genera texto; la variante turbo reduce el coste de decodificacion respecto a large-v3, aunque esta ficha no dispone de los detalles exactos de esa variante ni del proceso de entrenamiento del afinado persa.

Esta distribucion concreta no reentrena ni modifica los pesos: toma el fichero `ggml-persian-v3-turbo.bin` del modelo original y lo cuantiza a `q8_0` con `whisper-quantize` de whisper.cpp 1.9.6. No hay, por tanto, datos de entrenamiento, RLHF ni innovaciones de decodificacion propias de esta version; la unica transformacion es la cuantizacion de 16 a 8 bits, que reduce el tamano del fichero a aproximadamente la mitad con una perdida de precision medida de 0,1 puntos porcentuales en la prueba del autor.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en persa.
- Funcionamiento offline en dispositivos Apple (iPhone y Mac) mediante whisper.cpp.
- Carga rapida del modelo (unos 0,2 segundos en Mac con whisper.cpp 1.9.6).
- Compatible con la CLI `whisper-cli` y con la API de whisper.cpp.
- Requiere fijar explicitamente el idioma a `fa`; no se declara soporte multilingue ni deteccion automatica de idioma en esta version.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de reuniones y entrevistas en persa en macOS: se puede ejecutar `whisper-cli` sobre ficheros WAV de 16 kHz y obtener texto sin conexion, aprovechando la carga rapida del modelo cuantizado.
- Subtitulado de video en persa en produccion local: el modelo transcribe pistas de audio y el resultado se puede alinear con marcas de tiempo mediante las utilidades de whisper.cpp.
- Aplicaciones iOS de dictado o notas de voz: el fichero GGML de 0,87 GB cabe en el almacenamiento de un iPhone moderno y se carga en memoria de forma agil, lo que permite ASR en el dispositivo sin enviar audio a la nube.
- Investigacion linguistica sobre persa hablado: transcripcion de corpus de audio para analisis de vocabulario, fonetica o estudios de dialectos, con la ventaja de ejecutarse en hardware de consumo.
- Accesibilidad: generacion de subtitulos en tiempo casi real para contenido en persa en dispositivos Apple, con independencia de servicios externos.
- Prototipado rapido de pipelines ASR: al ser un unico fichero `.bin` y no requerir Python, se integra facilmente en scripts de shell, apps nativas o flujos de automatizacion en macOS.
- Transcripcion de archivos historicos o periodisticos en persa: el modelo puede procesar grabaciones de larga duracion por fragmentos, siempre que se ajuste el idioma a `fa`.

## Benchmarks y rendimiento

El autor solo publica una prueba de sanidad, no un benchmark formal:

| Prueba | Resultado |
|---|---|
| Palabras erroneas (WER) en fichero sintetico persa de 8,3 min, q8_0 | 3,2 % |
| Palabras erroneas (WER) en el mismo fichero, original 16 bits | 3,1 % |
| Tiempo de carga en Mac (whisper.cpp 1.9.6) | ~0,2 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo ASR. Para evaluaciones completas, el autor remite a la model card del modelo original.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero pesa 874.188.075 bytes (~0,87 GB); en inferencia whisper.cpp necesita ademas memoria para el contexto de audio y el decodificador, por lo que se recomienda al menos 1,5-2 GB de RAM libre.
- GPU recomendadas: no se especifican; whisper.cpp puede ejecutarse en CPU y en GPU Apple (Metal). Para servidores, cualquier GPU con suficiente memoria (por ejemplo, RTX 3060 o superior) es mas que suficiente para un modelo de este tamano.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer moderna (8 GB o mas), e incluso en CPU.
- Opciones de despliegue: whisper.cpp (CLI `whisper-cli` y API), integracion en apps iOS/macOS; no se documenta soporte para vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput: no disponibles; el autor solo reporta el tiempo de carga (~0,2 s) en Mac.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Hrt-freeman/whisper-large-v3-turbo-persian-ggml (este) | no disponible (base whisper-large-v3-turbo) | no disponible | Persa | CC-BY-4.0 | GGML q8_0 |
| givia/whisper-large-v3-turbo-persian (original) | no disponible (mismo base) | no disponible | Persa | CC-BY-4.0 | 16 bits (GGML) |
| openai/whisper-large-v3-turbo | no disponible en esta ficha | no disponible | Multilingue | MIT (OpenAI Whisper) | safetensors, GGML, etc. |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada, salvo la diferencia de WER (3,1 % frente a 3,2 %) entre el original en 16 bits y esta version q8_0.

## Limitaciones y advertencias

- Solo soporta persa (`fa`); es obligatorio fijar el idioma manualmente y no se declara deteccion automatica ni otros idiomas.
- La cuantizacion q8_0 introduce una perdida minima pero real de precision (3,2 % frente a 3,1 % de WER en la prueba del autor).
- La unica evaluacion publicada es una prueba de sanidad sobre un fichero sintetico de 8,3 minutos; no hay benchmark representativo de audio real, ruido, acentos o dominio.
- Riesgo de alucinacion inherente a los modelos Whisper, especialmente en segmentos de silencio o audio de baja calidad; no se documenta mitigacion especifica.
- No se dispone de informacion sobre sesgos del modelo afinado en persa.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; es necesario citar al autor del modelo original (`givia`) y mantener la licencia.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; es una distribucion reciente y sin validacion comunitaria.
- Depende de whisper.cpp (probado con 1.9.6); otras versiones pueden requerir verificacion de compatibilidad del formato GGML.
- No se documentan limitaciones de contexto ni de longitud de audio mas alla de las propias de Whisper.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Hrt-freeman/whisper-large-v3-turbo-persian-ggml
- Modelo base: https://huggingface.co/givia/whisper-large-v3-turbo-persian
- Repositorio whisper.cpp: https://github.com/ggerganov/whisper.cpp
- Whisper (OpenAI): https://github.com/openai/whisper
