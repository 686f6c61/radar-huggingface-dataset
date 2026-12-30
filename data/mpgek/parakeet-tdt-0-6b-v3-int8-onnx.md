# MPGek/parakeet-tdt-0.6b-v3-int8-onnx

## Resumen

Copia congelada de los ficheros ONNX en int8 del modelo de reconocimiento automatico del habla NVIDIA Parakeet TDT 0.6B v3, exportados y cuantizados originalmente por istupakov. El repositorio, mantenido por MPGek, preserva una revision fija (tag `onnx-asr-v0.13`, revision `96a516af41686ac16739edcdf3f3292d8cab5789`) del export para garantizar la reproducibilidad de la aplicacion de escritorio PlainMinutes.

El modelo transcribe 25 idiomas europeos (incluido espanol) y esta disenado para inferencia local en CPU o GPU sin necesidad de dependencias de NVIDIA NeMo, gracias al formato ONNX Runtime. Con 0.6B parametros en una arquitectura Token-and-Duration Transducer (TDT), ofrece un equilibrio entre precision y tamano que permite ejecutarlo en equipos de consumo.

Su relevancia radica en la cuantizacion int8 que reduce el repositorio a unos 0.7 GB y en la fijacion de una version concreta frente a la evolucion del repositorio fuente. No obstante, el autor advierte que no es un export oficial de NVIDIA ni de istupakov.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Token-and-Duration Transducer (TDT) |
| Parametros totales | 0.6B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | en, es, fr, de, bg, hr, cs, da, nl, et, fi, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, sv, ru, uk |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (encoder-model.int8.onnx, decoder_joint-model.int8.onnx, nemo128.onnx) |
| Tamano del repositorio | 0.7 GB |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

La arquitectura subyacente es Token-and-Duration Transducer (TDT), una variante de los transducers RNN-T donde el decoder predice conjuntamente el token emitido y su duracion. Este esquema permite saltos temporales durante la decodificacion y suele reducir el numero de pasos respecto a un RNN-T clasico. El export consta de tres componentes: un encoder (`encoder-model.int8.onnx`, 652.183.999 bytes), un decoder-joint (`decoder_joint-model.int8.onnx`, 18.202.004 bytes) y un modelo auxiliar `nemo128.onnx` (139.764 bytes) junto con un vocabulario de 93.939 bytes.

Los datos de entrenamiento, composicion del dataset, uso de RLHF/DPO y cualquier innovacion adicional de entrenamiento no estan disponibles en la informacion proporcionada. Este repositorio no efectua entrenamiento ni modificaciones: es una copia literal de los ficheros generados por istupakov a partir de `nvidia/parakeet-tdt-0.6b-v3`, unicamente cuantizados a int8.

## Capacidades

- Reconocimiento automatico del habla (ASR) offline para 25 idiomas europeos.
- Transcripcion monolingue; el modelo no realiza traduccion.
- Ejecucion via ONNX Runtime, sin dependencias del stack de NeMo.
- Inferencia en CPU y GPU, lo que permite despliegue en escritorio y servidores ligeros.
- Integracion en aplicaciones de escritorio (caso de uso del repositorio: PlainMinutes).
- No dispone de soporte documentado de tool calling, agentes, razonamiento multi-paso, vision ni audio de entrada adicional.

## Casos de uso

- Transcripcion de reuniones en local: integrable en una app de escritorio como PlainMinutes para generar actas sin enviar audio a la nube, lo que evita problemas de privacidad y dependencia de red.
- Subtitulado offline de videos en 25 idiomas europeos: el modelo procesa audio por fragmentos y genera transcripciones; su tamano int8 (~0.7 GB) es compatible con portatiles y equipos de escritorio.
- Atencion al cliente con grabaciones de llamadas: transcripcion por lotes en servidores sin GPU dedicada mediante ONNX Runtime, reduciendo costes frente a modelos grandes en la nube.
- Digitalizacion de entrevistas, podcasts y notas de voz en multiples lenguas europeas para busqueda y archivado.
- Sistemas de accesibilidad: generacion de subtitulos en tiempo real en aplicaciones de videoconferencia ejecutadas en CPU, dado el moderado consumo del modelo int8.
- Pipelines de analisis de contenido para organismos publicos que operan con lengua cooficiales de la UE (p. ej., espanol, frances, aleman, polaco, rumano, griego, maltes) y prefieren ejecucion soberana sin servicios externos.
- Prototipado rapido de aplicaciones ASR con Python y `onnxruntime`, gracias a la disponibilidad de los tres modelos ONNX y el vocabulario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en int8: aproximadamente 0.7-1 GB para los pesos; el pico de memoria depende de la duracion del audio procesado.
- GPU compatibles: cualquier GPU con soporte de ONNX Runtime (CUDA, DirectML, ROCm cuando aplique). GPU de datacenter como A100 o H100 son sobredimensionadas; tarjetas consumer como RTX 3060, RTX 4060 o superiores sobran para inferencia.
- Cabe en GPU consumer: si, incluso en GPU integradas o en CPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, Java), `onnx-asr` (original de istupakov), y frameworks que consuman ONNX como `optimum` o `sherpa-onnx` cuando el export sea compatible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del hardware y del backend (CPU AVX2/AVX-512 vs CUDA).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| NVIDIA Parakeet TDT 0.6B v3 (formato original) | 0.6B | 25 idiomas europeos | CC BY 4.0 | Hugging Face (requiere NeMo) |
| istupakov/parakeet-tdt-0.6b-v3-onnx (export fuente) | 0.6B | 25 idiomas europeos | CC BY 4.0 | Hugging Face, revision viva |
| OpenAI Whisper Large v3 | ~1.55B | ~99 idiomas | MIT | Hugging Face |
| Whisper Small | ~244M | ~99 idiomas | MIT | Hugging Face |

No se dispone de resultados numericos de benchmarks en la informacion proporcionada para realizar una comparacion cuantitativa.

## Limitaciones y advertencias

- La copia no esta respaldada por NVIDIA ni por istupakov; el autor lo indica explicitamente.
- Es un repositorio fijado a una revision antigua del export: no recibira mejoras de `istupakov/parakeet-tdt-0.6b-v3-onnx`, que ha evolucionado a exports mas recientes.
- La cuantizacion int8 puede degradar ligeramente el WER frente a la version fp16/fp32 original, aunque no se aportan mediciones en el repo.
- Cobertura linguistica limitada a 25 idiomas europeos; el autor no documenta soporte para arabe, mandarin, japones, coreano ni otras lenguas asiaticas.
- Tal como indica el repo, los ficheros no han sido modificados respecto al original: cualquier problema de seguridad o de calidad provine del export base.
- La licencia CC BY 4.0 obliga a atribuir autoria (NVIDIA por el modelo, istupakov por la conversion y cuantizacion) en cualquier redistribucion, incluso comercial.
- No hay garantia de que la API del export sea compatible con versiones futuras de `onnxruntime`, `onnx-asr` o `sherpa-onnx`.
- El modelo no gestiona rasgos paralinguisticos (diarizacion de hablantes, emociones, puntuacion rica) de forma documentada.

## Enlaces

- Hugging Face: https://huggingface.co/MPGek/parakeet-tdt-0.6b-v3-int8-onnx
- Repositorio base de istupakov: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v3-onnx
- Modelo original de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Aplicacion PlainMinutes: https://github.com/MPGek/plainminutes
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
