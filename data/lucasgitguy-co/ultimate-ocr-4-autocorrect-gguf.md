# Lucasgitguy-co/Ultimate-OCR-4-Autocorrect-GGUF

## Resumen

Ultimate-OCR-4-Autocorrect es un modelo multimodal de tipo image-text-to-text especializado en lectura de texto manuscrito y su posterior correccion ortografica y gramatical. Lo desarrolla el usuario Lucasgitguy-co y se distribuye bajo licencia Apache 2.0. El modelo parte de una base arquitectonica etiquetada como qwen3.5 y cuenta con 752.393.024 parametros totales (aproximadamente 750 millones), lo que lo situa en la categoria de modelos pequenos optimizados para una tarea concreta.

La variante que nos ocupa es la cuantizada en formato GGUF, pensada para ejecucion local con llama.cpp mediante su CLI multimodal (`llama-mtmd-cli`). El repositorio incluye los pesos en BF16 (`model.gguf`), el proyector de vision en BF16 (`mmproj.gguf`) y varias cuantizaciones dinamicas con imatrix (Q5_K_M, Q4_K_M y Q3_K_M) que reducen el peso hasta los 428 MiB en el caso mas agresivo.

Su relevancia practica radica en el enfoque de "lectura con correccion": no se limita a transcribir lo que aparece en la imagen, sino que devuelve el texto con la ortografia y la gramatica corregidas. Esto lo hace util para digitalizar notas manuscritas, formularios y documentos escaneados donde el texto original contiene errores o caligrafia irregular. El modelo se ha entrenado con conjuntos de datos publicos de OCR y escritura manuscrita, y se ofrece en multiples formatos (original, GGUF, MLX y OpenVINO).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | multimodal image-text-to-text (base etiquetada como qwen3.5) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q5_K_M, Q4_K_M, Q3_K_M (dinamicas con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (BF16 y cuantizados), con proyector de vision en BF16 |

## Arquitectura y entrenamiento

El modelo es un sistema multimodal compuesto por un modelo de lenguaje (etiquetado como qwen3.5) y un proyector de vision que se mantiene en BF16 en todas las variantes GGUF. El pipeline declarado es image-text-to-text: recibe una imagen y una instruccion de texto, y genera una transcripcion corregida. El tamano de 752 millones de parametros sugiere un modelo compacto, adecuado para despliegue en hardware modesto.

El entrenamiento se ha realizado sobre tres conjuntos de datos publicos de OCR y escritura manuscrita: `radhakrishnadeshpande/gnhk-pagelevel`, `vklinhhh/iam_paragraph` y `nielsr/funsd`. La model card no detalla el numero de tokens ni la composicion exacta del dataset, ni si hubo fases de RLHF o DPO. La innovacion tecnica destacable es el proceso de cuantizacion dinamica con imatrix: cada cuantizacion se conserva solo si supera en divergencia KL a la cuantizacion plana del mismo tipo sobre un conjunto de validacion, con valores de KL de 0,0039 (Q5_K_M), 0,0193 (Q4_K_M) y 0,0691 (Q3_K_M) frente a 0,0090, 0,0296 y 0,0965 de las versiones planas equivalentes. Los scripts de calibracion y entrenamiento estan publicados en el repositorio de GitHub del autor.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes, incluyendo texto manuscrito.
- Correccion ortografica y gramatical integrada en la salida: devuelve el texto leido con errores corregidos.
- Procesamiento de parrafos y documentos de varias lineas (se recomienda `-n 512` o mas para parrafos).
- Entrada multimodal: imagen mas prompt de texto en una sola llamada.
- Ejecucion local mediante llama.cpp con soporte multimodal (`llama-mtmd-cli`).
- Compatibilidad con endpoints (`endpoints_compatible` segun los tags del repositorio).
- Capacidad conversacional declarada en los tags del modelo.
- No se documentan capacidades de tool calling, agentes, audio ni modo de razonamiento explicito.

## Casos de uso

- Digitalizacion de notas manuscritas: el modelo lee una fotografia de una libreta y devuelve el texto transcrito con la ortografia corregida, lo que reduce el trabajo de post-edicion manual.
- Procesamiento de formularios escaneados: al haberse entrenado con FUNSD (formularios), puede extraer el texto de documentos administrativos y normalizar errores tipicos de caligrafia o de escaneo.
- Archivado de correspondencia historica: para cartas y documentos manuscritos donde la transcripcion literal contiene errores, el modelo entrega una version legible y corregida.
- Preprocesado en pipelines de datos: integrado en un flujo de ingestion documental para convertir imagenes en texto limpio antes de indexarlo en un motor de busqueda o en una base de datos vectorial.
- Asistencia a la accesibilidad: conversion de notas escritas a mano en texto digital corregido para personas con dificultades de lectura o para su uso con lectores de pantalla.
- Despliegue en dispositivos con recursos limitados: gracias a las cuantizaciones de 428-635 MiB, puede ejecutarse en portatiles y equipos sin GPU dedicada para tareas de OCR por lotes.
- Verificacion de calidad de digitalizacion: comparar la salida literal del modelo "Literal reader" (Ultimate-OCR-4) con la salida corregida de este modelo para detectar discrepancias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente proporciona la divergencia KL de las cuantizaciones respecto a BF16 (ver seccion de arquitectura), que mide la fidelidad de la cuantizacion, no la calidad de la tarea de OCR. Las puntuaciones y el metodo de entrenamiento se remiten a la model card del modelo principal, no incluida en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: el modelo BF16 ocupa 1.446 MiB (aproximadamente 1,4 GiB); la cuantizacion Q5_K_M ocupa 635 MiB, la Q4_K_M 517 MiB y la Q3_K_M 428 MiB. El proyector de vision se mantiene en BF16 y anade un consumo adicional no cuantificado en la informacion disponible.
- GPU recomendadas: al tratarse de un modelo de menos de 1.000 millones de parametros, cabe en practicamente cualquier GPU consumer (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso puede ejecutarse en CPU.
- Cabe en GPU consumer: si, con amplio margen, en todas las cuantizaciones.
- Opciones de despliegue: llama.cpp (CLI multimodal `llama-mtmd-cli`), y por los formatos publicados tambien MLX y OpenVINO. No se documenta soporte explicito para vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formatos |
|---|---|---|---|---|---|
| Ultimate-OCR-4-Autocorrect (GGUF) | 752 M | no disponible | OCR manuscrito + correccion | Apache 2.0 | GGUF, MLX, OpenVINO |
| Ultimate-OCR-4 (Literal reader) | no disponible | no disponible | OCR literal sin correccion | no disponible | no disponible |
| Modelos OCR multimodales genericos de gran tamano | miles de millones | variable | OCR generalista | variable | variable |

La comparacion con alternativas de la misma categoria no puede completarse con datos verificables a partir de la informacion proporcionada; los modelos OCR multimodales genericos de mayor tamano no se detallan aqui para no introducir cifras no confirmadas. La alternativa mas directa documentada es la variante "Literal reader" del mismo autor, que transcribe sin corregir.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse con datasets publicos de OCR, puede heredar sesgos de esos corpus (estilos de escritura, idiomas y dominios sobrerrepresentados).
- Riesgo de alucinacion: la correccion ortografica y gramatical implica reescritura del texto, por lo que la salida puede diferir del contenido literal de la imagen; no es adecuado cuando se requiere transcripcion fiel palabra por palabra.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados; los datasets de entrenamiento (FUNSD, IAM, GNHK) estan mayoritariamente en ingles, por lo que el rendimiento en castellano no esta garantizado.
- La divergencia KL de las cuantizaciones se mide sobre texto de validacion y "sigue al modelo de lenguaje, no a las correcciones", segun la propia model card; es decir, no garantiza la calidad de la correccion en las versiones cuantizadas.
- Para parrafos se recomienda generar al menos 512 tokens (`-n 512`); con valores menores la salida puede truncarse.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento por si imponen restricciones adicionales.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la fecha de creacion indicada es futura (2026-12-07), lo que sugiere que el modelo es muy reciente o que los metadatos no son fiables; no hay validacion externa de su calidad.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect-GGUF
- Modelo principal: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect
- Variante MLX: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect-MLX
- Variante OpenVINO: https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4-Autocorrect-OpenVINO
- Lector literal (sin correccion): https://huggingface.co/Lucasgitguy-co/Ultimate-OCR-4
- Codigo, scripts de entrenamiento y evaluacion: https://github.com/Gitguy268/ultimate-ocr-v4
- Herramienta de calibracion: https://github.com/Gitguy268/lvw-calibrate
- Dataset GNHK page-level: https://huggingface.co/datasets/radhakrishnadeshpande/gnhk-pagelevel
- Dataset IAM paragraph: https://huggingface.co/datasets/vklinhhh/iam_paragraph
- Dataset FUNSD: https://huggingface.co/datasets/nielsr/funsd
