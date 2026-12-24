# mobilint/whisper-large-v3-aries-rb

## Resumen

whisper-large-v3-aries-rb es una compilación del modelo de reconocimiento automatico del habla (ASR) Whisper large-v3 de OpenAI, publicada por Mobilint para su acelerador NPU aries-rb. No es un modelo nuevo: es el checkpoint original de Whisper large-v3 (identificador `06f233fe06e710322aca913c1bc4249a0d71fce1`) convertido a los formatos `.mxq` que carga el runtime de la NPU, con cuantización de pesos a 8 bits y activaciones mixtas de 8 y 16 bits.

El modelo emplea la arquitectura encoder-decoder transformer de Whisper (66,96 millones de parametros en los metadatos del Hub) y resuelve transcripcion y traduccion de audio a texto. Su relevancia ahora es que permite ejecutar Whisper large-v3 sobre hardware dedicado de Mobilint con un alto porcentaje de retencion de precision frente al modelo en coma flotante (97,58 % en Macro Error Rate en FLEURS).

El paquete se distribuye como repo de Hugging Face compatible con la libreria `transformers-mblt` (PyPI, version 0.1.0), con el codigo proxy `proxy_whisper.py` y el manifiesto de runtime `HF_RUNTIME_MANIFEST.json` incluidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parametros totales | 66.961.920 (metadatos Hub; parametros de pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens en decoder (`maxSequenceLength` y `maxCacheLength`); ventana de audio no disponible |
| Tipos de cuantizacion | Pesos a 8 bits y activaciones a 8 o 16 bits segun proyeccion (compilacion `.mxq` para NPU) |
| Idiomas soportados | no disponible (model card sin lista explicita) |
| Licencia | apache-2.0 (heredada de `openai/whisper-large-v3`) |
| Formato de pesos | `.safetensors` (runtime) y `.mxq` (encoder y decoder compilados para aries-rb) |

Bit widths detallados del compilado, tanto en encoder como en decoder:

| Proyeccion | Peso (bits) | Activacion (bits) |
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

No hay overrides de bit-width por capa.

## Arquitectura y entrenamiento

Whisper large-v3 es un modelo seq2seq transformer con un encoder que procesa el espectrograma mel del audio y un decoder autorregresivo que genera tokens de texto, con soporte de tokens especiales para transcripcion, traduccion, marcas de tiempo y deteccion de idioma. En esta publicacion el decoder se compila con `maxSequenceLength` 512, `maxCacheLength` 512 y `maxCoreDataLength` 128, `inference scheme: all`, `core mode: single`, batch size de runtime 1 y core objetivo `0:1:0`; el encoder usa core objetivo `0:0:0`.

La cuantizacion se realizo con el esquema post-entrenamiento de Mobilint, usando el dataset de calibracion `mobilint/whisper-large-v3_CalibrationDataset` (variante `nde-baseline`, run `20261221T130256Z-682d24f2`). No hubo reentrenamiento ni fine-tuning: la model card indica que se conservan la licencia y la atribucion del modelo upstream sin conceder derechos adicionales. No se proporcionan datos sobre metodos de alineacion como RLHF o DPO porque el procedimiento de entrenamiento es el del Whisper original.

## Capacidades

- Reconocimiento automatico del habla (ASR) con el pipeline `automatic-speech-recognition`.
- Traduccion de audio a texto, como en el modelo Whisper large-v3 original.
- Generacion de marcas de tiempo y segmentacion, segun `generation_config.json` y tokens especiales del tokenizer.
- Deteccion de idioma integrada en el checkpoint original (aunque la lista explicita de idiomas no figura en la model card).
- Ejecucion en la NPU aries-rb de Mobilint mediante `transformers-mblt`.
- Soporte de cuantizacion int8 con activaciones mixtas.
- No hay informacion sobre tool calling, agentes, modo de pensamiento, vision ni audio de salida en la model card.

## Casos de uso

- Transcripcion de reuniones y notas de voz: el modelo permite generar texto con marcas de tiempo usando el decoder de 512 tokens de cache, y el paquete compilado permite desplegarlo en hardware aries-rb sin GPU.
- Subtitulado automatico de audio y video: la capacidad de traducir y de emitir marcas de tiempo permite construir pipelines de subtitulado con inferencia local en NPU.
- Traduccion de audio en tiempo real en dispositivos embebidos: el runtime de batch 1 y core unico encaja en escenarios de inferencia continua con baja presion de memoria.
- Evaluacion de calidad ASR en produccion: los resultados publicados en FLEURS (WER 0,0407 en ingles) dan una referencia para validar el despliegue del modelo cuantizado frente al float.
- Prototipado de aplicaciones de voz para dispositivos edge: al estar el modelo precompilado para `aries-rb`, se elimina el trabajo de cuantizacion y conversion manual.
- Cumplimiento de privacidad en transcripcion ona-premise: la ejecucion en NPU local evita enviar audio a servicios en la nube, con la licencia Apache 2.0 heredada del modelo original.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre FLEURS, comparando NPU (`nde-baseline`) frente al modelo en coma flotante con el mismo protocolo y conjunto de evaluacion:

| Benchmark | Protocolo | Conjunto | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|---|
| fleurs | fleurs/fleurs-whisper-macro@1 | fleurs/test/first20-per-config-339 | 339 | Macro Error Rate | 0.0990 | 0.0966 | 97,58 % |
| fleurs | fleurs/fleurs-whisper-macro@1 | fleurs/test/en_us-all-647 | 647 | WER | 0.0407 | 0.0411 | 101,01 % |

No se han publicado resultados de benchmarks en la informacion disponible para otros conjuntos (MMLU, HumanEval, GSM8K u otros); estos no aplican a la tarea ASR en todo caso.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; el repo ocupa 5,3 GB, y los ficheros compilados `decoder.mxq` (966 MB) y `encoder.mxq` (655 MB) dan una referencia del espacio de pesos en NPU.
- Dispositivo objetivo: NPU Mobilint aries-rb (`Target device: aries-rb`), core `0:0:0` para encoder y `0:1:0` para decoder.
- GPUs recomendadas: no aplica ni se especifica; el modelo esta compilado para NPU, no para GPU.
- Cabida en consumer GPU: no disponible; el formato `.mxq` requiere el runtime de Mobilint.
- Opciones de despliegue: `transformers-mblt` (PyPI, 0.1.0) con `trust_remote_code=True`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento FLEURS |
|---|---|---|---|---|---|
| mobilint/whisper-large-v3-aries-rb | 66.961.920 | 512 tokens en decoder | apache-2.0 | Hugging Face, requiere NPU aries-rb | Macro ER 0,0990; WER en_us 0,0407 |
| openai/whisper-large-v3 | ~1.550 millones | 448 tokens (configuracion original) | apache-2.0 | Hugging Face, GPU/CPU | Macro ER 0,0966 (float de referencia) |
| mobilint/whisper-large-v3 (otras variantes aries-rb) | no disponible | no disponible | apache-2.0 | no verificado en la informacion | no disponible |

La model card solo identifica `openai/whisper-large-v3` como modelo base y como referencia de evaluacion en coma flotante; no se documentan comparaciones con otros modelos ni otros proveedores.

## Limitaciones y advertencias

- El paquete esta compilado exclusivamente para la NPU aries-rb; fuera de ese hardware el formato `.mxq` no es utilizable sin el runtime especifico.
- Cuantizacion int8 con activaciones mixtas: la retencion frente a float puede variar segun dominio y audio; los datos solo cubren FLEURS.
- Batch size de runtime fijado en 1 y modo core unico, lo que limita paralelizacion y throughput en produccion.
- Decoder limitado a 512 tokens de secuencia y cache, lo que restringe audios largos y requiere segmentacion.
- Riesgo de alucinacion y errores en silencios o audio con ruido, inherente a Whisper; no se documenta mitigacion especifica.
- No se detalla la lista de idiomas ni el comportamiento fuera de ingles; la evaluacion publicada solo cubre ingles y el conjunto macro multilingue de 339 muestras.
- La licencia Apache 2.0 se hereda del modelo upstream; la model card indica que no se otorgan derechos adicionales.
- La model card original contiene etiquetas propias del proceso de compilacion y del manifiesto de runtime; conviene revisar el `HF_RUNTIME_MANIFEST.json` antes de la integracion.
- El repo tiene 0 descargas y 0 likes y se creo el 2026-04-07, lo que sugiere un despliegue reciente sin validacion comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/whisper-large-v3-aries-rb
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Dataset de calibracion: https://huggingface.co/datasets/mobilint/whisper-large-v3_CalibrationDataset/tree/e42a9aa74e6668230a85c5d7ae229320b3239733
- Conjunto de evaluacion FLEURS macro (339 muestras): https://huggingface.co/datasets/mobilint/fleurs-test-first20-per-config-339_EvaluationDataset/tree/f7031db705290814ac1af9bb53d505bd0c0813de
- Conjunto de evaluacion FLEURS en_us (647 muestras): https://huggingface.co/datasets/mobilint/fleurs-test-en_us-all-647_EvaluationDataset/tree/bda7a15d997515ab549eab5a153a036f3e944a50
- Libreria de runtime: `transformers-mblt` (PyPI, version 0.1.0); repositorio y documentacion no disponibles en la informacion proporcionada.
