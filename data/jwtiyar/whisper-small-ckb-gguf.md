# jwtiyar/whisper-small-ckb-gguf

## Resumen

`jwtiyar/whisper-small-ckb-gguf` es una cuantizacion Q8_0 en formato GGUF del modelo de reconocimiento automatico del habla `jwtiyar/whisper-small-ckb`, un ajuste fino de OpenAI Whisper Small para kurdo central (sorani, codigo `ckb`). Lo publica el usuario jwtiyar y esta pensado para ejecutarse en `transcribe.cpp` y en la aplicacion Hex, no en `whisper.cpp` clasico. El archivo pesa unos 258 MB y contiene 242 millones de parametros en 481 tensores.

El modelo resuelve la transcripcion de voz en sorani, un idioma con muy poca cobertura en los sistemas ASR comerciales. Sobre el checkpoint fuente, el autor declara un WER normalizado del 20,15 % y un CER del 7,59 % en 500 clips de desarrollo de Common Voice 28 con hablantes disjuntos, frente al 62,90 % de WER del modelo base `razhan/whisper-small-ckb`. El formato GGUF Q8_0 permite desplegarlo en CPU o GPU con requisitos de memoria muy bajos.

La relevancia actual es practica: ofrece una ruta de despliegue autocontenida (un unico archivo) para transcripcion en kurdo central con licencia Apache 2.0, aunque con una limitacion importante: Whisper no tiene token nativo de idioma para `ckb`, por lo que hay que decodificar forzando `language="fa"`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Small) |
| Parametros totales | 241.751.392 (242 M segun la model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (ventana de audio estandar de Whisper de 30 s; no confirmado en la informacion) |
| Tipos de cuantizacion | Q8_0 (formato GGUF v3 de transcribe.cpp) |
| Idiomas soportados | Kurdo central / sorani (`ckb`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `whisper-small-ckb-Q8_0.gguf`, ~258 MB); no compatible con `.bin` de whisper.cpp |
| Modelo base | `jwtiyar/whisper-small-ckb` |
| Tensores | 481 |
| Repo en Hub | 0,3 GB |

## Arquitectura y entrenamiento

Se trata de un Whisper Small (transformer encoder-decoder con atencion completa) ajustado para kurdo central a partir de `jwtiyar/whisper-small-ckb`, que a su vez parte de `openai/whisper-small`. Esta publicacion concreta es unicamente una conversion/cuantizacion a Q8_0 en GGUF v3 para `transcribe.cpp` y Hex; el entrenamiento se realizo sobre el checkpoint fuente.

Segun la model card, el entrenamiento del checkpoint fuente uso voz leida publica de Mozilla Common Voice 28 en kurdo central; no se incluyo audio privado ni personal. Los datos de entrenamiento no contenian tokens de marcas de tiempo ni clips de silencio. No se informa del numero de tokens de audio, de la composicion exacta del dataset ni de si hubo RLHF o DPO. El codigo de entrenamiento y evaluacion esta en `github.com/jwtiyar/kurdish-asr` bajo licencia MIT.

## Capacidades

- Reconocimiento automatico del habla (ASR) en kurdo central (sorani) a partir de audio.
- Transcripcion con normalizacion formal sorani en la salida: `ھ` (U+06BE) para /h/, `ە` (U+06D5) para /æ/, y normalizacion de `ی` y `ک`.
- Decodificacion en modo transcripcion forzando `language="fa"` y `task="transcribe"`, dado que Whisper carece de token nativo para `ckb`.
- Soporte de marcas de tiempo: la model card indica que los datos de entrenamiento no incluian tokens de timestamp; usar VAD o `--timestamps none`.
- Ejecucion local via `transcribe.cpp` (CLI) y via Hex (importacion de modelo y uso con `--language fa`).
- No se documentan capacidades de traduccion, vision, audio-vision, tool calling, agentes ni modo de razonamiento; son un modelo ASR puro.

## Casos de uso

- Transcripcion de grabaciones en sorani de forma local y ligera: con un archivo de 258 MB y cuantizacion Q8_0, se puede integrar en equipos sin GPU dedicada para convertir audios de voz leida en texto.
- Subtitulado y documentacion en kurdo central: el modelo permite obtener transcripciones de contenido hablado para generar borradores de subtitulos o transcripciones que luego revisa un hablante nativo.
- Aplicaciones de dictado en escritorio: Hex ya soporta dictado con VAD incorporado, lo que encaja con el caso de introducir texto en sorani sin teclear.
- Procesamiento por lotes de corpus de voz en investigacion: el codigo MIT en `kurdish-asr` y el GGUF permiten reproducir o ampliar evaluaciones con Common Voice 28 en entornos de investigacion.
- Asistencia a archivistas y medios locales: transcripcion de entrevistas o programas de radio en kurdo central para indexacion y busqueda textual.
- Integracion en pipelines de transcripcion con preprocesado VAD: como el entrenamiento no incluyo clips de silencio, combinar un detector de actividad de voz con `transcribe.cpp --timestamps none` permite transcribir archivos largos con pausas.
- Evaluacion comparativa de modelos ASR de bajo recurso: sirve como referencia cuantizada para comparar frente a checkpoints en transformers o CTranslate2 del mismo modelo base.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card. La evaluacion se realizo con el checkpoint fuente sobre 500 clips de desarrollo de Common Voice 28 en kurdo central con hablantes disjuntos (`SEED = 42`, `DEV_SPEAKER_FRACTION = 0.05`), con normalizacion formal sorani (plegado de `ھ` a `ه` solo durante el scoring).

| Modelo | WER dev | CER dev | Notas |
|---|---:|---:|---|
| `razhan/whisper-small-ckb` | 62,90 % | No disponible | Baseline sobre hablantes no vistos de CV28 |
| `jwtiyar/whisper-small-ckb` | 20,15 % | 7,59 % | Checkpoint fuente cuantizado aqui a Q8_0 GGUF |

Las metricas no estan verificadas (`verified: false` en el model-index). No se han publicado resultados de benchmarks adicionales del archivo GGUF cuantizado en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el archivo GGUF Q8_0 pesa aproximadamente 258 MB, por lo que cabe holgadamente en cualquier memoria de sistema o GPU consumer.
- GPU recomendadas: no disponibles en la informacion; por tamano, cualquier GPU consumer (incluidas RTX 3090/4090 o tarjetas de gama media) es suficiente. Tambien funciona en CPU.
- Cabe en GPU consumer y en CPU: si, dado el tamano de ~258 MB en Q8_0.
- Opciones de despliegue: `transcribe.cpp` (`transcribe-cli --model ./whisper-small-ckb-Q8_0.gguf -l fa --timestamps none sample.wav`) y Hex (`hex model import` y `hex model use --language fa`). No funciona con aplicaciones que esperan `.bin` legacy de `whisper.cpp`. Para `transformers` o CTranslate2 hay que usar el checkpoint `jwtiyar/whisper-small-ckb`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto / ventana | WER dev CV28 (ckb) | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| `jwtiyar/whisper-small-ckb-gguf` | 242 M | GGUF Q8_0 (transcribe.cpp) | No disponible | 20,15 % (checkpoint fuente) | Apache 2.0 | Hugging Face |
| `jwtiyar/whisper-small-ckb` | No disponible | transformers y CTranslate2 `ct2/` | No disponible | 20,15 % | Apache 2.0 | Hugging Face |
| `razhan/whisper-small-ckb` | No disponible | No disponible | No disponible | 62,90 % | No disponible | Hugging Face |
| `openai/whisper-small` | No disponible | No disponible | No disponible | No disponible (sin ajuste ckb) | MIT | Hugging Face |

## Limitaciones y advertencias

- Whisper no tiene token nativo para kurdo (`ckb`): es obligatorio decodificar con `language="fa"` y `task="transcribe"`; otros ajustes de idioma pueden degradar la salida.
- El formato GGUF es especifico de `transcribe.cpp` y Hex; no es compatible con aplicaciones que esperan archivos `.bin` legacy de `whisper.cpp`.
- Los datos de entrenamiento no incluian tokens de marcas de tiempo ni clips de silencio: conviene usar VAD o `--timestamps none` para audios con silencios largos.
- Los terminos tecnicos en ingles mezclados en el habla pueden transcribirse foneticamente en escritura kurda.
- Sesgos y tasas de alucinacion: no se documentan en la informacion disponible; al ser entrenado solo con voz leida de Common Voice 28, el dominio es limitado a voz leida.
- Las metricas declaradas no estan verificadas (`verified: false`) y corresponden al checkpoint fuente, no necesariamente al GGUF Q8_0.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe cumplir los avisos de atribucion; el codigo de entrenamiento en `kurdish-asr` es MIT y los datos Common Voice 28.0 ckb son CC0.

## Enlaces

- Hugging Face (modelo GGUF): https://huggingface.co/jwtiyar/whisper-small-ckb-gguf
- Checkpoint fuente: https://huggingface.co/jwtiyar/whisper-small-ckb
- Baseline: https://huggingface.co/razhan/whisper-small-ckb
- Modelo base de OpenAI: https://huggingface.co/openai/whisper-small
- Codigo de entrenamiento y evaluacion: https://github.com/jwtiyar/kurdish-asr
- `transcribe.cpp`: https://github.com/handy-computer/transcribe.cpp
- Hex: https://github.com/anomalyco/hex
- Descarga directa del archivo: https://huggingface.co/jwtiyar/whisper-small-ckb-gguf/resolve/main/whisper-small-ckb-Q8_0.gguf
