# atasoglu/seda-v0.1

## Resumen

seda-v0.1 es un modelo de reconocimiento automático del habla (ASR) en turco desarrollado por el usuario atasoglu, diseñado específicamente para transcripción en streaming de baja latencia. Se trata de un transductor Zipformer2 (arquitectura RNN-T) de 66,1 millones de parámetros, entrenado con icefall y exportado a ONNX en int8 para su ejecución con sherpa-onnx.

El modelo resuelve la transcripción de voz en tiempo real en turco, un idioma con menos recursos que el inglés, ofreciendo resultados parciales mientras el hablante sigue hablando y un resultado final unos 40 ms después de terminar el audio. Su relevancia actual radica en que alcanza un 11,52 % de WER en FLEURS-TR con solo 66M de parámetros, un rendimiento comparable al de Whisper small (244M, offline) con una fracción del tamaño y con capacidad de streaming.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en formato ONNX int8, y está pensado para despliegues ligeros en CPU con un consumo de memoria de aproximadamente 170 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 encoder + decoder stateless + joiner (RNN-T / transductor), causal |
| Parametros totales | 66,1M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Chunk de 32 frames (0,64 s) con contexto izquierdo de 128 frames |
| Tipos de cuantizacion | int8 dinamico (encoder y joiner), fp32 (decoder); RNN LM en int8 |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.onnx, joiner.int8.onnx) |
| Entrada | Log-mel fbank de 80 dimensiones, 16 kHz mono |
| Vocabulario | 500 tokens BPE, texto en minusculas sin puntuacion, numeros escritos como palabras |
| Encoder | 6 stacks, capas 2,2,3,4,3,2; dimensiones 192,256,384,512,384,256; downsampling 1,2,4,8,4,2 |
| Decoder / joiner | Context size 2, dimension 512 |
| Modelo de lenguaje | RNN LM LSTM (2x512, 4,7 MB int8) para shallow fusion + bigrama de tokens para LODR |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Zipformer2 de tipo transductor (RNN-T) completamente causal, compuesta por un encoder Zipformer2 de 6 stacks con dimensiones decrecientes y crecientes (192 a 512) y factores de downsampling variables, un decoder stateless de context size 2 y dimension 512, y un joiner. El entrenamiento se realizo con el framework icefall del ecosistema k2-fsa. La exportacion a ONNX en int8 permite ejecucion eficiente en CPU con sherpa-onnx.

El entrenamiento se llevo a cabo en dos fases: primero se entreno un modelo solo con Common Voice durante 40 epocas, y despues se continuo el entrenamiento durante 12 epocas adicionales sobre la mezcla de Common Voice y el ISSAI Turkish Speech Corpus con learning rate 0,01. El modelo publicado promedia las epocas 5 a 12. Los datos de entrenamiento totalizan aproximadamente 415 horas: unas 69 horas unicas de Common Voice 27.0 turco (unas 206 horas con perturbacion de velocidad 0,9/1,0/1,1) y 209 horas del ISSAI Turkish Speech Corpus tras limpieza. Se eliminaron las frases de entrenamiento que aparecian en los conjuntos dev/test de Common Voice. El modelo de lenguaje LSTM se entreno con el dump de Wikipedia turca de 20231101 junto con las transcripciones de entrenamiento ASR, totalizando 8,1 millones de frases y 109 millones de palabras, tras filtrar las frases solapadas con los conjuntos de evaluacion. Los escalares del LM (0,6 / -0,5) se ajustaron solo sobre FLEURS dev.

## Capacidades

- Reconocimiento automatico del habla en turco con transcripcion en streaming (resultados parciales mientras el hablante continua).
- Transduccion en tiempo real con deteccion de fin de locucion (endpointing) integrada.
- Decodificacion greedy, beam search (beam 4) y beam search con fusion superficial de un modelo de lenguaje RNN.
- Reajuste automatico de la frecuencia de muestreo de entrada (con la libreria sedalib).
- Salida en texto normalizado: minusculas, sin puntuacion, numeros escritos como palabras.
- Ejecucion en CPU de un solo hilo con RTF de 0,027 a 0,034 segun modo de decodificacion.
- Integracion con sherpa-onnx directamente o mediante la libreria Python sedalib.
- No soporta otras modalidades (vision, audio generativo) ni otros idiomas aparte del turco.

## Casos de uso

- Subtitulado y transcripcion en directo de reuniones o conferencias en turco: el modelo genera resultados parciales con una latencia de primera palabra de 0,70 s en modo beam 4 + LM, adecuado para subtitulacion casi en tiempo real.
- Asistentes de voz y comandos por voz en aplicaciones turcas: el endpointing integrado y la baja latencia final (40 ms tras el audio) permiten detectar el fin de una orden para disparar acciones.
- Atencion al cliente telefónica automatizada: el modelo puede transcribir conversaciones multi-turno en turco con un consumo de memoria de 175 MB y un incremento de 1,4 MB por stream concurrente, lo que permite escalar a muchos canales simultaneos en un solo servidor.
- Transcripcion offline de grabaciones en dispositivos de recursos limitados (Raspberry Pi, moviles, embedded): con 169 MB de RAM pico y ejecucion en un hilo de CPU, cabe en hardware modesto.
- Generacion de actas y notas de reuniones en turco: el modelo transcribe con 11,52 % de WER en FLEURS-TR en modo beam + LM, suficiente para transcripcion asistida con revision humana posterior.
- Integracion en pipelines de procesamiento de audio por lotes: la velocidad de 30x tiempo real en un hilo de CPU permite procesar grandes volumenes de grabaciones turcas de forma economica sin GPU.
- Sistemas de dictado y entrada de texto por voz en aplicaciones de escritorio o web turcas.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (WER en %, streaming, CPU int8, chunk 32; referencias e hipotesis normalizadas de igual forma: minusculas, sin puntuacion, numeros escritos como palabras):

| Conjunto de test | greedy | beam 4 | beam 4 + LM |
|---|---|---|---|
| FLEURS-TR test (743 utt., zero-shot) | 15,14 | 14,24 | 11,52 |
| Common Voice 27.0 TR test (11.874 utt.) | 16,32 | 15,59 | 13,61 |
| ISSAI TSC test (3.484 utt.) | 16,00 | 15,72 | 15,23 |

Velocidad y latencia medidas en 1 hilo de CPU con el modelo int8:

| Metrica | greedy | beam 4 | beam 4 + LM |
|---|---|---|---|
| RTF | 0,027 | 0,029 | 0,034 |
| RAM pico | 169 MB | 169 MB | 175 MB |

Latencia en modo beam 4 + LM: primera palabra mediana a los 0,70 s; resultado final unos 40 ms tras el fin del audio. Incremento de RAM por stream concurrente adicional: aproximadamente 1,4 MB.

Comparativa declarada por el autor en FLEURS-TR: Whisper small (244M, offline, beam 5) obtiene 11,90 % de WER bajo la misma normalizacion, una diferencia de 0,4 puntos que el autor indica que esta dentro del intervalo de confianza bootstrap del 95 %.

## Requisitos de hardware

- VRAM no necesaria: el modelo esta disenado para ejecucion en CPU; requiere aproximadamente 169-175 MB de RAM pico segun el modo de decodificacion.
- GPU recomendadas: no se especifican; las GPU no son necesarias dado que el modelo corre en CPU a velocidad superior al tiempo real (RTF 0,027-0,034).
- Cabe en cualquier dispositivo consumer, incluidos Raspberry Pi y sistemas embebidos con al menos ~200 MB de RAM disponible, al ejecutarse en CPU.
- Opciones de despliegue: sherpa-onnx (directo), sedalib (liberia Python sobre sherpa-onnx, instalable con `pip install sedalib`), o la API Python de sherpa-onnx.
- Latencia y throughput: RTF de 0,027 a 0,034 en un solo hilo de CPU (aproximadamente 30x tiempo real); primera palabra mediana a 0,70 s en modo beam 4 + LM; latencia final de ~40 ms. El coste marginal por stream concurrente es de aproximadamente 1,4 MB de RAM.
- Optimizacion: se puede pasar `use_lm=False` para omitir el modelo de lenguaje y obtener la configuracion mas rapida.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Streaming | WER FLEURS-TR | Licencia |
|---|---|---|---|---|---|
| seda-v0.1 | 66,1M | Zipformer2 RNN-T | Si | 11,52 % (beam 4 + LM) | Apache 2.0 |
| Whisper small | 244M | Transformer encoder-decoder | No (offline) | 11,90 % (beam 5) | MIT |
| Whisper medium | 769M | Transformer encoder-decoder | No (offline) | No disponible en la informacion | MIT |
| Whisper large | 1550M | Transformer encoder-decoder | No (offline) | No disponible en la informacion | MIT |

Datos de Whisper small tomados de la comparativa declarada por el autor del modelo bajo la misma normalizacion. Los demas datos de Whisper no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta turco; no reconoce otros idiomas.
- La salida es siempre en minusculas, sin puntuacion y con numeros escritos como palabras; si se necesita texto con formato o puntuacion, habra que post-procesarlo.
- Los resultados de WER declarados (11,52 % en FLEURS-TR, 13,61 % en Common Voice, 15,23 % en ISSAI) no han sido verificados de forma independiente (marcados como `verified: false` en el model-index).
- El entrenamiento se realizo en dos fases y con una mezcla de datasets limitada (Common Voice e ISSAI); el rendimiento puede degradarse en dominios, acentos o condiciones de audio no representados.
- No se han documentado sesgos especificos del modelo en la informacion disponible.
- Riesgo de alucinacion o errores de transcripcion inherente a los modelos ASR, especialmente con audio ruidoso o vocabulario fuera del dominio de entrenamiento (500 tokens BPE).
- La licencia Apache 2.0 permite uso comercial con atribucion; incluye clausula de patentes.
- El ajuste de los escalares del modelo de lenguaje se realizo unicamente sobre FLEURS dev, lo que puede introducir sesgo hacia ese dominio en el modo beam + LM.
- El aumento de latencia y precision al usar beam 4 + LM frente a greedy (de 15,14 % a 11,52 % WER en FLEURS-TR) conlleva un coste de computo mayor (RTF de 0,027 a 0,034 y RAM de 169 a 175 MB).

## Enlaces

- Hugging Face: https://huggingface.co/atasoglu/seda-v0.1
- Repositorio sedalib: https://github.com/atasoglu/seda
- icefall: https://github.com/k2-fsa/icefall
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Ejemplos Python de sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx/tree/master/python-api-examples
- Dataset ISSAI Turkish Speech Corpus: https://huggingface.co/datasets/issai/Turkish_Speech_Corpus
- Common Voice: https://commonvoice.mozilla.org
