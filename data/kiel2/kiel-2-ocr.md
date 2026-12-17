# kiel2/Kiel-2-OCR

## Resumen

Kiel-2-OCR es un modelo de vision-lenguaje (VLM) especializado en OCR y extraccion de texto de documentos, desarrollado por KielTech. Se construye mediante ajuste fino con LoRA sobre Qwen/Qwen2.5-VL-3B-Instruct, un transformer multimodal de 3.000 millones de parametros con capacidad de procesar imagenes y texto en una unica conversacion.

El modelo resuelve tareas de document AI: extraccion de texto de documentos estructurados y no estructurados (capturas de PDF, recibos, facturas, formularios), comprension de disenos complejos, notas manuscritas y tablas. Su relevancia radica en que ofrece una alternativa ligera (3B) y con licencia Apache 2.0 para pipelines de OCR que necesitan ejecutarse en hardware modesto, sin depender de APIs externas.

Al estar basado en Qwen2.5-VL-3B-Instruct, hereda la arquitectura multimodal del modelo base, incluyendo su ventana de contexto y su soporte multilingue nativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language Model (transformer multimodal, derivado de Qwen2.5-VL-3B-Instruct) |
| Parametros totales | 3B (heredados del modelo base Qwen2.5-VL-3B-Instruct) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors (fp16 segun el ejemplo de la model card), GGUF |
| Idiomas soportados | Multilingue (ingles y los idiomas soportados por Qwen; lista concreta no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Kiel-2-OCR es un ajuste fino con LoRA (PEFT) sobre Qwen/Qwen2.5-VL-3B-Instruct, realizado con el framework TRL de Hugging Face. El modelo base es un transformer multimodal de 3.000 millones de parametros que combina un codificador visual con un modelo de lenguaje, capaz de procesar imagenes y texto de forma conjunta mediante plantillas de chat conversacionales (`image-text-to-text`).

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de ajuste ni si se emplearon tecnicas de RLHF o DPO. El entrenamiento se limita a adaptadores LoRA sobre el modelo base, lo que reduce el coste computacional del ajuste y mantiene las capacidades generales del modelo original.

## Capacidades

- Extraccion de texto de imagenes de documentos (capturas de PDF, recibos, facturas, formularios).
- Reconocimiento de texto en disenos complejos, notas manuscritas y bloques densos de texto.
- Comprension de tablas y extraccion de pares clave-valor.
- Generacion de texto y razonamiento multimodal a partir de imagenes y texto.
- Conversacion multi-turno con imagenes (pipeline `image-text-to-text`).
- Soporte multilingue heredado de Qwen2.5-VL (ingles y otros idiomas soportados por Qwen).
- Compatibilidad con `transformers` y carga mediante `Qwen2_5_VLForConditionalGeneration`.

## Casos de uso

- Digitalizacion de facturas y recibos: el modelo puede extraer campos clave (importes, fechas, emisores) de imagenes de documentos financieros, integrándose en pipelines contables automatizados.
- Procesamiento de formularios: extraccion de pares clave-valor de formularios escaneados o capturas de pantalla, reduciendo la introduccion manual de datos.
- Extraccion de tablas de informes: conversion de tablas en imagenes a texto estructurado para su posterior analisis en hojas de calculo o bases de datos.
- Atencion al cliente con documentos: el modelo puede gestionar conversaciones multi-turno donde el usuario adjunta imagenes de documentos (por ejemplo, justificantes) y solicita extraccion o resumen.
- Digitalizacion de notas manuscritas: reconocimiento de texto en notas y apuntes para su indexacion en sistemas de busqueda o archivo.
- Automatizacion de back-office: clasificacion y extraccion de datos de documentos en flujos de trabajo internos, aprovechando su tamano reducido para despliegue en infraestructura propia.
- Indexacion de archivos escaneados: generacion de texto a partir de imagenes de documentos para alimentar motores de busqueda o sistemas RAG.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el ejemplo de la model card usa `torch.float16` con `device_map="auto"`, lo que sugiere que el modelo cabe en GPUs con al menos ~8-10 GB de VRAM en fp16 (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible. Por tamano (3B) es compatible con GPUs consumer de gama alta y GPUs de datacenter.
- Cabe en GPU consumer: previsiblemente si (RTX 3090/4090 y similares), aunque no se detalla en la informacion disponible.
- Opciones de despliegue: `transformers` (confirmado en la model card), GGUF (formato presente en el repo), y previsiblemente llama.cpp/Ollama por la disponibilidad de GGUF; vLLM y TGI no confirmados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kiel-2-OCR | 3B | no disponible | Apache 2.0 | Hugging Face (kiel2/Kiel-2-OCR) |
| Qwen2.5-VL-3B-Instruct (modelo base) | 3B | no disponible | Apache 2.0 | Hugging Face (Qwen/Qwen2.5-VL-3B-Instruct) |
| Alternativas OCR/VLM de 3B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Hereda las limitaciones nativas de la arquitectura Qwen2.5-VL.
- El rendimiento en esquemas tecnicos muy densos o texto de baja resolucion depende criticamente de la resolucion de entrada configurada en inferencia.
- Riesgo de alucinacion inherente a los VLM: puede generar texto inexistente en imagenes ambiguas o de baja calidad.
- No se especifica la lista concreta de idiomas soportados ni el contexto maximo; conviene verificarlo antes de usarlo en produccion.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el modelo base Qwen2.5-VL-3B-Instruct tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- El modelo tiene pocas descargas (213) y 0 likes en el momento de la consulta; no hay evidencia publica de validacion extensa en produccion.
- No se han publicado benchmarks que respalden las capacidades declaradas en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/kiel2/Kiel-2-OCR
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Imagen de ejemplo usada en la model card: https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/transformers/tasks/car.jpg
