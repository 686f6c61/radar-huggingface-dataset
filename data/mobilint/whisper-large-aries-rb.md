# mobilint/whisper-large-aries-rb

## Resumen

Whisper Large para Mobilint Aries-RB es una compilación del modelo Whisper Large de OpenAI, adaptada y cuantizada por Mobilint para su acelerador NPU Aries-RB. Se trata de un modelo de reconocimiento automático del habla (ASR) de tipo encoder-decoder que convierte audio en texto, ahora con pesos y grafos de ejecución optimizados para el hardware propietario de Mobilint.

El checkpoint original de OpenAI (whisper-large) contiene alrededor de 67 millones de parámetros registrados en los metadatos del Hub, aunque Whisper Large en su versión float suele describirse con 1.550 millones de parámetros; el dato de metadatos debe interpretarse con cautela porque corresponde a la representación cuantizada publicada. El repositorio incluye los binarios `encoder.mxq` y `decoder.mxq` (propietarios del runtime de Mobilint), además de un `model.safetensors` con los pesos en formato estándar.

Es relevante porque muestra el patrón actual de despliegue de modelos open source en NPUs dedicadas: cuantización a 8 bits en pesos y activaciones, compilación específica de operadores y evaluación de retención frente al modelo float. El contexto máximo del decodificador está limitado a 512 tokens y el lote en tiempo de ejecución es 1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder Transformer (Whisper large) adaptada y compilada para NPU Mobilint Aries-RB |
| Parametros totales | ~67 millones segun metadatos del Hub (checkpoint cuantizado); se recomienda consultar el modelo base openai/whisper-large para el recuento en float |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens (maxSequenceLength y maxCacheLength del decodificador) |
| Tipos de cuantizacion | Pesos INT8 en todas las proyecciones (query, key, value, output, head, router, ffn.up, ffn.gate, ffn.down); activaciones INT8 o INT16 segun la proyeccion |
| Idiomas soportados | No disponible de forma explicita; Whisper Large upstream cubre decenas de idiomas, pero la model card no detalla la lista efectiva tras la cuantizacion |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`model.safetensors`) y formatos propietarios del runtime (`encoder.mxq`, `decoder.mxq`) |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large` (checkpoint `4ef9b41f0d4fe232daafdb5f76bb1dd8b23e01d7`), un transformer encoder-decoder con decodificacion autoregresiva para transcripcion y traduccion de voz. Mobilint ha compilado ambos componentes para el Aries-RB con cuantizacion de pesos a 8 bits en todas las proyecciones y activaciones mixtas INT8/INT16: las proyecciones de salida y el bloque FFN usan activaciones de 16 bits, mientras que query, key, value, head y router usan 8 bits.

La variante publicada se identifica como `m3-hqsym-bcoff-head-floor`, generada en la ejecucion `20261222T180952Z-8d2622cb`. El dataset de calibracion es `mobilint/whisper-large_CalibrationDataset`. El decodificador corre con `maxSequenceLength` y `maxCacheLength` de 512, `maxCoreDataLength` de 128 y batch size 1 en modo single core (`["0:1:0"]` para decoder y `["0:0:0"]` para encoder). No hay override de bits por capa. No se documenta en la model card si hubo pasos adicionales de RLHF/DPO; el entrenamiento es el heredado de Whisper Large.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) sobre el encoder-decoder de Whisper Large.
- Traduccion y transcripcion multilingue, en la medida en que Whisper Large upstream lo permite (no se confirma en la card una lista de idiomas evaluados tras la cuantizacion).
- Generacion autoregresiva del decodificador con contexto maximo de 512 tokens.
- Compatibilidad con la libreria `transformers-mblt` (version evaluada 0.1.0) mediante `AutoModelForSpeechSeq2Seq` y `AutoProcessor`.
- Soporte de ejecucion en NPU Aries-RB con batch size 1 en tiempo de ejecucion.
- No se documentan capacidades de tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Transcripcion en tiempo casi real en dispositivos empotrados con NPU Aries-RB: el modelo procesa audio en lotes de tamano 1, ideal para un flujo continuo de una unica fuente de audio por acelerador.
- Dispositivos de actas y notas de reunion: transcripcion de audio de hasta 512 tokens de salida, util para resumenes cortos y actas por segmentos encadenados.
- Subtitleado de video offline: el encoder-decoder de Whisper Large permite generar subtitulos en multiples idiomas al ejecutarse localmente en la NPU, sin enviar audio a la nube.
- Asistentes de voz empotrados: la cuantizacion INT8 y la compilacion para Aries-RB reducen el consumo energetico y el ancho de banda de memoria, adecuado para interfaces de voz en dispositivos.
- Post-procesado de llamadas o grabaciones en centralita local: transcripcion desatendida de audio en un equipo con NPU dedicada, manteniendo los datos dentro del perimetro.
- Evaluacion comparativa de retencion de precision en NPU: la evaluation set FLEURS permite comprobar la clasica perdida de calidad de la cuantizacion frente al float, util para validar pipelines antes de produccion.
- Sistemas de accesibilidad: transcripcion de audio a texto en tiempo real para personas con discapacidad auditiva sobre hardware Aries-RB.

## Benchmarks y rendimiento

La model card reporta evaluaciones sobre FLEURS comparando la version NPU con el modelo float en el mismo conjunto y protocolo. La retencion se calcula como NPU / float para metricas de precision y float / NPU para tasas de error.

| Benchmark | Protocolo | Conjunto | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---:|---:|---|---:|---:|---:|
| FLEURS | fleurs/fleurs-whisper-macro@1 | first20-per-config-339 | 339 | Macro Error Rate | 0.1279 | 0.1289 | 100.72% |
| FLEURS | fleurs/fleurs-whisper-macro@1 | en_us-all-647 | 647 | WER | 0.0455 | 0.0446 | 98.04% |

En el conjunto multilingue, la version NPU iguala o mejora ligeramente al modelo float (retencion 100.72%). En el subconjunto en ingles la retencion baja al 98.04%, lo que equivale a unos 0.09 puntos de WER adicionales.

## Requisitos de hardware

- VRAM/de memoria: el repositorio ocupa aproximadamente 1,9 GB; los binarios propietarios suman ~1,6 GB (`decoder.mxq` ~960 MB y `encoder.mxq` ~655 MB) y `model.safetensors` ~268 MB.
- Hardware objetivo: NPU Mobilint Aries-RB (no se especifican GPU compatibles en la card).
- No se indica que el checkpoint funcione en GPU consumer (RTX 4090, etc.) sin conversiones adicionales; la model card solo documenta ejecucion en Aries-RB.
- Opciones de despliegue: `transformers-mblt` (fork evaluado en 0.1.0) via `AutoModelForSpeechSeq2Seq.from_pretrained(..., trust_remote_code=True)`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles en la informacion publicada. Configuracion de runtime: batch 1, single core.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| mobilint/whisper-large-aries-rb | ~67 M segun Hub (checkpoint cuantizado) | 512 tokens (decoder) | Apache 2.0 | Hugging Face | Compilado para NPU Aries-RB, WER en_US ~4,55% en FLEURS |
| openai/whisper-large (upstream) | ~1.550 M | 448/512 tokens | Apache 2.0 | Hugging Face | Referencia float; WER en_US 4,46% en el mismo conjunto |
| Whisper large v3 (openai) | ~1.550 M | 448 tokens | Apache 2.0 | Hugging Face | Mejor cobertura multilingue que whisper-large original |
| distil-whisper variants (Hugging Face) | ~0,75 B | 448 tokens | Apache 2.0 | Hugging Face | Versiones destiladas para mayor velocidad en GPU |

Nota: en la informacion proporcionada no se detallan variantes adicionales especificas para Aries-RB ni otros modelos de Mobilint comparables.

## Limitaciones y advertencias

- El checkpoint esta compilado para la NPU Aries-RB: no hay garantia de funcionamiento en GPU o CPU sin reexportacion, y la card no documenta ese camino.
- El batch de ejecucion es fijo a 1, lo que limita el throughput en servidores de transcripcion masiva.
- La longitud de contexto del decodificador es 512 tokens, menor que la de otros Whisper (448-512 en configuracion, pero practicamente igual); esto restringe transcripciones largas sin trocear.
- La cuantizacion a INT8 provoca una ligera perdida de precision (WER 4,55% frente a 4,46% en ingles), aceptable pero no identica al float.
- No se documenta la lista de idiomas efectivamente soportados tras la cuantizacion; la cobertura multilingue debe validarse en el caso de uso concreto.
- Licencia Apache 2.0 heredada de OpenAI: permite uso comercial con atribucion; la card indica que no otorga derechos adicionales.
- Riesgo de alucinacion tipico en modelos Whisper sobre audio con ruido o silencios largos; no se han publicado evaluaciones de robustez tras la cuantizacion.
- Al requerir `trust_remote_code=True` y un fork de `transformers` (`transformers-mblt`), existe dependencia de codigo propietario de Mobilint que hay que auditar antes de uso en produccion.
- Los metadatos de parametros totales (67 M) parecen corresponder al checkpoint comprimido y no al modelo float de ~1,5 B; conviene no confundirlos en comparativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/whisper-large-aries-rb
- Modelo base: https://huggingface.co/openai/whisper-large
- Checkpoint base: https://huggingface.co/openai/whisper-large/tree/4ef9b41f0d4fe232daafdb5f76bb1dd8b23e01d7
- Dataset de calibracion: https://huggingface.co/datasets/mobilint/whisper-large_CalibrationDataset/tree/fb6d1959c05cb23c09d2b4bb8fc7548e9575af05
- Evaluation set FLEURS (first20-per-config-339): https://huggingface.co/datasets/mobilint/fleurs-test-first20-per-config-339_EvaluationDataset/tree/f7031db705290814ac1af9bb53d505bd0c0813de
- Evaluation set FLEURS (en_us-all-647): https://huggingface.co/datasets/mobilint/fleurs-test-en_us-all-647_EvaluationDataset/tree/bda7a15d997515ab549eab5a153a036f3e944a50
- Paper de Whisper (OpenAI): https://arxiv.org/abs/2212.04356
- Repositorio de OpenAI Whisper: https://github.com/openai/whisper
