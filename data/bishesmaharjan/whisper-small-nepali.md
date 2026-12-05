# bishesMaharjan/whisper-small-nepali

## Resumen

Whisper Small Nepali es un ajuste fino del modelo openai/whisper-small, desarrollado por el usuario bishesMaharjan, especializado en reconocimiento automatico del habla (ASR) para el idioma nepalí. El modelo parte de la arquitectura encoder-decoder transformer de Whisper, con 241.734.912 parametros, y ha sido reentrenado sobre un dataset personalizado de audio en nepalí con transcripciones asociadas, con el objetivo de mejorar el rendimiento del modelo original en esta lengua de bajos recursos.

El problema que resuelve es concreto: Whisper Small, en su version multilingue original, presenta un rendimiento limitado en nepalí debido a la escasez de datos de entrenamiento para este idioma. Este ajuste fino busca reducir la tasa de error de palabras (WER) y de caracteres (CER) en transcripciones de audio nepalí, tanto en escenarios en linea como fuera de linea. Los resultados declarados por el autor son un WER del 13,69 % y un CER del 3,43 % sobre un conjunto de test de 15.000 muestras.

El modelo es relevante para desarrolladores e investigadores que necesiten integrar transcripcion automatica de voz en nepalí dentro de aplicaciones de accesibilidad, subtitulado, analisis de contenido audiovisual o asistentes conversacionales. Su licencia Apache 2.0 y su compatibilidad con el ecosistema Transformers facilitan su adopcion en produccion, aunque el numero de descargas (7) y la ausencia de validacion externa de los resultados aconsejan tratarlo con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 segundos por segmento, propia de Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion a FP16, INT8 e INT4 mediante herramientas externas) |
| Idiomas soportados | nepalí (ne) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Whisper Small de OpenAI: un transformer encoder-decoder disenado para tareas de secuencia a secuencia sobre espectrogramas log-Mel. La entrada de audio se muestrea a 16 kHz y se procesa mediante `WhisperFeatureExtractor` para generar el `LogMelSpectrogram`. El ajuste fino se realizo con el `Seq2SeqTrainer` de Hugging Face y un `DataCollatorSpeechSeq2SeqWithPadding` personalizado.

Los hiperparametros de entrenamiento declarados son: learning rate de 3e-05, batch size de 4 con acumulacion de gradientes de 8 pasos (batch efectivo de 32), optimizador AdamW, scheduler coseno, 500 pasos de warmup, 8.000 pasos maximos y precision mixta FP16. El dataset de entrenamiento es personalizado, cargado mediante Pandas DataFrame, compuesto por archivos de audio en nepalí con sus transcripciones textuales. No se especifica el numero total de horas de audio ni la composicion del dataset. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales.

## Capacidades

- Transcripcion automatica de voz (speech-to-text) en nepalí.
- Procesamiento de audio en linea (tiempo real) y fuera de linea.
- Manejo de segmentos de audio de hasta 30 segundos por inferencia, caracteristica nativa de Whisper.
- Generacion de transcripciones con puntuacion y formato textual en nepalí.
- Compatibilidad con el pipeline `automatic-speech-recognition` de Transformers.
- No se declara soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se declara soporte de vision, audio mas alla de ASR, ni modo thinking.
- Capacidad multilingue limitada al nepalí; no se garantiza rendimiento en otros idiomas.

## Casos de uso

- Subtitulado automatico de contenido audiovisual en nepalí: el modelo puede transcribir videos, podcasts o retransmisiones para generar subtitulos en nepalí, aprovechando su WER declarado del 13,69 % en condiciones controladas.
- Atencion al cliente por voz: integracion en sistemas IVR o asistentes telefonicos para transcribir las consultas de usuarios nepalíes y derivarlas a un agente o a un sistema de procesamiento de lenguaje natural.
- Accesibilidad para personas con discapacidad auditiva: conversion de discursos, clases o reuniones en nepalí a texto en tiempo real, facilitando el seguimiento por parte de personas sordas o con hipoacusia.
- Analisis de contenido en redes sociales y medios: transcripcion masiva de audio en nepalí para tareas de moderacion, indexacion, busqueda o analisis de sentimiento sobre el texto resultante.
- Documentacion clinica o legal dictada: transcripcion de notas de voz en nepalí para su posterior revision y almacenamiento estructurado, reduciendo el trabajo manual de transcripcion.
- Sistemas de transcripcion offline en entornos con conectividad limitada: al ser un modelo de 241 millones de parametros, puede desplegarse en dispositivos con recursos moderados y funcionar sin conexion a internet.
- Investigacion en ASR para lenguas de bajos recursos: sirve como punto de partida para experimentos de ajuste fino, aumentacion de datos o comparacion de tecnicas en nepalí.

## Benchmarks y rendimiento

Los resultados declarados por el autor en la model card (no verificados externamente) son los siguientes:

| Metrica | Valor | Conjunto de evaluacion | Verificado |
|---|---|---|---|
| Word Error Rate (WER) | 13,69 % | Custom Nepali Dataset (15.000 muestras) | No |
| Character Error Rate (CER) | 3,43 % | Custom Nepali Dataset (15.000 muestras) | No |

No se han publicado resultados comparativos con otros modelos en la informacion disponible. Los valores proceden del model-index de la model card y no cuentan con verificacion independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,5 GB para los pesos (241,7 M de parametros), mas overhead de activaciones y buffers, tipicamente entre 1 y 2 GB en total.
- VRAM estimada en FP32: alrededor de 1 GB solo para pesos, con un total practico de 2 a 3 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente, incluyendo RTX 3060, RTX 4060, RTX 4090, asi como GPUs de datacenter como A100 o H100 (ampliamente sobredimensionadas para este modelo).
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 4 GB de VRAM; tambien puede ejecutarse en CPU con latencia mayor.
- Opciones de despliegue: pipeline de Transformers, vLLM (soporte limitado para ASR), llama.cpp no aplica directamente por ser un modelo de audio, TGI (soporte segun version), ONNX Runtime y despliegue via Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | WER declarado |
|---|---|---|---|---|---|
| Whisper Small Nepali (este modelo) | 241,7 M | 30 s por segmento | nepalí | Apache 2.0 | 13,69 % (no verificado) |
| openai/whisper-small | 241,7 M | 30 s por segmento | multilingue (99 idiomas) | Apache 2.0 | no disponible para nepalí |
| openai/whisper-medium | 769 M | 30 s por segmento | multilingue (99 idiomas) | Apache 2.0 | no disponible para nepalí |
| openai/whisper-large-v3 | 1.550 M | 30 s por segmento | multilingue (99 idiomas) | Apache 2.0 | no disponible para nepalí |

La comparativa se limita a la familia Whisper, ya que no se dispone de informacion sobre otros modelos especificos de ASR en nepalí en los datos proporcionados. El modelo ajustado deberia superar al Whisper Small original en nepalí, pero no se dispone de cifras comparativas verificadas.

## Limitaciones y advertencias

- Los resultados de WER y CER no estan verificados externamente y proceden unicamente de la model card del autor.
- El rendimiento puede degradarse significativamente en dialectos del nepalí o en audio con ruido de fondo no representado en el conjunto de entrenamiento.
- El dataset de entrenamiento es personalizado y no se detalla su composicion, tamano ni procedencia, lo que dificulta evaluar la representatividad y los posibles sesgos.
- El modelo esta especializado exclusivamente en nepalí; no se garantiza un rendimiento aceptable en otros idiomas ni en code-switching.
- Riesgo de alucinacion: como todos los modelos Whisper, puede generar texto no presente en el audio, especialmente en silencios, ruido o segmentos musicales.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la precision en dominios especificos (medico, legal, financiero).
- El numero de descargas (7) y la ausencia de likes sugieren una validacion comunitaria muy limitada; conviene realizar una evaluacion propia antes de usarlo en produccion.
- No se especifica el numero de horas de audio de entrenamiento ni si hubo limpieza o filtrado de datos, lo que afecta a la trazabilidad del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bishesMaharjan/whisper-small-nepali
- Modelo base: https://huggingface.co/openai/whisper-small
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
- Repositorio oficial de Whisper en OpenAI: https://github.com/openai/whisper
- Documentacion de Transformers para ASR: https://huggingface.co/docs/transformers/tasks/asr
