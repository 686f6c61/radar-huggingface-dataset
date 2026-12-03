# dlwj/inkmorph-ocr-qwen25vl-7b-lora

## Resumen

inkmorph-ocr-qwen25vl-7b-lora es un adaptador LoRA publicado por el usuario dlwj sobre el modelo base Qwen/Qwen2.5-VL-7B-Instruct. Se trata, por tanto, de un ajuste fino ligero (PEFT) orientado, segun el identificador del repositorio, a tareas de OCR (reconocimiento optico de caracteres) sobre un modelo vision-lenguaje de 7 mil millones de parametros. El artefacto publicado no contiene pesos completos, sino unicamente los pesos del adaptador en formato safetensors, con un tamano de repositorio de aproximadamente 0,1 GB.

La relevancia de este tipo de publicacion radica en que permite reproducir un ajuste especializado de OCR sobre Qwen2.5-VL sin necesidad de reentrenar el modelo completo: basta con cargar el modelo base y aplicar el adaptador mediante la libreria PEFT. No obstante, la model card del autor es practicamente una plantilla sin rellenar, por lo que la mayoria de los detalles tecnicos (datos de entrenamiento, hiperparametros, evaluacion, licencia) no estan disponibles.

El modelo base, Qwen2.5-VL-7B-Instruct, es un transformer multimodal desarrollado por Alibaba Qwen que combina un codificador visual con un decodificador de lenguaje. El adaptador hereda la arquitectura, la ventana de contexto y las capacidades del modelo base, y anade un ajuste especifico para extraccion de texto en imagenes. Cualquier evaluacion rigurosa del adaptador exige consultar la documentacion del modelo base y validar empiricamente el comportamiento del ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Qwen2.5-VL-7B-Instruct |
| Parametros totales | no disponible (adaptador; el modelo base tiene 7B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en el adaptador (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA) |
| Version de PEFT | 0.22.0 |
| Tamano del repositorio | ~0,1 GB |
| Modelo base | Qwen/Qwen2.5-VL-7B-Instruct |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo. La arquitectura subyacente es la de Qwen2.5-VL-7B-Instruct: un transformer multimodal con un componente de vision que procesa imagenes y un decodificador de lenguaje autorregresivo. El adaptador modifica un subconjunto de matrices del modelo base mediante descomposiciones de bajo rango, lo que reduce drasticamente el numero de parametros entrenables y el coste de almacenamiento (0,1 GB frente a los aproximadamente 15 GB del modelo base en precision completa).

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion de los datos de OCR, ni sobre si se aplicaron tecnicas de RLHF o DPO. La model card no documenta hiperparametros (rango del LoRA, alpha, tasa de aprendizaje, epochs) ni el procedimiento de preprocesado de imagenes. Tampoco se indica si el ajuste se realizo con precision mixta bf16 o fp16. Toda esta informacion figura como "More Information Needed" en la model card original.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes, segun la intencion declarada en el identificador del repositorio.
- Generacion de texto a partir de entradas multimodales, heredada del modelo base Qwen2.5-VL-7B-Instruct.
- Procesamiento de documentos escaneados y fotografias con texto, en la medida en que el ajuste LoRA lo haya entrenado (no verificable sin datos de evaluacion).
- Capacidades del modelo base potencialmente preservadas: comprension de imagenes, respuesta a preguntas visuales, descripcion de contenido grafico.
- Soporte de tool calling y function calling: no disponible de forma especifica en el adaptador; depende del modelo base.
- Razonamiento multi-paso y modo agentico: no documentado para el adaptador.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Digitalizacion de documentos administrativos: aplicar el adaptador sobre Qwen2.5-VL para extraer texto de facturas, formularios y escrituras escaneadas, integrandolo en un pipeline de ingestion documental. La idoneidad depende de la calidad del ajuste, que no esta documentada.
- Extraccion de texto en archivos historicos o manuscritos: el modelo base maneja imagenes de alta resolucion; el adaptador podria especializarse en tipografias o caligrafias concretas, aunque no hay evidencia publicada.
- Automatizacion de lectura de tickets y recibos: uso en sistemas de contabilidad que necesitan convertir imagenes de comprobantes en texto estructurado, con validacion posterior por reglas.
- Procesamiento de paneles de control y capturas de pantalla: extraccion de valores numericos o etiquetas de interfaces graficas para tareas de monitorizacion o testing automatizado.
- Indexacion de archivos PDF escaneados para busqueda semantica: el adaptador podria alimentar un pipeline RAG convirtiendo paginas en texto antes de la vectorizacion.
- Preprocesado en flujos de digitalizacion de bibliotecas: conversion masiva de imagenes de libros a texto editable, con revision humana posterior dado el riesgo de alucinacion.
- Prototipado rapido de OCR especializado: al ser un adaptador ligero, permite experimentar con distintas variantes sin reentrenar el modelo completo, siempre que se disponga de GPU suficiente para el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de evaluacion (ni CER, ni WER, ni exactitud sobre datasets de OCR), y el repositorio no contiene informacion sobre comparaciones con otros sistemas.

## Requisitos de hardware

- El adaptador en si ocupa ~0,1 GB, pero requiere cargar el modelo base Qwen2.5-VL-7B-Instruct para funcionar.
- VRAM estimada para el modelo base en bf16: aproximadamente 15-16 GB, mas el coste del codificador visual y las activaciones.
- VRAM estimada en cuantizacion 8 bits: aproximadamente 8-9 GB; en 4 bits: aproximadamente 5-6 GB.
- GPU recomendadas: A100 40GB o H100 para inferencia en precision completa con lotes grandes; RTX 4090 (24 GB) suficiente para bf16 con lote pequeno; RTX 3090 (24 GB) tambien viable.
- Cabe en GPU de consumo como RTX 4090 o RTX 3090 en bf16 con lote 1; en GPUs de 16 GB (RTX 4080, 4060 Ti 16GB) requeriria cuantizacion.
- Opciones de despliegue: transformers + PEFT para cargar el adaptador; vLLM y TGI para servir el modelo base fusionado; llama.cpp no soporta de forma nativa modelos multimodales Qwen2.5-VL con adaptadores LoRA de forma directa, por lo que habria que fusionar primero.
- Latencia y throughput: no disponibles; dependen del hardware y del tamano de las imagenes de entrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| inkmorph-ocr-qwen25vl-7b-lora | Adaptador sobre 7B | no disponible | LoRA OCR | no disponible | Hugging Face |
| Qwen/Qwen2.5-VL-7B-Instruct | 7B | 128K (segun model card oficial) | Multimodal completo | Apache 2.0 (segun model card oficial) | Hugging Face |
| PaddleOCR / PP-OCRv4 | no aplica (CNN+CTC) | no aplica | OCR clasico | Apache 2.0 | GitHub, PaddlePaddle |
| Tesseract 5 | no aplica | no aplica | OCR clasico | Apache 2.0 | GitHub |

La comparacion con Qwen2.5-VL-7B-Instruct es la mas directa: el adaptador anade especializacion OCR pero pierde la documentacion y garantias del modelo original. Frente a OCR clasicos como PaddleOCR o Tesseract, el enfoque basado en VLM ofrece mayor robustez ante variaciones tipograficas y layout, a costa de un coste computacional mucho mayor y de un riesgo de alucinacion que los motores clasicos no tienen.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, datos de entrenamiento ni evaluacion, por lo que no es posible determinar la calidad real del ajuste.
- Riesgo de alucinacion: al ser un modelo generativo, puede inventar texto que no aparece en la imagen, especialmente en documentos con baja calidad o tipografias inusuales. Requiere validacion humana o por reglas en produccion.
- Licencia no disponible: no se puede confirmar si el adaptador permite uso comercial. Ademas, la licencia final depende de la del modelo base Qwen2.5-VL-7B-Instruct, que debe verificarse por separado.
- Idiomas soportados no documentados: no hay evidencia de que el ajuste funcione correctamente en castellano u otros idiomas distintos del usado en el entrenamiento (desconocido).
- Sin informacion sobre el contexto efectivo tras el ajuste: el adaptador hereda la ventana del modelo base, pero no se ha verificado su comportamiento en documentos largos.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que sugiere ausencia de validacion por parte de la comunidad.
- Fecha de creacion futura (2026-12-03) en los metadatos, lo que puede indicar un error de publicacion o un repositorio de prueba.
- No se proporciona codigo de ejemplo ni instrucciones de uso; el usuario debe saber cargar adaptadores PEFT sobre modelos multimodales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dlwj/inkmorph-ocr-qwen25vl-7b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Libreria PEFT: https://github.com/huggingface/peft
- Paper de referencia citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto medioambiental: https://mlco2.github.io/impact
