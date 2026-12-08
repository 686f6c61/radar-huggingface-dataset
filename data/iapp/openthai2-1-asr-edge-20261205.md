# iapp/OpenThai2.1-ASR-Edge-20261205

## Resumen

OpenThai2.1-ASR-Edge es un modelo de reconocimiento automatico del habla (ASR) para tailandes, desarrollado por iApp Technology dentro de la familia OpenThai (anteriormente OpenThaiGPT). Se trata de un modelo compacto de 33,14 millones de parametros disenado especificamente para inferencia en CPU, sin necesidad de GPU. Su objetivo es ofrecer transcripcion de audio tailandes de forma economica y desplegable en entornos con recursos limitados, como portatiles, servidores sin acelerador o dispositivos edge.

Arquitectonicamente emplea un encoder FastConformer de 16 capas y 256 dimensiones con 4 cabezas de atencion, que produce un frame de salida cada 80 ms, combinado con dos cabezas de decodificacion: un transductor Token-and-Duration (TDT) y una cabeza CTC. El modelo fue entrenado desde pesos aleatorios sobre aproximadamente 4.500 horas de audio en tailandes y se distribuye tanto en formato NeMo (.nemo) como en grafos ONNX para ejecucion sin PyTorch.

Su relevancia actual radica en que demuestra que un modelo de ASR de solo 133 MB puede alcanzar un rendimiento competitivo frente a alternativas del mismo tamano (como Typhoon ASR Edge), con un 16,45 % de tasa de error de caracteres ponderada en el leaderboard publico de ASR tailandes, y con velocidades de entre 110x y 590x tiempo real en CPU segun la configuracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder de 16 capas, 256 de ancho, 4 cabezas de atencion, frame de salida cada 80 ms) con doble cabeza: TDT y CTC; clase NeMo `EncDecHybridRNNTCTCBPEModel` |
| Parametros totales | 33,14 millones (encoder 26,13 M, red de prediccion TDT 4,59 M, red conjunta 1,89 M, cabeza CTC 0,53 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo no streaming; procesa utterances completas, recomendado cortar en pausas con piezas de hasta ~28-30 s) |
| Tipos de cuantizacion | no disponible (pesos en 32 bits; se distribuye en .nemo y ONNX) |
| Idiomas soportados | tailandes (th) |
| Licencia | OpenThai Community License 1.0 (gratuita para investigacion y uso personal; uso comercial permitido a organizaciones con ingresos anuales de hasta 10 millones USD) |
| Formato de pesos | .nemo (133 MB, 32 bits, ambas cabezas); ONNX (encoder 115 MB + decoder TDT 26 MB, o grafo CTC de 117 MB) |
| Entrada | audio mono a 16 kHz, 80 bandas log-mel |
| Salida | texto tailandes sin puntuacion; numeros escritos como palabras; palabras en ingles mayoritariamente en caracteres latinos |
| Tokenizer | SentencePiece BPE de 2.048 piezas (tailandes, letras latinas y digitos) |
| Memoria en inferencia | ~0,5 GB con ONNX Runtime (560 MB con TDT, 480 MB con CTC) |

## Arquitectura y entrenamiento

El modelo se basa en un encoder FastConformer, una variante de Conformer optimizada para reducir el coste computacional mediante atencion con submuestreo de secuencia, que en este caso produce una representacion cada 80 ms. Sobre el encoder se montan dos cabezas de salida independientes: un transductor Token-and-Duration (TDT), que modela conjuntamente tokens y duraciones para acelerar la decodificacion, y una cabeza CTC, mas rapida pero ligeramente menos precisa. El modelo no es de tipo streaming: procesa utterances completas, por lo que para audio largo se recomienda segmentar en pausas.

El entrenamiento se realizo desde pesos aleatorios (no es un fine-tuning de un modelo previo) sobre aproximadamente 4.500 horas de audio en tailandes. La model card no detalla la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables directamente a un modelo ASR). La innovacion tecnica principal es la combinacion de doble cabeza en un modelo extremadamente compacto, junto con la exportacion a ONNX Runtime que permite ejecucion sin PyTorch y un runner ligero que solo requiere NumPy, ONNX Runtime, SentencePiece y soundfile. En las 900 clips de desarrollo usadas para seleccion de modelo, la tasa de error con ONNX iguala a la decodificacion con NeMo (9,41 con TDT, 10,40-10,43 con CTC).

## Capacidades

- Transcripcion de voz a texto en tailandes a partir de audio mono a 16 kHz.
- Dos modos de decodificacion: TDT (mayor precision) y CTC (aproximadamente 1,7x mas rapido, algo menos preciso).
- Procesamiento de audio de cualquier duracion mediante segmentacion en pausas con los scripts incluidos (`transcribe.py`).
- Ejecucion en CPU sin GPU, con soporte para multiples hilos y procesamiento paralelo por nucleo.
- Inferencia sin PyTorch mediante ONNX Runtime (solo NumPy, ONNX Runtime, SentencePiece y soundfile).
- Manejo de mezcla de tailandes con palabras en ingles (estas ultimas mayoritariamente en caracteres latinos).
- Salida de texto sin puntuacion y con numeros escritos como palabras.
- No soporta tool calling, function calling, agentes ni vision (es un modelo puramente ASR).
- No es un modelo streaming: no permite transcripcion en tiempo real incremental.

## Casos de uso

- Transcripcion de reuniones y actas: el modelo puede procesar grabaciones de reuniones con microfonos cercanos (21,17 % CER) o lejanos (56,19 % CER) y generar texto tailandes util para actas o busquedas, usando `transcribe.py` para segmentar el audio largo en pausas.
- Subtitulado de videos y contenido online: con un CER del 12,60 % en GigaSpeech 2, es adecuado para generar subtitulos de videos tailandeses en plataformas, ejecutandose en CPU de servidor a 110x-590x tiempo real.
- Atencion al cliente y centros de llamadas: transcripcion de grabaciones de llamadas para analisis de calidad, mineria de texto y cumplimiento, desplegable en servidores sin GPU a bajo coste.
- Investigacion linguistica y dialectologia: el modelo muestra buen rendimiento en dialecto isan (5,58 % CER) y en habla leida (FLEURS 7,21 %), lo que lo hace util para corpus y estudios del tailandes y sus variantes.
- Despliegue en dispositivos edge y portatiles: con 133 MB y ~0,5 GB de memoria, puede ejecutarse en un MacBook Pro (transcribe 60 minutos en 21 segundos) o en portatiles sin GPU para transcripcion personal o de campo.
- Accesibilidad y dictado: integracion en aplicaciones de dictado o lectura de subtitulos para personas con discapacidad auditiva, aprovechando la ejecucion local sin dependencia de servicios en la nube.
- Procesamiento por lotes en servidores CPU: con ONNX Runtime y una clip por nucleo, alcanza 590x tiempo real en 8 nucleos, adecuado para pipelines masivos de transcripcion de archivos de audio.

## Benchmarks y rendimiento

Tasa de error de caracteres (CER, % de caracteres incorrectos) segun el metodo del leaderboard publico de ASR tailandes, medido por el autor:

| Grupo de test | OpenThai2.1 ASR Edge | Typhoon ASR Edge |
|---|---|---|
| FLEURS | 7,21 | no disponible |
| Isan (dialecto) | 5,58 | no disponible |
| TVSpeech | 8,06 | nivel similar |
| GigaSpeech 2 | 12,60 | no disponible |
| Reuniones, microfonos cercanos | 21,17 | no disponible |
| Reuniones, microfonos lejanos | 56,19 | no disponible |
| Promedio ponderado | 16,45 | 22,70 |

Rendimiento en CPU (Intel Xeon Platinum 8468, 8 hilos, una clip a la vez):

| Configuracion | Velocidad |
|---|---|
| Cabeza TDT (NeMo) | 110x tiempo real |
| Cabeza CTC (NeMo) | 185x tiempo real |
| ONNX Runtime, una clip por nucleo, 8 nucleos | 590x tiempo real |

En las 900 clips de desarrollo: CER de 9,41 con TDT (NeMo y ONNX) y 10,40-10,43 con CTC (NeMo y ONNX).

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para CPU. Memoria RAM estimada de ~0,5 GB con ONNX Runtime (560 MB con TDT, 480 MB con CTC).
- GPU recomendadas: no necesarias. El modelo no requiere GPU; la model card no reporta cifras de inferencia en GPU.
- Cabe en cualquier equipo consumer: portatiles, MacBook Pro (Apple silicon), servidores CPU. El modelo completo es un archivo de 133 MB.
- Opciones de despliegue: NeMo Speech (version 3.1.0, commit `cf724ac`) con PyTorch 2.13.0 CPU; ONNX Runtime con el runner `onnx/edge_onnx.py` (solo NumPy, ONNX Runtime, SentencePiece y soundfile); script `transcribe.py` para audio de cualquier duracion y frecuencia de muestreo.
- Latencia y throughput: 110x tiempo real con TDT y 185x con CTC en 8 hilos de Xeon Platinum 8468; 590x tiempo real con ONNX Runtime y una clip por nucleo en 8 nucleos; 60 minutos de audio en 21 segundos en un MacBook Pro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | CER ponderado (leaderboard tailandes) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenThai2.1 ASR Edge | 33,14 M | audio 16 kHz, no streaming | 16,45 % | OpenThai Community License 1.0 | Hugging Face (NeMo + ONNX) |
| Typhoon ASR Edge | mismo tamano y forma de red (segun la model card) | no disponible | 22,70 % | no disponible | arXiv 2611.39339, modelo abierto |

El autor indica que la diferencia de rendimiento frente a Typhoon ASR Edge proviene de reuniones, dialecto isan, habla leida y video online, mientras que en programas de television ambos estan a la par y corren a la misma velocidad. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta tailandes; no es multilingue.
- No es un modelo streaming: no permite transcripcion incremental en tiempo real.
- Rendimiento muy degradado en reuniones con microfonos lejanos (56,19 % CER), lo que limita su uso en entornos con ruido o distancia.
- La salida no incluye puntuacion y los numeros se escriben como palabras, lo que puede requerir postprocesado para ciertos usos.
- Riesgo de alucinacion y errores en audio con ruido, acentos no representados en el entrenamiento o vocabulario tecnico fuera del dominio.
- Sesgos potenciales derivados de la composicion del corpus de entrenamiento (no detallada en la model card).
- Licencia OpenThai Community License 1.0: uso comercial limitado a organizaciones con ingresos anuales de hasta 10 millones USD; por encima se requiere licencia adicional.
- Para audio de mas de ~30 s es necesario segmentar en pausas con los scripts incluidos; el modelo no gestiona utterances largas de forma nativa.
- La model card no detalla la composicion del dataset de entrenamiento ni posibles sesgos demograficos o dialectales.

## Enlaces

- Hugging Face: https://huggingface.co/iapp/OpenThai2.1-ASR-Edge-20261205
- Paper de Typhoon ASR Edge (referencia comparativa): https://arxiv.org/abs/2611.39339
- Repositorio NeMo Speech (commit de referencia): https://github.com/NVIDIA-NeMo/Speech/tree/cf724ac337d1ebc7d0dda1e23fb80916f52927a5
- Assets de la model card: https://huggingface.co/datasets/iapp/OpenThai2.0-model-card-assets
- Script de transcripcion incluido en el repo: `transcribe.py` (descargable via `hf download`)
- Runner ONNX incluido en el repo: `onnx/edge_onnx.py`
