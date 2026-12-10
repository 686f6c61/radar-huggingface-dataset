# mujoosmanovic/sherpa-onnx-transcribepsy2-0.6b-int8

## Resumen

Sherpa-onnx-transcribepsy2-0.6b-int8 es un paquete de inferencia listo para produccion del modelo de reconocimiento automatico del habla (ASR) TranscribePsy2-0.6B, desarrollado por Tether Data, S.A. de C.V. y publicado bajo licencia Apache 2.0. Se trata de una exportacion a formato ONNX con cuantizacion dinamica a 8 bits, empaquetada con la misma estructura de ficheros que el modelo Parakeet TDT 0.6B v3 int8 de sherpa-onnx, lo que permite cargarlo sin modificaciones en cualquier runtime que ya soporte dicho modelo.

El modelo subyacente es un transductor TDT (Token-and-Duration Transducer), una variante de arquitectura transducer que predice conjuntamente tokens y duraciones, derivada de Parakeet TDT 0.6B v3 de NVIDIA (CC BY 4.0). Esta version concreta opera en modo verbatim, es decir, transcribe literalmente lo pronunciado sin aplicar normalizacion de puntuacion ni limpieza de disfluencias, y prescinde del adaptador de modo limpio del modelo original.

Su relevancia practica reside en el despliegue: con un repositorio de 0,7 GB y tres ficheros ONNX cuantizados (encoder de 652 MB, decoder de 11,8 MB, joiner de 6,3 MB), es adecuado para transcripcion en entornos con recursos limitados, incluidos dispositivos de borde y CPU, siempre que se use a traves de la libreria sherpa-onnx. El repositorio no registra descargas ni valoraciones, y no declara idiomas soportados en sus metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transductor TDT (token-and-duration transducer), exportado a ONNX |
| Parametros totales | 0,6B (segun denominacion del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinamica (encoder uint8; decoder y joiner int8) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.int8.onnx, joiner.int8.onnx, tokens.txt) |
| Tamano del repositorio | 0,7 GB |
| Modelo base | qvac/TranscribePsy2-0.6B (commit 45328459a6e37cdde4308fee90d8083f83bf3b0a) |
| Modo de decodificacion | verbatim |
| Compatibilidad | OfflineTransducerModelConfig con model_type = "nemo_transducer" |
| Metadatos del encoder | is_tdt = 1, "tdt" en url |

## Arquitectura y entrenamiento

La arquitectura es un transductor TDT, compuesto por un encoder, un decoder de prediccion y un joiner que combina ambas representaciones y emite simultaneamente el token y su duracion. El modelo deriva de Parakeet TDT 0.6B v3 de NVIDIA, que a su vez es un modelo NeMo exportable. La exportacion se realizo con el script `scripts/nemo/parakeet-tdt-0.6b-v3/export_onnx.py` de sherpa-onnx, modificado para cargar el checkpoint mediante la funcion `transcribepsy2.load` del modelo original en modo verbatim.

Los cambios respecto al modelo original son tres: conversion a ONNX, cuantizacion dinamica a 8 bits (pesos del encoder en uint8, decoder y joiner en int8) y eliminacion del adaptador de modo limpio. No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Los metadatos del encoder marcan el modelo como TDT (`is_tdt = 1` y la cadena "tdt" en el campo url), lo que permite que versiones antiguas de sherpa-onnx lo reconozcan correctamente.

## Capacidades

- Reconocimiento automatico del habla (ASR) en modo offline, sin streaming.
- Transcripcion verbatim: reproduce literalmente lo pronunciado, incluidas disfluencias y repeticiones, sin normalizacion.
- Decodificacion TDT con prediccion conjunta de token y duracion, lo que reduce el numero de pasos de decodificacion frente a transductores clasicos.
- Integracion directa con sherpa-onnx mediante `OfflineTransducerModelConfig` y `model_type = "nemo_transducer"`.
- Compatibilidad con cualquier runtime que ya cargue el modelo Parakeet TDT 0.6B v3 int8 de sherpa-onnx.
- No se declaran capacidades de traduccion, diarizacion, puntuacion automatica, tool calling ni agentes.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Transcripcion de reuniones y notas de voz en local: el modelo procesa audio offline en CPU o GPU de gama baja gracias a su encoder int8 de 652 MB, sin enviar datos a servicios externos.
- Subtitulado de contenido audiovisual: la salida verbatim es util cuando se necesita el texto exacto pronunciado para sincronizacion o para posteriores etapas de postprocesado.
- Dictado en aplicaciones de escritorio: al integrarse en sherpa-onnx, puede embeberse en aplicaciones nativas con requisitos de memoria moderados.
- Transcripcion en dispositivos de borde: el tamano reducido del paquete (0,7 GB) y la cuantizacion int8 permiten desplegarlo en equipos sin GPU dedicada.
- Pipelines de analisis de audio a gran escala: la inferencia offline y determinista facilita el procesamiento por lotes de archivos ya grabados.
- Investigacion en ASR: sirve como referencia cuantizada de un transductor TDT para experimentos de comparacion de latencia y precision frente al modelo original en precision completa.
- Sistemas de accesibilidad: transcripcion de voz a texto en tiempo casi real en entornos con conectividad limitada, al no requerir servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el encoder int8 ocupa 652 MB en disco, por lo que la huella en memoria es del orden de cientos de MB, aunque no se documenta el pico real.
- GPU recomendadas: no disponible. Al ser un modelo de 0,6B cuantizado a int8, es previsible que quepa en GPUs consumer, pero no se aportan datos verificados.
- Cabe en GPU consumer: no confirmado en la informacion disponible; el tamano del paquete sugiere que si, pero no se documenta.
- Opciones de despliegue: sherpa-onnx (libreria principal), con `OfflineTransducerModelConfig` y `model_type = "nemo_transducer"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| sherpa-onnx-transcribepsy2-0.6b-int8 | 0,6B | no disponible | ONNX int8 | Apache 2.0 | Modo verbatim, sin adaptador de modo limpio |
| Parakeet TDT 0.6B v3 (NVIDIA) | 0,6B | no disponible | NeMo / ONNX | CC BY 4.0 | Modelo origen; incluye modo limpio |
| TranscribePsy2-0.6B (Tether Data) | 0,6B | no disponible | no disponible | Apache 2.0 | Modelo base sin cuantizar |

La comparativa se limita a la familia de origen, ya que no se proporcionan datos de rendimiento ni de otros modelos ASR alternativos en la informacion disponible.

## Limitaciones y advertencias

- Modo verbatim: no aplica normalizacion de puntuacion ni limpieza, por lo que la salida puede contener disfluencias y texto sin formato.
- El adaptador de modo limpio del modelo original no esta incluido; no es posible alternar a ese modo con este paquete.
- Idiomas soportados no declarados; no debe asumirse cobertura multilingue sin verificacion previa.
- No se han publicado benchmarks ni evaluaciones de calidad para esta exportacion cuantizada; la cuantizacion int8 puede degradar la precision respecto al modelo en precision completa.
- Riesgo de alucinacion en audio con ruido, silencios largos o solapamiento de hablantes: no documentado, pero inherente a los modelos ASR.
- Sesgos: no documentados en la informacion disponible.
- Licencia Apache 2.0 para la exportacion, pero el modelo subyacente deriva de Parakeet TDT 0.6B v3 de NVIDIA bajo CC BY 4.0; es necesario atribuir a NVIDIA y a Tether Data, S.A. de C.V. y respetar ambas licencias.
- NVIDIA y Tether no respaldan esta exportacion concreta.
- Repositorio sin descargas ni valoraciones: no hay evidencia de uso en produccion ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/mujoosmanovic/sherpa-onnx-transcribepsy2-0.6b-int8
- Modelo base: https://huggingface.co/qvac/TranscribePsy2-0.6B
- Modelo origen (NVIDIA): https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
