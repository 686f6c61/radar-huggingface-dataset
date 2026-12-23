# KorbenSweetheart/gigaam-v4-e2e-rnnt-int8-sherpa-onnx

## Resumen

Este repositorio contiene una exportación a ONNX cuantizada en INT8 del modelo de reconocimiento automático del habla (ASR) `ai-sage/GigaAM-v4`, en su revisión `rnnt` y con la cabeza `e2e` que aplica puntuación, mayúsculas e ITN (inverse text normalization) de forma automática. Lo publica el usuario `KorbenSweetheart` y está empaquetado específicamente para su uso con la librería `sherpa-onnx` (versión >= 2.0.4), lo que permite desplegar transcripción de voz en local sin depender de frameworks de Python pesados.

El modelo subyacente es un transductor RNN-T (RNN-Transducer) de NeMo con `feature_dim = 64` sobre audio PCM mono a 16 kHz. La cuantización dinámica `QUInt8` se aplica únicamente al encoder, mientras que el decoder (4,4 MB) y el joiner (2,6 MB) se mantienen en FP32 para preservar velocidad y precisión de decodificación. El paquete incluye `bpe.vocab` para permitir sesgo de vocabulario mediante `modified_beam_search`, útil para hotwords o dominios específicos.

Su relevancia práctica radica en que ofrece un pipeline ASR completo y ligero (el repositorio ocupa 0,2 GB) con licencia MIT, soporte para inglés y ruso, y capacidad de ejecutarse en CPU mediante `sherpa-onnx`, lo que lo hace adecuado para aplicaciones de transcripción en tiempo real o por lotes en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-Transducer (NeMo transducer), cabeza `e2e` offline |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, no de contexto textual) |
| Tipos de cuantizacion | INT8 dinamico (`QUInt8`) en el encoder; decoder y joiner en FP32 |
| Idiomas soportados | en, ru |
| Licencia | MIT |
| Formato de pesos | ONNX (`encoder.int8.onnx`, `decoder.onnx`, `joiner.onnx`) empaquetados en `gigaam-v4-e2e-rnnt-int8.tar.bz2` |

## Arquitectura y entrenamiento

El modelo es un transductor RNN-T exportado desde `ai-sage/GigaAM-v4` (revisión `rnnt`, commit upstream `9fe3ebf50c9e0cce5eed60d546938632238b6a96`). La arquitectura RNN-T combina un encoder acústico, una red de predicción (`decoder`) y una red conjunta (`joiner`), y en esta exportación se utiliza únicamente la cabeza `e2e` offline, que integra puntuación, mayúsculas y normalización inversa de texto en la propia salida del modelo.

La cuantización aplicada es dinámica `QUInt8` sobre el encoder, mientras que decoder y joiner permanecen en FP32 para no degradar la precisión ni la velocidad de decodificación. Las características de entrada son audio PCM mono a 16 kHz con `feature_dim = 64` según el layout de transductor de NeMo. El paquete incluye `tokens.txt` (con token `<blk>`) y `bpe.vocab` para permitir sesgo de vocabulario en `sherpa-onnx` mediante `modified_beam_search`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) offline en inglés y ruso.
- Puntuación automática, capitalización y normalización inversa de texto (ITN) integradas en la cabeza `e2e`.
- Decodificación RNN-T con soporte de `modified_beam_search` en `sherpa-onnx`.
- Sesgo de vocabulario mediante hotwords usando `bpe.vocab`, útil para términos de dominio o nombres propios.
- Procesamiento de audio PCM mono a 16 kHz con `feature_dim = 64`.
- Ejecución en CPU mediante `sherpa-onnx` (>= 2.0.4), sin necesidad de GPU.
- No se dispone de información sobre soporte de tool calling, agentes, visión, audio de entrada distinto al ASR o modo de razonamiento.

## Casos de uso

- Transcripción de reuniones y videollamadas en local: el modelo procesa audio PCM a 16 kHz y genera texto con puntuación y mayúsculas automáticas, lo que permite integrarlo en pipelines de grabación sin depender de servicios en la nube.
- Subtitulado de vídeo en inglés y ruso: su tamaño reducido (0,2 GB) y la ejecución en CPU con `sherpa-onnx` permiten generar subtítulos por lotes en servidores sin GPU.
- Asistentes de voz embebidos: la cuantización INT8 del encoder reduce el consumo de memoria y permite desplegar ASR en dispositivos con recursos limitados.
- Atención al cliente con transcripción en tiempo real: el sesgo de vocabulario con `bpe.vocab` permite priorizar nombres de producto o términos del dominio durante la decodificación.
- Indexación y búsqueda de archivos de audio: la salida con ITN y puntuación facilita almacenar transcripciones normalizadas en bases de datos de texto para búsqueda posterior.
- Anotación de datasets de audio: el modelo puede generar transcripciones preliminares en inglés y ruso para acelerar el etiquetado manual en proyectos de investigación.
- Dictado y notas de voz en aplicaciones de escritorio: la integración con `sherpa-onnx` permite empaquetar el modelo en aplicaciones nativas sin runtime de Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,2 GB y el encoder está cuantizado en INT8, por lo que la inferencia en CPU es viable con huella de memoria reducida.
- GPU recomendadas: no se especifican; el modelo está orientado a ejecución en CPU mediante `sherpa-onnx`.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `sherpa-onnx` (>= 2.0.4), que carga los ficheros ONNX `encoder.int8.onnx`, `decoder.onnx` y `joiner.onnx` junto con `tokens.txt` y `bpe.vocab`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| GigaAM-v4 E2E RNN-T INT8 (este repo) | no disponible | no aplica (ASR) | en, ru | MIT | ONNX INT8/FP32 |
| ai-sage/GigaAM-v4 (original) | no disponible | no aplica (ASR) | en, ru | MIT | no disponible en esta ficha |
| Whisper (variantes) | no disponible en esta ficha | no aplica (ASR) | multilingue | MIT | no disponible en esta ficha |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Solo soporta inglés y ruso; no se ha verificado cobertura de otros idiomas.
- Es un modelo ASR offline: no está diseñado para generación de texto, razonamiento ni tareas de lenguaje general.
- La cuantización INT8 del encoder puede introducir una ligera degradación de precisión frente al modelo original en FP32; no se han publicado métricas comparativas.
- No se dispone de información sobre sesgos, tasas de alucinación ni comportamiento en audio con ruido o acentos no representados en el entrenamiento.
- La licencia MIT permite uso comercial, pero se recomienda revisar la licencia y condiciones del modelo base `ai-sage/GigaAM-v4`.
- Requiere `sherpa-onnx` >= 2.0.4; versiones anteriores pueden no ser compatibles con el formato exportado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria publicada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/KorbenSweetheart/gigaam-v4-e2e-rnnt-int8-sherpa-onnx
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Licencia del modelo base: https://huggingface.co/ai-sage/GigaAM-v4/blob/rnnt/LICENSE
- Librería sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
