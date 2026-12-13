# Hebrish/Sabich-Qwen3-ASR-1.7B-GGUF

## Resumen

Sabich-Qwen3-ASR-1.7B-GGUF es la version cuantizada en formato GGUF del modelo de reconocimiento automatico del habla (ASR) Sabich-Qwen3-ASR-1.7B, desarrollado por el usuario Hebrish. El modelo parte de la familia Qwen3 y esta especializado en transcripcion de audio en ingles y hebreo, con enfasis explicito en el fenomeno del code-switching (alternancia de idiomas dentro de una misma conversacion), un escenario habitual en comunidades bilingues y en tareas de dictado. Su publicacion en GGUF busca facilitar la inferencia local mediante llama.cpp y transcribe.cpp, sin depender de GPUs de datacenter.

El modelo cuenta con 1.720.574.976 parametros (aproximadamente 1,7 mil millones), lo que lo situa en la gama de modelos compactos aptos para equipos de consumo. El repositorio tiene un tamano de 10,9 GB, coherente con la presencia de multiples niveles de cuantizacion. La licencia es Apache 2.0, lo que permite uso comercial, aunque el acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

Su relevancia actual radica en la combinacion de un modelo ASR pequeno, multilingue (ingles-hebreo) y con soporte de code-switching, empaquetado en GGUF para despliegue en entornos con recursos limitados. No obstante, la informacion publica disponible es escasa: no se detallan datos de entrenamiento, composicion del dataset ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de la familia Qwen3; arquitectura concreta no especificada) |
| Parametros totales | 1.720.574.976 (aprox. 1,7 B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Multiples variantes GGUF (el repositorio ocupa 10,9 GB; niveles concretos no especificados) |
| Idiomas soportados | Ingles (en) y hebreo (he), con soporte de code-switching |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp y transcribe.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la informacion proporcionada. El modelo base es Hebrish/Sabich-Qwen3-ASR-1.7B, del que esta version GGUF es una cuantizacion. Por el nombre y la familia a la que pertenece, se infiere una base de tipo transformer adaptada a reconocimiento automatico del habla, pero no se confirma en la documentacion disponible.

Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El unico dato tecnico destacable es el enfasis en code-switching ingles-hebreo, lo que sugiere un conjunto de entrenamiento con audio bilingue y alternancia de idiomas, pero no se aportan cifras. La cuantizacion a GGUF constituye la innovacion practica principal de esta version, orientada a inferencia eficiente en CPU y GPU de consumo mediante llama.cpp y transcribe.cpp.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en ingles y hebreo.
- Manejo de code-switching: transicion entre ingles y hebreo dentro de una misma emision o conversacion.
- Orientado a tareas de dictado (dictation), segun los tags del repositorio.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su integracion en servicios de inferencia.
- Ejecucion local mediante llama.cpp y transcribe.cpp gracias al formato GGUF.
- Naturaleza conversacional (tag conversational) en el procesamiento de audio.
- No se documentan capacidades de tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Dictado bilingue en entornos profesionales: el modelo transcribe audio donde el hablante alterna ingles y hebreo, adecuado para reuniones de equipos internacionales o comunidades bilingues.
- Subtitulado y transcripcion de reuniones: permite generar actas o subtitulos de conversaciones mixtas ingles-hebreo sin cambiar de modelo a mitad de la sesion.
- Asistentes de voz para atencion al cliente: integrado en un pipeline de ASR, gestiona consultas de usuarios que mezclan ambos idiomas, algo frecuente en mercados como Israel.
- Herramientas de accesibilidad: conversion de voz a texto en tiempo real para personas con discapacidad auditiva en contextos bilingues.
- Investigacion linguistica: analisis de corpus orales con code-switching, donde el modelo sirve para transcribir entrevistas o grabaciones de campo.
- Despliegue en local y en el borde: al estar en GGUF, puede ejecutarse en portatiles o estaciones de trabajo sin GPU de datacenter, util para aplicaciones de privacidad donde el audio no debe salir del dispositivo.
- Transcripcion de contenido educativo o podcasts: soporta material donde el ponente alterna terminologia en ingles dentro de una exposicion en hebreo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1,7 B de parametros, una cuantizacion de 4 bits requeriria aproximadamente 1-1,5 GB de VRAM; en 8 bits, en torno a 2 GB; en FP16, unos 3,5 GB. Estas cifras son estimaciones por tamano y no datos publicados por el autor.
- GPU recomendadas: cualquier GPU de consumo con al menos 4 GB de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060) para cuantizaciones bajas; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, previsiblemente en la mayoria de GPUs modernas con 4 GB o mas, aunque no se confirma con datos oficiales.
- Opciones de despliegue: llama.cpp y transcribe.cpp (soporte explicito en los tags); Ollama y otros runners compatibles con GGUF de forma indirecta, no confirmado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Sabich-Qwen3-ASR-1.7B-GGUF | 1,7 B | No disponible | en, he | Apache 2.0 | GGUF |
| Whisper (variantes pequenas) | 39 M - 1,55 B | 30 s de audio por ventana (aprox.) | Multilingue amplio | MIT / Apache 2.0 | safetensors, GGUF |
| Qwen3-ASR base (familia) | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con Whisper se ofrece como referencia de categoria (ASR compacto), pero no se dispone de datos de rendimiento del modelo evaluado que permitan una comparacion cuantitativa. No se confirman otras alternativas equivalentes con soporte especifico de code-switching ingles-hebreo.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Informacion tecnica incompleta: no se publican datos de entrenamiento, contexto ni benchmarks, lo que dificulta evaluar su calidad frente a alternativas.
- Cobertura limitada de idiomas: solo ingles y hebreo; no se documenta soporte para castellano ni otros idiomas.
- Riesgo de alucinacion y errores de transcripcion: como todo modelo ASR, puede generar texto incorrecto en audio con ruido, acentos marcados o terminologia especializada; no hay metricas publicadas (WER) que lo cuantifiquen.
- Sesgos desconocidos: al no detallarse la composicion del dataset, no es posible evaluar sesgos demograficos o dialectales.
- Uso comercial: la licencia Apache 2.0 lo permite, pero conviene verificar las condiciones adicionales del acceso gated y la licencia del modelo base.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validacion de la comunidad.
- No se documentan capacidades de agentes, tool calling ni vision; no debe asumirse que las tenga.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/Hebrish/Sabich-Qwen3-ASR-1.7B-GGUF
- Modelo base: https://huggingface.co/Hebrish/Sabich-Qwen3-ASR-1.7B
- DOI asociado: https://doi.org/10.57967/hf/11182
- llama.cpp (runner compatible): https://github.com/ggml-org/llama.cpp
- transcribe.cpp (runner compatible, referencia del tag): no disponible en la informacion proporcionada
