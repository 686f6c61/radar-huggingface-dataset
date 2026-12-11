# devikon/gesturepilot-asr-indicconformer-hi

## Resumen

GesturePilot ASR IndicConformer Hindi es un paquete de reconocimiento automatico del habla (ASR) para hindi, empaquetado en formato ONNX con cuantizacion int8 dinamica y pensado para su uso con la libreria sherpa-onnx en entornos offline y en dispositivos. No se trata de un modelo entrenado desde cero por el autor del repositorio (devikon), sino de un espejo byte a byte de los ficheros que la aplicacion Android GesturePilot descarga en tiempo de ejecucion, de modo que el catalogo de modelos de la app pueda fijar una revision concreta y verificable.

Los pesos originales pertenecen a AI4Bharat IndicConformer, concretamente la variante hindi large con arquitectura hibrida CTC/RNNT (`ai4bharat/indicconformer_stt_hi_hybrid_ctc_rnnt_large`), publicada bajo licencia MIT. Este repositorio contiene unicamente la exportacion ONNX de la rama CTC con cuantizacion int8 dinamica, sin modificaciones respecto a la exportacion comunitaria previa (`betterflow-indicconformer-ctc`, carpeta `hi/`).

La relevancia del paquete es practica: ofrece un artefacto de 140 MB listo para inferencia local en sherpa-onnx, con un consumo de memoria medido de unos 210 MB de crecimiento del RSS tras cargar el modelo y decodificar tres segundos de audio, lo que lo hace apto para moviles y equipos de bajos recursos sin conexion a red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer hibrido CTC/RNNT (rama CTC exportada a ONNX) |
| Parametros totales | no disponible (el modelo base es la variante "large" de AI4Bharat) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ASR por segmentos; entrada de audio a 16 kHz mono) |
| Tipos de cuantizacion | int8 dinamica (fichero `model.int8.onnx`) |
| Idiomas soportados | hindi (hi) |
| Licencia | MIT (Copyright (c) 2024 AI4Bharat) |
| Formato de pesos | ONNX (int8), mas `tokens.txt` |
| Tamano del repositorio | 0.1 GB (modelo ONNX de 140.337.395 bytes) |
| Frecuencia de muestreo de entrada | 16 kHz mono, float32 en [-1, 1] |
| Salida | texto en devanagari sin puntuacion |
| Libreria de inferencia | sherpa-onnx (`OfflineRecognizer.from_nemo_ctc`), probado con 1.13.5 |

## Arquitectura y entrenamiento

El modelo subyacente es un Conformer hibrido que combina decodificacion CTC y RNNT (transducer). Este repositorio exporta exclusivamente la rama CTC a ONNX y aplica cuantizacion int8 dinamica, de modo que la inferencia se realiza con `OfflineRecognizer.from_nemo_ctc` de sherpa-onnx. La arquitectura Conformer combina capas de auto-atencion con convoluciones, un diseno habitual en ASR por su capacidad de capturar dependencias locales y globales en la señal acustica.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del corpus, ni sobre si se aplicaron tecnicas de ajuste fino con RLHF o DPO; estos detalles corresponden al modelo original de AI4Bharat y no se detallan en la informacion proporcionada. La innovacion tecnica destacable de este paquete es el propio proceso de empaquetado: exportacion a ONNX con cuantizacion int8 dinamica y verificacion mediante hashes SHA-256 de cada fichero, lo que permite reproducibilidad y fijacion de revision en produccion.

## Capacidades

- Reconocimiento automatico del habla en hindi a partir de audio de 16 kHz mono.
- Transcripcion a texto en escritura devanagari, sin puntuacion.
- Inferencia completamente offline y en dispositivo, sin dependencia de servicios en la nube.
- Decodificacion por segmentos mediante flujos (`create_stream` / `decode_stream`) en sherpa-onnx.
- Ejecucion multihilo configurable (`num_threads`), con 2 hilos como valor probado.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente acustico.
- No dispone de modo thinking, vision ni audio generativo.
- Capacidad multilingue limitada al hindi; no se documentan otros idiomas.

## Casos de uso

- Transcripcion de voz en aplicaciones Android offline: la app GesturePilot descarga este paquete y lo ejecuta con sherpa-onnx para dictado y comandos de voz sin conexion, gracias a su tamano de 140 MB y su consumo medido de unos 210 MB de RSS.
- Subtitulado local de reuniones o entrevistas en hindi: el modelo procesa segmentos de audio de 16 kHz y devuelve texto en devanagari que puede postprocesarse para anadir puntuacion.
- Asistentes de voz en dispositivos embebidos: al ser un ONNX int8 con inferencia CPU multihilo, puede desplegarse en Raspberry Pi o moviles de gama media sin GPU.
- Indexacion y busqueda de contenido audiovisual en hindi: transcripcion por lotes de archivos de audio para generar indices de texto consultables.
- Accesibilidad para personas con discapacidad auditiva: generacion de transcripciones en tiempo casi real en aplicaciones de escritorio o movil.
- Preprocesado de pipelines de NLP en hindi: conversion de audio a texto como paso previo a traduccion, resumen o analisis de sentimiento, todo ello en local.
- Prototipado e investigacion en ASR de bajo recurso: punto de partida reproducible (con hashes verificables) para experimentos con cuantizacion y despliegue en sherpa-onnx.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| FLEURS hi dev + test (657 frases) | 17,5 % WER | Entorno silencioso, Apple silicon, 2 hilos, normalizacion propia del banco de pruebas |
| Crecimiento de RSS tras carga y decodificacion de 3 s | ~210 MB | Apple silicon, 2 hilos |

El autor advierte explicitamente de que el 17,5 % de WER se ha medido con la normalizacion propia de su banco de pruebas y no es directamente comparable con cifras publicadas por otros evaluadores.

## Requisitos de hardware

- VRAM estimada: no aplica para el despliegue probado; la inferencia documentada es en CPU.
- Memoria RAM: aproximadamente 210 MB de crecimiento del RSS tras la carga y una decodificacion de 3 segundos.
- GPU recomendadas: no disponibles; el paquete esta orientado a CPU. En GPU podria ejecutarse via ONNX Runtime, pero no se documenta.
- Cabe en GPU de consumo: si, en cualquier GPU moderna, aunque el caso de uso principal es CPU y movil.
- Opciones de despliegue: sherpa-onnx (probado con 1.13.5) mediante `OfflineRecognizer.from_nemo_ctc`; tambien podria usarse ONNX Runtime directamente, aunque no se documenta.
- Latencia y throughput: no disponibles mas alla de la medicion de memoria; el banco de pruebas usa 2 hilos en Apple silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GesturePilot ASR IndicConformer Hindi (este paquete) | no disponible (variante large) | audio 16 kHz mono | 17,5 % WER en FLEURS hi (banco propio) | MIT | ONNX int8 en HF, sherpa-onnx |
| ai4bharat/indicconformer_stt_hi_hybrid_ctc_rnnt_large | no disponible (large) | audio 16 kHz mono | no disponible en esta ficha | MIT | HF, formato original |
| betterflow-indicconformer-ctc (carpeta hi/) | no disponible | audio 16 kHz mono | no disponible | no disponible | HF, exportacion comunitaria |

La comparativa con alternativas de otros autores no esta disponible en la informacion proporcionada; las unicas referencias documentadas son el modelo base de AI4Bharat y la exportacion comunitaria de la que deriva este paquete.

## Limitaciones y advertencias

- Solo reconoce hindi; no se documentan capacidades multilingues.
- La salida no incluye puntuacion, lo que exige postprocesado para muchos usos.
- El WER de 17,5 % corresponde a un banco de pruebas propio con normalizacion no estandar; no debe compararse con cifras de terceros sin recalibrar.
- Solo se exporta la rama CTC; la rama RNNT del modelo original no esta disponible en este paquete.
- No se han documentado sesgos especificos, pero al ser un modelo entrenado sobre corpus de hindi puede presentar sesgos dialectales o de dominio no evaluados.
- Riesgo de alucinacion y errores en audio con ruido, acentos no representados o vocabulario tecnico; no se aportan metricas en condiciones ruidosas.
- El autor no es el creador de los pesos; cualquier incidencia de calidad debe atribuirse a AI4Bharat IndicConformer.
- La licencia MIT permite uso comercial, pero se recomienda citar el trabajo de AI4Bharat al utilizar el modelo.
- El repositorio no incluye informacion sobre el proceso de cuantizacion mas alla de indicar int8 dinamica; no se documenta la perdida de precision respecto al modelo original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/devikon/gesturepilot-asr-indicconformer-hi
- Modelo base: https://huggingface.co/ai4bharat/indicconformer_stt_hi_hybrid_ctc_rnnt_large
- Repositorio de AI4Bharat IndicConformerASR: https://github.com/AI4Bharat/IndicConformerASR
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
