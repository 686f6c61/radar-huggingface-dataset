# ggufvault/OCRia-1-GGUF

## Resumen

OCRia-1-GGUF es la version cuantizada a formato GGUF de OCRia-1, un modelo multimodal de tipo imagen-a-texto desarrollado originalmente por LlamaIndex y cuantizado por el usuario ggufvault. Su proposito concreto es la extraccion de contenido estructurado a partir de documentos: conversion de PDF e imagenes a Markdown, reconocimiento optico de caracteres (OCR) con preservacion de la maquetacion, analisis de tablas y graficos, y localizacion de coordenadas sobre la pagina.

El modelo deriva de la arquitectura Qwen3_5ForConditionalGeneration (linaje Qwen/Qwen3.5-4B) y cuenta con aproximadamente 4,84 mil millones de parametros en los metadatos del Hub, cifra que la model card eleva a 5,17B. Esta publicado con tres niveles de cuantizacion estatica K-quant (Q6_K, Q5_K_M y Q4_K_M) junto con el proyector multimodal mmproj, lo que permite ejecutarlo localmente en llama.cpp, Ollama, LM Studio, Jan y Open WebUI sin depender de servicios en la nube.

Su relevancia actual radica en que, segun las cifras recogidas en la model card del modelo base, OCRia-1 ocupa el primer puesto entre los modelos de pesos abiertos en ParseBench 2 (85,24) y ParseBench 1 (84,65), por delante de alternativas sustancialmente mas grandes como Infinity-Parser2-Pro (35B), y obtiene 90,5 en olmOCR-bench, 84 en PulseBench-Tab y 72,1 en fr-bench-pdf2md. La cuantizacion GGUF traslada ese rendimiento a hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal vision-language) |
| Parametros totales | 4.841.450.496 (metadatos del Hub); 5,17B segun la model card |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (K-quants estaticos); variantes iMatrix IQ4_NL, IQ4_XS, IQ3_M en el repo ggufvault/OCRia-1-i1-GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | other |
| Formato de pesos | GGUF + mmproj (proyector multimodal) |

## Arquitectura y entrenamiento

OCRia-1 emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal imagen-texto con un codificador de vision acoplado a un modelo de lenguaje mediante un proyector (mmproj) que en la version GGUF se distribuye como fichero independiente. El modelo base es llamaindex/OCRia-1, a su vez derivado de Qwen/Qwen3.5-4B. La plantilla de chat es ChatML con soporte de modo de razonamiento (etiquetas think) y de invocacion de herramientas mediante bloques `<tool_call>`, con tokens de parada `<|im_end|>` y `<|im_start|>`.

La cuantizacion se realizo con llama.cpp aplicando K-quants estaticos y un corpus de calibracion denominado `vlm_multimodal`, descrito como mezcla de calibracion para vision VLM, OCR y GUI. La composicion declarada combina sondas de OCR, GUI y graficos con Bartowski v5 y teknium/OpenHermes-2.5, orientada a prompts de maquetacion de OCR, analisis de graficos, grounding de coordenadas y dialogo multimodal. No se proporcionan datos sobre el numero de tokens de entrenamiento del modelo base, la composicion completa del dataset original ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Conversion de documentos a Markdown, con OCR sobre imagenes y PDF renderizados.
- Preservacion de estructura de documento: tablas, graficos (incluidos graficos de lineas) y maquetacion.
- Grounding de coordenadas sobre la pagina, util para localizar elementos en documentos.
- Dialogo multimodal multi-turno con contenido de imagen en los mensajes de usuario (la plantilla Jinja rechaza imagenes y videos en mensajes de sistema).
- Soporte de tool calling / function calling mediante bloques `<tool_call>` con nombre y argumentos en JSON.
- Plantilla ChatML preparada para modo de razonamiento extensible (etiquetas think).
- Capacidades multilingues limitadas al ingles segun los metadatos del modelo.

## Casos de uso

- Digitalizacion de archivo administrativo: el modelo convierte PDF escaneados en Markdown estructurado, manteniendo encabezados, listas y tablas, lo que permite indexar el contenido en un motor de busqueda o en un RAG posterior.
- Extraccion de tablas financieras: a partir de estados de resultados o balances en imagen, el modelo genera tablas Markdown o JSON interpretables, apoyandose en su resultado de 84 en PulseBench-Tab para tareas tabulares concretas.
- Procesamiento de facturas y albaranes: combinando OCR con grounding de coordenadas, se pueden localizar importes, fechas y numeros de referencia en posiciones concretas de la pagina para alimentar flujos de validacion contable.
- Analisis de graficos en informes: el modelo describe y transcribe graficos de lineas y barras a texto o tablas, util para resumir memorias anuales o articulos cientificos que presentan resultados solo en forma visual.
- Ingesta de documentacion tecnica en pipelines de desarrollo: la conversion PDF a Markdown permite incorporar manuales de producto o especificaciones a bases de conocimiento locales sin salida de datos a la nube.
- Asistentes locales sobre documentos: desplegado en Ollama o LM Studio, el modelo responde preguntas sobre un documento aportado como imagen, con soporte de tool calling para delegar busquedas o calculos a herramientas externas.
- Evaluacion de calidad documental: usar el modelo como extractor de referencia en pruebas de regresion de pipelines de parseo, comparando su salida frente a la de parsers deterministas.

## Benchmarks y rendimiento

Las cifras corresponden al modelo base llamaindex/OCRia-1 antes de la cuantizacion y estan copiadas de la model card.

| Benchmark | Dimensiones | Paginas | OCRia-1 | Rank | Rank en pesos abiertos |
|---|---:|---:|---:|---:|---:|
| ParseBench 2 | 6 | 4.317 | 85,24 | 7 de 61 | 1 de 23 |
| ParseBench 1 | 5 | 2.078 | 84,65 | 2 de 158 | 1 de 53 |

| Modelo | olmOCR-bench | PulseBench-Tab | fr-bench-pdf2md |
|---|---:|---:|---:|
| Infinity-Parser2-Pro (35B) | 90,2 | 82 | 54,9 |
| LightOnOCR-3-4B | 90,1 | 82 | 71,4 |
| olmOCR-2 (7B) | 83,1 | 80 | 56,9 |
| Chandra-OCR-2 (4B) | 89,4 | 80 | 65,5 |
| dots.mocr (3B) | 87,4 | 82 | 56,8 |
| Surya OCR 2 (0,7B) | 85,4 | 71 | 50,9 |
| LightOnOCR-2-1B | 88,1 | 81 | 53,5 |
| Mistral OCR 4.1 | 80,3 | 75 | 54,1 |
| OCRia-1 (4B) | 90,5 | 84 | 72,1 |

Nota: la model card no indica que la evaluacion se haya repetido sobre los ficheros cuantizados; las cifras son de referencia pre-cuantizacion.

## Requisitos de hardware

- No se proporciona tamaño en bytes por fichero en la informacion disponible; el repositorio completo ocupa 12,2 GB con los tres niveles de cuantizacion y los ficheros mmproj.
- VRAM estimada: orientativamente, los K-quants de un modelo de ~5B con cuantizacion Q6_K, Q5_K_M y Q4_K_M se situan en la horquilla de unos 4 GB a 6 GB de pesos, a los que hay que sumar el proyector multimodal mmproj y la cache KV; esta estimacion no procede de la model card y debe validarse con el tamano real de cada fichero.
- GPU recomendadas: no disponible en la documentacion aportada.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; el respaldo declarado (llama.cpp, Ollama, LM Studio, Jan, Open WebUI) es compatible con GPU de consumo, pero no se detallan modelos concretos como RTX 4090.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y la libreria transformers declarada en el Hub. Los ficheros IQ4_NL, IQ4_XS e IQ3_M se distribuyen en el repositorio separado ggufvault/OCRia-1-i1-GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | olmOCR-bench | PulseBench-Tab | fr-bench-pdf2md | Formato GGUF | Licencia |
|---|---|---:|---:|---:|---|---|
| OCRia-1-GGUF (este) | ~4,8B (5,17B segun model card) | 90,5 | 84 | 72,1 | Si (Q6_K, Q5_K_M, Q4_K_M) | other |
| LightOnOCR-3-4B | 4B | 90,1 | 82 | 71,4 | no disponible | no disponible |
| Chandra-OCR-2 | 4B | 89,4 | 80 | 65,5 | no disponible | no disponible |
| olmOCR-2 | 7B | 83,1 | 80 | 56,9 | no disponible | no disponible |
| dots.mocr | 3B | 87,4 | 82 | 56,8 | no disponible | no disponible |
| Infinity-Parser2-Pro | 35B | 90,2 | 82 | 54,9 | no disponible | no disponible |

Contexto y disponibilidad de cada alternativa: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia "other": no se detallan los terminos en la informacion disponible, por lo que el uso comercial debe verificarse en la ficha del modelo base llamaindex/OCRia-1 antes de cualquier despliegue en produccion.
- Idiomas: el modelo declara unicamente ingles. El rendimiento en documentos en castellano u otros idiomas no esta documentado y no puede asumirse a partir de las cifras publicadas.
- Longitud de contexto no documentada: no se puede garantizar el tratamiento de documentos muy largos en una sola pasada; conviene trocear paginas o documentos.
- Riesgo de alucinacion en OCR: como en cualquier modelo generativo, puede completar texto ausente o transcribir de forma incorrecta caracteres ambiguos, cifras o simbolos; en entornos contables o legales se recomienda validacion posterior.
- Cuantizacion: la evaluacion publicada corresponde al modelo base original, no a los K-quants; la degradacion introducida por Q4_K_M, Q5_K_M o Q6_K no esta cuantificada.
- Repositorio nuevo: el repositorio registra cero descargas y cero likes en el momento de la consulta, y el autor no es el desarrollador del modelo base, por lo que la trazabilidad de la cuantizacion debe auditarse.
- Plantilla multimodal: los mensajes de sistema no admiten imagenes ni videos; las imagenes deben ir en turnos de usuario.
- Los enlaces a las variantes iMatrix (IQ4_NL, IQ4_XS, IQ3_M) apuntan a un repositorio distinto, por lo que no estan incluidos en este paquete.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/OCRia-1-GGUF
- Modelo base: https://huggingface.co/llamaindex/OCRia-1
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.5-4B
- Variantes iMatrix: https://huggingface.co/ggufvault/OCRia-1-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Dataset ParseBench 2: https://huggingface.co/datasets/llamaindex/ParseBench-2
- Dataset ParseBench 1: https://huggingface.co/datasets/llamaindex/ParseBench
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Recursos graficos del modelo base: https://huggingface.co/llamaindex/OCRia-1/resolve/main/assets/ocria1_radar.png
