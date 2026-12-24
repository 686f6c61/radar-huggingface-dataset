# mobilint/whisper-large-v2-aries-rb

## Resumen

`mobilint/whisper-large-v2-aries-rb` es una version compilada y cuantizada de Whisper large-v2 de OpenAI, preparada por Mobilint para su acelerador NPU aries-rb. No es un modelo nuevo: es el mismo checkpoint de reconocimiento automatico del habla (ASR) de 1.550 millones de parametros, transformado a un formato propietario (`.mxq`) con pesos de 8 bits y activaciones mixtas de 8 y 16 bits, pensado para ejecutarse en hardware dedicado.

El paquete incluye el encoder y el decoder compilados por separado (654,9 MB y 959,8 MB en `.mxq`), ademas de un `model.safetensors` de 267,8 MB con los tensores no compilados, un script proxy (`proxy_whisper.py`) y el runtime `transformers-mblt` en PyPI. Se distribuye bajo licencia Apache-2.0, la misma del modelo original, sin derechos adicionales.

Su relevancia es acotada pero clara: permite desplegar ASR de alta calidad en el NPU aries-rb con una retencion de precision respecto al modelo float del 98,25% en FLEURS multilingue y una tasa de error de palabra (WER) de 4,20% en ingles estadounidense. Es una pieza de despliegue de borde (edge inference), no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper, modelo base openai/whisper-large-v2) compilado para NPU aries-rb |
| Parametros totales | 1.550 millones (66.960.640 segun metadatos del Hub; el dato del README de OpenAI es 1.550 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens en decoder (`maxSequenceLength` y `maxCacheLength`); ventana de audio estandar de Whisper de 30 segundos |
| Tipos de cuantizacion | Formatos `.mxq` propietarios: pesos INT8 en todas las proyecciones; activaciones INT8 en query/key/value/head/router y INT16 en output/ffn.up/ffn.gate/ffn.down |
| Idiomas soportados | no disponible en la informacion de la model card (herencia de Whisper large-v2: multilingue, sin listado explicitado) |
| Licencia | Apache-2.0 (heredada de openai/whisper-large-v2, sin derechos adicionales) |
| Formato de pesos | `.mxq` (propietario Mobilint) + `model.safetensors` + `HF_RUNTIME_MANIFEST.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper large-v2: un transformer encoder-decoder entrenado por OpenAI sobre pares audio-transcripcion para reconocimiento automatico del habla multilingue y traduccion de voz. No hay entrenamiento adicional: esta publicacion es un proceso de compilacion y cuantizacion post-entrenamiento.

El detalle tecnico propio de esta version es la configuracion de compilacion. Tanto encoder como decoder usan un esquema de inferencia `all`, modo de core `single`, batch runtime de 1 y cores designados (core `0:0:0` para el encoder, `0:1:0` para el decoder). La variante se identifica como `m3-hqsym-bcoff-head-floor`, con calibracion realizada sobre el dataset `mobilint/whisper-large-v2_CalibrationDataset`. El decoder tiene `maxCoreDataLength` de 128 y caches de prefilling vacios. No hay overrides de bits por capa: todas las capas comparten el mismo esquema INT8/INT16.

## Capacidades

- Reconocimiento automatico del habla (ASR): transcripcion de audio a texto, con la calidad heredada de Whisper large-v2.
- Traduccion de voz: capacidades multilingues de Whisper large-v2 (traduccion a ingles de audio en otros idiomas), aunque la model card no las lista explicitamente.
- Segmentacion y timestamps: herencia del tokenizer y configuracion de generacion de Whisper.
- Ejecucion en NPU aries-rb: el modelo esta compilado para ese acelerador, con runtime a traves de `transformers-mblt`.
- No soporta tool calling, agentes ni razonamiento multi-paso: no es un LLM generativo general.
- Sin capacidades de vision ni audio-beyond-ASR (no es un modelo multimodal tipo audio-LLM).
- El script `proxy_whisper.py` y `trust_remote_code=True` son necesarios para cargar el modelo con la libreria `transformers`.

## Casos de uso

- Transcripcion de reuniones en tiempo casi real en dispositivos con NPU aries-rb: el modelo procesa audio de 30 segundos por ventana y produce transcripciones con WER del 4,20% en ingles estadounidense sobre FLEURS, adecuado para capturas de notas reunidas en el propio dispositivo sin enviar audio a la nube.
- Subtitulado de video en produccion de borde: compilado para NPU dedicado con batch 1, encaja en pipelines de transcripcion de flujos de video en directo donde la latencia y el consumo energetico importan mas que el throughput agregado.
- Asistentes de voz locales: integrado en aplicaciones de escritorio o embebidas con acceso a grupos de altavoces, el modelo ejecuta la transcripcion dentro del dispositivo, evitando la exposicion de audio privado.
- Archivado y busqueda de contenido multimedia: transcripcion masiva offline de grabaciones en un dispositivo con aries-rb; el WER bajo en multilingue (macro error rate 11,15% en FLEURS frente al 10,96% del float) permite indexar audio historico para busqueda textual.
- Accesibilidad: generacion de subtitulos automaticos en kioscos o pantallas interactivas con el NPU aries-rb, con el modelo cargado una vez y reutilizado en sesiones consecutivas por batch de 1.
- Traduccion de audio en aplicaciones de atencion al publico: uso de las capacidades multilingues de Whisper large-v2 para transcribir y traducir audio de entrada en entornos con idiomas mezclados; la retencion del 98,25% frente al modelo float indica que la cuantizacion apenas degrada la precision.

## Benchmarks y rendimiento

Evaluacion publicada en la model card, con el modelo float evaluado sobre el mismo conjunto y protocolo:

| Benchmark | Protocolo | Conjunto | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|---|
| FLEURS | fleurs/fleurs-whisper-macro@1 | fleurs/test/first20-per-config-339 | 339 | Macro Error Rate | 0,1115 | 0,1096 | 98,25% |
| FLEURS | fleurs/fleurs-whisper-macro@1 | fleurs/test/en_us-all-647 | 647 | WER | 0,0420 | 0,0428 | 101,80% |

Conjuntos de evaluacion utilizados: `mobilint/fleurs-test-first20-per-config-339_EvaluationDataset` y `mobilint/fleurs-test-en_us-all-647_EvaluationDataset`. No se han publicado otros benchmarks comparativos con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible. El modelo no se ejecuta en GPU; esta compilado para el NPU aries-rb de Mobilint. El paquete ocupa 3,8 GB en disco (encoder y decoder `.mxq` suman unos 1,61 GB; el resto son archivos de tokenizer, configuracion y safetensors).
- GPU recomendadas: no aplica, hardware objetivo es el NPU aries-rb (core `0:0:0` para encoder, `0:1:0` para decoder).
- Consumer GPU: no es el objetivo de esta publicacion. No estan documentadas opciones de ejecucion en GPU con los archivos `.mxq`.
- Opciones de despliegue: `transformers` con el paquete `transformers-mblt==0.1.0` (PyPI) y `trust_remote_code=True`; el runtime de Mobilint. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. La configuracion de runtime es batch 1, lo que limita el throughput agregado a inferencia secuencial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/whisper-large-v2-aries-rb | 1.550 M | 512 tokens en decoder | FLEURS en_us WER 4,20% (NPU) | Apache-2.0 | Hugging Face, requiere NPU aries-rb y `transformers-mblt` |
| openai/whisper-large-v2 | 1.550 M | 512 tokens en decoder | Referencia float: FLEURS en_us WER 4,28%; macro error 10,96% | Apache-2.0 | Hugging Face, ejecutable en GPU/CPU |
| openai/whisper-large-v3 | no disponible en la informacion | no disponible | no disponible | Apache-2.0 | Hugging Face |

Los dos primeros son el mismo modelo en formatos distintos: la version de Mobilint esta cuantizada a INT8/INT16 y compilada para NPU, con una retencion del 98,25% (macro) y 101,80% (WER en ingles) frente a la float. No se dispone de datos de benchmarks de whisper-large-v3 para una comparacion numerica.

## Limitaciones y advertencias

- El modelo esta atado al hardware aries-rb: los archivos `.mxq` no son portables a GPU ni CPU sin soporte del runtime de Mobilint. No es un sustituto drop-in de `openai/whisper-large-v2` en entornos genericos.
- Requiere `trust_remote_code=True` y el paquete `transformers-mblt==0.1.0`, lo que implica ejecutar codigo del autor; revisar `proxy_whisper.py` antes de produccion.
- Contexto maximo de 512 tokens en el decoder y audio por ventana de 30 segundos: audios largos deben segmentarse, con riesgo de cortes en frases y perdida de coherencia entre segmentos.
- Riesgo de alucinacion heredado de Whisper large-v2 en audio ruidoso, silencioso o con idiomas poco representados; la model card no documenta filtros adicionales.
- Idiomas soportados no detallados en la model card; la cobertura multilingue se hereda del modelo base sin verificacion especifica sobre esta compilacion.
- Licencia Apache-2.0 sin derechos adicionales: se mantiene la atribucion de OpenAI y no se conceden permisos extra por parte de Mobilint.
- Batch runtime fijado en 1 y modo de core `single`: el throughput agregado dependera del numero de dispositivos, no de paralelizar peticiones en un mismo NPU.
- Datos de calibracion y evaluacion publicados por Mobilint (pertenecen al propio autor del modelo compilado); validar con conjuntos propios antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/whisper-large-v2-aries-rb
- Modelo base: https://huggingface.co/openai/whisper-large-v2
- Commit del checkpoint base: https://huggingface.co/openai/whisper-large-v2/tree/ae4642769ce2ad8fc292556ccea8e901f1530655
- Dataset de calibracion: https://huggingface.co/datasets/mobilint/whisper-large-v2_CalibrationDataset
- Conjunto de evaluacion FLEURS first20-per-config-339: https://huggingface.co/datasets/mobilint/fleurs-test-first20-per-config-339_EvaluationDataset
- Conjunto de evaluacion FLEURS en_us-all-647: https://huggingface.co/datasets/mobilint/fleurs-test-en_us-all-647_EvaluationDataset
