# AleksTheBorsh/sherpa-onnx-nemo-transducer-gigaam-v4-ru-int8

## Resumen

GigaAM-v4 RNN-T es un modelo de reconocimiento automatico del habla (ASR) para ruso desarrollado originalmente por ai-sage (SaluteDevices). Esta ficha describe una exportacion no oficial del modelo al formato que espera el reconocedor offline `nemo_transducer` de sherpa-onnx, con el encoder cuantizado a int8 para ejecucion en CPU, incluidos dispositivos Android. La conversión la firma el usuario AleksTheBorsh y no procede ni de ai-sage ni del equipo k2-fsa.

El modelo resuelve transcripcion de voz a texto en ruso con una arquitectura RNN-T (transducer) sobre encoder Zapformer de contexto completo. El encoder consume 64 bins mel y produce representaciones de 768 dimensiones con factor de subsampling 4; el predictor es una LSTM de una capa con 320 unidades ocultas y el joiner proyecta a un vocabulario de 1025 tokens (1024 piezas SentencePiece mas el token de blanco).

Es relevante porque permite desplegar un ASR ruso moderno en entornos sin GPU mediante sherpa-onnx, con un peso total de repositorio de unos 0,2 GB y licencia MIT. El autor reporta, en 720 clips rusos sinteticos, una reduccion del WER del 22-26 % (GigaAM-v3) al 12-16 % manteniendo velocidad y memoria pico similares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (transducer) con encoder Zapformer, predictor LSTM y joiner |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (encoder de contexto completo; entrada de 64 bins mel) |
| Tipos de cuantizacion | int8 dinamico (QUInt8) en el encoder; decoder y joiner en fp32 |
| Idiomas soportados | ruso (ru) |
| Licencia | MIT |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.onnx, joiner.onnx) + tokens.txt + bpe.vocab |

## Arquitectura y entrenamiento

El modelo es un transducer RNN-T. El encoder es un Zapformer de contexto completo que recibe `audio_signal [B, 64, T]` y una longitud, y devuelve `encoded [B, 768, T']` junto con `encoded_len`; usa factor de subsampling 4 y opset ONNX 17. El predictor es una LSTM de una sola capa con 320 unidades ocultas que consume `x int32 [1, 1]` junto con estado `h` y `c`. El joiner combina `enc [1, 768, 1]` y `dec [1, 320, 1]` para producir `joint [1, 1, 1, 1025]`. El vocabulario son 1024 piezas SentencePiece del `raw_tokenizer.model` mas `<blk>` como id 1024.

Esta ficha corresponde a una exportacion, no a un entrenamiento nuevo: los pesos son los oficiales de `ai-sage/GigaAM-v4` (revision `rnnt`, commit `9fe3ebf50c9e0cce5eed60d546938632238b6a96`). La receta sigue `scripts/nemo/GigaAM/export-onnx-rnnt-v3.py` de sherpa-onnx, adaptada a v4. La cuantizacion se aplica con `onnxruntime.quantization.quantize_dynamic` en modo QUInt8 solo sobre el encoder. La correccion de la exportacion se verifico comparando la salida del encoder ONNX contra PyTorch en entradas de 157 a 2999 frames. Solo se incluye la cabeza `raw` (texto en minusculas, sin puntuacion, numeros escritos con palabras y grafia latina para nombres extranjeros); la cabeza `e2e` no esta incluida. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Transcripcion de voz a texto en ruso a partir de audio de 16 kHz.
- Salida con la cabeza `raw`: texto en minusculas, sin puntuacion, numeros verbalizados y nombres extranjeros en grafia latina.
- Reconocimiento offline mediante el reconocedor `nemo_transducer` de sherpa-onnx.
- Soporte de hotwords mediante `modified_beam_search` con `hotwords_file`, `hotwords_score` y `modeling_unit="bpe"` usando `bpe.vocab`.
- Ejecucion en CPU, incluidos dispositivos Android, gracias al encoder int8.
- No incluye tool calling, function calling, capacidades de agente, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de reuniones y notas de voz en ruso: el modelo procesa audio de 16 kHz de forma offline con sherpa-onnx, adecuado para generar actas en local sin enviar datos a la nube.
- Subtitulado de contenido audiovisual en ruso: al ser un modelo compacto (repositorio de 0,2 GB) y ejecutable en CPU, permite generar subtitulos por lotes en servidores sin GPU.
- Asistentes de voz embebidos en Android: el encoder int8 esta pensado para CPU y Android, lo que facilita integrar dictado por voz en aplicaciones moviles sin depender de servicios externos.
- Atencion al cliente con transcripcion de llamadas: la ventana de contexto del encoder de contexto completo permite transcribir fragmentos de audio completos antes de pasarlos a un sistema de analisis posterior.
- Adaptacion de vocabulario de dominio con hotwords: en entornos como soporte tecnico o sanidad, el uso de `hotwords_file` con `modeling_unit="bpe"` permite sesgar la decodificacion hacia terminos especificos.
- Procesamiento por lotes en pipelines de datos: la API `OfflineRecognizer.from_transducer` con `num_threads` configurable permite transcribir grandes volumenes de clips cortos en CPU.
- Investigacion y evaluacion de ASR ruso: sirve como referencia reproducible para comparar variantes de cuantizacion (int8 frente a fp32) en condiciones de ruido, como el ruido de coche a 15/5/0 dB usado en las pruebas del autor.

## Benchmarks y rendimiento

El autor reporta una comparacion cualitativa frente a la build de GigaAM-v3 de k2-fsa, sin tabla numerica completa:

| Metrica | GigaAM-v4 (esta exportacion int8) | GigaAM-v3 (build k2-fsa) |
|---|---|---|
| WER en 720 clips rusos sinteticos (limpio y ruido de coche 15/5/0 dB) | 12-16 % | 22-26 % |
| Velocidad por frase | similar | similar |
| Memoria pico | similar | similar |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM: no aplica; el encoder int8 esta disenado para ejecucion en CPU.
- Tamano en disco: encoder int8 de 239.979.834 bytes (unos 229 MB), decoder de 4.600.104 bytes y joiner de 2.713.190 bytes; repositorio total de aproximadamente 0,2 GB.
- GPU recomendadas: no disponibles; el autor solo documenta pruebas en CPU con sherpa-onnx 1.12.31.
- GPU de consumo: no requerida; el modelo cabe en CPU y en Android.
- Despliegue: sherpa-onnx (version 1.12.31 o superior) mediante `OfflineRecognizer.from_transducer` con `model_type="nemo_transducer"`; extraccion de caracteristicas a 16 kHz.
- Latencia y throughput: no se proporcionan cifras absolutas; el autor indica que la velocidad por frase y la memoria pico son practicamente iguales a las de la build de GigaAM-v3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| GigaAM-v4 RNN-T int8 (esta exportacion) | no disponible | no disponible | ru | MIT | ONNX int8/fp32 | Hugging Face (exportacion no oficial) |
| GigaAM-v4 original (ai-sage) | no disponible | no disponible | ru | MIT | pesos PyTorch/NeMo | Hugging Face (oficial) |
| GigaAM-v3 (build k2-fsa) | no disponible | no disponible | ru | no disponible en la informacion | sherpa-onnx | Hugging Face (build de k2-fsa) |

No se dispone de datos de parametros ni de benchmarks comparativos con otros modelos ASR rusos en la informacion proporcionada.

## Limitaciones y advertencias

- Exportacion no oficial: no procede de ai-sage ni de k2-fsa; el autor recomienda usar la build oficial de k2-fsa cuando este disponible.
- Solo cabeza `raw`: sin puntuacion, sin digitos (numeros verbalizados) y con grafia latina para nombres extranjeros; la cabeza `e2e` no esta incluida.
- Solo ruso: no se declaran otros idiomas.
- Evaluacion limitada: las cifras de WER provienen de 720 clips sinteticos con voces sinteticas, no de audio real ni de un benchmark estandar.
- Riesgo de alucinacion y errores en audio ruidoso: el propio autor reporta WER del 12-16 % incluso en condiciones controladas, por lo que la transcripcion debe revisarse en produccion.
- Sesgos: no se documentan sesgos especificos en la informacion disponible.
- Requiere sherpa-onnx 1.12.31 o superior y extraccion de caracteristicas a 16 kHz; `feature_dim` debe dejarse en su valor por defecto.
- Licencia MIT: permite uso comercial, pero debe conservarse el aviso de licencia copiado del repositorio original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AleksTheBorsh/sherpa-onnx-nemo-transducer-gigaam-v4-ru-int8
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Script de exportacion de referencia: `scripts/nemo/GigaAM/export-onnx-rnnt-v3.py` en el repositorio de sherpa-onnx
