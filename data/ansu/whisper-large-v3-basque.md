# Ansu/whisper-large-v3-basque

## Resumen

Whisper large-v3 basque es un ajuste fino del modelo de reconocimiento automatico del habla (ASR) openai/whisper-large-v3, publicado por el usuario Ansu en Hugging Face. El modelo esta especializado en la transcripcion de audio en euskera (codigo de idioma `eu`) y se ha entrenado sobre un corpus compuesto que el autor denomina composite_eu, faktoria y Dialektoak. El resultado declarado en la model card es un WER de 12,09 sobre el conjunto de evaluacion, con una perdida de validacion de 0,2101.

El modelo conserva la arquitectura original de Whisper large-v3, un transformer encoder-decoder con aproximadamente 1.610 millones de parametros, y se distribuye en formato safetensors con un peso de repositorio de 3,2 GB. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales mas alla de las atribuciones habituales.

Su relevancia es acotada pero concreta: el euskera es un idioma de bajos recursos en el ecosistema ASR y los ajustes finos especializados como este cubren un hueco que los modelos multilingues genericos no resuelven con la misma calidad. Aun asi, la informacion publicada por el autor es escasa (la model card esta generada automaticamente y contiene secciones sin completar), por lo que la evaluacion independiente es recomendable antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parametros totales | 1.609.879.040 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | euskera (eu) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-large-v3, un transformer encoder-decoder disenado para ASR y traduccion de voz. La entrada es un espectrograma mel de 80 canales calculado sobre ventanas de 30 segundos, y la salida es texto con marcas de tiempo opcionales. El ajuste fino no modifica la arquitectura, solo los pesos, por lo que se mantienen las capacidades nativas del modelo base (deteccion de idioma, marcas de tiempo, traduccion a ingles desde otros idiomas).

El entrenamiento se realizo con 2 GPUs en modo multi-GPU, batch total de 512, tasa de aprendizaje 2e-5 con scheduler lineal y 500 pasos de calentamiento, durante 5.000 pasos (aproximadamente 4,2 epocas). Se uso Adam con betas (0,9; 0,999) y epsilon 1e-8, precision mixta nativa (AMP) y semilla 42. El dataset combina tres fuentes: composite_eu, faktoria y Dialektoak; el autor no detalla la composicion, el numero de horas ni el proceso de filtrado. No se menciona RLHF, DPO ni ninguna innovacion tecnica adicional.

## Capacidades

- Transcripcion de voz a texto en euskera, con soporte de marcas de tiempo a nivel de segmento.
- Deteccion automatica de idioma heredada de Whisper large-v3 (aunque el ajuste fino esta orientado a euskera).
- Traduccion de voz a ingles desde euskera, capacidad nativa del modelo base que puede verse degradada por el ajuste fino.
- Robustez ante variantes dialectales del euskera, segun la inclusion del corpus Dialektoak en el entrenamiento.
- Procesamiento de audio de hasta 30 segundos por ventana, con manejo de audio mas largo mediante segmentacion.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.
- No soporta vision, audio generativo ni modo thinking.

## Casos de uso

- Transcripcion de reuniones y actas en euskera: el modelo convierte grabaciones de audio en texto con marcas de tiempo, util para generar actas automaticas en entornos administrativos y empresariales del Pais Vasco.
- Subtitulado de contenido audiovisual: integrado en un pipeline de segmentacion de audio y postprocesado de marcas de tiempo, permite generar subtitulos en euskera para videos, cursos o television.
- Atencion al cliente en euskera: transcripcion de llamadas o mensajes de voz para su analisis posterior, clasificacion o enrutamiento, con la ventaja de cubrir un idioma que los ASR genericos tratan con mayor tasa de error.
- Accesibilidad: conversion de audio a texto para personas con discapacidad auditiva en contenidos en euskera, con la licencia Apache 2.0 facilitando su integracion en productos comerciales.
- Investigacion linguistica y dialectologia: el entrenamiento con el corpus Dialektoak lo hace adecuado para estudiar variacion dialectal del euskera y para construir corpus anotados.
- Digitalizacion de archivos sonoros: transcripcion de entrevistas, archivos de radio o fondos documentales en euskera para su indexacion y busqueda textual.
- Asistentes de voz locales: al ser un modelo de 1,6 mil millones de parametros y 3,2 GB, puede desplegarse en infraestructura propia sin depender de APIs externas, lo que resulta relevante para requisitos de soberania de datos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (conjunto de evaluacion propio):

| Metrica | Valor |
|---|---|
| WER | 12,0919 |
| Loss (evaluacion) | 0,2101 |

Evolucion durante el entrenamiento (seleccion de los hitos mas relevantes):

| Paso | Epoca | Validation loss | WER |
|---|---|---|---|
| 500 | 0,42 | 0,2720 | 18,1932 |
| 1500 | 1,26 | 0,2117 | 13,5962 |
| 2500 | 2,10 | 0,2015 | 12,1739 |
| 3500 | 2,94 | 0,1982 | 11,7142 |
| 4000 | 3,36 | 0,2101 | 12,0919 |
| 5000 | 4,20 | 0,2195 | 12,1370 |

El mejor WER se alcanzo en el paso 3500 (11,71), mientras que el checkpoint final presenta un ligero sobreajuste. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,5-4 GB, incluyendo pesos y buffers de activacion.
- VRAM estimada en fp32: aproximadamente 7 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4090, A10, L4, A100, H100).
- Cabe en GPU de consumo: si, en modelos como RTX 3060 12 GB, RTX 4060 Ti, RTX 4070 o superiores; tambien en GPUs con 8 GB usando cuantizacion o fp16.
- Opciones de despliegue: transformers (pipeline ASR), faster-whisper (CTranslate2), whisper.cpp, vLLM (soporte ASR experimental), Hugging Face Inference Endpoints y TGI con soporte de audio.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del backend y del hardware. En una RTX 4090 con faster-whisper en fp16 se espera un rendimiento en tiempo real holgado, pero no hay cifras publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Idiomas | Licencia | WER euskera |
|---|---|---|---|---|---|
| Ansu/whisper-large-v3-basque | 1,61 B | 30 s de audio | eu | Apache 2.0 | 12,09 (declarado) |
| openai/whisper-large-v3 | 1,55 B | 30 s de audio | multilingue (99 idiomas) | Apache 2.0 | no disponible |
| openai/whisper-large-v3-turbo | 809 M | 30 s de audio | multilingue | Apache 2.0 | no disponible |
| whisper-small | 244 M | 30 s de audio | multilingue | Apache 2.0 | no disponible |

La comparativa se limita a la familia Whisper porque no se dispone de datos de otros ajustes finos para euskera en la informacion proporcionada. El modelo ajustado deberia superar al large-v3 generico en euskera, pero no hay cifras publicadas que lo confirmen de forma independiente.

## Limitaciones y advertencias

- La model card esta generada automaticamente y contiene secciones sin completar ("More information needed"), lo que impide conocer la composicion exacta del dataset, el numero de horas de audio y el proceso de limpieza.
- El WER de 12,09 se ha medido sobre un conjunto de evaluacion propio del autor; no hay validacion independiente ni comparacion con el modelo base en las mismas condiciones.
- El ajuste fino esta orientado exclusivamente al euskera; el rendimiento en otros idiomas puede degradarse respecto al modelo base.
- Riesgo de alucinacion en audio con ruido, musica o silencios largos, comportamiento comun en la familia Whisper.
- Posible sobreajuste: el checkpoint final (paso 5000) tiene peor WER y mayor perdida de validacion que el paso 3500.
- No se documentan sesgos especificos, pero al entrenar con un corpus dialectal concreto puede tener peor rendimiento en variedades no representadas.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene auditar el modelo en el dominio objetivo antes de desplegarlo.
- El numero de descargas (70) y la ausencia de likes sugieren poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ansu/whisper-large-v3-basque
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Repositorio de Whisper (OpenAI): https://github.com/openai/whisper
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- faster-whisper (CTranslate2): https://github.com/SYSTRAN/faster-whisper
- whisper.cpp: https://github.com/ggerganov/whisper.cpp
