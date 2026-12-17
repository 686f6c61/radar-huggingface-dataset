# Blablablab/EnCoRe-adapters-phi-4-reasoning

## Resumen

EnCoRe-adapters-phi-4-reasoning es un conjunto de adaptadores LoRA (PEFT) publicados por el usuario Blablablab que se aplican sobre el modelo base microsoft/Phi-4-reasoning. Su objetivo declarado, segun los tags del repositorio, es mejorar el razonamiento en escenarios de code-switching (alternancia de idiomas dentro de una misma conversacion o frase) y en un conjunto de idiomas de bajos recursos: amharico, hindi, indonesio, igbo, malayo, swahili, yoruba e ingles. El problema que aborda es la degradacion del rendimiento de los LLM cuando el usuario mezcla idiomas o consulta en lenguas poco representadas en los datos de entrenamiento.

El repositorio se distribuye en formato de adaptadores LoRA en safetensors con la libreria PEFT, con un tamano de 4,5 GB, y se asocia al dataset Blablablab/EnCoRe y al paper arXiv:2604.15490. La licencia es MIT, pero el acceso al repositorio esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo. Al tratarse de adaptadores y no de un modelo completo, los parametros totales y activos del modelo efectivo son los del base Phi-4-reasoning mas los parametros entrenables de los adaptadores, que no se detallan en la informacion disponible.

La relevancia actual radica en que el code-switching es un fenomeno frecuente en comunidades multilingues y en aplicaciones reales de atencion al usuario, y los adaptadores permiten especializar un modelo de razonamiento ya existente sin reentrenarlo por completo, reduciendo coste computacional y manteniendo la licencia permisiva del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre transformer decoder-only (modelo base microsoft/Phi-4-reasoning) |
| Parametros totales | No disponible (depende del base Phi-4-reasoning; no se detalla el numero de parametros de los adaptadores) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Phi-4-reasoning) |
| Tipos de cuantizacion | No disponible (los adaptadores se distribuyen en safetensors; la cuantizacion del base no se especifica) |
| Idiomas soportados | am (amharico), hi (hindi), id (indonesio), ig (igbo), ms (malayo), sw (swahili), yo (yoruba), en (ingles) |
| Licencia | MIT |
| Formato de pesos | Safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto publicado no es un modelo completo, sino un conjunto de adaptadores LoRA de bajo rango que se cargan sobre microsoft/Phi-4-reasoning mediante la libreria PEFT. La arquitectura subyacente es la del modelo base, un transformer decoder-only orientado a razonamiento, pero la informacion proporcionada no detalla el numero de capas, dimensiones ni la configuracion exacta de los adaptadores (rango, modulos objetivo, alpha).

El entrenamiento se asocia al dataset Blablablab/EnCoRe y al articulo arXiv:2604.15490, cuyo contenido no se incluye en la informacion disponible. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o ajuste supervisado. La especializacion declarada es el code-switching y el razonamiento multilingue en los ocho idiomas listados.

## Capacidades

- Generacion de texto y razonamiento sobre el modelo base Phi-4-reasoning, con etiquetas think propias del modelo base para el modo de razonamiento.
- Manejo de code-switching: alternancia de idiomas dentro de una misma conversacion o frase, segun los tags del repositorio.
- Cobertura multilingue en amharico, hindi, indonesio, igbo, malayo, swahili, yoruba e ingles.
- Capacidades heredadas del modelo base (generacion, matematicas, codigo) no verificadas de forma especifica para los adaptadores en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multilingue en mercados africanos y del sudeste asiatico: el adaptador permite atender consultas en swahili, yoruba, igbo, malayo o indonesio, y gestionar usuarios que mezclan su lengua materna con ingles en el mismo mensaje, un patron habitual en soporte tecnico y comercial.
- Moderacion y analisis de contenido en redes sociales: deteccion y clasificacion de mensajes con code-switching (por ejemplo, hindi-ingles o swahili-ingles), donde los modelos entrenados solo en ingles o en un unico idioma pierden matices.
- Asistentes educativos para estudiantes bilingues: explicacion de conceptos en la lengua local con terminos tecnicos en ingles, aprovechando el modo de razonamiento del modelo base para desglosar problemas de matematicas o ciencias.
- Traduccion asistida y normalizacion de texto: conversion de conversaciones mixtas a un idioma unico o generacion de respuestas coherentes cuando la entrada alterna idiomas, util en pipelines de localizacion.
- Sistemas de salud y servicios publicos en paises con alta diversidad linguistica: triaje o formularios conversacionales donde el ciudadano escribe en yoruba, amharico o swahili con prestamos del ingles.
- Investigacion academica en NLP multilingue: evaluacion de tecnicas de adaptacion LoRA para code-switching, usando el adaptador como linea base reproducible junto al dataset EnCoRe.
- Integracion en pipelines de generacion aumentada (RAG) para bases de conocimiento multilingues: recuperacion de documentos en un idioma y generacion de la respuesta en otro o en formato mixto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; el repositorio ocupa 4,5 GB en disco, pero el consumo en inferencia depende del modelo base Phi-4-reasoning y de la precision o cuantizacion elegida, datos no incluidos en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende del base y de la cuantizacion empleada.
- Opciones de despliegue: al ser adaptadores PEFT, se cargan con la libreria PEFT sobre el modelo base; no se documentan en la informacion proporcionada opciones como vLLM, llama.cpp, Ollama o TGI para estos adaptadores.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EnCoRe-adapters-phi-4-reasoning | Adaptadores LoRA sobre Phi-4-reasoning (total no disponible) | No disponible | Code-switching y razonamiento en 8 idiomas | MIT | Gated en Hugging Face |
| microsoft/Phi-4-reasoning (base) | No disponible en la informacion proporcionada | No disponible | Razonamiento general | No disponible en la informacion proporcionada | Publico en Hugging Face |
| Otros adaptadores LoRA multilingues | No disponible | No disponible | Especializacion por idioma o tarea | Variable | Variable |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas; la comparacion se limita al modelo base y a la categoria generica de adaptadores LoRA.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el repositorio, lo que puede complicar la automatizacion en CI/CD.
- Al ser adaptadores y no un modelo completo, requieren cargar el modelo base microsoft/Phi-4-reasoning, con los requisitos de hardware y licencia de este.
- No hay resultados de benchmarks publicados en la informacion disponible, por lo que el rendimiento real en code-switching no esta verificado.
- Cobertura limitada a ocho idiomas; el comportamiento fuera de ese conjunto no esta documentado.
- Riesgo de alucinacion inherente a los modelos de razonamiento del base, no evaluado de forma especifica para los adaptadores.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Restricciones de licencia para uso comercial: la licencia MIT del repositorio es permisiva, pero el uso comercial puede estar condicionado por la licencia del modelo base, no detallada en la informacion disponible.
- Numero de descargas y likes igual a cero en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Blablablab/EnCoRe-adapters-phi-4-reasoning
- Dataset: Blablablab/EnCoRe (referenciado en los tags; URL no proporcionada)
- Paper: arXiv:2604.15490 (referenciado en los tags; URL no proporcionada)
- Modelo base: microsoft/Phi-4-reasoning (referenciado en los tags; URL no proporcionada)
