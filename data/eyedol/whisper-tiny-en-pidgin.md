# EYEDOL/whisper-tiny-en-pidgin

## Resumen

EYEDOL/whisper-tiny-en-pidgin es un ajuste fino (fine-tuning) de openai/whisper-tiny.en, el modelo de reconocimiento automatico del habla (ASR) de OpenAI en su variante tiny y solo para ingles. Lo desarrolla el usuario EYEDOL y esta especializado en reconocimiento de voz en pidgin nigeriano, una lengua criolla de base inglesa ampliamente hablada en Nigeria que los modelos ASR genericos suelen transcribir con alta tasa de error.

El modelo parte de los 37.760.256 parametros de whisper-tiny.en y se ha entrenado sobre el dataset EYEDOL/nigerian-pidgin-audio-text. El autor reporta una tasa de error de palabras (WER) del 17,9 % sobre 1.000 clips de test, lo que lo convierte en una opcion ligera y especializada para transcripcion de audio en pidgin nigeriano en entornos con recursos limitados.

Su relevancia radica en la escasez de modelos ASR dedicados a variedades no estandar del ingles: al adaptar un modelo de apenas 38 millones de parametros, puede ejecutarse en CPU o en GPUs de gama baja, lo que facilita su despliegue en aplicaciones de transcripcion para comunidades nigerianas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 37.760.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s en Whisper estandar) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles; especializado en pidgin nigeriano) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper de OpenAI en su variante tiny: un transformer encoder-decoder que procesa espectrogramas de audio de hasta 30 segundos y genera transcripciones token a token. Con 37,76 millones de parametros, es la variante mas pequena de la familia Whisper.

El ajuste fino se realizo sobre el dataset EYEDOL/nigerian-pidgin-audio-text, compuesto por pares audio-texto en pidgin nigeriano. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de regularizacion o aumentacion de datos. La metrica declarada es WER, con un resultado del 17,9 % sobre 1.000 clips de dev_test. No se mencionan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento automatico del habla (ASR) en pidgin nigeriano, con transcripcion a texto en alfabeto latino.
- Transcripcion de audio en ingles estandar, heredada del modelo base whisper-tiny.en.
- Procesamiento de clips de audio de hasta 30 segundos (limitacion estandar de Whisper).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles y al pidgin nigeriano; no hay soporte declarado para otros idiomas.
- No dispone de modo de razonamiento (thinking mode), vision ni audio generativo.

## Casos de uso

- Transcripcion de entrevistas y testimonios en pidgin nigeriano: el modelo convierte grabaciones de campo en texto para analisis cualitativo, aprovechando su ajuste especifico sobre el dataset de pidgin.
- Subtitulado de contenido audiovisual nigeriano: permite generar subtitulos automaticos para videos en pidgin, un nicho poco cubierto por modelos ASR genericos.
- Atencion al cliente en centros de llamadas locales: transcripcion de conversaciones telefonicas en pidgin para su posterior analisis o archivado, con un modelo ligero que puede desplegarse en infraestructura modesta.
- Investigacion linguistica y sociolinguistica: recopilacion de corpus escritos a partir de audio en pidgin para estudios de variacion dialectal.
- Sistemas de accesibilidad para comunidades nigerianas: conversion de voz a texto en aplicaciones moviles o web con recursos computacionales limitados.
- Prototipado rapido de pipelines ASR: al ser un modelo de 38 millones de parametros, sirve como base para experimentos de ajuste fino adicional o para validar arquitecturas de despliegue antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto de evaluacion |
|---|---|---|
| WER | 17,9 % | 1.000 clips de dev_test |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. No se proporcionan comparaciones con otros modelos ASR en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2-0,5 GB en precision completa (float32) para 37,76 millones de parametros; menos de 0,2 GB en cuantizacion de 8 bits.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es mas que suficiente; tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en Raspberry Pi o dispositivos embebidos.
- Opciones de despliegue: transformers (Hugging Face), whisper.cpp, faster-whisper, vLLM (con soporte ASR), Ollama (si se convierte a GGUF), TGI (segun soporte de Whisper).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; para un modelo de este tamano se espera transcripcion en tiempo real o mas rapida en CPU moderna, pero no hay datos confirmados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EYEDOL/whisper-tiny-en-pidgin | 37,76 M | 30 s de audio | WER 17,9 % en pidgin | no disponible | Hugging Face |
| openai/whisper-tiny.en | 37,76 M | 30 s de audio | no disponible en pidgin | MIT (segun OpenAI) | Hugging Face |
| openai/whisper-small | 244 M | 30 s de audio | no disponible en pidgin | MIT (segun OpenAI) | Hugging Face |
| whisper-tiny multilingue | 37,76 M | 30 s de audio | no disponible en pidgin | MIT (segun OpenAI) | Hugging Face |

La comparativa se limita a modelos de la familia Whisper, ya que no se dispone de datos de otros modelos ASR especializados en pidgin nigeriano en la informacion proporcionada. El modelo ajustado deberia superar a whisper-tiny.en en pidgin, aunque no se aportan cifras comparativas directas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero al entrenarse sobre un dataset concreto de pidgin nigeriano puede presentar sesgos hacia las variedades y hablantes representados en dicho dataset.
- Riesgo de alucinacion: como todo modelo Whisper, puede generar transcripciones plausibles pero incorrectas en segmentos de audio ruidoso o silencioso.
- Limitaciones de contexto o idioma: ventana de audio de 30 segundos (estandar en Whisper); soporte limitado a ingles y pidgin nigeriano; no se declara soporte para otros idiomas.
- Restricciones de licencia: la licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar si permite uso comercial. Es necesario consultar la model card o contactar con el autor antes de usarlo en produccion.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el Hub, lo que indica que no ha sido validado por la comunidad; el WER del 17,9 % puede ser insuficiente para aplicaciones que requieran alta precision; no se detalla el proceso de entrenamiento ni la calidad del dataset.
- El modelo base whisper-tiny.en esta limitado a ingles, por lo que el ajuste en pidgin depende de la proximidad linguistica entre ambos.

## Enlaces

- Hugging Face: https://huggingface.co/EYEDOL/whisper-tiny-en-pidgin
- Modelo base: https://huggingface.co/openai/whisper-tiny.en
- Dataset: https://huggingface.co/datasets/EYEDOL/nigerian-pidgin-audio-text
