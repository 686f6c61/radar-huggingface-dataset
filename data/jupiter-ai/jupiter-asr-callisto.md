# Jupiter-AI/Jupiter-ASR-Callisto

## Resumen

Jupiter-ASR-Callisto es un adaptador LoRA de reconocimiento automatico del habla (ASR) para neerlandes, especializado en dominio medico, desarrollado por Jupiter-AI. Se construye sobre el modelo base CohereLabs/cohere-transcribe-2.0 y se distribuye como adaptador PEFT en formato safetensors, con un tamano de repositorio de 0,1 GB, lo que indica que unicamente contiene los pesos del adaptador y no el modelo completo.

El modelo resuelve la transcripcion de audio en neerlandes en contextos clinicos y medicos, un nicho donde los modelos ASR genericos suelen degradarse por terminologia especializada, acronimos y condiciones acusticas de consulta o telemedicina. Su relevancia radica en que aplica ajuste fino parametrizado eficiente (LoRA) sobre un backbone moderno de transcripcion, permitiendo desplegar transcripcion medica en neerlandes con un coste de almacenamiento minimo adicional respecto al modelo base.

El acceso al repositorio esta restringido (gated): requiere aceptar las condiciones en Hugging Face antes de descargar los pesos. La licencia es la jupiter-asr-research-license-1.0, orientada a investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre CohereLabs/cohere-transcribe-2.0; arquitectura del backbone no disponible |
| Parametros totales | No disponible (el repo de 0,1 GB contiene solo el adaptador; los parametros del modelo base no se detallan) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Neerlandes (nl) |
| Licencia | jupiter-asr-research-license-1.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado mediante PEFT sobre el checkpoint CohereLabs/cohere-transcribe-2.0. Al tratarse de un adaptador, la arquitectura efectiva en inferencia es la del modelo base con las matrices de bajo rango inyectadas en las capas seleccionadas; el repositorio no detalla que capas se adaptaron, el rango del adaptador ni el modulo alfa.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del corpus (horas de audio, procedencia, anotaciones), ni sobre si se aplicaron tecnicas de aumento de datos o ajuste adicional. Tampoco hay datos publicados sobre el proceso de validacion o sobre posibles innovaciones tecnicas especificas del adaptador. El tag "medical" indica la especializacion de dominio, pero no se documenta el protocolo de anotacion ni los criterios de calidad del corpus clinico utilizado.

## Capacidades

- Reconocimiento automatico del habla (ASR) en neerlandes, con especializacion declarada en dominio medico.
- Transcripcion de audio a texto mediante el pipeline automatic-speech-recognition de Hugging Face.
- Especializacion en terminologia clinica y medica en neerlandes (segun los tags del repositorio).
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue: el unico idioma declarado es nl.
- No se documentan capacidades de vision, audio generativo, modo thinking ni etiquetas think.

## Casos de uso

- Transcripcion de consultas medicas en neerlandes: el adaptador convierte grabaciones de consulta en texto para historia clinica electronica, aprovechando el ajuste fino sobre terminologia medica neerlandesa.
- Dictado clinico para especialistas: medicos que dictan notas en neerlandes pueden obtener transcripciones con vocabulario tecnico del dominio, reduciendo correcciones manuales.
- Telemedicina y consulta remota: transcripcion de llamadas o videollamadas en neerlandes para generar resumenes posteriores o registros auditables.
- Documentacion de enfermeria: transcripcion de notas de turno dictadas en entorno hospitalario neerlandes.
- Investigacion clinica: conversion de entrevistas o grabaciones de estudio a texto para analisis cualitativo, siempre que el uso encaje en la licencia de investigacion.
- Generacion de subtitulos en contenido sanitario neerlandes: subtitulado de material formativo o divulgativo medico en neerlandes.
- Pipelines de accesibilidad: transcripcion en tiempo casi real de sesiones clinicas para pacientes con discapacidad auditiva en neerlandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; al ser un adaptador LoRA sobre CohereLabs/cohere-transcribe-2.0, los requisitos vendran determinados por el modelo base, cuyos parametros no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; depende del tamano del modelo base y de la cuantizacion aplicada.
- Opciones de despliegue: el adaptador es compatible con el ecosistema PEFT y puede cargarse junto al modelo base en frameworks de inferencia que soporten transformers/PEFT; no se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para comparar con modelos alternativos de ASR en neerlandes de dominio medico. No disponible.

## Limitaciones y advertencias

- El acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.
- La licencia jupiter-asr-research-license-1.0 esta orientada a investigacion; el uso comercial requiere revision legal explicita de sus terminos, que no se detallan en la informacion disponible.
- El modelo solo cubre neerlandes (nl); no se declara soporte de otros idiomas, por lo que no es adecuado para entornos multilingues sin validacion adicional.
- Al ser un adaptador LoRA, no es autocontenido: requiere cargar el modelo base CohereLabs/cohere-transcribe-2.0, con los requisitos de hardware y licencia que este imponga.
- No hay benchmarks publicados que permitan estimar la tasa de error (WER) en audio clinico real ni compararla con alternativas.
- Riesgo de alucinacion en transcripcion: los modelos ASR pueden generar texto plausible en segmentos con ruido, solapamiento de hablantes o jerga no vista; se recomienda validacion humana en contextos clinicos.
- Sesgos conocidos: no disponibles; al estar especializado en dominio medico neerlandes, puede degradarse en acentos regionales, audio telefonico de baja calidad o terminologia fuera del corpus de entrenamiento.
- No se documentan procesos de evaluacion de sesgo, privacidad de datos de entrenamiento ni cumplimiento normativo sanitario (por ejemplo, RGPD o normativa de datos clinicos), aspectos criticos antes de un despliegue en produccion sanitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jupiter-AI/Jupiter-ASR-Callisto
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- No se han encontrado en la busqueda web enlaces relevantes adicionales al modelo (los resultados obtenidos corresponden a la planeta Jupiter y a una pelicula homonima, sin relacion con el modelo).
