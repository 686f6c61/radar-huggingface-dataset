# getwavery/whisper

## Resumen

`getwavery/whisper` es un repositorio de espejo que redistribuye conversiones a GGUF de los modelos Whisper de OpenAI, empaquetadas para el motor de inferencia transcribe.cpp 0.6.0 (proyecto handy-computer, licencia MIT) y utilizadas por la aplicacion Wavery Studio. No es un modelo nuevo: cada fichero es una copia byte a byte de la conversion publicada en el repositorio handy-computer correspondiente, con nombre versionado e inmutable y hash SHA-256 verificable.

El repositorio cubre diez variantes del modelo base: whisper-tiny, tiny.en, base, base.en, small, small.en, medium, medium.en, large-v2 y large-v3, todas en cuantizacion Q6_K. Whisper es un modelo de reconocimiento automatico del habla (ASR) de arquitectura transformer encoder-decoder entrenado por OpenAI sobre cientos de miles de horas de audio etiquetado, con una ventana de entrada fija de 30 segundos de audio.

Su relevancia practica es de distribucion: al alojar los ficheros en un repositorio controlado por el propio desarrollador, Wavery Studio puede descargar pesos con integridad verificada y sin depender de la disponibilidad de terceros. El tamano total del repo es de 4,5 GB, correspondiente a la suma de los diez ficheros GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper de OpenAI) |
| Parametros totales | No disponible en la informacion proporcionada (el recuento de parametros no esta verificado y no debe inferirse del tamano del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; Whisper procesa ventanas de audio de 30 segundos con 1500 posiciones de tokens de audio |
| Tipos de cuantizacion | Q6_K (unica cuantizacion publicada en este repo) |
| Idiomas soportados | No disponible en la metadata del repo; las variantes `.en` cubren solo audio en ingles |
| Licencia | Apache-2.0 (pesos de OpenAI; la conversion a GGUF y la cuantizacion Q6_K por transcribe.cpp, MIT, no alteran la licencia) |
| Formato de pesos | GGUF |
| Libreria | gguf |
| Pipeline | automatic-speech-recognition |
| Tamano del repo | 4,5 GB (suma de los diez ficheros) |
| Descargas / likes | 0 / 0 |

Tamano de cada fichero GGUF Q6_K:

| Fichero | Modelo base | Bytes |
|---|---|---|
| `whisper-tiny-Q6_K.gguf` | openai/whisper-tiny | 44 838 304 |
| `whisper-tiny.en-Q6_K.gguf` | openai/whisper-tiny.en | 44 761 760 |
| `whisper-base-Q6_K.gguf` | openai/whisper-base | 67 865 664 |
| `whisper-base.en-Q6_K.gguf` | openai/whisper-base.en | 67 789 088 |
| `whisper-small-Q6_K.gguf` | openai/whisper-small | 212 107 328 |
| `whisper-small.en-Q6_K.gguf` | openai/whisper-small.en | 212 030 528 |
| `whisper-medium-Q6_K.gguf` | openai/whisper-medium | 648 019 904 |
| `whisper-medium.en-Q6_K.gguf` | openai/whisper-medium.en | 647 942 912 |
| `whisper-large-v2-Q6_K.gguf` | openai/whisper-large-v2 | 1 296 353 280 |
| `whisper-large-v3-Q6_K.gguf` | openai/whisper-large-v3 | 1 297 130 208 |

## Arquitectura y entrenamiento

Whisper es un transformer encoder-decoder disenado para transcripcion y traduccion de voz. El encoder consume espectrogramas log-Mel de 80 canales (o 128 en large-v3) en ventanas de 30 segundos y el decoder genera tokens de texto autoregresivamente, con tokens especiales para idioma, tarea (transcribir o traducir) y marcas de tiempo. El modelo se entreno de forma supervisada sobre una mezcla a gran escala de audio y transcripciones, con una parte importante de audio debilmente etiquetado; no se documento RLHF ni DPO en la informacion disponible.

En este repositorio no hay entrenamiento propio ni cambios de arquitectura: el trabajo realizado es la conversion de los pesos originales a formato GGUF y su cuantizacion a Q6_K mediante el proyecto transcribe.cpp. La cuantizacion Q6_K reduce el peso en disco y memoria frente a los pesos en punto flotante, manteniendo una precision alta (6 bits con escalas por bloque). Cada fichero conserva el nombre de la version y no se sobrescribe: una reconversion se publica con un nombre nuevo, lo que permite fijar versiones por hash SHA-256.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en las variantes multilingues.
- Traduccion de voz a texto en ingles para las variantes multilingues de Whisper (tarea de traduccion del decoder).
- Marcas de tiempo a nivel de segmento y de token, utiles para subtitulado y alineacion.
- Deteccion automatica de idioma en las variantes multilingues.
- Variantes `.en` especializadas en audio en ingles, con menor tamano y sin capacidad multilingue.
- No soporta tool calling ni function calling: es un modelo ASR, no un modelo de instrucciones.
- No soporta modo de razonamiento extendido ni etiquetas think.
- No tiene capacidades de vision ni de audio generativo: solo entrada de audio y salida de texto.

## Casos de uso

- Subtitulado y transcripcion de video en produccion: se usa `whisper-large-v3-Q6_K.gguf` con transcribe.cpp para generar transcripciones con marcas de tiempo, aprovechando la ventana de 30 segundos y la salida estructurada del decoder.
- Actas de reuniones y notas de voz: las variantes `small` y `medium` en Q6_K (212 MB y 648 MB) permiten transcripcion local en equipos sin GPU dedicada, con latencia aceptable para audio de varios minutos.
- Dictado en aplicaciones de escritorio: `whisper-base-Q6_K.gguf` (68 MB) o `whisper-tiny-Q6_K.gguf` (45 MB) son adecuados para transcripcion en tiempo casi real en CPU, integrados en el cliente mediante transcribe.cpp.
- Indexado y busqueda de archivos de audio: transcripcion por lotes de un corpus de grabaciones con `large-v3` para generar texto indexable y busqueda semantica posterior.
- Traduccion de contenido audiovisual en ingles: las variantes multilingues permiten traducir audio en otros idiomas a texto en ingles en una sola pasada, sin pipeline separado de traduccion.
- Accesibilidad en aplicaciones moviles o embebidas: los ficheros tiny y base, de menos de 70 MB, caben en dispositivos con memoria limitada y permiten transcripcion offline sin conexion.
- Verificacion de integridad en pipelines de distribucion: al ser espejos byte a byte con SHA-256 publicado, se pueden usar como origen fiable en builds reproducibles de Wavery Studio o de cualquier cliente de transcribe.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de WER, MMLU ni de ningun otro conjunto de evaluacion; solo documenta ficheros, cuantizacion, tamanos y hashes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial en la informacion proporcionada. Como referencia de orden de magnitud, el tamano en disco de cada fichero Q6_K (45 MB en tiny, 68 MB en base, 212 MB en small, 648 MB en medium, 1,3 GB en large) da una cota inferior del espacio de pesos en memoria; el pico real depende del runtime y de la ventana de audio.
- GPU recomendadas: no disponible en la informacion proporcionada. Los modelos tiny, base y small son candidatos razonables para GPU de consumo; medium y large requieren mas memoria y encajan mejor en GPU de gama alta o profesional.
- Cabe en GPU de consumo: si para las variantes tiny, base y small por tamano de pesos; medium y large dependen de la VRAM disponible y del backend.
- Opciones de despliegue: transcribe.cpp 0.6.0 (runtime objetivo de estos GGUF). No se documenta compatibilidad con vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| getwavery/whisper (Q6_K) | No disponible (diez variantes de Whisper) | Ventanas de 30 s | GGUF | Apache-2.0 | Hugging Face, repo espejo |
| openai/whisper-large-v3 | No disponible en la informacion | Ventanas de 30 s | PyTorch / safetensors | Apache-2.0 | Hugging Face, modelo original |
| handy-computer/whisper-large-v3-gguf | No disponible en la informacion | Ventanas de 30 s | GGUF | Apache-2.0 | Hugging Face, origen de la conversion |

La diferencia entre este repositorio y los anteriores no es de arquitectura ni de calidad: los pesos son identicos byte a byte. La diferencia es operativa (espejo controlado por el desarrollador, nombres versionados, hashes publicados).

## Limitaciones y advertencias

- Es un espejo de conversiones, no un modelo entrenado por getwavery: cualquier limitacion de Whisper aplica integramente (alucinacion en audio con ruido o silencio, errores en acentos y nombres propios, dependencia del idioma detectado).
- Las variantes `.en` solo cubren audio en ingles; usarlas con otro idioma produce transcripciones incorrectas.
- La cuantizacion Q6_K introduce una perdida de precision frente a los pesos originales; no se han publicado evaluaciones del impacto en WER.
- La licencia Apache-2.0 permite uso comercial, pero la atribucion a OpenAI y el aviso de licencia deben conservarse al redistribuir.
- El repositorio tiene 0 descargas y 0 likes y fue creado en 2026-12-18: no hay evidencia publica de uso ni de validacion por terceros.
- El recuento de parametros no esta verificado y no debe inferirse del tamano del repo.
- La compatibilidad esta orientada a transcribe.cpp 0.6.0; otros runtimes GGUF pueden no cargar estos ficheros.
- No se documentan idiomas soportados en la metadata del repo; debe consultarse la model card de cada modelo base de OpenAI.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/getwavery/whisper
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Modelos base en OpenAI: https://huggingface.co/openai/whisper-tiny, https://huggingface.co/openai/whisper-tiny.en, https://huggingface.co/openai/whisper-base, https://huggingface.co/openai/whisper-base.en, https://huggingface.co/openai/whisper-small, https://huggingface.co/openai/whisper-small.en, https://huggingface.co/openai/whisper-medium, https://huggingface.co/openai/whisper-medium.en, https://huggingface.co/openai/whisper-large-v2, https://huggingface.co/openai/whisper-large-v3
- Repositorios de origen de las conversiones: https://huggingface.co/handy-computer/whisper-tiny-gguf, https://huggingface.co/handy-computer/whisper-tiny.en-gguf, https://huggingface.co/handy-computer/whisper-base-gguf, https://huggingface.co/handy-computer/whisper-base.en-gguf, https://huggingface.co/handy-computer/whisper-small-gguf, https://huggingface.co/handy-computer/whisper-small.en-gguf, https://huggingface.co/handy-computer/whisper-medium-gguf, https://huggingface.co/handy-computer/whisper-medium.en-gguf, https://huggingface.co/handy-computer/whisper-large-v2-gguf, https://huggingface.co/handy-computer/whisper-large-v3-gguf
