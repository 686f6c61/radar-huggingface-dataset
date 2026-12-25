# jwtiyar/whisper-small-ckb

## Resumen

`jwtiyar/whisper-small-ckb` es un ajuste fino (*fine-tuning*) de Whisper-small para reconocimiento automático del habla (ASR) en kurdo central, tambien conocido como sorani (codigo de idioma `ckb`). Lo publica el usuario jwtiyar el 25 de diciembre de 2026 y parte del checkpoint `razhan/whisper-small-ckb`, que a su vez deriva de `openai/whisper-small`. El problema que aborda es la baja calidad del ASR en un idioma de bajos recursos: el modelo base de referencia obtenia un WER del 62,90 % sobre hablantes no vistos, mientras que esta version reporta un 20,15 % de WER y un 7,59 % de CER en el mismo conjunto de evaluacion.

La relevancia practica es doble: por un lado mejora sustancialmente la transcripcion en kurdo central con un modelo pequeno de 241,7 millones de parametros que puede ejecutarse en CPU; por otro, normaliza las etiquetas de entrenamiento a Unicode formal de sorani (uso de `ھ` U+06BE y `ە` U+06D5, y sustitucion de `ي` por `ی` y `ك` por `ک`), de modo que la salida es textualmente coherente con la ortografia normativa. El repositorio incluye tanto el checkpoint estandar de `transformers` en `safetensors` como un paquete cuantizado en CTranslate2 `int8` para `faster-whisper`.

Whisper-small tiene una ventana de contexto de audio de 30 segundos y una arquitectura encoder-decoder tipo transformer; al no existir un token de idioma nativo para kurdo en Whisper, la decodificacion debe forzarse con `language="fa"` y `task="transcribe"`. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper-small (encoder-decoder transformer) |
| Parametros totales | 241.734.912 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio (ventana estandar de Whisper) |
| Tipos de cuantizacion | CTranslate2 `int8` incluido en `ct2/`; el checkpoint `safetensors` se sirve en precision nativa (pesos ~922 MB) |
| Idiomas soportados | Kurdo central / sorani (`ckb`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (raiz) y CTranslate2 `int8` (`ct2/`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Whisper-small original de OpenAI, un transformer encoder-decoder con 241,7 millones de parametros y una ventana de audio fija de 30 segundos, sin cambios estructurales. El ajuste se realizo durante 3 epocas sobre Mozilla Common Voice 28.0 para kurdo central, con aproximadamente 113 000 clips de entrenamiento limpios y una particion estricta 95/5 por hablante (*speaker-disjoint*) para evitar fuga de datos entre entrenamiento y evaluacion. No se menciona el uso de RLHF ni DPO; se trata de un ajuste supervisado clasico con transcripciones de referencia.

La innovacion principal esta en la normalizacion de etiquetas a Unicode formal de sorani: consonantica `/h/` con `ھ` (U+06BE), vocalia `/æ/` con `ە` (U+06D5), sustitucion de `ي` por `ی` y de `ك` por `ک`, y eliminacion de tatweel y diacriticos arabigos. Ademas se filtraron 2 566 filas corruptas (el 2,22 % del total) generadas por teclado arabigo que escribian `ه` donde correspondia `ە`, manteniendo intacta la particion de desarrollo para una comparacion justa. Como Whisper carece de token nativo de kurdo, toda la decodificacion debe invocarse con `language="fa"`.

## Capacidades

- Reconocimiento automatico del habla para audio en kurdo central (sorani) a 16 kHz mono.
- Transcripcion con normalizacion ortografica formal de sorani en la salida.
- Evaluacion reportada de WER y CER sobre 500 clips de desarrollo de Common Voice 28 de hablantes disjuntos.
- Ejecucion en CPU mediante `faster-whisper` con cuantizacion `int8` y `beam_size=5`.
- Ejecucion en GPU mediante `transformers` con `WhisperForConditionalGeneration`.
- Soporte de procesamiento por lotes a traves de `WhisperProcessor`.
- No se documentan capacidades de traduccion, tool calling, agentes ni razonamiento multi-paso; el modelo es exclusivamente ASR.

## Casos de uso

- Subtitulado y transcripcion de contenidos audiovisuales en kurdo central: el modelo convierte audio de 16 kHz en texto con normalizacion ortografica formal, util para plataformas de video y medios de comunicacion kurdo-sorani.
- Digitacion de entrevistas y materiales orales para investigacion linguistica: con un CER del 7,59 % sobre hablantes no vistos, la revision manual del texto resultante es considerablemente menor que con el modelo base de referencia.
- Servicios de atencion telefonica o asistencia vocal en sorani: el modelo puede ejecutarse en CPU en `int8`, lo que permite transcripciones en tiempo real sin depender de GPUs dedicadas.
- Generacion de conjuntos de datos etiquetados para entrenar modelos posteriores: transcribir audios sin etiqueta y reutilizar las salidas como pseudoetiquetas para ampliar corpus de habla kurdo central.
- Accesibilidad para personas sordas y con discapacidad auditiva en comunidades sorani: transcripcion de reuniones y charlas en tiempo real con un modelo ligero de 238 MB en `int8`.
- Indexacion y busqueda de archivos de audio historicos o noticiarios: convertir horas de grabacion en texto buscable con un modelo que cabe en servidores modestos o incluso en portatiles.
- Integracion en aplicaciones moviles o sistemas embebidos con restricciones de memoria: el paquete CTranslate2 `int8` de ~238 MB es viable en entornos con poca RAM y sin acelerador grafico.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 500 clips de desarrollo de Common Voice 28.0 en kurdo central, particion *speaker-disjoint* con `SEED = 42` y `DEV_SPEAKER_FRACTION = 0.05`:

| Modelo | WER (dev) | CER (dev) | Notas |
|---|---:|---:|---|
| `razhan/whisper-small-ckb` | 62,90 % | — | Baseline evaluado sobre hablantes no vistos de CV28 |
| `jwtiyar/whisper-small-ckb` | 20,15 % | 7,59 % | Mejora de 42,75 puntos de WER; salida nativa con `ھ` (U+06BE) y `ە` (U+06D5) |

No se han publicado resultados de benchmarks en la informacion disponible fuera de los anteriores. Las metricas del model-index figuran con `verified: false`, es decir, son declaradas por el autor y no verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,0-1,5 GB en `safetensors` con precision nativa en fp16/fp32 (los pesos ocupan ~922 MB); ~0,3-0,5 GB con el paquete CTranslate2 `int8`.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; en la practica funcionan RTX 3050, RTX 4060, RTX 4090, A100 o H100, pero las GPU de gama alta no son necesarias dado el tamano del modelo.
- Cabe en GPU consumer: si, practicamente cualquier GPU consumer moderna e incluso GPU integradas; tambien se ejecuta en CPU sin acelerador dedicado mediante `faster-whisper` con `compute_type="int8"`.
- Opciones de despliegue: `transformers` (PyTorch, checkpoint raiz `model.safetensors`) y `faster-whisper` (CTranslate2, subcarpeta `ct2/`). No se indica soporte explicito para vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Rendimiento (WER dev CV28 ckb) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jwtiyar/whisper-small-ckb` | 241,7 M | 30 s | 20,15 % (CER 7,59 %) | Apache 2.0 | Hugging Face (rade: 0 descargas, 0 likes; creado 2026-12-25) |
| `razhan/whisper-small-ckb` | 241,7 M (estimado, misma familia Whisper-small) | 30 s | 62,90 % | Apache 2.0 (segun model card) | Hugging Face |
| `openai/whisper-small` | 244 M | 30 s | no disponible para `ckb` (sin token nativo de kurdo) | MIT | Hugging Face / OpenAI |

Los tres modelos comparten la misma arquitectura Whisper-small y la misma ventana de audio. La diferencia principal es el ajuste al dominio de kurdo central: el checkpoint de `jwtiyar` reduce el WER en 42,75 puntos respecto al baseline `razhan` sobre el mismo conjunto. Se desconoce el rendimiento de `openai/whisper-small` sin ajuste en `ckb`, porque el modelo no dispone de token de idioma kurdo y no se proporciona metrica.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entreno exclusivamente con habla leida de Mozilla Common Voice 28.0, por lo que puede degradarse con habla espontanea, dialectos o registros informales no representados en el corpus.
- Riesgo de alucinacion: como todo Whisper, puede generar texto plausible en segmentos sin voz o con audio de baja calidad; se recomienda usar decodificacion con VAD u opciones de supresion de no-voz.
- Limitaciones de contexto e idioma: la ventana de audio es de 30 segundos, y es obligatorio especificar `language="fa"` y `task="transcribe"` al decodificar, ya que Whisper no tiene token nativo de kurdo.
- Debilidad con terminos tecnicos en ingles: los prestamos tecnicos en ingles mezclados en el habla a menudo se transcriben de forma fonetica en alfabeto kurdo.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin obligaciones de copyleft; el corpus Common Voice 28.0 es CC0.
- Caveat importante para produccion: los benchmarks estan declarados por el autor con `verified: false`, y el modelo no ha sido validado de forma independiente; ademas, el repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere una adopcion incipiente.

## Enlaces

- Hugging Face: https://huggingface.co/jwtiyar/whisper-small-ckb
- Modelo base en Hugging Face: https://huggingface.co/razhan/whisper-small-ckb
- Modelo original de OpenAI: https://huggingface.co/openai/whisper-small
- Repositorio de scripts de entrenamiento y evaluacion: https://github.com/jwtiyar/kurdish-asr
