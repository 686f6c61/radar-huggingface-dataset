# esacodeorg/reco-ewe

## Resumen

reco-ewe es un modelo de reconocimiento automatico del habla (ASR) especializado en ewe, una lengua gbe hablada principalmente en Ghana y Togo, desarrollado por esacode, una organizacion con sede en Benin. El modelo transcribe audio de ewe a texto preservando los tonos, un aspecto critico en lenguas tonales donde el tono cambia el significado lexico de las palabras. Se construye mediante fine-tuning completo de las 24 capas de facebook/w2v-bert-2.0 (600 M de parametros) con una cabeza CTC.

El modelo aborda la escasez de herramientas ASR de calidad para lenguas africanas de bajos recursos. Segun la model card, alcanza un 29,2 % de tasa de error de palabras (WER) sobre 601 frases de validacion de hablantes no vistos, y un 31,3 % en un banco de pruebas independiente de 150 frases, frente al 50,3 % de Meta omniASR LLM 1B y el 63,4 % de omniASR CTC 1B en el mismo conjunto. Estos resultados lo posicionan como una alternativa sustancialmente mas precisa que modelos multilingues genericos de mayor tamano para esta lengua concreta.

El modelo se entreno en noviembre de 2026 sobre el corpus WAXAL de Google (parte de ewe, licencia CC-BY 4.0), con un total de 17 605 frases (92,8 horas) de entrenamiento. Se distribuye bajo licencia CC-BY 4.0 y el repositorio ocupa 4,9 GB, incluyendo dos variantes del modelo, un modelo de lenguaje KenLM y los registros de entrenamiento y evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (w2v-BERT 2.0) con cabeza CTC |
| Parametros totales | 600 M (aproximado, heredado de w2v-bert-2.0) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (segmentos de audio de 0,8 a 30 s en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ewe (codigo ISO `ee`) |
| Licencia | CC-BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de facebook/w2v-bert-2.0 de Meta (licencia MIT), un modelo de representacion del habla de 600 M de parametros. esacode reentreno las 24 capas del encoder junto con una cabeza de clasificacion CTC para producir transcripciones directas. La entrada es audio mono a 16 kHz y la salida es texto en minusculas, sin puntuacion, conservando los tonos y los caracteres especiales del ewe (ɖ, ɛ, ɔ, ƒ, ŋ, ʋ, entre otros) con normalizacion Unicode NFD.

El entrenamiento se realizo en dos etapas. La primera (`complet`) consistio en 10 pasadas sobre 17 605 frases (92,8 h) del corpus WAXAL, con decodificacion por voz para evitar fugas entre particiones, usando una A100 de 80 GB en bf16, optimizador AdamW y tasa de aprendizaje 5e-5. La segunda etapa (`complet_pseudo`) aplico pseudo-etiquetado sobre 25 409 frases sin transcripcion (134 h), de las que se retuvieron 15 209 (80,9 h) con umbral de confianza 0,93, y se reentreno sobre 173,8 h durante 6 pasadas. Segun la model card, esta segunda etapa no aporto mejoras para el ewe. Tambien se entreno un modelo de lenguaje KenLM de 3-gramas sobre las frases de entrenamiento, aunque la decodificacion sin modelo de lenguaje obtuvo mejores resultados en la evaluacion reportada.

## Capacidades

- Transcripcion de voz a texto en ewe con preservacion de tonos.
- Manejo de caracteres especiales del alfabeto ewe (ɖ, ɛ, ɔ, ƒ, ŋ, ʋ) y normalizacion Unicode NFD.
- Procesamiento de segmentos de audio de entre 0,8 y 30 segundos.
- Decodificacion CTC con opcion de integrar un modelo de lenguaje KenLM de 3-gramas.
- No soporta tool calling, function calling ni razonamiento multi-paso (es un modelo puramente ASR).
- Capacidad multilingue limitada exclusivamente al ewe.
- No dispone de modo thinking, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Subtitulado automatico de contenido audiovisual en ewe: el modelo transcribe audio a texto preservando los tonos, adecuado para generar subtitulos de videos, programas de radio o television en ewe con una tasa de error cercana al 30 %.
- Digitalizacion de archivos orales: transcripcion de grabaciones historicas o etnograficas en ewe para su catalogacion y busqueda textual, aprovechando la ventana de hasta 30 segundos por segmento.
- Atencion al ciudadano en servicios publicos: integracion en sistemas de transcripcion de llamadas o mensajes de voz en ewe para su procesamiento posterior en Ghana y Togo.
- Investigacion linguistica: generacion de corpus transcritos con tonos para estudios fonologicos y lexicograficos del ewe, gracias a la preservacion tonal del modelo.
- Aplicaciones de accesibilidad: conversion de voz a texto en tiempo casi real para personas con discapacidad auditiva en comunidades ewe, desplegable en servidores con GPU.
- Educacion y alfabetizacion: transcripcion de material didactico hablado en ewe para crear recursos textuales de apoyo a la ensenanza de la lengua.
- Preservacion del patrimonio cultural: documentacion de tradiciones orales, cuentos y canciones en ewe con transcripcion textual que conserva la informacion tonal.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre 601 frases (3,4 h) de 23 voces no vistas durante el entrenamiento:

| Modelo | WER | WER sin tonos | Tasa de error de caracteres |
|---|---|---|---|
| esacode `complet` sin modelo de lenguaje | 29,2 % | 27,6 % | 8,9 % |
| esacode `complet_pseudo` sin modelo de lenguaje | 29,3 % | 27,8 % | 9,0 % |
| esacode `complet` con modelo de lenguaje | 31,7 % | 30,5 % | 10,1 % |
| Primer modelo esacode en CPU (validacion) | 46 % | no disponible | no disponible |

Banco de pruebas esacode (diciembre de 2026, 150 frases nunca vistas, mismo conjunto para todos los modelos):

| Modelo | WER |
|---|---|
| esacode reco-ewe | 31,3 % |
| Meta omniASR LLM 1B | 50,3 % |
| Meta omniASR CTC 1B | 63,4 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 600 M de parametros en bf16 se estima en torno a 1,2-1,5 GB, aunque la model card no lo confirma.
- GPU recomendadas: A100 de 80 GB para entrenamiento (reportado); para inferencia, cualquier GPU con al menos 2-4 GB de VRAM deberia ser suficiente.
- Cabe en GPU de consumo: previsiblemente si (RTX 3060, RTX 4090 y similares), aunque no se documenta en la model card.
- Opciones de despliegue: transformers 5.x con torch y soundfile (unico flujo documentado); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El entrenamiento completo requirio aproximadamente 13 horas en A100 con un coste de unos 28 USD (noviembre de 2026).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER en ewe (banco esacode) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| esacode reco-ewe | 600 M | segmentos de 0,8-30 s | 31,3 % | CC-BY 4.0 | Hugging Face |
| Meta omniASR LLM 1B | 1 B | no disponible | 50,3 % | no disponible | no disponible |
| Meta omniASR CTC 1B | 1 B | no disponible | 63,4 % | no disponible | no disponible |

## Limitaciones y advertencias

- El corpus WAXAL contiene habla leida o descrita a partir de imagenes; el habla espontanea se transcribira con mayor tasa de error.
- La evaluacion se realizo con solo 23 voces en el conjunto de prueba, por lo que la puntuacion puede variar varios puntos con otros hablantes.
- La licencia de los datos es CC-BY 4.0 y exige citar Google WAXAL; el modelo tambien es CC-BY 4.0, lo que permite uso comercial con atribucion.
- El modelo solo soporta ewe; no es multilingue ni transferible a otras lenguas sin reentrenamiento.
- Es un modelo puramente ASR: no genera texto libre, no razona y no soporta agentes ni tool calling.
- La decodificacion con modelo de lenguaje empeoro los resultados en la evaluacion reportada (31,7 % frente a 29,2 % sin LM).
- Riesgo de alucinacion en transcripciones: como todo modelo CTC, puede producir palabras plausibles pero incorrectas en audio ruidoso o con acentos no representados.
- No se documentan sesgos especificos ni evaluaciones de robustez ante ruido, musica o solapamiento de hablantes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/esacodeorg/reco-ewe
- Modelo base w2v-BERT 2.0: https://huggingface.co/facebook/w2v-bert-2.0
- Dataset WAXAL: https://huggingface.co/datasets/google/WaxalNLP
- Sitio de esacode: https://esacode.org
- GitHub de esacode: https://github.com/esacodeorg
- LinkedIn: https://www.linkedin.com/company/esacodeorg
- Facebook: https://www.facebook.com/esacodeorg
- Instagram: https://www.instagram.com/esacodeorg
- X: https://twitter.com/esacodeorg
- TikTok: https://www.tiktok.com/@esacodeorg
- YouTube: https://www.youtube.com/@esacodeorg
- Contacto: contact@esacode.org
