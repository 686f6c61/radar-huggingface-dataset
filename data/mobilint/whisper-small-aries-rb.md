# mobilint/whisper-small-aries-rb

## Resumen

`mobilint/whisper-small-aries-rb` es una compilacion cuantizada de Whisper small de OpenAI preparada por Mobilint para ejecutarse en su acelerador NPU aries-rb. No es un modelo nuevo: es un artefacto de despliegue derivado de `openai/whisper-small` (checkpoint `973afd24965f72e36ca33b3055d56a652f456b4d`), con pesos convertidos a formato `.mxq` para el runtime propietario y una variante de compilacion llamada `m3-hqsym-bcoff-head-floor`.

El modelo resuelve reconocimiento automatico del habla (ASR) con la arquitectura encoder-decoder transformer de Whisper, y lo hace con pesos de 8 bits en proyecciones y activaciones de 8 o 16 bits segun la capa. Su relevancia actual es acotada pero tecnica: sirve para quien quiere ejecutar Whisper small en el NPU aries-rb de Mobilint con el paquete `transformers-mblt`, y ademas incluye una evaluacion reproducible frente al modelo en punto flotante (96,72 % de retencion macro en FLEURS). No esta pensado para inferencia en GPU convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) compilado para NPU aries-rb |
| Parametros totales | 40.176.384 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | `maxSequenceLength` 512 y `maxCacheLength` 512 en el decoder; `maxCoreDataLength` 128 |
| Tipos de cuantizacion | 8 bits en pesos; activaciones de 8 bits (query, key, value, head, router) y 16 bits (output, ffn.up, ffn.gate, ffn.down) |
| Idiomas soportados | no disponible (la tarjeta del modelo no enumera idiomas; la evaluacion solo cubre FLEURS, incluido `en_us`) |
| Licencia | Apache 2.0 (heredada de `openai/whisper-small`) |
| Formato de pesos | `decoder.mxq` (170.253.177 bytes), `encoder.mxq` (93.777.300 bytes) y `model.safetensors` (160.705.784 bytes) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper small: transformer encoder-decoder con 12 capas en cada torre y 384 dimensiones, disenado para traducir audio espectral a tokens de texto. En este repositorio los componentes se despliegan por separado en el NPU aries-rb: el `encoder` en el nucleo `0:0:0` y el `decoder` en el nucleo `0:1:0`, ambos con `Core mode: single`, `Inference scheme: all` y `Runtime batch size: 1`. El decoder tiene `maxSequenceLength` y `maxCacheLength` de 512 y un `maxCoreDataLength` de 128.

No se publican datos de entrenamiento propios: el modelo hereda los pesos de `openai/whisper-small` y solo aplica calibracion y compilacion cuantizada. El conjunto de calibracion es `mobilint/whisper-small_CalibrationDataset` (commit `6ef465419b2f7e9bd0626a029f9efc735d8e7b7d`) y la variante de compilacion es `m3-hqsym-bcoff-head-floor`, ejecutada en la run `20261222T185851Z-92a6d587`. No hay indicios de RLHF, DPO ni reentrenamiento adicional; el unico proceso diferencial es la cuantizacion simetrica de alto rango con desplazamiento de sesgo y ajuste de cabecera que sugiere el nombre de la variante.

## Capacidades

- Reconocimiento automatico del habla (pipeline `automatic-speech-recognition`) en modo no-batch, con tamano de lote de runtime fijo en 1.
- Transcripcion de audio a texto mediante el encoder-decoder de Whisper small, con ventana de decodificacion de 512 tokens (unos 30 segundos de audio en el diseno original de Whisper).
- Capacidad multilingue potencial heredada de Whisper small, aunque no se documenta el listado de idiomas en este repositorio.
- Sin datos sobre tool calling, function calling, modo agente, razonamiento multi-paso, vision, audio adicional o modo de pensamiento: la tarjeta no los menciona.
- Ejecucion con `trust_remote_code=True` y el paquete `transformers-mblt` version `0.1.0`, que aporta los ficheros `proxy_whisper.py` y `HF_RUNTIME_MANIFEST.json`.

## Casos de uso

- Transcripcion en dispositivos embebidos con NPU aries-rb: el modelo se carga desde `mobilint/whisper-small-aries-rb` con `transformers-mblt` y ejecuta encoder y decoder en dos nucleos separados del NPU, lo que encaja en cajas con aceleracion de borde y sin GPU.
- Subtitulado de audio de menos de 30 segundos en tiempo cuasi-real: la ventana de 512 tokens del decoder y el lote 1 del runtime permiten procesar clips cortos de forma determinista, con la retencion medida del 98,27 % en WER sobre `fleurs/test/en_us-all-647` (WER 0,0637 frente a 0,0626 en punto flotante).
- Evaluacion de calidad de cuantizacion en pipelines propios: los conjuntos `fleurs/test/first20-per-config-339` y `fleurs/test/en_us-all-647` permiten reproducir el protocolo `fleurs/fleurs-whisper-macro@1` y comparar contra el modelo float.
- Prototipado de ASR multilingue de bajo coste: al heredar los pesos de Whisper small, el modelo sirve para pruebas de transcripcion en varios idiomas en entornos de laboratorio con NPU antes de escalar a un despliegue en produccion.
- Verificacion de integracion de runtime: la manifiesta `HF_RUNTIME_MANIFEST.json` y los ficheros `.mxq` con SHA-256 documentados permiten validar que la carga en produccion es bit a bit la esperada.
- Bases para tareas derivadas de Whisper (traduccion de audio a texto, deteccion de idioma) si el pipeline de transformers-mblt expone los tokens de tarea correspondientes, siempre verificando el comportamiento real con `decoder.mxq`.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|---|
| FLEURS | `fleurs/fleurs-whisper-macro@1` | `fleurs/test/first20-per-config-339` | 339 | Macro Error Rate | 0,2069 | 0,2001 | 96,72 % |
| FLEURS | `fleurs/fleurs-whisper-macro@1` | `fleurs/test/en_us-all-647` | 647 | WER | 0,0637 | 0,0626 | 98,27 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La retencion se define como NPU/float para precision y float/NPU para tasa de error.

## Requisitos de hardware

- Plataforma objetivo: NPU Mobilint aries-rb, con el `encoder` en el nucleo `0:0:0` y el `decoder` en el nucleo `0:1:0`; no se describe despliegue fuera de esa plataforma.
- VRAM estimada en GPU: no disponible. El repo pseudocuanto pesa 2,2 GB, pero los pesos `.mxq` ocupan 170 MB (decoder) y 94 MB (encoder); el `model.safetensors` de 160 MB es el artefacto auxiliar en punto flotante.
- GPUs recomendadas: no aplica oficialmente. Aunque `model.safetensors` podria cargarse en GPU por tamano, la tarjeta no soporta ni documenta ejecucion fuera de aries-rb.
- Si cabe en GPU consumer: si, por tamano (equivale a Whisper small, ~40,2 M de parametros), pero carece de soporte oficial y de garantia de precision.
- Opciones de despliegue: `transformers-mblt` 0.1.0 con `AutoModelForSpeechSeq2Seq` y `AutoProcessor`, ambos con `trust_remote_code=True`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El runtime esta fijado a lote 1 y modo single-core, sin mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mobilint/whisper-small-aries-rb` | 40,2 M | 512 tokens (decoder) | WER 0,0637 en FLEURS `en_us`; Macro Error Rate 0,2069 | Apache 2.0 | Hugging Face; requiere aries-rb |
| `openai/whisper-small` | 40,2 M | 512 tokens (decoder) | WER 0,0626 en el mismo conjunto (referencia float) | Apache 2.0 | Hugging Face; ejecutable en cualquier plataforma compatible con transformers |
| Otros modelos ASR de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Acoplamiento total al hardware aries-rb: sin el NPU de Mobilint, los ficheros `.mxq` no son utiles y el flujo documentado depende de `transformers-mblt` 0.1.0.
- Ejecucion en lote 1 y core unico: no apta para cargas concurrentes sin particionar manualmente en varias instancias.
- Lista de idiomas no disponible: aunque Whisper small es multilingue, este repositorio no declara los idiomas soportados ni evalua mas que un subconjunto, por lo que la calidad fuera de `en_us` es una incognita.
- Riesgo de alucinacion y sesgos heredados de Whisper small en segmentos con ruido, silencio o audio de baja calidad.
- La cuantizacion introduce una perdida medida del 3,28 % en el macro error rate y del 1,73 % en WER para `en_us`; en otros idiomas o dominios acusticos esta perdida podria ser mayor.
- La licencia Apache 2.0 de `openai/whisper-small` se mantiene, pero el repo no concede derechos adicionales sobre los binarios `.mxq`; conviene revisar las condiciones del runtime de Mobilint antes de uso comercial.
- Cargar con `trust_remote_code=True` ejecuta codigo del autor (`proxy_whisper.py`), lo que implica revisar ese fichero antes de desplegarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/whisper-small-aries-rb
- Modelo base: https://huggingface.co/openai/whisper-small
- Conjunto de calibracion: https://huggingface.co/datasets/mobilint/whisper-small_CalibrationDataset/tree/6ef465419b2f7e9bd0626a029f9efc735d8e7b7d
- Conjunto de evaluacion FLEURS (macro): https://huggingface.co/datasets/mobilint/fleurs-test-first20-per-config-339_EvaluationDataset/tree/f7031db705290814ac1af9bb53d505bd0c0813de
- Conjunto de evaluacion FLEURS (`en_us`): https://huggingface.co/datasets/mobilint/fleurs-test-en_us-all-647_EvaluationDataset/tree/bda7a15d997515ab549eab5a153a036f3e944a50
- Paquete de ejecusion: `pip install transformers-mblt` (version citada en la tarjeta: 0.1.0)
