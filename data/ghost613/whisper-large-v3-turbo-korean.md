# ghost613/whisper-large-v3-turbo-korean

## Resumen

whisper-large-v3-turbo-korean es un ajuste fino (fine-tuning) del modelo de reconocimiento automatico del habla Whisper Large V3 Turbo de OpenAI, especializado en transcripcion de audio en coreano. Lo desarrolla el usuario ghost613 y se publica en Hugging Face bajo el pipeline `automatic-speech-recognition`. El modelo parte de los pesos de `openai/whisper-large-v3-turbo` y se entrena exclusivamente sobre el split de entrenamiento del dataset Zeroth Korean, sin anadir otras fuentes de datos.

El objetivo es mejorar la precision de transcripcion en coreano respecto al modelo base multilingue, que suele rendir por debajo en idiomas distintos del ingles cuando no se ha ajustado. Segun la model card, el ajuste reduce el WER de validacion del 26,26 % al 4,90 % y el CER del 6,67 % al 1,78 %. El checkpoint publicado tiene 808.878.080 parametros en safetensors y ocupa 17,8 GB en el repositorio.

Es relevante para quienes necesitan ASR en coreano con un modelo de tamano medio (arquitectura encoder-decoder tipo transformer de Whisper) que puede desplegarse con las herramientas habituales del ecosistema Whisper. La licencia no esta declarada en la informacion disponible, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) |
| Parametros totales | 808.878.080 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (formato safetensors en fp16) |
| Idiomas soportados | coreano (ko) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Whisper Large V3 Turbo: un transformer encoder-decoder con atencion estandar, disenado para transcripcion de audio en ventanas de 30 segundos. El ajuste fino se realiza sobre el checkpoint `openai/whisper-large-v3-turbo` y se entrena unicamente con el split `train` del dataset Zeroth Korean, que comprende 22.263 enunciados y aproximadamente 51 horas y 40 minutos de audio. No se anadieron otros datasets ni se aplico aumento de datos (sin perturbacion de ruido ni de velocidad).

La configuracion de entrenamiento fue: batch efectivo de 32 (8 por dispositivo, 2 GPU, 2 pasos de acumulacion de gradiente), learning rate de 2e-5 con schedule coseno, 500 pasos de warmup y precision fp16. El entrenamiento se detuvo tras 5 epocas y se selecciono el mejor checkpoint por perdida de validacion. El split de validacion y test se obtuvo dividiendo al 50 % el conjunto de test de Zeroth Korean (unos 35 minutos cada uno), sin semilla fija, por lo que la particion no es reproducible exactamente. La model card incluye una correccion de diciembre de 2026 sobre las duraciones publicadas anteriormente, que estaban sobredimensionadas por un error del script de calculo.

## Capacidades

- Reconocimiento automatico del habla (ASR) en coreano: transcripcion de audio a texto.
- Generacion de transcripciones con puntuacion y estructura propias de Whisper.
- Procesamiento de audio en ventanas de 30 segundos, con capacidad de trocear audios mas largos mediante las utilidades estandar de Whisper.
- Soporte de metricas CER y WER para evaluacion de calidad de transcripcion.
- No se documentan capacidades de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades de vision, audio generativo ni modo de razonamiento extendido.
- Capacidad multilingue limitada al coreano en este ajuste, aunque el modelo base es multilingue.

## Casos de uso

- Transcripcion de reuniones y entrevistas en coreano: el modelo convierte grabaciones de audio en texto con un WER de validacion del 4,90 %, adecuado para actas y resumenes posteriores.
- Subtitulado automatico de contenido audiovisual coreano: permite generar subtitulos en coreano para videos, cursos o podcasts, con la posibilidad de traducir despues a otros idiomas.
- Atencion al cliente basada en voz: transcripcion de llamadas o mensajes de voz de usuarios coreanos para su analisis, clasificacion o enrutamiento en sistemas de soporte.
- Generacion de notas clinicas o legales dictadas en coreano: el CER del 1,78 % en validacion reduce errores en terminos y cifras, aunque requiere revision humana.
- Investigacion linguistica y creacion de corpus: transcripcion masiva de audio coreano para construir datasets de texto anotados.
- Accesibilidad: conversion de audio a texto para personas con discapacidad auditiva en entornos de habla coreana.
- Integracion en pipelines de datos: procesamiento por lotes de archivos de audio con las herramientas del ecosistema Whisper (transformers, faster-whisper) para indexacion y busqueda.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el dataset Zeroth Korean:

| Metrica | Validacion inicial | Validacion final | Test inicial | Test final |
|---|---|---|---|---|
| WER | 26,26 % | 4,90 % | 26,75 % | 4,89 % |
| CER | 6,67 % | 1,78 % | 7,58 % | 2,06 % |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en fp16 ocupa aproximadamente 1,6 GB de pesos (808,9 M de parametros), por lo que la inferencia en fp16 requiere del orden de 2-4 GB de VRAM, dependiendo del framework y del tamano de lote.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; A100, H100 o RTX 4090 ofrecen margen para lotes mayores y mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores con 6-8 GB de VRAM; tambien puede ejecutarse en CPU con cuantizacion.
- Opciones de despliegue: transformers, faster-whisper, Whisper.cpp, vLLM (con soporte de Whisper), TGI y Ollama mediante conversiones a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ghost613/whisper-large-v3-turbo-korean | 808,9 M | ventanas de 30 s | coreano | no disponible | Hugging Face |
| openai/whisper-large-v3-turbo | 809 M | ventanas de 30 s | multilingue | MIT (modelo base) | Hugging Face, OpenAI |
| openai/whisper-large-v3 | 1.550 M | ventanas de 30 s | multilingue | MIT (modelo base) | Hugging Face, OpenAI |

El ajuste fino parte de Whisper Large V3 Turbo y comparte su tamano, pero restringe el uso al coreano y no declara licencia. Frente al modelo base, mejora el WER en coreano a costa de perder capacidades multilingues. No se dispone de datos de benchmarks comparativos con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La model card indica que los modelos "no convergieron" y que podrian obtenerse mejores resultados; el entrenamiento se detuvo tras 5 epocas.
- El split de validacion y test no es reproducible exactamente por la ausencia de semilla fija, lo que dificulta comparaciones estrictas.
- El modelo esta especializado solo en coreano; su rendimiento en otros idiomas no esta documentado y probablemente sea deficiente.
- Riesgo de alucinacion en audio con ruido, acentos marcados o vocabulario tecnico no representado en Zeroth Korean.
- La licencia no esta declarada, lo que impide confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de usarlo en produccion.
- El dataset de entrenamiento (Zeroth Korean) puede introducir sesgos de dominio y de registro linguistico.
- No se documentan capacidades de diarizacion de hablantes ni de deteccion de eventos de audio.
- Para audios superiores a 30 segundos es necesario trocear la entrada con las utilidades de Whisper, lo que puede introducir errores en las fronteras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ghost613/whisper-large-v3-turbo-korean
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset Zeroth Korean: https://huggingface.co/datasets/Bingsu/zeroth-korean
- Repositorio oficial de Whisper (OpenAI): https://github.com/openai/whisper
- Paper de Whisper: https://arxiv.org/abs/2212.04356
