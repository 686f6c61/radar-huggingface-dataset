# BricksDisplay/zipformer-bilingual-zh-en-qnn-mixed

## Resumen

`BricksDisplay/zipformer-bilingual-zh-en-qnn-mixed` es un empaquetado de los grafos ONNX precompilados por Qualcomm AI Hub del modelo Zipformer (transducer en streaming) para reconocimiento automatico del habla bilingue chino-ingles, adaptados para ejecutarse sobre la NPU Hexagon mediante el execution provider QNN de ONNX Runtime. El checkpoint de origen es `pfluo/k2fsa-zipformer-chinese-english-mixed` (icefall `pruned_transducer_stateless7_streaming`, 6254 tokens), el mismo que usa sherpa-onnx en su receta `streaming-zipformer-bilingual-zh-en-2023-02-20`.

Su relevancia radica en que permite ASR en streaming de baja latencia en dispositivos Snapdragon y Dragonwing sin GPU dedicada, aprovechando la NPU integrada. La variante "mixed" usa precision mixta: encoder en w8a16 y decoder y joiner en w16a16. El repositorio incluye compilaciones separadas por familia de chip (cada una con su context binary QNN) y un total de 0,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer transducer (encoder-decoder-joiner) en streaming, exportado a ONNX con nodos EPContext para QNN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; procesa 64 frames de features (+7 de contexto derecho) por ejecucion del encoder, 40 ms por frame |
| Tipos de cuantizacion | Precision mixta QNN: encoder w8a16, decoder y joiner w16a16 (builds float en `BricksDisplay/zipformer-bilingual-zh-en-qnn`) |
| Idiomas soportados | Chino (mandarin) e ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX con nodos EPContext y ficheros `.onnx_data` (context binaries QNN); config, tokenizer y preprocessor compartidos en la raiz |

## Arquitectura y entrenamiento

El modelo es un transducer Zipformer en streaming (`pruned_transducer_stateless7_streaming` de icefall), dividido en tres grafos con formas estaticas: `encoder_model` (entrada `x [1, 71, 80]` mas 35 estados de cache, salida `encoder_out [1, 16, 512]`), `decoder_model` (entrada `y [1, 2]` con los dos ultimos tokens, salida `decoder_out [1, 512]`) y `joint_model` (entradas encoder y decoder, salida `logit [1, 6254]`). La decodificacion es greedy search en streaming: se alimentan 64 frames cada vez (con zero-padding del ultimo chunk), se arrastran los estados y se emite como maximo un token por frame del encoder, con id de blank 0 y 40 ms por frame.

Las features son Kaldi fbank de 80 bins, ventana povey de 25/10 ms, `snip_edges=false`, `high_freq` -400, sin dither y muestras en [-1, 1] (`preprocessor_config.json`, `ZipformerFeatureExtractor`). Los grafos provienen de Qualcomm AI Hub (qai-hub-models v0.70.0, QAIRT 2.51.0.260929181845). No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion o RLHF en la informacion proporcionada.

## Capacidades

- Reconocimiento automatico del habla en streaming bilingue chino-ingles, con salida de texto incremental.
- Decodificacion greedy transducer con estados recurrentes persistidos entre chunks (encoder con 35 estados de cache).
- Ejecucion sobre NPU Hexagon mediante ONNX Runtime y el execution provider QNN (backend HTP).
- Compatibilidad con `@fugood/bricks-transformers` (`model_type: "zipformer_transducer"`) y con el pipeline `automatic-speech-recognition` de transformers.js.
- Compilaciones especificas por familia de chip: QCS8275, QCS8550 (proxy), QCS9075, Snapdragon 8 Elite Extreme Gen 6, Snapdragon 8 Elite for Galaxy, Snapdragon 8 Elite Gen 5 for Galaxy, Snapdragon 8 Elite Gen 6, Snapdragon X Elite y Snapdragon X2 Elite.
- No dispone de tool calling, capacidades de vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Subtitulado en tiempo real en movil: el modelo procesa chunks de 64 frames con 40 ms por frame, lo que permite transcripciones incrementales de conversaciones en chino o ingles directamente en el dispositivo.
- Asistentes de voz on-device: integracion en aplicaciones Android o Windows on Snapdragon para dictado y comandos de voz sin enviar audio a la nube, reduciendo latencia y coste de red.
- Transcripcion de reuniones bilingues: al soportar chino e ingles en un unico modelo, sirve para entornos de trabajo mixtos sin cambiar de motor de ASR.
- Sistemas de atencion al cliente en kioscos o dispositivos embebidos: despliegue sobre Dragonwing IQ-8275 o IQ-9075 en equipos sin GPU, aprovechando la NPU Hexagon.
- Accesibilidad en portatiles Snapdragon X: dictado por voz en aplicaciones de escritorio con ejecucion local y sin dependencia de conectividad.
- Pipelines de transcripcion en borde para grabaciones de campo: el modelo consume audio en streaming y puede encadenarse con postprocesado de texto en el mismo dispositivo.
- Evaluacion y prototipado con ONNX Runtime: la version float y la exportacion ONNX estandar permiten validar la logica de decodificacion en CPU antes de desplegar en NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Ejecucion pensada para NPU Hexagon (HTP) mediante ONNX Runtime con el execution provider QNN y QAIRT 2.51 o superior.
- Cada context binary solo carga en un HTP que coincida con su compilacion; es necesario seleccionar la carpeta del SoC correspondiente (v73, v75, v79, v81 o v85 segun el chip).
- No requiere GPU dedicada; el modelo esta disenado para SoCs Qualcomm: Dragonwing IQ-8275, QCS8550, Dragonwing IQ-9075, Snapdragon 8 Elite (varias generaciones), Snapdragon X Elite y Snapdragon X2 Elite.
- El tamano del repositorio es de 0,9 GB, repartido entre las compilaciones por chip; en el dispositivo solo es necesario descargar la carpeta del SoC objetivo.
- Opciones de despliegue: ONNX Runtime con QNN EP y `@fugood/bricks-transformers`; para CPU u otros providers existe la exportacion ONNX estandar en `BricksDisplay/zipformer-bilingual-zh-en-ONNX`.
- Latencia y throughput estimados: no disponibles; la decodificacion emite como maximo un token por frame de encoder con 40 ms por frame.
- Advertencia del autor: estas compilaciones no se han ejecutado aun en dispositivo; el runtime se verifico con la exportacion ONNX estandar de los mismos grafos, que tiene las mismas entradas y salidas.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto / chunk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BricksDisplay/zipformer-bilingual-zh-en-qnn-mixed | Zipformer transducer, ONNX QNN (w8a16 / w16a16) | zh, en | 64 frames (+7 de contexto derecho), 40 ms por frame | Apache-2.0 | Hugging Face, compilaciones por chip Qualcomm |
| BricksDisplay/zipformer-bilingual-zh-en-qnn | Zipformer transducer, ONNX QNN en float | zh, en | Igual que el anterior | Apache-2.0 | Hugging Face |
| BricksDisplay/zipformer-bilingual-zh-en-ONNX | Zipformer transducer, exportacion ONNX estandar | zh, en | Igual que el anterior | Apache-2.0 | Hugging Face, CPU y otros providers |
| qualcomm/Zipformer | Zipformer transducer, grafos AI Hub de origen | zh, en | Igual que el anterior | Apache-2.0 | Hugging Face / Qualcomm AI Hub |
| pfluo/k2fsa-zipformer-chinese-english-mixed | Checkpoint icefall original | zh, en | Streaming | Apache-2.0 | Hugging Face |

Los cuatro primeros son variantes del mismo modelo base; la diferencia esta en el formato de despliegue y la precision. No se dispone de datos de benchmarks para comparar rendimiento numerico.

## Limitaciones y advertencias

- Las compilaciones QNN no se han probado en dispositivo segun el autor; la validacion se hizo con la exportacion ONNX estandar, por lo que puede haber diferencias de comportamiento en hardware real.
- Cada context binary esta ligado a una familia de HTP concreta; usar la carpeta equivocada impedira cargar el modelo.
- Solo cubre chino (mandarin) e ingles; no hay soporte declarado para otros idiomas.
- Decodificacion greedy sin modelo de lenguaje externo: la precision en dominios ruidosos o con vocabulario tecnico puede ser inferior a la de sistemas con LM de rescoring.
- Riesgo de alucinacion en ASR: en audio ambiguo o con ruido el transducer puede emitir texto incorrecto, como cualquier modelo de reconocimiento.
- No se han publicado datos sobre sesgos, composicion del dataset de entrenamiento ni evaluacion de robustez.
- Requiere ONNX Runtime con QNN EP y QAIRT 2.51 o superior, y `@fugood/bricks-transformers` con soporte de `zipformer_transducer`.
- Licencia Apache-2.0, permisiva para uso comercial, igual que el modelo de origen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/BricksDisplay/zipformer-bilingual-zh-en-qnn-mixed
- Build float: https://huggingface.co/BricksDisplay/zipformer-bilingual-zh-en-qnn
- Exportacion ONNX estandar: https://huggingface.co/BricksDisplay/zipformer-bilingual-zh-en-ONNX
- Checkpoint original: https://huggingface.co/pfluo/k2fsa-zipformer-chinese-english-mixed
- Grafos de Qualcomm AI Hub: https://huggingface.co/qualcomm/Zipformer
- Qualcomm AI Hub: https://aihub.qualcomm.com/
- Repositorio de `@fugood/bricks-transformers`: https://github.com/mybigday
- k2-fsa/icefall: https://github.com/k2-fsa/icefall
