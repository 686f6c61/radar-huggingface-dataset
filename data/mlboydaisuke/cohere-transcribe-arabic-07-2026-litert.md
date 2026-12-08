# mlboydaisuke/cohere-transcribe-arabic-07-2026-LiteRT

## Resumen

Cohere Transcribe Arabic 07-2026 LiteRT es una conversion del modelo de reconocimiento automatico del habla CohereLabs/cohere-transcribe-arabic-07-2026 a formato LiteRT-LM y MediaPipe, publicada por el usuario mlboydaisuke. El repositorio contiene dos ficheros `.litertlm` de 2,05 GB cada uno: uno transcribe voz en arabe y el otro voz en ingles, ambos en ventanas de 30 segundos. El modelo esta pensado para inferencia en dispositivo (on-device), sin depender de servidores externos.

El modelo base es un finetune de CohereLabs/cohere-transcribe-03-2026, de tipo `cohere_asr`, con un encoder FastConformer con atencion de posicion relativa y un decoder Transformer. La conversion mantiene la arquitectura pero cuantiza a int8 y empaqueta los pesos para los runtimes de LiteRT-LM y MediaPipe, lo que reduce el peso a aproximadamente 2 GB por idioma.

Su relevancia radica en que permite ejecutar ASR de calidad en CPU de dispositivos moviles y servidores sin GPU. Segun la model card, el fichero en ingles alcanza un 1,83 % de word error rate sobre 73 clips de LibriSpeech dev-clean en CPU de servidor, y en un Pixel 8a reproduce las mismas transcripciones letra por letra. La licencia Apache 2.0 facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder FastConformer con atencion de posicion relativa y decoder Transformer (tipo `cohere_asr`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de audio de 30 segundos por inferencia |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | arabe (ar) e ingles (en), un fichero por idioma |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM / MediaPipe), dos ficheros de 2.054.723.120 bytes cada uno |

## Arquitectura y entrenamiento

El modelo base es `cohere_asr`: un encoder FastConformer con atencion de posicion relativa seguido de un decoder Transformer autorregresivo. La conversion a LiteRT-LM utiliza el tipo de modelo Whisper del runtime y escribe la aritmetica en PyTorch mediante transformers 5.14.1. Segun la model card, en el primer clip de LibriSpeech la aritmetica exportada difiere de transformers como maximo en 7,2e-7 en la salida del encoder y 2,1e-5 en los logits del decoder, con el mismo argmax en cada posicion; el grafo int8 decodifica los mismos 22 tokens que esa aritmetica en ese clip.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La conversion se realizo con las etapas de reconocimiento del habla de la herramienta hf-to-litertlm sobre la revision `b4ed00974b7adaf3089eb34eaecb9c7f955b49e7` del modelo fuente. Cada fichero lleva fijado en su prompt el token de no timestamps, por lo que no genera marcas de tiempo por palabra.

## Capacidades

- Transcripcion de voz a texto en arabe y en ingles, en ventanas de 30 segundos.
- Inferencia en dispositivo sobre CPU, sin GPU, mediante LiteRT-LM o MediaPipe.
- Dos ficheros independientes: `cohere-transcribe-arabic-07-2026_ar_int8.litertlm` para arabe y `cohere-transcribe-arabic-07-2026_en_int8.litertlm` para ingles.
- Reproduccion determinista entre plataformas: mismas transcripciones en CPU de servidor x86-64 y en CPU de Pixel 8a.
- No soporta cambio de idioma en tiempo de ejecucion: el idioma queda fijado al escribir cada fichero.
- No genera marcas de tiempo por palabra.
- No soporta traduccion ni otros idiomas fuera de ar y en.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.

## Casos de uso

- Transcripcion de reuniones y notas de voz en ingles: el fichero `_en_` procesa clips de hasta 30 segundos con un 1,83 % de WER en LibriSpeech dev-clean, adecuado para dictado y actas en dispositivos sin GPU.
- Subtitulado y transcripcion de contenido en arabe: el fichero `_ar_` reproduce el texto del modelo fuente en los ejemplos de referencia, util para digitalizar audio en arabe en entornos con requisitos de privacidad.
- Procesamiento en el borde (edge) en Android: al ejecutarse en CPU de un Pixel 8a con LiteRT-LM v0.19.0, permite transcribir sin enviar audio a la nube, lo que reduce latencia y cumple requisitos de privacidad.
- Integracion en aplicaciones de escritorio Linux: MediaPipe 1.2.0 en Python permite incorporar la transcripcion en pipelines locales con `soundfile` y `numpy`.
- Sistemas de accesibilidad: transcripcion de voz a texto en tiempo casi real en dispositivos de gama media, sin necesidad de hardware especializado.
- Automatizacion de archivos de audio en servidores x86-64: el modelo se ejecuto en CPU Intel Xeon Platinum 8488C con 16 vCPUs, por lo que puede desplegarse en flotas de servidores sin GPU para procesamiento por lotes.
- Prototipado rapido de ASR bilingue: al disponer de dos ficheros separados y ligeros (2 GB cada uno), se pueden evaluar ambos idiomas en un mismo equipo sin infraestructura dedicada.

## Benchmarks y rendimiento

| Fichero | Dispositivo y runtime | Audio | Resultado |
|---|---|---|---|
| Ingles | CPU de servidor Ubuntu (Intel Xeon Platinum 8488C, 16 vCPUs), MediaPipe 1.2.0 | 73 clips de LibriSpeech dev-clean (hf-internal-testing/librispeech_asr_dummy), de 1,6 a 29,4 s cada uno | 1,83 % de word error rate (21 errores en 1.150 palabras) |
| Arabe | mismo | los dos ejemplos en arabe del repositorio fuente (`examples/sample1.wav`, `examples/sample2.wav`) | mismo texto que el modelo fuente en transformers (`language="ar"`) en ambos, tras eliminar el espacio inicial del texto del modelo fuente |
| Ambos | CPU de Pixel 8a (Android 16), LiteRT-LM v0.19.0 | fichero ingles: los 3 primeros de los 73 clips; fichero arabe: los dos ejemplos en arabe | mismas transcripciones que en el servidor Ubuntu, letra por letra |

Comparado con el modelo fuente en transformers (greedy, `language="en"`) sobre los 8 primeros de los 73 clips: tras la normalizacion del chequeo de WER, 7 transcripciones coinciden (6 de ellas letra por letra tras eliminar el espacio inicial) y la octava difiere en 1 edicion de palabra sobre 199 palabras. No se han publicado cifras de velocidad; la model card indica que el rendimiento se sigue ajustando.

## Requisitos de hardware

- VRAM: no aplica; la inferencia se ejecuta en CPU.
- Tamano en disco: 2,05 GB por fichero (dos ficheros, uno por idioma).
- GPU recomendadas: no se han probado GPU; la model card indica que no se ha testeado en GPU.
- Cabe en dispositivos consumer: si, se ejecuto en CPU de un Pixel 8a (Android 16) con LiteRT-LM v0.19.0.
- Servidor de referencia: CPU Intel Xeon Platinum 8488C con 16 vCPUs y Ubuntu 24.04, con MediaPipe 1.2.0.
- Opciones de despliegue: LiteRT-LM (`omni_runner` con `--backend=cpu --model_name=whisper`) y MediaPipe (`AudioTranscriber` en Python). Para MediaPipe en Linux se requieren `libegl1`, `libgles2` y `libgl1`.
- Latencia y throughput: no disponibles; la model card no publica cifras y senala que la velocidad se sigue ajustando.
- No probado: GPU, iOS, MediaPipe fuera de Linux y audio de mas de una ventana de 30 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe Arabic 07-2026 LiteRT (este) | no disponible | ventanas de 30 s | ar, en | Apache 2.0 | `.litertlm` int8 |
| CohereLabs/cohere-transcribe-arabic-07-2026 (fuente) | no disponible | ventanas de 30 s | ar, en | no disponible en la informacion proporcionada | safetensors (transformers) |
| CohereLabs/cohere-transcribe-03-2026 | no disponible | ventanas de 30 s | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos ASR en la informacion proporcionada.

## Limitaciones y advertencias

- El idioma esta fijado en cada fichero: usar el fichero `_ar_` para arabe y el `_en_` para ingles; no hay cambio de idioma en tiempo de ejecucion.
- En LiteRT-LM de la rama principal, si una `Speech2TextSessionConfig` fija `language`, la sesion reconstruye el prompt con tokens de control de Whisper que el tokenizer de estos ficheros no incluye (vocabulario de 16.384 tokens), por lo que se debe dejar el idioma sin fijar. LiteRT-LM v0.19.0 y MediaPipe 1.2.0 leen el prompt solo del fichero.
- No genera marcas de tiempo por palabra: el prompt fijado incluye el token de no timestamps.
- El fichero en arabe solo se verifico con los dos ejemplos en arabe del repositorio fuente, por lo que la cobertura de evaluacion en arabe es muy limitada.
- No probado en GPU, iOS, MediaPipe fuera de Linux ni con audio de mas de 30 segundos; no hay cifras de velocidad en telefono.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; al ser un modelo ASR, los errores se manifiestan como sustituciones, omisiones o inserciones de palabras.
- Licencia Apache 2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base CohereLabs, no detalladas en la informacion proporcionada.
- La cuantizacion int8 introduce una desviacion numerica respecto al modelo fuente (hasta 2,1e-5 en los logits del decoder en el clip de prueba), aunque sin cambios en el argmax en ese caso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/cohere-transcribe-arabic-07-2026-LiteRT
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-arabic-07-2026
- Modelo antecesor del base: https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
- Herramienta de conversion: https://github.com/john-rocky/hf-to-litertlm
- Instrucciones de reproduccion: https://github.com/john-rocky/hf-to-litertlm/blob/06a302b1da114eef5dfbfcb84f30ebd0ec8cc7ff/REPRODUCE.md#cohere-transcribe-arabic-cohere_asr-a-gated-repo--the-export-the-pack-and-the-check-as-separate-steps-2026-12-08
- Dataset de evaluacion: https://huggingface.co/datasets/hf-internal-testing/librispeech_asr_dummy
