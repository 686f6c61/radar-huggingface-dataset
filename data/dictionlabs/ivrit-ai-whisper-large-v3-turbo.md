# DictionLabs/ivrit-ai-whisper-large-v3-turbo

## Resumen

DictionLabs/ivrit-ai-whisper-large-v3-turbo es un ajuste fino (entrenamiento continuado) en hebreo del modelo de reconocimiento automatico del habla OpenAI Whisper Large v3 Turbo, desarrollado originalmente por ivrit-ai y publicado en el espacio de DictionLabs en Hugging Face. Su proposito es transcribir audio en hebreo con mayor precision que el modelo base, aprovechando corpus especificos del dominio hebreo como transcripciones colaborativas, recitados de articulos de Wikipedia y protocolos del parlamento israeli (Knesset).

La arquitectura es la de Whisper, un transformer encoder-decoder de tipo seq2seq orientado a audio, con 808.878.080 parametros en pesos completos y un tamano de repositorio de 3,2 GB en formato safetensors. El modelo se distribuye bajo licencia Apache-2.0, con metadatos en transformers y soporte de endpoints compatibles, y esta especializado en un unico idioma: hebreo.

Es relevante porque los modelos ASR generalistas como Whisper tienen un rendimiento desigual en hebreo, y este ajuste fino incorpora aproximadamente 5.050 horas de datos en hebreo (4.700 h de plenarios del Knesset, 300 h de transcripcion colaborativa y 50 h de recitales de Wikipedia), lo que lo convierte en una opcion concreta para pipelines de transcripcion en hebreo. No obstante, el propio autor advierte que la deteccion de idioma y la tarea de traduccion se degradaron durante el entrenamiento, por lo que debe usarse con el token de idioma fijado explicitamente a hebreo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Large v3 Turbo), seq2seq para ASR |
| Parametros totales | 808.878.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper, no se detalla en la informacion) |
| Tipos de cuantizacion | no disponible en la model card; el autor remite a la pagina de ivrit-ai para otros formatos y cuantizaciones (existe una variante CoreML int8 de terceros) |
| Idiomas soportados | hebreo (he) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 3,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-large-v3-turbo y se sometio a entrenamiento continuado en dos fases. La primera, de preentrenamiento sobre los aproximadamente 4.700 h de datos del Knesset, duro 3 epocas (~48 h de ejecucion). La segunda, de posentrenamiento mixto, combino crowd-transcribe-v5 (300 h), crowd-recital-whisper-training (50 h) y 150 h de datos del Knesset filtrados por maxima calidad, durante 2 epocas, con probabilidades de muestreo de (0,9, 0,025, 0,075) respectivamente. Dado que crowd-transcribe-v5 tiene muestras aproximadamente 5 veces mas cortas de media, se sobremuestreo.

El resultado final es una media ponderada de los dos checkpoints con menor perdida de evaluacion (hacia el final de la epoca 2) de dos ejecuciones independientes con la misma configuracion. En el preprocesamiento se usaron marcas de tiempo en el 40 % de las muestras de los datasets de Crowd Recital y Knesset, y texto previo en el 50 % de esas muestras, respetando las entradas esperadas por Whisper; el dataset de Crowd Transcribe solo requirio extraccion de caracteristicas melspec y codificacion de texto. Se aplico precision mixta bf16 con SDPA, tasa de aprendizaje 1e-5 con decaimiento lineal, 800 pasos de calentamiento para 3 epocas y tamano de lote de 32. El entrenamiento se ejecuto en una maquina con 8 GPU Nvidia A40 durante aproximadamente 55 h entre ambas fases. El codigo de entrenamiento esta disponible en el repositorio github.com/ivrit-ai/asr-training.

## Capacidades

- Reconocimiento automatico del habla (ASR) en hebreo, con salida de transcripcion de texto.
- Aprovechamiento de marcas de tiempo y de texto previo como contexto en la decodificacion, al heredar el esquema de entradas de Whisper.
- Entrenado sobre audio de dominios diversos: discursos formales (plenarios del Knesset), articulos de Wikipedia leidos en voz alta y audio general transcrito por multitudes.
- No soporta traduccion: la tarea de traduccion no se entreno y se degrada respecto al modelo base.
- La deteccion automatica de idioma esta degradada; debe fijarse el token de idioma a hebreo de forma explicita.
- No se menciona soporte de tool calling, function calling, agentes ni capacidades multimodales en la informacion proporcionada.

## Casos de uso

- Transcripcion de sesiones parlamentarias: el modelo se entreno con aproximadamente 4.700 h de plenarios del Knesset, por lo que resulta adecuado para transcribir debates legislativos en hebreo con vocabulario institucional especifico.
- Accesibilidad de contenido audiovisual en hebreo: generacion de subtitulos para videos, podcasts y cursos en hebreo, usando las marcas de tiempo que el modelo puede aprovechar en la decodificacion.
- Archivado y busqueda de audio historico: conversion de grabaciones en hebreo a texto indexable para archivos, bibliotecas y medios de comunicacion.
- Investigacion en linguistica hebrea: generacion de corpus transcritos a partir de audio de fuentes diversas, con la ventaja de estar ajustado a registros formales y casuales.
- Pipelines de atencion al cliente en hebreo: transcripcion de llamadas y mensajes de voz para analitica y control de calidad, fijando el idioma a hebreo para evitar errores de deteccion.
- Integracion en aplicaciones de transcripcion via transformers o endpoints compatibles: despliegue con la libreria transformers sustituyendo el nombre del modelo en el codigo de ejemplo de Whisper.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al leaderboard de transcripcion en hebreo de ivrit-ai (huggingface.co/spaces/ivrit-ai/hebrew-transcription-leaderboard) para evaluaciones comparativas.

## Requisitos de hardware

- GPU recomendada para inferencia en precision completa (bf16): 8 x Nvidia A40 fue la configuracion de entrenamiento; para inferencia basta una GPU con al menos 8 GB de VRAM en bf16, aunque no se proporciona una estimacion oficial.
- GPU de gama consumer: el modelo, con ~809 M de parametros, puede ejecutarse en tarjetas consumer (por ejemplo RTX 4090, RTX 3090 o RTX 3060 con cuantizacion), si bien no se detallan requisitos exactos.
- Existe una variante CoreML int8 publicada por terceros (eranshir/ivrit-ai-whisper-large-v3-turbo-coreml-int8), adecuada para dispositivos Apple.
- Opciones de despliegue: transformers (libreria indicada en los metadatos), endpoints compatibles y pesos alternativos publicados en la pagina de ivrit-ai en Hugging Face; el autor indica que existen scripts de ejemplo para otros runtimes en el repositorio de GitHub.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|
| DictionLabs/ivrit-ai-whisper-large-v3-turbo (este) | 808.878.080 | Hebreo | Apache-2.0 | Hugging Face, safetensors |
| openai/whisper-large-v3-turbo (modelo base) | no disponible en la informacion | Multilingue | no disponible en la informacion | Hugging Face |
| eranshir/ivrit-ai-whisper-large-v3-turbo-coreml-int8 | no disponible | Hebreo | no disponible | Hugging Face (CoreML int8) |
| DictionLabs/whisperkit-coreml | no disponible | no disponible | no disponible | Hugging Face |

El modelo base de OpenAI es el punto de referencia natural: es multilingue y no esta ajustado al hebreo, mientras que este ajuste prioriza el rendimiento en hebreo a costa de degradar la deteccion de idioma y la traduccion. La variante CoreML int8 de terceros es una alternativa optimizada para inferencia en Apple Silicon. No hay mas datos comparativos en la informacion disponible.

## Limitaciones y advertencias

- La capacidad de deteccion de idioma se degrada durante el entrenamiento; el modelo esta pensado para audio mayoritariamente en hebreo y el token de idioma debe fijarse explicitamente a hebreo.
- La tarea de traduccion no se entreno y se degrada; el modelo no puede traducir de forma razonable.
- Riesgo de alucinacion inherente a Whisper, especialmente en audio ruidoso o con silencios, y acentuado al estar especializado en un solo idioma.
- Sesgos potenciales derivados de los datasets de entrenamiento (plenarios del Knesset, recitales de Wikipedia, transcripcion colaborativa), sin analisis de sesgo publicado en la model card.
- Licencia Apache-2.0: permite uso comercial con atribucion y cumplimiento de la licencia, sin restricciones adicionales conocidas.
- El modelo se publica en el espacio de DictionLabs (0 descargas, 0 likes en el momento de la consulta), lo que indica una disponibilidad temprana y poca validacion comunitaria.
- No se han publicado resultados de WER en la informacion disponible; conviene consultar el leaderboard de ivrit-ai antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/DictionLabs/ivrit-ai-whisper-large-v3-turbo
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Pagina de ivrit-ai (otros formatos y cuantizaciones): https://huggingface.co/ivrit-ai
- Repositorio de entrenamiento: https://github.com/ivrit-ai/asr-training
- Scripts de ejemplo: https://github.com/ivrit-ai/asr-training/tree/master/examples
- Leaderboard de transcripcion en hebreo: https://huggingface.co/spaces/ivrit-ai/hebrew-transcription-leaderboard
- Dataset crowd-transcribe-v5: https://huggingface.co/datasets/ivrit-ai/crowd-transcribe-v5
- Dataset crowd-recital-whisper-training: https://huggingface.co/datasets/ivrit-ai/crowd-recital-whisper-training
- Dataset knesset-plenums-whisper-training: https://huggingface.co/datasets/ivrit-ai/knesset-plenums-whisper-training
- Variante CoreML int8: https://huggingface.co/eranshir/ivrit-ai-whisper-large-v3-turbo-coreml-int8
- Modelos compatibles con WhisperKit: https://huggingface.co/models?library=whisperkit&sort=downloads
