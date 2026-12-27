# ggufvault/Infinity-Parser3-Preview-GGUF

## Resumen

Infinity-Parser3-Preview es un modelo vision-language (image-text-to-text) de 2,21B parametros orientado al parseo de documentos, OCR y extraccion estructurada a Markdown. Lo desarrolla infly y esta disponible en Hugging Face bajo licencia Apache 2.0, con pesos originales en formato transformers. La presente ficha cubre la version cuantizada en GGUF publicada por ggufvault, creada con llama.cpp y acompanada de fichero mmproj para el codificador visual.

El modelo deriva de Qwen/Qwen3.5-2B y emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer multimodal de ~1,88B parametros totales segun los metadatos del Hub. Su proposito es convertir imagenes de paginas, formularios, graficos y capturas de interfaces en texto estructurado, por lo que resulta relevante para pipelines de document AI desplegables en local sin depender de APIs externas.

La cuantizacion GGUF incluye Q8_0, Q6_K, Q5_K_M y Q4_K_M, lo que permite ejecutar el modelo en GPU de consumo (por ejemplo RTX 3080/4070/4090) o incluso en CPU con llama.cpp, Ollama, LM Studio o Jan. El repo ocupa 7,0 GB y el modelo base de referencia es infly/Infinity-Parser3-Preview.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, vision-language) |
| Parametros totales | 1.881.825.088 (~2,21B segun model card del cuantizador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas); IQ4_NL, IQ4_XS, IQ3_M disponibles en repo separado i1-GGUF |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) con fichero mmproj para vision; original en transformers |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de tipo decoder-only con modulos de vision, heredado de la familia Qwen3.5 (base Qwen/Qwen3.5-2B). El chat template incluido en el GGUF declara tokens especiales de vision (`vision_start`, `image_pad`, `vision_end`) y de video (`vision_start`, `video_pad`, `vision_end`), lo que indica capacidad de procesar imagenes y fotogramas de video como entrada. El template de chat es ChatML con soporte de modo thinking y tool calling.

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas especificas del modelo base en la documentacion proporcionada. Si se documenta que la calibracion de las cuantizaciones se realizo con un corpus VLM multimodal (mezcla de probes de OCR, GUI y graficos junto con Bartowski v5 y OpenHermes-2.5), orientado a prompts de layout OCR, analisis de graficos, grounding de coordenadas y dialogo multimodal.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Parseo de documentos: conversion de imagenes de paginas, formularios y tablas a Markdown o texto estructurado.
- OCR y extraccion de texto en imagenes.
- Analisis de graficos y diagramas.
- Grounding de coordenadas (localizacion de elementos en imagen).
- Procesamiento de imagenes y soporte experimental de video segun el chat template embebido.
- Tool calling / function calling mediante formato XML propio (`tool_call`, `function`, `parameter`).
- Modo thinking compatible con chat template Qwen (etiquetas think).
- Capacidad multilingue limitada a ingles y chino.
- Pensado para dialogos multimodales image-text-to-text.

## Casos de uso

- Digitalizacion de facturas y recibos: el modelo procesa imagenes de documentos y las convierte a Markdown estructurado, extrayendo importes, fechas y lineas de detalle listos para alimentar un ERP o sistema contable.
- Extraccion de formularios escaneados: dada una imagen, devuelve pares campo-valor; combinado con grounding de coordenadas permite autocompletar BDs sin reglas manuales por plantilla.
- Parsing de tablas en informes tecnicos: util en pipelines de analisis financiero o cientifico donde las tablas solo existen como imagen.
- Comprension de graficos y dashboards: capturas de paneles o graficas -> descripcion textual con ejes, series y valores aproximados, apto para resumen automatico.
- Automatizacion de atencion al cliente con documentos adjuntos: el usuario sube una factura o justificante y el modelo lo interpreta y responde en conversacion multi-turno, manteniendo contexto del dialogo.
- Agentes GUI: las capacidades de grounding de coordenadas y la calibracion sobre probes GUI permiten construir agentes que ubiquen botones o campos en capturas de pantalla.
- Extraccion masiva en local: la version GGUF Q4_K_M puede desplegarse en estacion de trabajo sin GPU dedicada, procesando lotes de imagenes de documentos para clasificacion o indexacion.
- Generacion de Markdown para wikis o LLMs superiores: como preprocesador de imagenes que producen texto limpio para alimentar un RAG o un LLM mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada cualitativa (no se indican tamanos exactos por cuantizacion en la informacion): con ~2,21B parametros y pesos int4 con fichero mmproj, la inferencia cabria en GPU consumer de 8 GB; Q8_0 exigiria aproximadamente 3-4 GB adicionales para el tower de vision, por lo que se recomienda GPU con al menos 8-12 GB.
- GPU recomendadas: GPU consumer RTX 3060/3070/4060/4090 para cuantizaciones Q4_K_M a Q8_0; en servidor A10, L4, A100 o H100 como referencia para lotes grandes; tambien es viable en CPU con llama.cpp (latencia mayor).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y cualquier runtime compatible con GGUF que soporte mmproj. No se recomienda vLLM/TGI para este repo porque solo se distribuyen pesos GGUF; para ello habria que usar el modelo base en transformers.
- Latencia y throughput estimados: no disponibles en la documentacion proporcionada.
- Tamanos de fichero: el repo completo suma 7,0 GB, con variantes individuales Q8_0, Q6_K, Q5_K_M y Q4_K_M (tamano exacto por variante no disponible).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| Infinity-Parser3-Preview (infly/Ggufvault) | ~2,21B | no disponible | Imagen-texto (document parsing) | Apache 2.0 | Orientado a OCR y Markdown, GGUF disponible |
| Qwen/Qwen3.5-2B | ~2B | no disponible en esta ficha | Texto | Apache 2.0 (familia Qwen) | Modelo base textual del que deriva |
| Alternativas VLM 2B-3B tipo Qwen2.5-VL-3B / PaliGemma 2 | 3B | no disponible en esta ficha | Imagen-texto generalista | Apache 2.0 / Gemma license | No son especialistas en parseo de documentos |

Las alternativas generalistas no estan documentadas en la informacion proporcionada; los datos concretos de cada una deberian verificarse en sus respectivas fichas.

## Limitaciones y advertencias

- Idiomas: solo se declaran ingles y chino; el castellano no esta soportado oficialmente y su rendimiento no esta garantizado.
- Contexto: no se publica la longitud maxima de contexto, lo que complica dimensionar pipelines con documentos extensos.
- Es un modelo en fase Preview: no se garantiza estabilidad ni soporte a largo plazo.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar obligaciones de atribucion del modelo base (infly/Infinity-Parser3-Preview) y del linaje Qwen3.5.
- Riesgo de alucinacion: en OCR y extraccion de tablas, los modelos pequenos pueden inventar valores o celdas; se recomienda validacion posterior.
- La cuantizacion Q4_K_M introduce perdida adicional de precision respecto al original en transformers; para tareas de OCR fino conviene usar Q6_K o Q8_0.
- No hay benchmarks publicados en este repo, por lo que no es posible cuantificar calidad frente a alternativas.
- Soporte de video: el chat template usa tokens de video, pero no se documenta calidad ni requisitos del modulo de vision al respecto.
- Repo con 0 descargas y 0 likes en el momento de la consulta: comunidad muy pequena, sin validacion externa.

## Enlaces

- Hugging Face (este repo GGUF): https://huggingface.co/ggufvault/Infinity-Parser3-Preview-GGUF
- Modelo base: https://huggingface.co/infly/Infinity-Parser3-Preview
- Repo i1-GGUF (imatrix): https://huggingface.co/ggufvault/Infinity-Parser3-Preview-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Qwen3.5-2B (linaje): https://huggingface.co/Qwen/Qwen3.5-2B
- llama.cpp: https://github.com/ggml-org/llama.cpp
