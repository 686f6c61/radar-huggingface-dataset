# kjarni-ai/whisper-small

## Resumen

Whisper-small es el modelo de reconocimiento automático del habla (ASR) de tamano pequeno de la familia Whisper desarrollada por OpenAI. Con 241,7 millones de parametros, es el modelo mas pequeno de la familia que mantiene una calidad de transcripcion solida en la mayoria de idiomas, lo que lo convierte en el punto de entrada habitual para despliegues de transcripcion multilingue. Esta ficha concreta, publicada por kjarni-ai, es una copia sin modificar de los pesos originales de OpenAI, empaquetada para su uso con la libreria nativa Kjarni.

El modelo resuelve dos tareas: transcripcion de voz a texto en 99 idiomas y traduccion de voz de cualquiera de esos idiomas al ingles. Su relevancia actual radica en que permite ejecutar ASR de calidad en local sin necesidad de runtime de Python, PyTorch, ffmpeg ni CUDA, lo que simplifica el despliegue en entornos de produccion y en hardware heterogeneo (GPU AMD, Intel, Apple o NVIDIA via Vulkan, Metal o DirectX 12).

La arquitectura es un transformer encoder-decoder de tipo sequence-to-sequence entrenado sobre pares audio-texto, con una ventana de contexto de audio de 30 segundos que se aplica de forma deslizante para grabaciones de cualquier duracion. El repositorio ocupa 1,0 GB y los pesos estan en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (sequence-to-sequence) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas de audio de 30 segundos (procesamiento deslizante para audio mas largo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 99 idiomas (en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model.safetensors) |

## Arquitectura y entrenamiento

Whisper-small sigue la arquitectura encoder-decoder de Whisper: el encoder procesa espectrogramas Mel de audio y el decoder genera tokens de texto de forma autorregresiva. El modelo base es openai/whisper-small en la revision `973afd24965f72e36ca33b3055d56a652f456b4d`, y segun la model card de esta copia, todos los ficheros de pesos y configuracion son identicos byte a byte a los originales de OpenAI. No hay fine-tuning ni modificacion alguna respecto al modelo base.

El entrenamiento original de Whisper se realizo sobre 680.000 horas de audio etiquetado o pseudo-etiquetado, con una combinacion de datos supervisados y no supervisados en multiples idiomas. Whisper emplea una formulacion multitarea: el mismo modelo realiza transcripcion, traduccion al ingles, deteccion de idioma y prediccion de marcas temporales, controladas mediante tokens especiales de tarea e idioma. La model card de esta copia no detalla la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion practica de esta publicacion no esta en el modelo, sino en el empaquetado: Kjarni lee directamente el fichero safetensors sin requerir PyTorch, ffmpeg ni CUDA, y soporta aceleracion por GPU mediante Vulkan, Metal o DirectX 12. El procesamiento de audio se realiza en ventanas de 30 segundos, lo que permite transcribir grabaciones de cualquier longitud.

## Capacidades

- Transcripcion de voz a texto en 99 idiomas con deteccion automatica del idioma a partir de los primeros 30 segundos de audio.
- Traduccion de voz de cualquiera de los 99 idiomas al ingles mediante el parametro `translate`.
- Generacion de marcas temporales a nivel de palabra con `word_timestamps=True`.
- Diarizacion de hablantes con `speakers=True`, etiquetando quien dice cada segmento y palabra, apoyandose en Nemotron 3 Diarization.
- Salida en formatos de subtitulos SRT y WebVTT.
- Lectura de audio en WAV, MP3, FLAC, Ogg Vorbis, M4A, MP4 y AAC sin necesidad de ffmpeg.
- Fijacion manual del idioma de entrada mediante `language` para evitar errores de deteccion.
- Ejecucion en GPU mediante Vulkan, Metal o DirectX 12, sin CUDA.
- API disponible en linea de comandos, Python, Rust, C#, C++23 y Go.

## Casos de uso

- Transcripcion de reuniones y entrevistas: el modelo procesa audio de cualquier duracion en ventanas de 30 segundos y genera transcripciones con marcas temporales, adecuado para actas automaticas y busqueda en texto.
- Generacion de subtitulos para video: la salida directa en SRT y WebVTT permite integrar el modelo en pipelines de publicacion de contenido audiovisual sin pasos intermedios de conversion.
- Traduccion de contenido hablado al ingles: con `translate=True`, un equipo puede convertir entrevistas o ponencias en otros idiomas a texto en ingles para su difusion internacional.
- Atencion al cliente con analisis de llamadas: la transcripcion local y sin dependencias de nube permite procesar grabaciones de soporte telefonico cumpliendo requisitos de privacidad.
- Diarizacion de reuniones multiparticipante: con `speakers=True`, el modelo etiqueta quien habla en cada segmento, util para minutas y analisis de intervenciones.
- Despliegue en entornos sin Python ni CUDA: al funcionar como libreria nativa con aceleracion por Vulkan, Metal o DirectX 12, encaja en aplicaciones de escritorio y sistemas embebidos donde PyTorch no es viable.
- Accesibilidad: transcripcion en tiempo casi real de audio a texto para personas con discapacidad auditiva, con soporte de 99 idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo pesa aproximadamente 970 MB en los pesos safetensors; con overhead de inferencia, se estima un consumo de VRAM de entre 1 y 2 GB, aunque no se proporciona una cifra oficial.
- GPU recomendadas: cualquier GPU compatible con Vulkan, Metal o DirectX 12, incluyendo NVIDIA, AMD, Intel y Apple Silicon. No requiere CUDA.
- Cabe en GPU de consumo: si, dado el reducido tamano del modelo (970 MB), es viable en practicamente cualquier GPU de consumo moderna.
- Opciones de despliegue: libreria Kjarni (CLI, Python, Rust, C#, C++23, Go). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este empaquetado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small (esta ficha) | 241,7 M | ventanas de 30 s | 99 | apache-2.0 | Hugging Face, Kjarni |
| openai/whisper-small (original) | 241,7 M | ventanas de 30 s | 99 | apache-2.0 | Hugging Face |
| Modelos Whisper de mayor tamano (medium, large) | no disponible en esta informacion | ventanas de 30 s | 99 | apache-2.0 | Hugging Face |

La diferencia principal entre esta publicacion y el modelo original de OpenAI es el empaquetado: mismos pesos, pero orientado a la libreria Kjarni y sin las copias en PyTorch, TensorFlow y Flax. No se dispone de datos de benchmarks para comparar el rendimiento relativo con otras alternativas.

## Limitaciones y advertencias

- El modelo es una copia sin modificar de openai/whisper-small; hereda por tanto todos los sesgos y limitaciones del modelo original de OpenAI.
- Riesgo de alucinacion: como todo modelo generativo de ASR, puede producir texto plausible que no corresponde al audio, especialmente con ruido de fondo, musica o silencios prolongados.
- La deteccion automatica de idioma se basa en los primeros 30 segundos; en grabaciones con cambios de idioma o audio inicial poco claro puede fallar, por lo que se recomienda fijar el idioma manualmente.
- La ventana de contexto es de 30 segundos; el procesamiento de audio mas largo es por segmentacion deslizante, lo que puede introducir errores en las fronteras entre ventanas.
- No se dispone de informacion sobre cuantizacion, lo que limita las opciones de reduccion de memoria.
- La licencia apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base original de OpenAI.
- El modelo esta empaquetado para la libreria Kjarni; su uso fuera de ese ecosistema requiere cargar los pesos safetensors con otras herramientas compatibles con la arquitectura Whisper.
- No se han publicado datos de benchmarks ni de latencia/throughput en la informacion disponible, lo que dificulta la evaluacion comparativa previa a produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kjarni-ai/whisper-small
- Modelo base original: https://huggingface.co/openai/whisper-small
- Repositorio de Whisper: https://github.com/openai/whisper
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Documentacion de Kjarni: https://kjarni.ai
- Repositorio de Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Ejemplos de Kjarni: https://github.com/kjarni-ai/kjarni-examples
- Ejemplo Python de speech-to-text: https://github.com/kjarni-ai/kjarni-examples/tree/main/python-speech-to-text
- Paquete Go de Kjarni: https://github.com/kjarni-ai/kjarni-go
- Modelo de diarizacion Nemotron 3 Diarization: https://huggingface.co/kjarni-ai/Nemotron-3-Diarization
- Muestra de audio jfk.wav de whisper.cpp: https://github.com/ggml-org/whisper.cpp/raw/master/samples/jfk.wav
