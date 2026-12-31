# jwtiyar/whisper-small-ckb

## Resumen

`jwtiyar/whisper-small-ckb` es un ajuste fino de Whisper-small para reconocimiento automatico del habla (ASR) en kurdo central (sorani, codigo `ckb`), publicado por el desarrollador jwtiyar. Parte del checkpoint `razhan/whisper-small-ckb`, a su vez derivado de `openai/whisper-small`, y se ha reentrenado durante 3 epocas sobre Mozilla Common Voice 28.0 en kurdo central, con aproximadamente 113 000 clips de entrenamiento limpios y una particion 95/5 disjunta por hablante.

El modelo resuelve un problema concreto: Whisper original no dispone de token de idioma nativo para kurdo central, por lo que la transcripcion en esta lengua requeria checkpoints adaptados y una convencion de decodificacion con `language="fa"`. Este ajuste reduce el WER en el conjunto de desarrollo de Common Voice 28 del 62,90 % del baseline al 20,15 %, una mejora de 42,75 puntos.

Su relevancia practica reside en que se distribuye en tres formatos listos para produccion: safetensors para `transformers` (~922 MB), un paquete CTranslate2 `int8` para `faster-whisper` (~238 MB) y un GGUF `Q8_0` para `transcribe.cpp` y Hex (~258 MB), lo que permite desplegarlo tanto en servidor como en equipos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper-small) para ASR |
| Parametros totales | no disponible (el autor advierte de que el recuento de parametros no esta verificado) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper, no confirmada en la informacion proporcionada) |
| Tipos de cuantizacion | safetensors (fp32/fp16 segun checkpoint), CTranslate2 `int8`, GGUF `Q8_0` |
| Idiomas soportados | kurdo central / sorani (`ckb`); decodificacion con `language="fa"` |
| Licencia | Apache 2.0 (pesos); codigo de entrenamiento MIT |
| Formato de pesos | safetensors, CTranslate2 (`ct2/`), GGUF (`Q8_0`) |

## Arquitectura y entrenamiento

La base es la arquitectura Whisper-small de OpenAI: un transformer encoder-decoder orientado a transcripcion de audio a texto, con entrada de audio mono a 16 kHz. El modelo se inicializa (warm start) desde `razhan/whisper-small-ckb` y se ajusta durante 3 epocas sobre Mozilla Common Voice 28.0 en kurdo central, con unos 113 000 clips depurados y una particion 95/5 disjunta por hablante para evitar fuga entre entrenamiento y desarrollo. No se documenta en la informacion disponible el uso de RLHF, DPO ni datos adicionales fuera de Common Voice.

Una parte relevante del trabajo es la normalizacion de etiquetas al sorani formal: la consonante `/h/` se representa como `ھ` (U+06BE), la vocal `/æ/` como `ە` (U+06D5), se sustituye la `ي` arabe (U+064A) por la `ی` kurda (U+06CC) y la `ك` arabe (U+0643) por la `ک` kurda (U+06A9), eliminando tatweel y diacriticos arabes. Ademas se descartaron 2 566 filas (2,22 %) con confusion de `ه` por `ە` procedentes de teclados arabes, manteniendo el conjunto de desarrollo sin cambios para preservar la comparabilidad. Como Whisper carece de token nativo de kurdo `ckb`, la decodificacion debe hacerse forzando `language="fa"` y `task="transcribe"`.

## Capacidades

- Transcripcion de voz a texto en kurdo central (sorani) con salida en escritura kurda formal.
- Reconocimiento de habla sobre audio a 16 kHz mono, compatible con el pipeline `automatic-speech-recognition` de Hugging Face.
- Ejecucion en tres ecosistemas distintos: `transformers` (PyTorch, safetensors), `faster-whisper` (CTranslate2 `int8`) y `transcribe.cpp` / Hex (GGUF `Q8_0`).
- Decodificacion con beam search (`beam_size=5`) y filtrado VAD en `faster-whisper` (`vad_filter=True`), recomendado por el autor.
- Salida en modo transcripcion pura (`task="transcribe"`); la informacion disponible no documenta soporte de traduccion ni de marcas de tiempo fiables.
- Capacidad multilingue limitada al kurdo central: la model card no declara otros idiomas, y los terminos tecnicos en ingles mezclados pueden transcribirse foneticamente en escritura kurda.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de ASR.

## Casos de uso

- Transcripcion de contenido audiovisual en sorani: el modelo convierte grabaciones de 16 kHz en texto con escritura kurda formal, lo que permite subtitular videos, podcasts o programas de radio en kurdo central, un idioma sin cobertura nativa en Whisper.
- Atencion al ciudadano en organismos publicos: servicio de dictado o transcripcion de llamadas y reclamaciones orales en kurdo central usando el paquete CTranslate2 `int8` (~238 MB), desplegable en CPU sin GPU dedicada.
- Archivado y busqueda de entrevistas orales: transcripcion por lotes de fondos de historia oral o entrevistas periodisticas para indexarlas y hacerlas consultables por texto.
- Dictado en escritorio para creadores de contenido en kurdo: el GGUF `Q8_0` (~258 MB) funciona con Hex en modo dictado, que incluye VAD integrado, y evita enviar audio a servicios en la nube.
- Integracion en aplicaciones moviles o edge: con `faster-whisper` en `int8` sobre CPU, el modelo cabe en dispositivos con pocos recursos, lo que permite transcripcion offline de notas de voz en kurdo.
- Generacion de subtitulos para plataformas educativas: transcripcion de clases y cursos en sorani para producir material accesible; el CER normalizado de 7,59 % indica una calidad de caracteres suficiente para revision humana ligera.
- Evaluacion comparativa de ASR de bajos recursos: el checkpoint sirve como referencia reproducible para investigacion en kurdo central, con codigo de entrenamiento y evaluacion bajo licencia MIT en `github.com/jwtiyar/kurdish-asr`.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre 500 clips de desarrollo de Common Voice 28 en kurdo central, disjuntos por hablante (`SEED = 42`, `DEV_SPEAKER_FRACTION = 0.05`), con normalizacion sorani formal y plegado de `ھ` a `ه` solo durante la evaluacion:

| Modelo | WER dev | CER dev | Notas |
|---|---:|---:|---|
| `razhan/whisper-small-ckb` | 62,90 % | no disponible | Baseline evaluado sobre hablantes no vistos de CV28 |
| `jwtiyar/whisper-small-ckb` | 20,15 % | 7,59 % | 42,75 puntos de WER por debajo del baseline; emite `ھ` (U+06BE) y `ە` (U+06D5) |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor no publica cifras. Como referencia de tamano de artefacto, el checkpoint safetensors ocupa ~922 MB y el paquete CTranslate2 `int8` ~238 MB; el GGUF `Q8_0` ~258 MB.
- GPU recomendadas: no disponibles en la informacion proporcionada. El modo `int8` de `faster-whisper` esta documentado por el autor con `device="cpu"`, de modo que la inferencia en CPU es una via soportada explicitamente.
- Cabe en GPU de consumo: no hay datos verificados del autor; el tamano del paquete cuantizado (~238 MB) es compatible con GPU de consumo, pero no se confirma en la documentacion disponible.
- Opciones de despliegue: `transformers` (PyTorch), `faster-whisper` con CTranslate2 `int8`, `transcribe.cpp` (`transcribe-cli`) y Hex con GGUF `Q8_0`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Recomendacion operativa del autor: usar VAD (integrado en Hex o `vad_filter=True` en `faster-whisper`) o `--timestamps none` al transcribir archivos con silencios largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | WER dev CV28 ckb | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jwtiyar/whisper-small-ckb` | no disponible (Whisper-small) | no disponible (Whisper, audio 30 s) | 20,15 % (CER 7,59 %) | Apache 2.0 | Hugging Face, safetensors + CTranslate2 int8 + GGUF Q8_0 |
| `razhan/whisper-small-ckb` | no disponible (Whisper-small) | no disponible | 62,90 % | Apache 2.0 (heredada) | Hugging Face |
| `openai/whisper-small` | no disponible en la informacion | no disponible | no disponible | MIT | Hugging Face |
| Otros ASR para kurdo central | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado unicamente con voz leida de Common Voice 28; el rendimiento en habla espontanea, dialectos distintos del sorani estandar o ruido de fondo no esta documentado.
- Los terminos tecnicos en ingles intercalados pueden transcribirse foneticamente en escritura kurda.
- Necesario forzar `language="fa"` y `task="transcribe"`: Whisper no tiene token nativo para `ckb`, y usar otro idioma degrada la salida.
- Las etiquetas de entrenamiento no incluian tokens de marca de tiempo ni clips de silencio, por lo que la transcripcion de audio con silencios largos requiere VAD o `--timestamps none`.
- Riesgo de alucinacion en pasajes de audio ambiguo o silencioso, propio de la familia Whisper; no hay evaluacion especifica de este extremo en la informacion disponible.
- El checkpoint elimina la confusion `ه` por `ە` en entrenamiento, pero el conjunto de desarrollo conserva esas filas, lo que debe tenerse en cuenta al comparar cifras con otros trabajos.
- Sesgos: no se documentan analisis de sesgo por genero, edad o acento; la cobertura de Common Voice depende de los hablantes que contribuyeron al corpus.
- Licencia Apache 2.0 en los pesos y MIT en el codigo de entrenamiento: uso comercial permitido, conservando avisos de licencia y atribucion a `openai/whisper-small` (MIT) y Common Voice 28.0 (CC0).
- Los resultados de benchmark estan declarados por el autor y no han sido verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jwtiyar/whisper-small-ckb
- Repositorio GGUF: https://huggingface.co/jwtiyar/whisper-small-ckb-gguf
- Modelo base: https://huggingface.co/razhan/whisper-small-ckb
- Modelo original: https://huggingface.co/openai/whisper-small
- Codigo de entrenamiento y evaluacion: https://github.com/jwtiyar/kurdish-asr
- `transcribe.cpp`: https://github.com/handy-computer/transcribe.cpp
- Hex: https://github.com/anomalyco/hex
