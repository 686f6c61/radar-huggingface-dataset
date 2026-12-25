# mlboydaisuke/cohere-transcribe-arabic-07-2026-LiteRT

## Resumen

`mlboydaisuke/cohere-transcribe-arabic-07-2026-LiteRT` es una conversion a LiteRT-LM del modelo de reconocimiento automatico del habla `CohereLabs/cohere-transcribe-arabic-07-2026`, publicada por el usuario mlboydaisuke el 8 de diciembre de 2026. Su objetivo es llevar un modelo ASR de Cohere a inferencia en dispositivo (CPU de Linux o de Android) mediante MediaPipe y el runtime LiteRT-LM, sin necesidad de GPU ni de servidores de inferencia.

El repositorio contiene dos ficheros `.litertlm` de 2,05 GB cada uno: uno especializado en voz en arabe y otro en voz en ingles. Cada fichero fija su idioma en el momento de escritura, ya que el modelo base solo declara arabe e ingles en su configuracion. La conversion usa el tipo de modelo Whisper de LiteRT-LM y transcribe en ventanas de 30 segundos.

Es relevante porque demuestra un flujo reproducible (documentado con comandos de `hf-to-litertlm`) para empaquetar un codificador FastConformer con decodificador Transformer en un formato que corre en el CPU de un Pixel 8a con LiteRT-LM v0.19.0, con un WER de 1,83 % en 73 clips de LibriSpeech dev-clean. La traccion es todavia baja (87 descargas, 0 likes) y el rendimiento solo se ha verificado en dos ejemplos de arabe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer encoder con atencion de posicion relativa + Transformer decoder (tipo `cohere_asr` en el modelo base) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio procesado en ventanas fijas de 30 s) |
| Tipos de cuantizacion | INT8 (ficheros `*_int8.litertlm`, 2,05 GB cada uno) |
| Idiomas soportados | arabe (ar) e ingles (en), con un fichero por idioma; no hay deteccion automatica de idioma |
| Licencia | apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM / MediaPipe AudioTranscriber, tipo de modelo Whisper) |

## Arquitectura y entrenamiento

El modelo base `CohereLabs/cohere-transcribe-arabic-07-2026` es un finetune de `CohereLabs/cohere-transcribe-03-2026`, de tipo `cohere_asr`: un codificador FastConformer con atencion de posicion relativa y un decodificador Transformer. El repositorio no aporta datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

La conversion se realizo con los pasos de reconocimiento del habla de `hf-to-litertlm`, ejecutados uno a uno sobre una copia local del modelo base en la revision `b4ed00974b7adaf3089eb34eaecb9c7f955b49e7`. El export carga el modelo con transformers 5.14.1 y traduce su aritmetica al grafo LiteRT equivalente. El prompt fijado en cada fichero incluye la etiqueta de control `<|notimestamp|>`, por lo que no se generan marcas temporales por palabra. El vocabulario de cada fichero es de 16.384 tokens y carece de `<|translate|>`, lo que tiene consecuencias en el manejo del idioma de sesion (ver Limitaciones).

## Capacidades

- Transcripcion de voz en arabe (fichero `_ar_`) y en ingles (fichero `_en_`), en ventanas de 30 segundos de audio.
- Inferencia en CPU en dispositivos Android (probado en Pixel 8a con Android 16) y en servidores x86-64 con Ubuntu 24.04.
- Integracion con MediaPipe `AudioTranscriber` (Python, MediaPipe 1.2.0) y con LiteRT-LM (`omni_runner`, v0.19.0).
- Entrada de audio mono a 16 kHz en formato float32 (en el ejemplo de uso).
- No soporta marcas temporales por palabra.
- No soporta hall expectations de traduccion ni cambio de idioma en tiempo de ejecucion: el idioma esta fijado por fichero.
- No se han probado GPU, iOS, MediaPipe fuera de Linux ni audio de duracion superior a una ventana de 30 segundos.

## Casos de uso

- Subtitulado y transcripcion en movil sin conexion: con los ficheros `_en_` o `_ar_` y MediaPipe en Android, se puede transcribir voz en el propio dispositivo (probado en el CPU de un Pixel 8a) sin enviar audio a la nube, util en entornos con requisitos de privacidad.
- Dictado offline en terminal Android: usando LiteRT-LM `omni_runner` con `--backend=cpu` y la carpeta de cache propia de cada fichero, se obtiene un transcript de texto a partir de un WAV de 16 kHz.
- Pipeline de transcripcion por lotes en servidor CPU: en un servidor Ubuntu x86-64 se puede procesar audio de hasta 30 segundos por ventana con MediaPipe 1.2.0, con el WER de referencia de 1,83 % del fichero en ingles sobre LibriSpeech dev-clean.
- Prototipado de ASR arabe en investigacion: el fichero `_ar_` reproduce el texto del modelo original en transformers (con `language="ar"`) en los dos ejemplos oficiales, lo que permite validar conversiones o comparar runtimes sin levantar un entorno de transformers.
- Evaluaciones de bajo coste en dispositivos de borde: el consumo de 2,05 GB por fichero y la inferencia por CPU permiten desplegar en hardware sin GPU para experimentos puntuales.
- Base para transcripciones de cadenas idiomaticas almacenadas en Android: al fijar el idioma por fichero y no depender de red, encaja en apps que graban audio monolingue y necesitan texto sin latencia de servidor.
- Referencia de reproducibilidad de conversion: los comandos de `REPRODUCE.md` en `hf-to-litertlm` permiten a otro equipo replicar el export de un `cohere_asr` a LiteRT-LM y comprobar transcripts contra el modelo base.

## Benchmarks y rendimiento

| Fichero | Dispositivo y runtime | Audio | Resultado |
|---|---|---|---|
| Ingles | CPU de servidor Ubuntu (Intel Xeon Platinum 8488C, 16 vCPUs), MediaPipe 1.2.0 | 73 clips de LibriSpeech dev-clean (`hf-internal-testing/librispeech_asr_dummy`), 1,6 a 29,4 s cada uno | 1,83 % WER (21 errores en 1.150 palabras) |
| Arabe | mismo | los dos ejemplos arabes del repo base (`examples/sample1.wav`, `examples/sample2.wav`) | mismo texto que el modelo base en transformers (`language="ar"`), quitando el espacio inicial |
| Ambos | CPU de Pixel 8a (Android 16), LiteRT-LM v0.19.0 | Ingles: primeros 3 clips de los 73; arabe: los dos ejemplos | mismos transcripts que en el servidor Ubuntu, letra por letra |

Comparativa adicional frente al modelo base en transformers (greedy, `language="en"`) sobre los 8 primeros clips: tras normalizar el texto, 7 transcripts coinciden (6 letra por letra quitando el espacio inicial) y el restante difiere en 1 edicion de palabra sobre 199 palabras.

No se han publicado datos de throughput ni latencia. No se han publicado resultados de benchmarks para arabe salvo la igualdad de texto en dos ejemplos.

## Requisitos de hardware

- VRAM: no se requiere GPU; la inferencia se ha ejecutado en CPU. Cada fichero ocupa 2,05 GB en disco y en memoria durante la carga (cuantizacion INT8).
- GPU recomendadas: no hay GPU recomendada ni probada; el autor indica que no se ha probado GPU.
- Cabe en dispositivos de consumo: si, en telefonos Android con LiteRT-LM v0.19.0 (probado en Pixel 8a, Android 16) con CPU y en servidores x86-64 Ubuntu 24.04.
- Opciones de despliegue: MediaPipe `AudioTranscriber` (Python, MediaPipe 1.2.0) y LiteRT-LM `omni_runner` con `--backend=cpu --model_name=whisper`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Dependencias del sistema: en Linux, el wheel de MediaPipe requiere `libEGL.so.1`, `libGLESv2.so.2` y `libGL.so.1` (`apt-get install libegl1 libgles2 libgl1` en Debian/Ubuntu).
- Latencia y throughput: no disponibles; el autor indica que la velocidad se sigue ajustando.
- Cache: `omni_runner` exige una carpeta de cache distinta para cada fichero (`cache_ar`, por ejemplo) y copiar el fichero como `model_ar.litertlm` o `model_en.litertlm`.
- `libwebgpu_dawn.so` debe estar en la misma carpeta que `omni_runner` en Android.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mlboydaisuke/cohere-transcribe-arabic-07-2026-LiteRT` | no disponible | ventanas de 30 s | 1,83 % WER en LibriSpeech dev-clean (ingles, MediaPipe, CPU); arabe verificado en 2 ejemplos | apache-2.0 | LiteRT-LM / MediaPipe |
| `CohereLabs/cohere-transcribe-arabic-07-2026` (modelo base) | no disponible | no disponible | referencia de comparacion del arbol; sin tabla publica en la informacion disponible | no disponible en la informacion | Hugging Face, transformers |
| `CohereLabs/cohere-transcribe-03-2026` | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Whisper original de OpenAI (tipo de modelo usado por LiteRT-LM) | no disponible | ventanas de 30 s | no disponible | no disponible en la informacion | runtime LiteRT-LM `whisper` |

## Limitaciones y advertencias

- Idioma fijo por fichero: usar el fichero `_ar_` para arabe y `_en_` para ingles. El fichero y el idioma no se pueden cambiar en ejecucion, porque la configuracion del modelo base solo lista esos dos idiomas.
- Idioma de sesion en LiteRT-LM main branch: si una `Speech2TextSessionConfig` fija `language`, aunque sea el mismo idioma del fichero, la sesion Whisper reconstruye el prompt con los tokens de control de Whisper y recurre a la tabla de idiomas de Whisper (ids desde 50258), fuera del vocabulario de 16.384 tokens del fichero. Hay que dejar `language` sin definir. LiteRT-LM v0.19.0 y MediaPipe 1.2.0 leen el prompt solo del fichero.
- Sin marcas temporales: el prompt fijado contiene `<|notimestamp|>`, por lo que no se pueden obtener timestamps por palabra.
- Validacion limitada en arabe: el fichero `_ar_` solo se ha comprobado con los dos ejemplos del repositorio base; no hay evaluacion con un conjunto mayor.
- No probado: GPU, iOS, MediaPipe fuera de Linux y audio de mas de una ventana de 30 segundos (no hay procesado de audio largo ni troceado documentado). No hay cifras de velocidad en telefono.
- Riesgo de alucinacion y sesgos: no hay datos sobre sesgos ni sobre el comportamiento del modelo en audios fuera de dominio o con ruido de fondo; no se debe asumir robustez fuera de los clips de prueba.
- Compatibilidad de runtime: las pruebas se han hecho con LiteRT-LM v0.19.0 y MediaPipe 1.2.0; otras versiones pueden requerir el backend CPU y las librerias graficas de Linux.
- Repositorio con poca traccion (87 descargas, 0 likes) y creado el 8 de diciembre de 2026; la informacion de velocidad esta incompleta.
- La conversacion del export se interrumpe en la model card disponible, de modo que las notas completas de conversion deben consultarse en `REPRODUCE.md`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/cohere-transcribe-arabic-07-2026-LiteRT
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-arabic-07-2026
- Modelo prebase: https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
- Fichero arabe: https://huggingface.co/mlboydaisuke/cohere-transcribe-arabic-07-2026-LiteRT/blob/main/cohere-transcribe-arabic-07-2026_ar_int8.litertlm
- Fichero ingles: https://huggingface.co/mlboydaisuke/cohere-transcribe-arabic-07-2026-LiteRT/blob/main/cohere-transcribe-arabic-07-2026_en_int8.litertlm
- Herramienta de conversion: https://github.com/john-rocky/hf-to-litertlm
- Instrucciones de reproduccion: https://github.com/john-rocky/hf-to-litertlm/blob/06a302b1da114eef5dfbfcb84f30ebd0ec8cc7ff/REPRODUCE.md#cohere-transcribe-arabic-cohere_asr-a-gated-repo--the-export-the-pack-and-the-check-as-separate-steps-2026-12-08
- Conjunto de evaluacion en ingles: https://huggingface.co/datasets/hf-internal-testing/librispeech_asr_dummy
