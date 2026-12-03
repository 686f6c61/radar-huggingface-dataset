# fwgpiyawudk/OpenThai2.2-OCR-Markdown-MLX-8bit

## Resumen

OpenThai2.2-OCR-Markdown es un modelo de vision-lenguaje especializado en OCR y conversion de imagenes de documentos a Markdown, con enfasis en tailandes e ingles. Lo desarrolla el usuario iapp y esta disponible en Hugging Face; esta ficha concreta es una conversion a MLX en cuantizacion de 8 bits realizada por fwgpiyawudk. El modelo resuelve el problema de digitalizar documentos (texto, tablas, formulas y contenido grafico) preservando la estructura en formato Markdown, algo relevante para pipelines de ingesta documental en entornos tailandeses donde el soporte OCR de calidad es escaso.

La arquitectura se etiqueta como `nemotron_parse`, un diseno multimodal de tipo image-text-to-text con un tower de vision y un modelo de lenguaje, y cuenta con 628.701.296 parametros totales (aproximadamente 629 millones). Es un modelo compacto, pensado para despliegue en hardware modesto, y esta disponible en formato MLX (safetensors) para ejecucion en Apple Silicon. Su relevancia actual radica en la combinacion de un dominio especializado (OCR estructurado a Markdown), soporte nativo de tailandes y una licencia OpenMDW-1.1 que permite uso amplio.

Esta variante concreta no reentrena nada: es una conversion de pesos del modelo base `iapp/OpenThai2.2-OCR-Markdown-20261127`, con el modelo de lenguaje cuantizado a 8 bits y el tower de vision mantenido en bfloat16. El repositorio ocupa 1,1 GB y acumula 55 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_parse (vision-lenguaje, image-text-to-text) |
| Parametros totales | 628.701.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits en el modelo de lenguaje; tower de vision en bfloat16 |
| Idiomas soportados | tailandes (th), ingles (en) |
| Licencia | OpenMDW-1.1 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors (MLX) |
| Libreria | mlx |
| Modelo base | iapp/OpenThai2.2-OCR-Markdown-20261127 |
| Tamano del repositorio | 1,1 GB |

## Arquitectura y entrenamiento

El modelo sigue el esquema `nemotron_parse`, una arquitectura multimodal que combina un tower de vision con un modelo de lenguaje para tareas de parsing documental. La salida se genera como texto estructurado (Markdown) a partir de una imagen de entrada. En esta conversion MLX, el modelo de lenguaje se cuantiza a 8 bits mientras que el tower de vision permanece en bfloat16, lo que reduce el peso del repositorio manteniendo la calidad de la representacion visual.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card indica explicitamente que no se ha reentrenado nada en esta conversion: los pesos provienen del modelo base y solo se han transformado al formato MLX mediante el fork `mlx-vlm` de Neywa-Labs (version 0.8.0, variante `nemotron_parse_v3_5`). El repositorio incluye un postprocesador propio del autor original, `nemotron_parse/`, libre de dependencias de torch y sin modificar, que convierte la salida cruda en Markdown limpio. La generacion utiliza un prompt con etiquetas de control (`predict_bbox`, `predict_classes`, `output_markdown`, `predict_text_in_pic`) que guian al modelo sobre que elementos detectar y como estructurar la salida.

## Capacidades

- Conversion de imagenes de documentos a Markdown estructurado, incluyendo texto, tablas y contenido grafico.
- Deteccion de bounding boxes y clasificacion de elementos del documento mediante etiquetas de control en el prompt.
- Reconocimiento de texto en tailandes e ingles.
- Extraccion de texto incrustado en imagenes (`predict_text_in_pic`).
- Salida conversacional en formato image-text-to-text.
- Postprocesado integrado mediante `nemotron_parse.postprocessing` para limpiar la salida cruda.
- No se documentan capacidades de tool calling, function calling, agentes ni modo de razonamiento explicito.

## Casos de uso

- Digitalizacion de documentos administrativos tailandeses: el modelo convierte escaneos de formularios y documentos oficiales en Markdown estructurado, preservando tablas y campos, lo que facilita su indexacion en sistemas de gestion documental.
- Ingesta de facturas y recibos: con la deteccion de bounding boxes y clases, se pueden aislar regiones como totales o lineas de detalle y exportarlas a un formato legible por maquina para contabilidad automatizada.
- Construccion de corpus para RAG: los documentos convertidos a Markdown se trocean y embeben con mayor fidelidad estructural que el texto plano extraido por OCR tradicional, mejorando la recuperacion en asistentes sobre normativa o manuales.
- Extraccion de contenido de capturas y figuras: la capacidad `predict_text_in_pic` permite recuperar texto presente dentro de imagenes, util en presentaciones o infografias.
- Procesamiento local en Apple Silicon: al estar en formato MLX con 8 bits y ~629 millones de parametros, puede ejecutarse en un portatil Mac para tareas de OCR por lotes sin depender de servicios en la nube, lo que resulta adecuado cuando hay requisitos de privacidad.
- Migracion de archivos historicos: conversion masiva de PDFs escaneados a Markdown para su publicacion en wikis o repositorios de documentacion, manteniendo encabezados y listas.
- Preprocesado para traduccion o analisis: la salida Markdown bilingue (th/en) sirve como entrada limpia a pipelines de traduccion automatica o mineria de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 1,1 GB en 8 bits; en ejecucion se requiere memoria adicional para el tower de vision en bfloat16 y el estado de inferencia, por lo que se estima un consumo en torno a 2-3 GB, aunque no se dispone de una cifra oficial.
- GPU recomendadas: al ser un formato MLX, esta pensado para Apple Silicon (chips M1, M2, M3, M4 y superiores). No es directamente compatible con CUDA sin reconversion.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada de 8 GB o superior; en GPUs NVIDIA consumer requeriria convertir los pesos a otro formato.
- Opciones de despliegue: `mlx_vlm.generate` con los parametros recomendados por el autor (temperature 0, repetition-penalty 1.1, max-tokens 6000) y postprocesado con `nemotron_parse.postprocessing`. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI en esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| OpenThai2.2-OCR-Markdown-MLX-8bit | 628,7 M | no disponible | th, en | OpenMDW-1.1 | MLX safetensors 8 bits |
| OpenThai2.2-OCR-Markdown-20261127 (base) | no disponible | no disponible | th, en | OpenMDW-1.1 | safetensors (formato original) |
| Otros modelos OCR especializados | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria con datos verificables de rendimiento, por lo que la comparativa se limita al modelo base y a la ausencia de alternativas documentadas.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en OCR y conversion a Markdown; no es un modelo de proposito general y su rendimiento fuera de esa tarea no esta documentado.
- Solo cubre tailandes e ingles; otros idiomas no estan soportados.
- La cuantizacion a 8 bits puede introducir una ligera perdida de calidad frente al modelo base en bfloat16, aunque no se han publicado metricas que la cuantifiquen.
- Requiere el prompt de control exacto y el postprocesado con `nemotron_parse.postprocessing` para obtener Markdown limpio; usar la salida cruda directamente produce texto con etiquetas y ruido.
- Riesgo de alucinacion en documentos con baja calidad de escaneo, tipografias poco comunes o layouts complejos; conviene validar la salida en produccion.
- La licencia OpenMDW-1.1 debe revisarse en el archivo LICENSE del repositorio para confirmar las condiciones exactas de uso comercial, ya que en Hugging Face aparece etiquetada como `other`.
- Depende del fork `mlx-vlm` de Neywa-Labs (0.8.0); no es compatible con la libreria `mlx-vlm` estandar sin ese fork.
- El repositorio incluye avisos de terceros (`THIRD_PARTY_NOTICES.md`, `TOKENIZER_ATTRIBUTION.md`) que deben respetarse en la redistribucion.
- Al ser una conversion de un tercero (fwgpiyawudk) y no del autor original, la trazabilidad y el soporte dependen de esa conversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fwgpiyawudk/OpenThai2.2-OCR-Markdown-MLX-8bit
- Modelo base: https://huggingface.co/iapp/OpenThai2.2-OCR-Markdown-20261127
- Licencia (OpenMDW-1.1): https://huggingface.co/fwgpiyawudk/OpenThai2.2-OCR-Markdown-MLX-8bit/blob/main/LICENSE
- Avisos de terceros: https://huggingface.co/fwgpiyawudk/OpenThai2.2-OCR-Markdown-MLX-8bit/blob/main/THIRD_PARTY_NOTICES.md
- Atribucion del tokenizer: https://huggingface.co/fwgpiyawudk/OpenThai2.2-OCR-Markdown-MLX-8bit/blob/main/TOKENIZER_ATTRIBUTION.md
