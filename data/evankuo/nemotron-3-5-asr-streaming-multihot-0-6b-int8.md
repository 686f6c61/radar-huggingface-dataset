# evankuo/nemotron-3.5-asr-streaming-multihot-0.6b-int8

## Resumen

`evankuo/nemotron-3.5-asr-streaming-multihot-0.6b-int8` es una modificacion del modelo NVIDIA Nemotron 3.5 ASR Streaming 0.6B, orientada a reconocimiento automatico del habla (ASR) en streaming con cuantizacion INT8 y exportacion a ONNX. El modelo original es una arquitectura encoder-decoder con joiner (estilo transducer / RNN-T o similar) de aproximadamente 600 millones de parametros, disenada por NVIDIA para transcripcion en tiempo real con chunks de 320 ms. Esta variante, publicada por el usuario `evankuo`, anade una mascara multi-hot de 128 dimensiones (`prompt_mask`) que permite activar y desactivar multiples idiomas simultaneamente en tiempo de decodificacion sin recargar el modelo.

La modificacion principal sustituye la entrada original de un solo `prompt_index` (1-hot escalar) por un vector `float32[batch, 128]` multi-hot. Ademas, el autor indica que el modelo fue ajustado con datos multilingues de cuatro pistas, cambio de codigo dentro de una misma locucion y transliteracion fonetica entre idiomas, de modo que el habla fuera de la lista de idiomas permitidos produce romanizacion fonetica en lugar de salida vacia o traduccion semantica. El paquete se distribuye como tres archivos ONNX cuantizados a INT8 (encoder de 657,6 MB, decoder de 15,0 MB y joiner de 9,5 MB) mas el vocabulario `tokens.txt`, y esta pensado para integrarse en `sherpa-onnx` y en la aplicacion Android `com.scsonic.nemotronasr`.

Su relevancia actual radica en que permite ASR multilingue en streaming sobre dispositivos moviles con un peso total inferior a 1 GB, algo poco habitual en modelos con soporte de code-switching nativo. No obstante, la ficha del repositorio no aporta datos de evaluacion, idiomas exactos ni condiciones de licencia mas alla de `other`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder con joiner (transducer), exportada a ONNX; inferencia en streaming con chunks de 320 ms |
| Parametros totales | ~0,6 B (segun el nombre del modelo base `nemotron-3.5-asr-streaming-0.6b`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (encoder, decoder y joiner en ONNX) |
| Idiomas soportados | Multilingue; lista concreta no disponible (el modelo usa una mascara de 128 posiciones para seleccionar idiomas) |
| Licencia | other |
| Formato de pesos | ONNX (`encoder.int8.onnx`, `decoder.int8.onnx`, `joiner.int8.onnx`) + `tokens.txt` |
| Tamano del repositorio | 0,7 GB |
| Entrada de control de idioma | `prompt_mask` multi-hot de dimension 128 (`float32[batch, 128]`) |
| Runtime objetivo | sherpa-onnx y aplicacion Android `com.scsonic.nemotronasr` |

## Arquitectura y entrenamiento

El modelo base `nvidia/nemotron-3.5-asr-streaming-0.6b` es un sistema ASR en streaming de NVIDIA con arquitectura de tipo transducer (encoder, decoder y joiner) y alrededor de 600 millones de parametros. La variante aqui descrita mantiene esa estructura y la exporta a ONNX con cuantizacion INT8, lo que reduce el encoder a 657,6 MB, el decoder a 15,0 MB y el joiner a 9,5 MB. El modo de prompt del encoder es `multihot`, segun se indica en la model card.

La innovacion tecnica declarada es doble. Por un lado, la entrada de prompt pasa de un indice escalar 1-hot (`prompt_index`) a un vector multi-hot de 128 dimensiones (`prompt_mask`), lo que permite activar varios idiomas a la vez en tiempo de decodificacion y cambiar de configuracion sin recargar pesos. Por otro lado, el autor afirma haber realizado ajuste fino con datos multilingues de cuatro pistas, cambio de codigo intra-locucion y transliteracion fonetica cruzada entre idiomas. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO; tampoco se detalla el esquema exacto de cuantizacion INT8 (por ejemplo, si es dinamica o estatica por tensor). Toda esta informacion debe considerarse no disponible.

## Capacidades

- Reconocimiento automatico del habla en streaming con chunks de 320 ms, adecuado para transcripcion en tiempo real.
- Seleccion multilingue dinamica mediante `prompt_mask` multi-hot de 128 dimensiones: se pueden activar varios idiomas simultaneamente.
- Soporte declarado de cambio de codigo dentro de una misma locucion (code-switching).
- Transliteracion fonetica o romanizacion de habla fuera de la lista de idiomas permitidos, en lugar de devolver salida vacia o traducir semanticamente.
- Ejecucion en dispositivo mediante ONNX Runtime y `sherpa-onnx`, con integracion prevista en Android.
- No se documentan capacidades de vision, audio generativo, tool calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion en tiempo real en Android: el modelo, con chunks de 320 ms y un peso total inferior a 1 GB, puede ejecutarse en el propio dispositivo para dictado o subtitulado sin enviar audio a la nube.
- Aplicaciones de accesibilidad: subtitulado en directo de conversaciones presenciales para personas con discapacidad auditiva, aprovechando el streaming y la baja huella de memoria.
- Asistentes de voz con varios idiomas activos: gracias a la mascara multi-hot de 128 posiciones, un asistente puede mantener activos a la vez varios idiomas y cambiar entre ellos sin recargar el modelo.
- Reuniones multilingues con code-switching: el ajuste declarado sobre cambio de codigo intra-locucion permite transcribir intervenciones que mezclan idiomas en una misma frase.
- Notas de voz y transcripcion offline: al no requerir conexion, encaja en aplicaciones de grabadora o productividad que procesan audio localmente por privacidad.
- Procesamiento de nombres propios o terminos extranjeros: la romanizacion fonetica de habla fuera de la lista de idiomas evita huecos en la transcripcion cuando aparecen palabras de otro idioma.
- Integracion en pipelines `sherpa-onnx`: los tres archivos ONNX y `tokens.txt` pueden cargarse directamente en servidores o dispositivos con ese runtime para servicios de ASR de baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: en torno a 0,7 GB de pesos en INT8; se recomienda al menos 1 GB adicional para buffers de activacion, especialmente en el encoder, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: no disponible; el modelo esta orientado a ejecucion en dispositivo (Android) y a `sherpa-onnx`, por lo que puede correr en CPU y en aceleradores moviles.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 1-2 GB de VRAM libre (por ejemplo, GTX 1650 o superiores), aunque no hay datos oficiales de consumo.
- Opciones de despliegue: `sherpa-onnx` (runtime principal), ONNX Runtime; la aplicacion Android `com.scsonic.nemotronasr` es el cliente de referencia.
- Latencia y throughput estimados: no disponibles; el chunk de 320 ms marca el retardo minimo nominal del streaming, pero no se publican mediciones de RTF ni de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `evankuo/nemotron-3.5-asr-streaming-multihot-0.6b-int8` | ~0,6 B | Streaming, chunks de 320 ms | Multilingue con mascara de 128 posiciones | other | Hugging Face (repo de 0,7 GB) |
| `nvidia/nemotron-3.5-asr-streaming-0.6b` (base) | ~0,6 B | Streaming | Multilingue con `prompt_index` 1-hot | no disponible en la informacion | Hugging Face (modelo base referenciado) |
| Otras alternativas de ASR en streaming (p. ej. Whisper de 0,8 B en variantes optimizadas) | 0,8 B aprox. | Por ventanas, no nativo en streaming | Multilingue | MIT en el modelo original de OpenAI | Amplia, con GGUF/ONNX de terceros |

La comparacion con Whisper es orientativa y no procede de la informacion proporcionada; no hay datos de rendimiento que permitan establecer que modelo es mejor en precision o latencia.

## Limitaciones y advertencias

- La licencia es `other`: no se detallan las condiciones exactas de uso comercial, por lo que conviene revisar el texto licencia del modelo base `nvidia/nemotron-3.5-asr-streaming-0.6b` antes de desplegar.
- No se publican datos de precision (WER/CER), sesgos conocidos ni evaluaciones por idioma.
- El repositorio no enumera los idiomas concretos soportados; la mascara de 128 posiciones sugiere un conjunto amplio, pero no se especifica el mapeo.
- Es un derivado cuantizado a INT8 y modificado por un tercero: puede presentar degradaciones de precision respecto al modelo base, y el ajuste fino declarado no esta documentado con hiperparametros ni datasets.
- El modelo no incorpora mecanismos de mitigacion de alucinacion en transcripcion; la romanizacion fonetica de habla fuera de la lista de idiomas puede producir transcripciones que no correspondan literalmente al audio.
- Aunque el modelo solo tiene 0,6 B de parametros, el encoder en INT8 ocupa 657,6 MB, por lo que en moviles de gama baja con poca RAM podria haber presion de memoria.
- No hay garantia de soporte ni mantenimiento por parte de NVIDIA; el repositorio pertenece a un autor individual con 0 descargas y 0 likes en el momento de redactar esta ficha.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/evankuo/nemotron-3.5-asr-streaming-multihot-0.6b-int8
- Modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Codigo fuente y aplicacion Android: https://github.com/scsonic/android-nemotron-asr
