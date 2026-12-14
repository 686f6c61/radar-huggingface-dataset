# atasoglu/seda-v0.2-tiny

## Resumen

seda-v0.2-tiny es un modelo de reconocimiento automático del habla (ASR) en streaming para turco, desarrollado por el autor independiente atasoglu. Se trata de una versión destilada y 15 veces más pequeña de su modelo predecesor seda-v0.2 (66M de parámetros), reducida a 4,49M de parámetros y exportada a ONNX en int8 para su uso con sherpa-onnx. Su objetivo es llevar ASR de calidad a dispositivos con recursos muy limitados: CPUs lentas, teléfonos de gama baja y el navegador.

El modelo emplea una arquitectura Zipformer2 (transducer con encoder Zipformer2, decoder stateless y joiner con RNN-T podado), de naturaleza causal y entrenada con chunks dinámicos, lo que permite decodificación en streaming con latencias de chunk configurables entre 0,16 s y 1,28 s. El modelo acústico ocupa aproximadamente 7 MB en disco, y el repositorio completo 0,1 GB.

Su relevancia actual radica en la relación precisión/tamaño: según el autor, iguala aproximadamente la precisión de Whisper small (244M de parámetros) en turco con 50 veces menos parámetros y salida en streaming, y supera a seda-v0.1 (66M) siendo 15 veces más pequeño. Está pensado para despliegues en producción donde el coste computacional y el tamaño del binario son críticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 encoder + decoder stateless + joiner (pruned RNN-T), causal, entrenado con chunks dinamicos |
| Parametros totales | 4,49M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (streaming con chunks de 0,16 a 1,28 s; contexto izquierdo de 1,28 s en los modos c8/c16) |
| Tipos de cuantizacion | int8 (dinamica) |
| Idiomas soportados | turco (tr) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (int8), compatible con sherpa-onnx |

Detalles adicionales del encoder: 6 stacks con capas `1,1,2,2,1,1`, dimension 128, feedforward 256 y 4 cabezas de atencion. Entrada de 80 dimensiones log-mel fbank a 16 kHz mono (otras frecuencias se remuestrean). Salida de 500 tokens BPE, turco hablado en minusculas sin puntuacion, con numeros escritos como palabras.

## Arquitectura y entrenamiento

La arquitectura es un transducer Zipformer2 causal con encoder, decoder stateless y joiner, entrenado con chunks dinamicos para permitir inferencia en streaming. El modelo se obtuvo mediante destilacion de conocimiento desde el modelo profesor seda-v0.2 (66M de parametros) y se exporto a ONNX int8 para sherpa-onnx. El decoder stateless y el joiner podado (pruned RNN-T) reducen el coste computacional por frame.

Los datos de entrenamiento declarados en la model card incluyen los datasets issai/Turkish_Speech_Corpus, cloud0day3/alania-synthetic-speech-tr, ysdede/commonvoice_17_tr_fixed, espnet/yodas2 y atasoglu/yodas-tr-whisper-labels. No se especifica en la informacion disponible el numero total de horas ni si hubo fases de RLHF o DPO (no aplica habitualmente en ASR). El modelo comparte el mismo language model, detector de actividad de voz y formateador de texto que seda-v0.2, con ajustes de LM `modified_beam_search`, `lm_scale=0.6` y `lodr_scale=-0.5`.

## Capacidades

- Reconocimiento de voz en streaming para turco con salida parcial incrementales y deteccion de fin de enunciado (endpointing).
- Decodificacion en tres modos: `fast` (chunks de 0,64 s, greedy), `balanced` (1,28 s, beam 4 + LM) y `accurate` (0,64 s en vivo seguido de una segunda pasada con contexto completo, beam + LM).
- Chunks configurables de 0,16 s, 0,32 s, 0,64 s y 1,28 s, con directorios especificos (`c8/`, `c16/`, `c32/` y raiz) para cada tamano.
- Integracion con language model externo (20 MB adicionales) para mejorar la precision en modo beam search.
- Formateo de texto opcional (puntuacion, mayusculas y digitos) mediante el extra `[format]` de sedalib.
- Compatibilidad directa con `sherpa_onnx.OnlineRecognizer.from_transducer` y con sherpa-onnx WASM para ejecucion en navegador.
- No soporta vision, audio multimodal, tool calling ni razonamiento multi-paso; es un modelo puramente acustico de ASR.

## Casos de uso

- Subtitulado en directo en turco: el modelo produce texto parcial a medida que llega el audio con chunks de 0,16 a 0,64 s, adecuado para subtitulos con latencia baja en retransmisiones o videoconferencias.
- Dictado por voz en aplicaciones moviles: con 7 MB de modelo acustico y ejecucion en sherpa-onnx WASM, puede integrarse en apps Android de gama baja sin depender de la nube.
- Transcripcion en el navegador: la exportacion WASM permite procesar audio localmente en una pestana, con el modo `balanced` a 0,77x tiempo real en un solo hilo de un Android de gama baja.
- Asistentes de voz embebidos: el endpointing integrado y la salida en streaming permiten detectar el final de cada intervencion y activar comandos o respuestas sin esperar a la grabacion completa.
- Transcripcion de reuniones y llamadas en servidores modestos: el modo `accurate` aplica una segunda pasada con contexto completo (chunk de 20,48 s) para mejorar la calidad final cuando la latencia no es critica.
- Investigacion en destilacion de ASR: sirve como caso de estudio de destilacion de un transducer Zipformer2 de 66M a 4,5M parametros manteniendo precision cercana a Whisper small.
- Procesamiento por lotes de audio turco en CPU: con decodificacion greedy y chunks de 1,28 s se obtiene un WER de 16,50 en FLEURS sin necesidad de GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (WER en %, menor es mejor; referencias y hipotesis normalizadas en minusculas, sin puntuacion y numeros escritos como palabras). Whisper se ejecuto con faster-whisper en GPU y decodifica grabaciones completas offline.

| Test set | Whisper small (244M) | seda-v0.1 (66M) | seda-v0.2-tiny (4,5M) `balanced` | seda-v0.2-tiny `accurate` | seda-v0.2 (66M) `accurate` |
|---|---|---|---|---|---|
| FLEURS-TR test (743 utt.) | 11,87 | 11,60 | 11,24 | 10,51 | 6,38 |
| MediaSpeech TR (broadcast, 10 h) | 23,25 | 17,50 | 16,88 (0,64 s, beam 4 + LM) | no disponible | 11,27 |

Otros conjuntos de prueba con chunks de 0,64 s:

| Test set | Greedy | Beam 4 + LM | Profesor seda-v0.2, greedy |
|---|---|---|---|
| Khan Academy TR test (no esta en los datos de entrenamiento del tiny) | 14,61 | 11,63 | 8,72 |
| ISSAI TSC test | 23,33 | 20,68 | 14,86 |

Efecto del tamano de chunk en FLEURS test (WER en %):

| Chunk | Directorio | Greedy | Beam 4 + LM |
|---|---|---|---|
| 0,16 s (`chunk=8`) | `c8/` | 21,08 | 13,99 |
| 0,32 s (`chunk=16`) | `c16/` | 19,20 | 12,85 |
| 0,64 s (`chunk=32`) | `c32/` | 17,30 | 11,67 |
| 1,28 s (`chunk=64`) | raiz | 16,50 | 11,24 |

Medicion: sherpa-onnx int8 en CPU, audio seguido de 1 s de silencio. La fila `accurate` decodifica cada enunciado con contexto completo (chunk de 20,48 s) y beam 4 + LM. Las filas de 0,16 y 0,32 s se midieron con 0,64 s de contexto izquierdo; los `c8/` y `c16/` publicados usan 1,28 s, lo que mejoro entre 0,5 y 0,8 de WER en FLEURS dev.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta pensado para CPU. El modelo acustico ocupa unos 7 MB en int8 y el language model anade 20 MB.
- GPU recomendadas: no necesarias; el autor no publica requisitos de GPU. La evaluacion se realizo en CPU con sherpa-onnx int8.
- Consumer GPU: irrelevante para el caso de uso; cabe en cualquier dispositivo, incluido un telefono de gama baja o el navegador.
- Opciones de despliegue: sherpa-onnx (nativo y WASM), libreria sedalib 1.1 o superior (`pip install "sedalib[format]"`), y carga directa con `sherpa_onnx.OnlineRecognizer.from_transducer`.
- Latencia y throughput: en un Android de gama baja con sherpa-onnx WASM y un solo hilo, los chunks de 0,16 s con beam search necesitaron 1,07 s de computo por segundo de audio y se quedaron atras; 0,32 s greedy necesito 0,89 s y 0,64 s con beam search 0,77 s. En CPUs rapidas, chunks de 0,16 s son viables cuando prima la reaccion temprana.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | WER FLEURS-TR test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| seda-v0.2-tiny | 4,49M | Streaming, chunks 0,16-1,28 s | 10,51 (`accurate`) / 11,24 (`balanced`) | CC BY-SA 4.0 | Hugging Face, sherpa-onnx |
| seda-v0.2 (profesor) | 66M | Streaming, misma configuracion | 6,38 (`accurate`) | no disponible en la informacion proporcionada | Hugging Face |
| seda-v0.1 | 66M | Streaming, chunks de 0,64 s | 11,60 | no disponible en la informacion proporcionada | Hugging Face |
| Whisper small | 244M | Offline, grabacion completa | 11,87 | no disponible en la informacion proporcionada | Hugging Face, faster-whisper |

El modelo tiny hace aproximadamente 1,6 veces mas errores que su profesor seda-v0.2, pero supera a seda-v0.1 y a Whisper small en FLEURS-TR con una fraccion de los parametros y con capacidad de streaming. En audio de difusion (MediaSpeech) la ventaja frente a Whisper small es mayor: 16,88 frente a 23,25.

## Limitaciones y advertencias

- Solo soporta turco; no hay capacidades multilingues declaradas.
- La salida es turco hablado en minusculas, sin puntuacion y con numeros como palabras; la puntuacion, mayusculas y digitos requieren el formateador adicional de sedalib.
- El WER en dominios alejados del entrenamiento es notablemente peor: 20,68 en ISSAI TSC y 11,63 en Khan Academy TR con beam 4 + LM, frente a 11,24 en FLEURS.
- La brecha de precision con el profesor seda-v0.2 es el precio de 15 veces menos parametros; en escenarios donde quepa el modelo de 66M, este rinde mejor.
- Riesgo de alucinacion o sustituciones en audio ruidoso, con acentos no vistos o con solapamiento de hablantes; no se publican analisis de sesgos en la informacion disponible.
- La licencia CC BY-SA 4.0 impone atribucion y compartir igual (share-alike) en obras derivadas; conviene revisar las implicaciones para uso comercial antes de integrarlo en productos propietarios.
- En dispositivos lentos, chunks demasiado pequenos pueden provocar que el decodificador no siga el ritmo en tiempo real; el autor recomienda 0,32 o 0,64 s en ese caso.
- Los resultados de benchmarks estan declarados por el autor y no estan verificados de forma independiente (campo `verified: false` en el model-index).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/atasoglu/seda-v0.2-tiny
- Modelo profesor seda-v0.2: https://huggingface.co/atasoglu/seda-v0.2
- Repositorio de la libreria sedalib: https://github.com/atasoglu/seda
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Dataset issai/Turkish_Speech_Corpus: https://huggingface.co/datasets/issai/Turkish_Speech_Corpus
- Dataset cloud0day3/alania-synthetic-speech-tr: https://huggingface.co/datasets/cloud0day3/alania-synthetic-speech-tr
- Dataset ysdede/commonvoice_17_tr_fixed: https://huggingface.co/datasets/ysdede/commonvoice_17_tr_fixed
- Dataset espnet/yodas2: https://huggingface.co/datasets/espnet/yodas2
- Dataset atasoglu/yodas-tr-whisper-labels: https://huggingface.co/datasets/atasoglu/yodas-tr-whisper-labels
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
