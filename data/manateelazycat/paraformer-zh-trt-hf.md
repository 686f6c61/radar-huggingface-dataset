# manateelazycat/paraformer-zh-trt-hf

## Resumen

Paraformer-zh es un modelo de reconocimiento automatico del habla (ASR) de tipo no autorregresivo (NAR) desarrollado por el equipo de FunASR en Alibaba DAMO Academy. A diferencia de los modelos autorregresivos como Whisper, que generan la transcripcion token a token, Paraformer produce la secuencia completa de salida en paralelo, lo que se traduce en una velocidad de inferencia muy superior (hasta 120x tiempo real en GPU) manteniendo una precision competitiva en mandarin.

El modelo resuelve el cuello de botella de latencia tipico de los sistemas ASR autorregresivos en produccion, y esta disenado especificamente para mandarin con soporte de reconocimiento mixto chino-ingles. Con 220M de parametros y entrenado sobre mas de 60.000 horas de audio, se integra en el ecosistema FunASR junto con modulos auxiliares de VAD (fsmn-vad), restauracion de puntuacion (ct-punc) y diarizacion de hablantes (campplus).

Este repositorio concreto (`manateelazycat/paraformer-zh-trt-hf`) es una redistribucion del modelo oficial de FunASR, presumiblemente orientada a despliegue con TensorRT, publicado bajo licencia Apache 2.0. Es relevante para equipos que necesitan transcripcion de audio en tiempo real o por lotes en produccion con coste computacional bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paraformer (transformer no autorregresivo, end-to-end) |
| Parametros totales | 220M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada; soporta audio largo via VAD externo) |
| Tipos de cuantizacion | no disponible (soporta exportacion ONNX; cuantizacion no detallada) |
| Idiomas soportados | chino (mandarin) e ingles (reconocimiento mixto) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 1.4 GB; libreria funasr; exportacion ONNX soportada) |
| Frecuencia de muestreo | 16 kHz |
| Datos de entrenamiento | mas de 60.000 horas de audio |

## Arquitectura y entrenamiento

Paraformer emplea una arquitectura transformer no autorregresiva que predice todos los tokens de la transcripcion de forma paralela. Para resolver el problema de alineacion y de dependencias entre tokens que afecta a los modelos NAR, incorpora un predictor de numero de tokens y un mecanismo de "continuous integrate-and-fire" (CIF) que genera los embeddings de los caracteres objetivo a partir de la secuencia acustica. Esto permite decodificacion en paralelo sin sacrificar demasiado la precision respecto a modelos autorregresivos.

El modelo fue entrenado sobre mas de 60.000 horas de audio en mandarin e ingles. La model card no detalla la composicion exacta del dataset ni si se aplico RLHF o ajuste por preferencias (procedimientos no habituales en ASR). La innovacion principal es la decodificacion paralela, que reduce drasticamente la latencia frente a Whisper y otros modelos autorregresivos, y su integracion con modulos de VAD, puntuacion y diarizacion para construir pipelines completos.

## Capacidades

- Transcripcion de voz a texto en mandarin e ingles, incluyendo habla mixta chino-ingles.
- Decodificacion no autorregresiva en paralelo (hasta 120x tiempo real en GPU).
- Procesamiento de audio largo mediante integracion con VAD (fsmn-vad).
- Restauracion de puntuacion mediante el modelo ct-punc.
- Diarizacion de hablantes mediante el modelo campplus.
- Modos de inferencia streaming y offline.
- Exportacion a ONNX para despliegue optimizado.
- Generacion de marcas de tiempo (timestamps) por segmento.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un modelo puro de ASR).

## Casos de uso

- Transcripcion de reuniones y actas automaticas: combinando VAD, ASR, puntuacion y diarizacion se obtiene una transcripcion etiquetada por hablante con marcas de tiempo, adecuada para generar resumenes posteriores.
- Subtitulado automatico de video en mandarin: la velocidad de 120x tiempo real permite procesar horas de contenido en minutos, generando subtitulos con timestamps.
- Atencion al cliente y centros de llamadas: transcripcion por lotes de grabaciones telefonicas para analitica, control de calidad y busqueda de texto completo sobre el audio.
- Asistentes de voz en tiempo real: el modo streaming y la baja latencia del decodificador NAR lo hacen apto para dictado y comandos de voz interactivos.
- Generacion de notas clinicas o legales: transcripcion de dictados profesionales con puntuacion restaurada para reducir el trabajo de post-edicion.
- Indexacion y busqueda de archivos de audio: conversion masiva de un archivo de audio a texto buscable en pipelines de datos, aprovechando el bajo coste computacional.
- Investigacion en ASR: base para experimentos con modelos NAR, evaluacion de tecnicas de alineacion (CIF) y comparativas frente a modelos autorregresivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica una velocidad de hasta 120x tiempo real en GPU y una precision "competitiva" frente a modelos autorregresivos, sin cifras concretas de CER (character error rate) ni comparativas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB para el modelo ASR de 220M parametros en FP32/FP16; el pipeline completo (VAD + ASR + puntuacion + diarizacion) anade modulos adicionales pequenos.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM; A100, H100 o RTX 4090 para maximo throughput en procesamiento por lotes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en CPU para modo offline con latencia mayor.
- Opciones de despliegue: FunASR (AutoModel), exportacion ONNX, TensorRT (segun el nombre del repo), y despliegue en CPU o GPU.
- Latencia y throughput: hasta 120x tiempo real en GPU segun la model card; latencia por segmento no detallada.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Paraformer-zh (este) | 220M | NAR transformer | zh, en | Apache 2.0 | Muy rapido, ASR puro |
| Whisper large-v3 | ~1.550M | Autorregresivo transformer | multilingue | MIT | Mas lento, mas idiomas, mayor contexto |
| Whisper small | ~244M | Autorregresivo transformer | multilingue | MIT | Tamano comparable, menor velocidad |
| SenseVoice | no disponible | no autorregresivo | multilingue | no disponible | Mismo ecosistema FunASR, incluye emocion/eventos |

La ventaja principal de Paraformer-zh frente a Whisper es la velocidad de decodificacion (paralela frente a autorregresiva) y su integracion nativa en un pipeline ASR completo; su limitacion es el menor soporte multilingue (solo chino e ingles) frente a Whisper.

## Limitaciones y advertencias

- Soporte limitado a chino (mandarin) e ingles; no cubre otros idiomas.
- Al ser un modelo NAR, puede presentar mayor tasa de error en audio con ruido, acentos marcados o solapamiento de hablantes que modelos autorregresivos grandes.
- Riesgo de alucinacion o insercion de texto en segmentos de silencio o ruido, aunque menor que en modelos autorregresivos.
- Requiere modulos externos (VAD, puntuacion, diarizacion) para obtener transcripciones completas y legibles.
- Este repositorio es una redistribucion no oficial (`manateelazycat`); conviene verificar la integridad de los pesos frente al modelo oficial `funasr/paraformer-zh`.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y la atribucion.
- No dispone de capacidades de razonamiento, agentes ni tool calling; es exclusivamente un modelo de reconocimiento de voz.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/manateelazycat/paraformer-zh-trt-hf
- Modelo oficial FunASR: https://huggingface.co/funasr/paraformer-zh
- GitHub FunASR: https://github.com/modelscope/FunASR
- Documentacion FunASR: https://modelscope.github.io/FunASR/
- Paper (arXiv): https://arxiv.org/abs/2206.08317
- Modelo VAD: https://huggingface.co/funasr/fsmn-vad
- Modelo de puntuacion: https://huggingface.co/funasr/ct-punc
- Modelo de diarizacion: https://huggingface.co/funasr/campplus
- Version streaming: https://huggingface.co/funasr/paraformer-zh-streaming
