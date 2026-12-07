# cdli/whisper-large-v3_finetuned_rwandan_kinyarwanda_standard_speech_v1.0

## Resumen

El modelo `cdli/whisper-large-v3_finetuned_rwandan_kinyarwanda_standard_speech_v1.0` es un ajuste fino de `openai/whisper-large-v3` para reconocimiento automatico del habla (ASR) en kinyarwanda. Lo publica la organizacion CDLI en Hugging Face, en el marco de su linea de trabajo para mejorar la tecnologia del habla en lenguas con poca cobertura por parte de los sistemas ASR comerciales. El repositorio tiene 41 descargas y ningun "like" en el momento de la consulta.

El modelo resuelve un problema concreto: Whisper large-v3 no incluye el kinyarwanda entre sus idiomas de entrenamiento, por lo que el ajuste se realiza y se decodifica forzando el idioma swahili (`sw`), el mas proximo tipologicamente dentro de los soportados por Whisper. Se han reentrenado todos los parametros (codificador, decodificador y proyeccion de salida) sobre el split de entrenamiento de un corpus derivado de Afrivoice Kinyarwanda de Digital Umuganda.

Con 1.543.490.560 parametros y un repositorio de 6,2 GB en safetensors, es un modelo denso de tipo transformer encoder-decoder, no un sistema MoE. Su relevancia actual radica en que demuestra que un ajuste fino completo sobre un corpus de dominio general puede llevar a un WER de corpus de 0,18 en una lengua africana de bajos recursos, y en que documenta de forma explicita la estrategia de sustituir el token de idioma por el de una lengua cercana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parametros totales | 1.543.490.560 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | ventana de audio de 30 segundos por segmento (limite de Whisper; las utterances de mas de 30 s se excluyeron de la evaluacion) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; el repo no documenta variantes GGUF, int8 ni int4) |
| Idiomas soportados | kinyarwanda (`rw`), decodificado con el token de idioma swahili (`sw`) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper large-v3: un transformer encoder-decoder con attention multi-cabeza estandar, entrenado originalmente por OpenAI para transcripcion y traduccion multilingue sobre ventanas de audio de 30 segundos. En este ajuste se han actualizado todos los parametros del modelo, incluidos el codificador, el decodificador y la proyeccion de salida, no solo las capas finales. El resultado es un checkpoint de 1,54 mil millones de parametros en formato safetensors compatible con la libreria transformers y con el pipeline `automatic-speech-recognition`.

El entrenamiento utiliza el split *train* del dataset `ElizabethMwangi/kinyarwanda_afrivoice_all_domains_v0.2`, una version del corpus Afrivoice Kinyarwanda de Digital Umuganda (licencia CC BY 4.0), y el split *dev* para seleccionar el mejor checkpoint. La innovacion tecnica destacable no esta en la arquitectura sino en la estrategia de idioma: como Whisper no tiene token para kinyarwanda, tanto el ajuste como la decodificacion se hacen con `language=sw`, el idioma soportado mas cercano. La decodificacion en evaluacion es greedy search (`num_beams=1`, `do_sample=False`) con `task=transcribe`. No se documentan en la informacion disponible detalles sobre volumen de horas de audio, composicion del corpus ni uso de RLHF o DPO.

## Capacidades

- Transcripcion de voz a texto en kinyarwanda para habla estandar, con un WER de corpus de 0,18 en el conjunto de test.
- Reconocimiento sobre utterances de hasta 30 segundos, el limite nativo de la ventana de Whisper.
- Normalizacion de apostrofes especifica para kinyarwanda en el postprocesado de referencias y predicciones (unificacion de glifos y eliminacion del apostrofo de elision, por ejemplo `n'abantu` a `nabantu`).
- Generacion de transcripciones con puntuacion y mayusculas segun el comportamiento estandar del decodificador de Whisper.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio mas alla de la transcripcion.
- Capacidad multilingue limitada: el modelo esta especializado en kinyarwanda y no se ha evaluado su comportamiento en otros idiomas tras el ajuste.
- No se documenta un modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Transcripcion de reuniones y actas administrativas en kinyarwanda: el modelo convierte grabaciones de dominio general en texto con un WER de 0,18, adecuado para generar borradores que un revisor humano corrige despues.
- Subtitulado de contenido audiovisual y medios publicos: al trabajar sobre segmentos de hasta 30 segundos, encaja en pipelines de segmentacion previa y decodificacion por bloques para generar subtitulos en kinyarwanda.
- Atencion al cliente en centros de llamadas: permite transcribir conversaciones telefonicas para analitica, busqueda y control de calidad, con la salvedad de que el audio telefonico puede degradar el WER respecto al corpus de evaluacion.
- Documentacion clinica y de servicios publicos: dictado de notas en kinyarwanda para su posterior revision, aprovechando que el corpus de entrenamiento cubre "all domains" y no un unico dominio.
- Investigacion linguistica y construccion de corpus: generacion de transcripciones a escala para anotacion, mineria de terminos y estudios de variacion, con la licencia CC BY-SA 4.0 imponiendo condiciones de comparticion.
- Accesibilidad para personas con discapacidad auditiva: conversion de discursos y clases en kinyarwanda a texto en tiempo casi real mediante despliegue con transformers y decodificacion greedy, que es la configuracion evaluada.
- Integracion en asistentes de voz locales: como componente ASR en un pipeline mayor, enviando el texto resultante a un modulo de comprension o a un sistema de comandos.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el split `test` del dataset, con 8431 ejemplos evaluados, utterances de hasta 30 segundos, decodificacion con `language=sw`, `task=transcribe`, `num_beams=1` y `do_sample=False`, y texto normalizado con `BasicTextNormalizer` tras la normalizacion de apostrofes de kinyarwanda.

| Modelo | WER estandar (corpus) | WER medio por utterance |
|---|---|---|
| Este modelo | 0,18 | 0,17 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos, ni cifras de MMLU, HumanEval, GSM8K u otros benchmarks, que no aplican a un sistema ASR. El autor advierte que el WER medio por utterance limita cada utterance a [0, 1] y no es directamente comparable con WER publicados de otros sistemas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,1 GB solo para pesos, mas memoria para activaciones y buffers de audio; en la practica conviene reservar entre 6 y 8 GB.
- En fp32, los pesos ocupan unos 6,2 GB, lo que se corresponde con el tamano del repositorio.
- GPU recomendadas: A100 o H100 para procesamiento por lotes de alto throughput; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual con margen amplio.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM en fp16, incluidas RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB y superiores. En tarjetas de 4 a 6 GB seria necesario cuantizar, aunque el autor no publica variantes cuantizadas.
- Opciones de despliegue: transformers con el pipeline `automatic-speech-recognition`, y servidores compatibles con ese formato como TGI. No se documentan pesos GGUF para llama.cpp u Ollama, ni recetas para vLLM, que en la practica no soporta de forma nativa el pipeline ASR de Whisper.
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion evaluada es greedy (`num_beams=1`), la opcion mas rapida, lo que sugiere un coste por segmento de 30 segundos bajo en GPU moderna, pero no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | WER en kinyarwanda |
|---|---|---|---|---|---|
| Este modelo | 1.543.490.560 | 30 s por segmento | kinyarwanda (token `sw`) | CC BY-SA 4.0 | 0,18 (corpus, test propio) |
| openai/whisper-large-v3 | 1.550 millones | 30 s por segmento | multilingue, sin kinyarwanda | MIT | no disponible |
| openai/whisper-large-v3-turbo | no disponible en la informacion | 30 s por segmento | multilingue, sin kinyarwanda | MIT | no disponible |
| Otros ajustes de Whisper para kinyarwanda | no disponible | 30 s por segmento | kinyarwanda | variable | no disponible |

La comparacion con otros ajustes especificos para kinyarwanda no puede cuantificarse porque la informacion proporcionada no incluye sus resultados. La diferencia clave frente a Whisper large-v3 original es que este ultimo no dispone de token de kinyarwanda y no ha sido entrenado en esa lengua, por lo que su uso directo en `rw` no es equiparable.

## Limitaciones y advertencias

- El modelo se decodifica con el token de idioma swahili (`sw`), no con un token propio de kinyarwanda; cualquier integracion debe replicar esa configuracion o el rendimiento puede degradarse.
- La evaluacion excluye utterances de mas de 30 segundos y no registra el numero de hablantes (el campo "Speakers" aparece como 0), por lo que no hay evidencia publicada sobre robustez ante variacion de hablante, acento o ruido.
- El WER de 0,18 se obtiene sobre el test del mismo corpus de origen (Afrivoice Kinyarwanda); el rendimiento en dominios, canales o acentos no representados puede ser peor.
- No se documentan sesgos conocidos, pero un corpus de una unica fuente geografica y de recogida puede infrarepresentar variedades dialectales del kinyarwanda.
- Riesgo de alucinacion inherente a los modelos Whisper: en segmentos con silencio, ruido o audio musical el decodificador puede generar texto no presente en el audio.
- La licencia CC BY-SA 4.0 permite uso comercial, pero obliga a atribucion y a compartir las obras derivadas bajo la misma licencia, lo que puede condicionar productos propietarios que distribuyan el modelo o adaptaciones.
- El corpus de entrenamiento deriva de Afrivoice Kinyarwanda (CC BY 4.0); deben respetarse tambien las condiciones de atribucion del dataset original.
- El modelo solo cubre kinyarwanda; no debe emplearse como sistema ASR multilingue generico tras el ajuste.
- Con 41 descargas y 0 "like", la validacion externa de la comunidad es practicamente inexistente; conviene tratarlo como checkpoint de investigacion y validarlo en el dominio de destino antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cdli/whisper-large-v3_finetuned_rwandan_kinyarwanda_standard_speech_v1.0
- Pagina de CDLI en Hugging Face: https://huggingface.co/cdli
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Dataset utilizado: https://huggingface.co/datasets/ElizabethMwangi/kinyarwanda_afrivoice_all_domains_v0.2
- Dataset original Afrivoice Kinyarwanda (Digital Umuganda): https://huggingface.co/datasets/DigitalUmuganda/Afrivoice_Kinyarwanda
- Web de CDLI: https://cdli.earth/
