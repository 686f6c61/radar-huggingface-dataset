# mobilint/whisper-small-aries-rb

## Resumen

`mobilint/whisper-small-aries-rb` es una version compilada y cuantizada de Whisper small de OpenAI para la NPU aries-rb de Mobilint. No es un modelo entrenado desde cero: el repositorio contiene los artefactos de compilacion (grafos `.mxq` de encoder y decoder), los pesos en safetensors y un proxy de Python que permite cargarlo con `transformers` mediante el paquete `transformers-mblt`.

El modelo resuelve reconocimiento automatico del habla (ASR) en hardware dedicado de Mobilint, con pesos y activaciones cuantizados a 8 bits en la mayoria de proyecciones. Su relevancia esta en que permite desplegar Whisper small (unos 40 millones de parametros de pesos reportados en metadatos del Hub) en un acelerador NPU de bajo consumo, con una retencion de precision del 96,72 % en el error macro de FLEURS frente al modelo en coma flotante.

La compilacion se ejecuto con la variante `m3-hqsym-bcoff-head-floor` (run `20261222T185851Z-92a6d587`) y requiere `transformers-mblt==0.1.0`. El repositorio conserva la licencia Apache 2.0 del modelo base y no otorga derechos adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) compilado para NPU aries-rb; artefactos `.mxq` mas proxy `proxy_whisper.py` |
| Parametros totales | 40.176.384 (metadatos del Hub para los pesos completos) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | encoder/decoder limitados a `maxSequenceLength: 512` y `maxCacheLength: 512`; `maxCoreDataLength: 128` en el decoder |
| Tipos de cuantizacion | Pesos a 8 bits en todas las proyecciones; activaciones a 8 bits en query, key, value, head y router, y a 16 bits en output, ffn.up, ffn.gate y ffn.down (sin overrides por capa) |
| Idiomas soportados | no disponible (heredados de `openai/whisper-small`, no declarados en la model card de este repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors`, `encoder.mxq`, `decoder.mxq`, `config.json`, `generation_config.json` |

## Arquitectura y entrenamiento

Se trata de un Whisper small estandar (encoder-decoder transformer con atencion y capas feed-forward) que hereda el checkpoint `openai/whisper-small@973afd24965f72e36ca33b3055d56a652f456b4d`. Mobilint compilo por separado los modulos `encoder` y `decoder` para la NPU aries-rb, asignando el encoder al nucleo `0:0:0` y el decoder al nucleo `0:1:0`, ambos en modo `single` y con inferencia `all`. El decoder corre con batch de runtime 1 y cache de hasta 512 posiciones.

La cuantizacion se realizo con el dataset de calibracion publicado por Mobilint (`whisper-small_CalibrationDataset@6ef4654...`). El esquema `m3-hqsym-bcoff-head-floor` aplica pesos int8 simetricos y activaciones mixtas (8 y 16 bits) segun la proyeccion. No hay informacion sobre entrenamiento adicional, RLHF, DPO ni ajuste fino: el modelo es una transformacion de despliegue del checkpoint original, no un modelo reentrenado. El pipeline de evaluacion compara el modelo en NPU frente al modelo en coma flotante sobre los mismos conjuntos y muestras.

## Capacidades

- Reconocimiento automatico del habla (transcripcion audio a texto) en ingles estadounidense y multilingue segun lo heredado de Whisper small.
- Traduccion de voz a texto y deteccion de idioma, segun las capacidades heredadas del modelo base.
- Servicio de inferencia con batch 1 y secuencia maxima de 512 posiciones, adecuado para audio de duracion moderada por segmento.
- Soporte de ejecucion en NPU aries-rb mediante `transformers-mblt`.
- Soporte de tool calling / function calling: no disponible (es un modelo ASR, no un modelo conversacional con herramientas).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (vision, audio, pensamiento): solo entrada de audio; no hay modo de razonamiento ni vision.

## Casos de uso

- Transcripcion de llamadas de atencion al cliente: el modelo procesa audio en ventanas de hasta 512 tokens de secuencia con batch 1, suficiente para segmentos de conversacion transcritos en tiempo casi real sobre la NPU aries-rb.
- Subtitulado en tiempo real en dispositivos de borde: la compilacion para NPU reduce el consumo frente a una GPU, por lo que encaja en reproductores, kioscos o terminales sin refrigeracion activa.
- Generacion de transcripciones para actas de reuniones: el modelo puede ejecutarse localmente en un equipo con NPU aries-rb, evitando enviar audio a la nube.
- Evaluacion comparativa de cuantizacion: util para equipos que quieran medir la perdida de precision al pasar Whisper small a int8 en hardware dedicado, usando los conjuntos FLEURS publicados.
- Pipeline de investigacion en ASR multilingue: el modelo conserva la interfaz de `AutoModelForSpeechSeq2Seq`, por lo que se puede integrar en scripts de evaluacion ya existentes.
- Deteccion de idioma y transcripcion en cadenas de procesado de audio: al mantener la configuracion de generacion de Whisper, permite alimentar datos a sistemas de busqueda o indexado por voz.

## Benchmarks y rendimiento

Resultados publicados por el autor, comparados con el modelo en coma flotante sobre los mismos conjuntos:

| Benchmark | Protocolo | Conjunto | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|---|
| FLEURS | `fleurs/fleurs-whisper-macro@1` | `fleurs/test/first20-per-config-339` | 339 | Macro Error Rate | 0,2069 | 0,2001 | 96,72 % |
| FLEURS | `fleurs/fleurs-whisper-macro@1` | `fleurs/test/en_us-all-647` | 647 | WER | 0,0637 | 0,0626 | 98,27 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- NPU objetivo: aries-rb de Mobilint, con encoder en el nucleo `0:0:0` y decoder en `0:1:0`, ambos en modo `single`.
- VRAM estimada para inferencia en GPU: no disponible; los artefactos estan compilados para NPU y el repositorio ocupa 2,2 GB en total (incluyendo pesos y ficheros auxiliares).
- GPU recomendadas: no disponible; el modelo no esta pensado para ejecutarse en GPU con este repositorio.
- Compatibilidad con GPU de consumo: no disponible con los artefactos `.mxq`; los pesos safetensors podrian cargarse en `transformers` estandar, pero no hay datos de rendimiento.
- Opciones de despliegue: `transformers` con `transformers-mblt==0.1.0` y `trust_remote_code=True`; no se reportan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/whisper-small-aries-rb` | 40.176.384 | 512 tokens de secuencia (encoder/decoder), maxCacheLength 512 | FLEURS macro ER 0,2069 NPU / 0,2001 float; WER en_us 0,0637 NPU / 0,0626 float | Apache 2.0 | Hugging Face, con compilacion para NPU aries-rb |
| `openai/whisper-small` | ~244 M (segun documentacion de OpenAI) | 30 s de audio / 448 posiciones en Whisper estandar, no declarado en la model card | Referencia en coma flotante del mismo checkpoint | Apache 2.0 | Hugging Face, ampliamente disponible |
| Whisper small cuantizados de terceros (GGUF, int8 en CUDA) | ~244 M | Similar a Whisper small | no disponible en la informacion de esta ficha | Apache 2.0 en la mayoria | Comunidad, no verificado aqui |

La comparativa con alternativas concretas fuera de Whisper no se puede construir con la informacion disponible.

## Limitaciones y advertencias

- Es un modelo ASR, no un modelo de texto general: no conviene usarlo para generacion de texto libre, codigo ni razonamiento.
- La cuantizacion int8 introduce una perdida medible: la retencion del error macro en FLEURS baja al 96,72 % frente al 98,27 % del WER en ingles, por lo que en idiomas distintos del ingles el impacto puede ser mayor.
- El repositorio esta compilado especificamente para la NPU aries-rb; ejecutarlo fuera de esa plataforma con los ficheros `.mxq` no es posible sin recompilacion.
- Requiere `transformers-mblt==0.1.0` y `trust_remote_code=True`, lo que implica ejecutar codigo remoto del autor (`proxy_whisper.py`); conviene auditar ese fichero antes de usarlo en produccion.
- No se declaran idiomas soportados en la model card de esta version; hay que asumir los del modelo base y validar con datos propios.
- Batch de runtime fijo a 1 en decoder y sin overrides por capa: el throughput puede ser limitado en despliegues con muchas peticiones concurrentes.
- Riesgo de alucinacion de Whisper en audio con ruido, silencios o baja calidad, heredado del modelo base.
- La licencia Apache 2.0 se hereda del modelo base; el repositorio no otorga derechos adicionales ni garantias sobre la compilacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/whisper-small-aries-rb
- Modelo base: https://huggingface.co/openai/whisper-small
- Checkpoint base (commit): https://huggingface.co/openai/whisper-small/tree/973afd24965f72e36ca33b3055d56a652f456b4d
- Dataset de calibracion: https://huggingface.co/datasets/mobilint/whisper-small_CalibrationDataset/tree/6ef465419b2f7e9bd0626a029f9efc735d8e7b7d
- Conjunto de evaluacion FLEURS multiidioma: https://huggingface.co/datasets/mobilint/fleurs-test-first20-per-config-339_EvaluationDataset/tree/f7031db705290814ac1af9bb53d505bd0c0813de
- Conjunto de evaluacion FLEURS en_us: https://huggingface.co/datasets/mobilint/fleurs-test-en_us-all-647_EvaluationDataset/tree/bda7a15d997515ab549eab5a153a036f3e944a50
- Paquete `transformers-mblt` en PyPI: https://pypi.org/project/transformers-mblt/0.1.0/
