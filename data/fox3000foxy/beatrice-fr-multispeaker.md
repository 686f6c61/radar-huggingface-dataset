# fox3000foxy/beatrice-fr-multispeaker

## Resumen

Beatrice FR Multispeaker 20k es un modelo de conversion de voz (voice conversion) orientado a un conjunto de 15 voces objetivo en frances, publicado por el usuario fox3000foxy en Hugging Face bajo licencia MIT. El modelo se distribuye como exportacion nativa de inferencia de Beatrice y pesos FP32 para escritorio, con un manifiesto de pitch (`pitch-manifest.json`) que contiene los desplazamientos calibrados de tono por voz.

No se trata de un modelo de lenguaje sino de un sistema de conversion de voz: transforma una grabacion de entrada en la voz de uno de los 15 hablantes objetivo. El entrenamiento se realizo con el trainer de Project Beatrice (MIT) sobre el corpus fox3000foxy/beatrice-fr-multispeaker, manteniendo vigentes los terminos aplicables de MLS para las fuentes originales.

Su relevancia radica en que ofrece un pipeline de conversion de voz en frances listo para usar en escritorio con pesos FP32, aunque la informacion publicada es muy escasa: no hay detalle de arquitectura, numero de parametros, frecuencias de muestreo ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de conversion de voz) |
| Tipos de cuantizacion | FP32 (pesos de escritorio); otras cuantizaciones no disponibles |
| Idiomas soportados | Frances (fr) |
| Licencia | MIT |
| Formato de pesos | Exportacion nativa de inferencia Beatrice y pesos FP32 para escritorio (no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Se indica unicamente que se trata de una exportacion nativa de inferencia de Beatrice y que se proporcionan pesos FP32 para escritorio. El entrenamiento se realizo con el trainer de Project Beatrice, publicado bajo licencia MIT.

El corpus de entrenamiento es el propio repositorio fox3000foxy/beatrice-fr-multispeaker. La model card advierte de que siguen vigentes los terminos aplicables de MLS (Multilingual LibriSpeech) para las fuentes originales, lo que implica que parte de los datos proceden de ese corpus. No se especifica el numero de horas de audio, la composicion del dataset, la frecuencia de muestreo ni si se aplico alguna tecnica de aumento de datos o calibracion adicional aparte del manifiesto de pitch.

## Capacidades

- Conversion de voz en frances hacia 15 voces objetivo distintas.
- Exportacion nativa de inferencia Beatrice, pensada para ejecucion en escritorio.
- Pesos FP32 que favorecen la fidelidad numerica en inferencia.
- Manifiesto de pitch (`pitch-manifest.json`) con desplazamientos de tono calibrados por voz objetivo.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes, dado que no es un modelo de lenguaje.
- No se documenta soporte multilingue: el modelo esta etiquetado exclusivamente como frances.

## Casos de uso

- Doblaje y localizacion de contenido en frances: el modelo permite transformar la voz de un narrador en una de las 15 voces objetivo, util para adaptar videos o audiolibros a un elenco concreto sin regrabar.
- Prototipado de personajes para videojuegos: con 15 voces objetivo y desplazamientos de pitch calibrados, se pueden asignar timbres diferenciados a personajes en fases de preproduccion.
- Creacion de contenido en redes sociales: conversion de la propia voz a una voz objetivo para mantener una identidad sonora consistente en canales en frances.
- Investigacion en conversion de voz: el modelo sirve como baseline reproducible bajo licencia MIT para comparar tecnicas de voice conversion en frances.
- Accesibilidad y lectura de textos: generacion de audios con una voz objetivo a partir de grabaciones de referencia para personas que necesitan una voz sintetica consistente.
- Pruebas de calidad de pipelines de audio: los pesos FP32 permiten validar cadenas de procesamiento (resampling, normalizacion, pitch shifting) en escritorio antes de desplegar versiones optimizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,3 GB, lo que sugiere que los pesos FP32 caben en GPU consumer, pero no se detalla el consumo real.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: probable por el tamano del repositorio (0,3 GB), aunque no se confirma en la model card.
- Opciones de despliegue: exportacion nativa de inferencia Beatrice y pesos FP32 para escritorio; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de conversion de voz).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con modelos de conversion de voz comparables (parametros, contexto, rendimiento, licencia y disponibilidad). No disponible.

## Limitaciones y advertencias

- La informacion publicada es muy escasa: no hay arquitectura, parametros, frecuencia de muestreo ni evaluaciones objetivas.
- El modelo esta limitado al frances; no se documenta soporte para otros idiomas.
- Los terminos de MLS aplicables a las fuentes originales siguen vigentes, por lo que la licencia MIT del modelo no elimina las obligaciones derivadas del corpus de origen.
- Riesgo de artefactos y perdida de naturalidad inherente a la conversion de voz, no cuantificado en la model card.
- No se documentan sesgos por genero, edad o acento de las 15 voces objetivo.
- Uso comercial: la licencia MIT lo permite, pero debe revisarse la compatibilidad con los terminos de MLS para las fuentes de entrenamiento.
- No se especifica el formato exacto de los pesos ni el procedimiento de inferencia, lo que dificulta la reproducibilidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/fox3000foxy/beatrice-fr-multispeaker
- Project Beatrice (trainer, MIT): no se proporciona URL en la informacion disponible.
- Corpus MLS (Multilingual LibriSpeech): no se proporciona URL en la informacion disponible.
