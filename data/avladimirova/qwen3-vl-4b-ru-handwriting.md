# avladimirova/qwen3-vl-4b-ru-handwriting

## Resumen

`avladimirova/qwen3-vl-4b-ru-handwriting` es un ajuste fino (fine-tune) del modelo multimodal Qwen/Qwen3-VL-4B-Instruct, publicado por el usuario avladimirova, especializado en la transcripcion de texto manuscrito en cuadernos escolares rusos. El modelo recibe una imagen de una pagina de cuaderno y devuelve el texto manuscrito transcrito, manteniendo el orden de las lineas y sin anadir explicaciones.

El ajuste se realizo mediante QLoRA (base cuantizada en 4 bits NF4) con un adaptador LoRA de rango 16 fusionado posteriormente en los pesos del modelo base. El encoder de vision permanece congelado durante el entrenamiento; solo se adaptan las proyecciones de atencion y MLP del modelo de lenguaje. El conjunto de datos empleado son 600 paginas del split de entrenamiento de `zimka/school_notebooks_pages`, derivado de `ai-forever/school_notebooks_RU`.

Es relevante porque demuestra un caso de uso muy concreto (OCR de escritura manuscrita escolar en ruso) con un presupuesto de entrenamiento minimo (150 pasos), sobre una arquitectura VLM moderna de ~4.400 millones de parametros y licencia Apache 2.0, lo que facilita su reutilizacion y despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (vision-language model, transformer multimodal) |
| Parametros totales | 4.437.815.808 (~4,44 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (el ajuste uso base 4-bit NF4; pesos publicados en safetensors) |
| Idiomas soportados | ru (ruso) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-VL-4B-Instruct, un VLM con encoder de vision y un modelo de lenguaje de ~4,4 B de parametros. Sobre esa base se aplico un ajuste QLoRA: la base se cuantizo a 4 bits en formato NF4, y se entrenaron adaptadores LoRA con rango r = 16, alpha = 16 y dropout 0,05 sobre las proyecciones de atencion y MLP del modelo de lenguaje. El encoder de vision quedo congelado. Los adaptadores resultantes se fusionaron en los pesos, de modo que el repositorio publica un modelo unico en safetensors, no un adaptador separado.

El entrenamiento consistio en 150 pasos con lotes de 4 paginas, tasa de aprendizaje 2e-4 con planificador coseno. Los datos proceden del split de entrenamiento de `zimka/school_notebooks_pages` (600 paginas), derivado de `ai-forever/school_notebooks_RU`. La instruccion de entrenamiento fue: «Перепиши весь рукописный текст на странице тетради. Сохрани порядок строк. Выведи только текст, без пояснений.» (transcribir todo el texto manuscrito de la pagina del cuaderno, mantener el orden de lineas y devolver solo el texto). No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto a partir de imagen (pipeline image-text-to-text): transcripcion de paginas manuscritas.
- Transcripcion de escritura manuscrita en ruso de cuadernos escolares, respetando el orden de lineas.
- Salida restringida al texto transcrito, sin comentarios adicionales, segun el prompt de entrenamiento.
- Capacidades heredadas del modelo base Qwen3-VL-4B-Instruct (razonamiento visual, comprension de imagenes, conversacion multimodal), aunque no estan verificadas para este ajuste concreto.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara ruso (ru).
- Modo thinking, audio u otras modalidades: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de archivos escolares: el modelo transcribe paginas de cuadernos manuscritos en ruso y permite convertir fondos documentales en texto indexable para busqueda o analisis.
- Correccion ortografica y evaluacion automatica de ejercicios: al obtener el texto transcrito en orden de lineas, un sistema posterior puede compararlo con la respuesta esperada y detectar errores del alumno.
- Extraccion de texto para pipelines de OCR en lote: integrado en un proceso que recorre imagenes de cuadernos y guarda el resultado en una base de datos o en un indice de busqueda.
- Apoyo a la accesibilidad: conversion de notas manuscritas en texto legible por lectores de pantalla o para personas con dificultades de lectura.
- Investigacion en reconocimiento de escritura manuscrita: sirve como punto de partida (fine-tune base) para experimentos con otros dominios o estilos de escritura rusa.
- Prototipado rapido de asistentes de transcripcion: con 4,4 B de parametros y licencia Apache 2.0, se puede desplegar en una GPU de consumo para pruebas de concepto de aplicaciones de digitalizacion.
- Generacion de conjuntos de datos etiquetados: transcripcion masiva de imagenes para crear corpus de texto alineado con imagenes en tareas de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa por tamano (4,44 B de parametros), en fp16/bf16 se situaria en torno a 9-10 GB de pesos, y en cuantizacion de 4 bits en torno a 3-4 GB; estas cifras son estimaciones generales, no datos publicados para este modelo.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cabria en GPU de consumo como RTX 4090 (24 GB) en fp16 y en GPUs de menor VRAM con cuantizacion; no hay datos especificos del autor.
- Cabe en consumer GPU: previsiblemente si, dado el tamano de ~4,4 B, aunque no se confirma en la model card.
- Opciones de despliegue: el repositorio declara compatibilidad con transformers y endpoints_compatible; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| avladimirova/qwen3-vl-4b-ru-handwriting | ~4,44 B | no disponible | Transcripcion de manuscrito ruso (VLM) | apache-2.0 | Hugging Face (2 descargas, 0 likes) |
| Qwen/Qwen3-VL-4B-Instruct (base) | ~4,44 B | no disponible | VLM generalista | apache-2.0 | Hugging Face |
| ai-forever/school_notebooks_RU | no disponible | no disponible | Conjunto de datos de cuadernos rusos | no disponible | Hugging Face |
| zimka/school_notebooks_pages | no disponible | no disponible | Conjunto de datos derivado (600 paginas de train) | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado solo con 600 paginas de cuadernos escolares rusos; el rendimiento fuera de ese dominio (otras escrituras, idiomas, formularios, documentos impresos) no esta garantizado.
- Entrenamiento muy corto (150 pasos), lo que puede limitar la generalizacion y la robustez ante variaciones de estilo, iluminacion o calidad de imagen.
- El encoder de vision esta congelado, por lo que la adaptacion depende exclusivamente del modelo de lenguaje.
- Riesgo de alucinacion: como todo VLM, puede inventar texto cuando la imagen es ambigua o de baja calidad; no se han publicado metricas de error (CER/WER) que lo cuantifiquen.
- Idioma: solo se declara ruso; no hay soporte verificado para otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los conjuntos de datos de origen (`ai-forever/school_notebooks_RU` y `zimka/school_notebooks_pages`), cuya licencia no se detalla en la informacion disponible.
- Modelo con muy poca traccion (2 descargas, 0 likes) y publicado recientemente; no hay validacion externa ni evaluaciones independientes.
- La longitud de contexto no esta documentada, lo que dificulta planificar el procesamiento de paginas de gran resolucion o conversaciones multi-turno.

## Enlaces

- Hugging Face: https://huggingface.co/avladimirova/qwen3-vl-4b-ru-handwriting
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/zimka/school_notebooks_pages
- Conjunto de datos de origen: https://huggingface.co/datasets/ai-forever/school_notebooks_RU
