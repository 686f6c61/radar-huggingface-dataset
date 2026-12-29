# mobilint/whisper-large-v3-aries-rb

## Resumen

Whisper large-v3 aries-rb es una version compilada y cuantizada del modelo de reconocimiento automatico del habla Whisper large-v3 de OpenAI, publicada por Mobilint para su acelerador NPU aries-rb. El repositorio no contiene el modelo en formato entrenable, sino los artefactos que carga el runtime de Mobilint: un encoder y un decoder compilados en formato `.mxq`, junto con un `model.safetensors` auxiliar de 133,9 MB y los ficheros de tokenizer y preprocesado necesarios.

El objetivo del modelo es ejecutar transcripcion de audio en el hardware aries-rb con pesos y activaciones cuantizados a 8 y 16 bits. La evaluacion publicada compara la precision en NPU frente al modelo en punto flotante sobre los mismos conjuntos de FLEURS, con una retencion del 97,58% en error macro y del 101,01% en WER para ingles estadounidense.

Es relevante ahora porque permite llevar Whisper large-v3 (arquitectura encoder-decoder de 66.961.920 parametros de pesos totales) a un dispositivo de inferencia especializado sin perder de forma apreciable la calidad del modelo original, y con una licencia Apache 2.0 heredada del upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parametros totales | 66.961.920 de pesos (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens en el decoder (`maxSequenceLength` y `maxCacheLength` = 512); ventana de audio de 30 s en Whisper |
| Tipos de cuantizacion | Pesos a 8 bits y activaciones mixtas a 8/16 bits en encoder y decoder; formato propietario `.mxq` |
| Idiomas soportados | no disponible en la ficha; hereda la cobertura multilingue de openai/whisper-large-v3 |
| Licencia | Apache 2.0 |
| Formato de pesos | `.mxq` (compilado para aries-rb), `model.safetensors`, tokenizer JSON |

Detalles adicionales de la compilacion:

| Componente | Esquema | Modo de nucleo | Nucleos objetivo | Lote en runtime |
|---|---|---|---|---|
| Encoder | `all` | single | `["0:0:0"]` | no disponible (el decoder indica batch 1) |
| Decoder | `all` | single | `["0:1:0"]` | 1 |

Anchos de bit por proyeccion, identicos en encoder y decoder:

| Proyeccion | Peso | Activacion |
|---|---|---|
| query | 8 | 8 |
| key | 8 | 8 |
| value | 8 | 8 |
| output | 8 | 16 |
| head | 8 | 8 |
| router | 8 | 8 |
| ffn.up | 8 | 16 |
| ffn.gate | 8 | 16 |
| ffn.down | 8 | 16 |

No hay sobreescritura de anchos por capa.

## Arquitectura y entrenamiento

La arquitectura base es Whisper large-v3, un transformer encoder-decoder de speech-to-text con 66,96 millones de parametros de pesos registrados en el Hub y una ventana de audio de 30 segundos. El modelo no se ha entrenado en este repositorio: los pesos provienen del checkpoint `openai/whisper-large-v3@06f233fe06e710322aca913c1bc4249a0d71fce1`, y Mobilint solo aplica un proceso de compilacion y cuantizacion para su NPU.

La cuantizacion usa un dataset de calibracion publico (`mobilint/whisper-large-v3_CalibrationDataset`, commit `e42a9aa74e6668230a85c5d7ae229320b3239733`) y produce la variante `nde-baseline`, ejecutada en el run `20261221T130256Z-682d24f2`. El decoder limita `maxCoreDataLength` a 128 y mantiene una cache de 512 posiciones. La inferencia requiere el paquete `transformers-mblt` (version evaluada 0.1.0) y `trust_remote_code=True`, porque el repositorio incluye `proxy_whisper.py` para cargar el modelo compilado. No se documentan en la informacion disponible detalles sobre datos de entrenamiento, RLHF/DPO ni innovaciones tecnicas del modelo original.

## Capacidades

- Reconocimiento automatico del habla (ASR) con salida de texto, en la tarea `automatic-speech-recognition`.
- Transcripcion de audio de hasta 30 segundos por ventana, con cache de decoder de 512 posiciones.
- Cobertura multilingue heredada de Whisper large-v3 (los idiomas exactos no se detallan en la ficha).
- Ejecucion en NPU aries-rb con cuantizacion 8/16 bits.
- Integracion mediante la libreria `transformers` con el paquete `transformers-mblt`.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripcion de audio en dispositivos aries-rb: el modelo compilado se carga con `transformers-mblt` y ejecuta el encoder y el decoder directamente en la NPU, lo que permite ASR local sin GPU.
- Subtitulado o actas de reuniones en ingles: la evaluacion en `fleurs/test/en_us-all-647` da un WER de 0.0407 en NPU, adecuado para transcripcion de voz en ingles con calidad cercana a la del modelo en punto flotante.
- Evaluacion de retencion de precision tras cuantizar: el factor de retencion del 97,58% en error macro permite decidir si la variante `nde-baseline` es aceptable antes de desplegarla.
- Procesado por lotes en runtime con batch 1: el decoder esta configurado para `Runtime batch size: 1`, por lo que encaja en pipelines secuenciales de transcripcion de ficheros.
- Integracion en aplicaciones Python existentes: al exponerse como `AutoModelForSpeechSeq2Seq` y `AutoProcessor`, se puede sustituir el modelo original por esta version compilada cambiando el identificador del repositorio.
- Reproduccion de resultados: los conjuntos de evaluacion y los commits estan publicados, lo que permite revalidar el WER y el error macro en el propio entorno.

## Benchmarks y rendimiento

Evaluacion publicada en la model card, con el modelo en punto flotante puntuado sobre los mismos conjuntos, protocolo y muestras. La retencion se define como NPU / float, o float / NPU cuando la metrica es una tasa de error.

| Benchmark | Protocolo | Conjunto de evaluacion | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|---|
| fleurs | fleurs/fleurs-whisper-macro@1 | fleurs/test/first20-per-config-339 | 339 | Macro Error Rate | 0.0990 | 0.0966 | 97.58% |
| fleurs | fleurs/fleurs-whisper-macro@1 | fleurs/test/en_us-all-647 | 647 | WER | 0.0407 | 0.0411 | 101.01% |

No hay otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Dispositivo objetivo: NPU Mobilint aries-rb, con el encoder en el nucleo `0:0:0` y el decoder en el nucleo `0:1:0`.
- El decoder esta compilado en modo de nucleo unico (`single`) y con batch 1.
- Tamano del repositorio: 5,3 GB, que incluye `decoder.mxq` (966.138.717 bytes), `encoder.mxq` (655.505.179 bytes) y `model.safetensors` (133.924.096 bytes).
- No es ejecutable en GPUs consumer como RTX 4090 ni en A100/H100 sin el runtime de Mobilint, ya que los pesos principales estan en formato `.mxq`.
- Opciones de despliegue: `transformers` con el paquete `transformers-mblt` (version evaluada 0.1.0) y `trust_remote_code=True`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/whisper-large-v3-aries-rb | 66.961.920 de pesos | 512 tokens de decoder; audio de 30 s | WER 0.0407 en fleurs en_us; error macro 0.0990 | Apache 2.0 | Hugging Face, requiere transformers-mblt y NPU aries-rb |
| openai/whisper-large-v3 | no disponible en la informacion | 512 tokens de decoder; audio de 30 s | float: WER 0.0411 en fleurs en_us; error macro 0.0966 | Apache 2.0 | Hugging Face, transformers estandar |
| Otras alternativas ASR | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa con datos es frente al modelo base en punto flotante, ya que la ficha no incluye informacion sobre otros sistemas ASR.

## Limitaciones y advertencias

- El modelo solo funciona en hardware aries-rb de Mobilint; los ficheros `.mxq` no son portables a GPU ni CPU.
- Requiere el paquete `transformers-mblt` (0.1.0 en la evaluacion) y `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio (`proxy_whisper.py`).
- El decoder esta limitado a batch 1, lo que reduce el rendimiento en escenarios de alto volumen.
- Los conjuntos de evaluacion son pequenos (339 y 647 muestras) y se centran en fleurs y en ingles estadounidense; no cubren todos los idiomas de Whisper large-v3.
- La cuantizacion a 8/16 bits introduce una pequena perdida de precision: la retencion en error macro es del 97,58%.
- No se documentan sesgos especificos, riesgo de alucinacion ni limitaciones de idioma en la informacion disponible.
- La licencia Apache 2.0 se hereda del upstream y el repositorio no concede derechos adicionales.
- El repositorio tiene 34 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/whisper-large-v3-aries-rb
- Modelo upstream: https://huggingface.co/openai/whisper-large-v3
- Checkpoint upstream: https://huggingface.co/openai/whisper-large-v3/tree/06f233fe06e710322aca913c1bc4249a0d71fce1
- Dataset de calibracion: https://huggingface.co/datasets/mobilint/whisper-large-v3_CalibrationDataset/tree/e42a9aa74e6668230a85c5d7ae229320b3239733
- Dataset de evaluacion (first20-per-config-339): https://huggingface.co/datasets/mobilint/fleurs-test-first20-per-config-339_EvaluationDataset/tree/f7031db705290814ac1af9bb53d505bd0c0813de
- Dataset de evaluacion (en_us-all-647): https://huggingface.co/datasets/mobilint/fleurs-test-en_us-all-647_EvaluationDataset/tree/bda7a15d997515ab549eab5a153a036f3e944a50
