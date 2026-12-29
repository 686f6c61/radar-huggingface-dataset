# Markusvk/mt_slm_doc_extract-4b-general

## Resumen

`mt_slm_doc_extract-4b-general` es un modelo de lenguaje pequeno (SLM) especializado en extraccion de datos estructurados a partir de documentos ("grounded schema extraction"). Lo desarrolla el usuario Markusvk de Hugging Face como un fine-tuning sobre el modelo base `Qwen/Qwen3.5-4B`, empleando el dataset `microtensor-io/doc-extract-4b-general`. El objetivo concreto es convertir texto no estructurado (facturas, contratos, formularios, informes) en salidas con esquema fijo (JSON u otro formato estructurado) minimizando alucinaciones al anclarse al contenido del documento fuente.

El modelo tiene 4.659.865.088 parametros, se distribuye en formato safetensors con licencia Apache 2.0 y ocupa 9,3 GB en el repositorio de Hugging Face. Al estar afinado sobre Qwen3.5-4B, hereda la arquitectura y la ventana de contexto del modelo base. La relevancia practica es alta para desarrolladores que necesitan un modelo desplegable en una sola GPU de consumo o en un nodo pequeno para tareas de extraccion documental, ya que sustituyen un LLM generalista de mayor tamano por uno especializado con menor coste por inferencia.

El modelo es muy reciente (creado el 29 de diciembre de 2026) y no tiene descargas ni "likes" registrados en el Hub, por lo que se encuentra en una fase inicial de validacion externa. Los detalles exactos de arquitectura, longitud de contexto y composicion del conjunto de entrenamiento no estan publicados en la model card y se reportan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-4B; tipos especificos no disponibles) |
| Parametros totales | 4.659.865.088 (~4,66 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-4B; no explicitada) |
| Tipos de cuantizacion | no disponible en la model card; safetensors permite cuantizacion posterior a BF16/FP16 |
| Idiomas soportados | no disponibles (heredados del modelo base; no explicitados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 9,3 GB |
| Modelo base | Qwen/Qwen3.5-4B (revision 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a) |
| Dataset de fine-tuning | microtensor-io/doc-extract-4b-general |
| Pipeline del Hub | no disponible |
| Tags | safetensors, qwen3_5, microtensor, doc-extract |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del checkpoint `Qwen/Qwen3.5-4B` (revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`) sobre el dataset `microtensor-io/doc-extract-4b-general`. La model card no detalla la arquitectura interna (numero de capas, dimension oculta, tipo de atencion, uso de GQA o SSM, etc.), por lo que se asume la arquitectura transformer propia de la familia Qwen3.5. Tampoco se indica si el entrenamiento empleo SFT, DPO, RLHF u otras tecnicas de alineacion, ni el numero de tokens de entrenamiento o la composicion exacta del dataset.

El enfoque de "grounded schema extraction" indica que el objetivo del fine-tuning es producir salidas que respeten un esquema predefinido y esten ancladas al texto del documento fuente, reduciendo la tendencia de modelos generalistas a inventar valores faltantes. No se han publicado innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, thinking mode explicito, etc.) en la informacion disponible.

## Capacidades

- Extraccion de datos estructurados a partir de documentos de texto, con esquema fijo y anclaje al contenido fuente.
- Generacion de texto y razonamiento general heredados del modelo base Qwen3.5-4B.
- Capacidad esperada de seguir instrucciones y formatos JSON u otros esquemas, dada la naturaleza del fine-tuning (no verificada de forma independiente).
- Soporte multilingue no disponible: no se documentan los idiomas cubiertos.
- Soporte de tool calling / function calling: no documentado.
- Capacidades de agente y multi-step reasoning: no documentadas de forma especifica.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Extraccion de campos de facturas: a partir de un OCR o texto plano de una factura, el modelo produce un JSON con proveedor, fecha, importe total, IVA y lineas de detalle, usando el esquema propio del negocio y con el anclaje como salvaguarda frente a valores inventados.
- Procesado de contratos y polizas: extraccion de identificadores, partes, fechas, clausulas clave y condiciones economicas para alimentar un sistema de gestion documental o un ERP.
- Parsing de formularios y documentos administrativos regulados: conversion de instancias gubernamentales o corporativas a registros estructurados para validacion posterior en un pipeline de compliance.
- Automatizacion de data entry en back-office: toma de texto en bruto (correos, PDFs convertidos a texto) y generacion de filas listas para insertar en CRM o base de datos, reduciendo el trabajo manual.
- Enriquecimiento de corpus para RAG: extraccion previa de campos estructurados (titulos, autores, fechas, clausulas) sobre miles de documentos antes de indexarlos, mejorando la precisión del filtrado y las consultas.
- Pipeline de atencion al cliente sobre documentos adjuntos: el modelo puede extraer informacion relevante de reclamaciones, partes de siniestro o justificantes para clasificarlos o responder con datos citados.
- Evaluacion comparativa en entornos academicos: servir como punto de partida para estudiar tecnicas de grounded extraction sobre un modelo de 4B con licencia permisiva Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en BF16/FP16 (~9,3 GB en disco), se necesita en torno a 10-12 GB de VRAM para carga completa con algo de margen para KV cache; en cuantizacion de 8 bits se reduce a unos 5-6 GB, y en 4 bits a unos 3-4 GB (estimaciones basadas en el tamano de los pesos; no confirmadas por el autor).
- GPU recomendadas para precision completa: NVIDIA A100 40/80 GB, H100 80 GB, L40S o RTX 6000 Ada; tambien una RTX 4090 de 24 GB o una RTX 3090 de 24 GB son suficientes en BF16 para contextos moderados.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) en BF16; en cuantizacion 8 o 4 bits cabe en tarjetas de 8-12 GB (RTX 3060 12 GB, RTX 4070, etc.), siempre con margen para la KV cache segun el contexto.
- Opciones de despliegue: al ser un transformer estandar en safetensors, es compatible con vLLM, TGI, llama.cpp (via conversion a GGUF), Ollama (mediante Modelfile tras conversion), SGLang y transformers de Hugging Face.
- Latencia y throughput: no disponibles; dependeran de la GPU y de la cuantizacion escogida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento en extraccion documental |
|---|---|---|---|---|---|
| `Markusvk/mt_slm_doc_extract-4b-general` | ~4,66 B | no disponible | Apache 2.0 | Hugging Face (0 descargas) | Sin benchmarks publicados |
| `Qwen/Qwen3.5-4B` (modelo base) | ~4 B | heredada, no disponible aqui | Apache 2.0 (tipicamente) | Hugging Face | No es un especialista en extraccion con esquema |
| Otros SLM 3B-7B generalistas (Qwen, Llama, Mistral) | 3-7 B | variable | varios (Apache 2.0, otros) | Hugging Face | Requieren prompting para extraccion; no afinados para grounded schema extraction |

No se dispone de una comparativa cuantitativa frente a alternativas especializadas en extraccion documental, ya que no hay datos de benchmarks en la informacion proporcionada.

## Limitaciones y advertencias

- Sin benchmarks publicados: no hay evidencia cuantitativa del rendimiento ni comparativas con modelos similares.
- Modelo muy reciente con cero descargas y cero "likes" en el Hub: el nivel de validacion por la comunidad es nulo.
- La model card es minima y no documenta arquitectura interna, contexto, idiomas ni hiperparametros de entrenamiento.
- Al ser un fine-tuning especializado, puede degradar capacidades generales respecto al modelo base Qwen3.5-4B (olvido catastrofico) en tareas ajenas a la extraccion documental.
- Riesgo de alucinacion: aunque el entrenamiento "grounded" esta disenado para mitigarlo, no hay garantias de que el modelo no rellene campos ausentes del documento.
- Sesgos e idiomas cubiertos no documentados; no se puede asumir comportamiento multilingue fiable sin validacion propia.
- Licencia Apache 2.0: permite uso comercial y redistribucion, pero debe conservarse el aviso de copyright y la atribucion; se recomienda revisar las condiciones del modelo base y del dataset `microtensor-io/doc-extract-4b-general`, cuyo uso comercial no se detalla aqui.
- Advertencia adicional: la procedencia del dataset y su calidad no son verificables con la informacion disponible; conviene auditar el modelo en el propio dominio antes de integrarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Markusvk/mt_slm_doc_extract-4b-general
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de fine-tuning: https://huggingface.co/datasets/microtensor-io/doc-extract-4b-general
