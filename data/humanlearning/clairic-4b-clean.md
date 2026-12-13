# Humanlearning/clairic-4b-clean

## Resumen

clairic-4b-clean es un modelo de lenguaje de 4.022.468.096 parametros (aproximadamente 4B) desarrollado por el usuario Humanlearning, obtenido mediante ajuste fino del modelo base Qwen/Qwen3-4B-Instruct-2507. Su proposito especifico es la extraccion de JSON tipado y estructurado a partir de documentos, texto OCR y transcripciones, en el contexto del desafio Interfaze System One Extraction Challenge. No es un modelo de proposito general, sino una especializacion vertical orientada a information extraction con salida validada contra esquemas JSON.

El modelo se distribuye como un checkpoint fusionado en BF16, con una longitud de contexto configurada de hasta 262.144 tokens, lo que lo hace adecuado para documentos extensos. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones significativas. Su relevancia actual radica en que aborda un problema recurrente en pipelines de datos: convertir texto no estructurado en JSON conforme a un esquema, con temperatura 0 para maximizar la determinacion de la salida.

La model card indica que fue destilado "limpiamente", sin entrenar sobre ninguna particion de evaluacion del benchmark SOB, y que el corpus de entrenamiento se limita a 104 documentos del dataset interfaze-ai/system-one-extraction. El acceso al modelo es publico en Hugging Face, aunque con cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 262.144 tokens (configurada) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (checkpoint publicado en BF16) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-4B-Instruct-2507, un transformer decoder-only de aproximadamente 4.000 millones de parametros. Sobre esa base se aplico un proceso de ajuste fino orientado a extraccion estructurada, combinando tres fuentes segun la model card: objetivos supervisados de extraccion estructurada, inferencias del profesor Cloudflare/clairic de 27B verificadas contra esquema sobre documentos de practica, y alineamiento de representaciones de estados ocultos ("Plato Key") contra anclas de Kimi K3.1 Pro. Este enfoque de destilacion combina supervision directa con alineamiento representacional, una tecnica que busca transferir capacidades del profesor sin depender unicamente de las etiquetas de salida.

El corpus de entrenamiento declarado son estrictamente los 104 documentos de entrenamiento del dataset interfaze-ai/system-one-extraction, sin usar filas de evaluacion ni de entrenamiento del benchmark SOB. El checkpoint publicado es una fusion limpia de pesos en BF16 exportada desde `/pilots/p1/clairic-4b-clean`. No se detalla el numero total de tokens de entrenamiento ni la composicion exacta del dataset mas alla de esa referencia.

## Capacidades

- Extraccion de JSON tipado a partir de documentos, texto OCR y transcripciones, validado contra un JSON Schema proporcionado en el prompt.
- Generacion de texto condicionada a instrucciones de extraccion y esquema, con temperatura 0 para salidas deterministas.
- Salida estructurada compatible con servidores OpenAI-compatible (vLLM 0.24.0 o equivalente).
- Soporte de contexto largo: hasta 262.144 tokens configurados, adecuado para documentos extensos.
- Capacidad conversacional heredada del modelo base Qwen3-4B-Instruct-2507.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Extraccion de datos de facturas y albaranes: el modelo recibe el texto OCR de una factura junto con un JSON Schema que define campos como importe, fecha, emisor y lineas de detalle, y devuelve el JSON tipado correspondiente. Es adecuado por su especializacion en salida estructurada y su contexto largo para documentos con muchas lineas.
- Procesamiento de transcripciones de reuniones: a partir de una transcripcion, se le pasa un esquema con asistentes, decisiones y tareas, y el modelo genera el JSON de acta estructurada. La ventana de 262.144 tokens permite manejar reuniones de varias horas sin truncar.
- Enriquecimiento de documentos legales: extraccion de clausulas, partes y fechas de contratos en JSON conforme a un esquema interno, integrable en un pipeline de gestion documental.
- Normalizacion de datos de formularios: conversion de formularios escaneados (via OCR) en registros JSON validados contra el esquema de la base de datos destino, reduciendo el trabajo manual de captura.
- Pipeline de ingesta de datos para analitica: el modelo actua como paso de estructuración en un ETL, transformando texto libre en registros JSON que alimentan un almacen de datos, con temperatura 0 para reproducibilidad.
- Extraccion de entidades en documentos financieros: identificacion de contrapartes, importes y referencias en extractos y confirmaciones, con salida validada por esquema para su consumo por sistemas downstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB solo para los pesos (4.022 millones de parametros x 2 bytes), mas memoria para el contexto KV; con contexto largo la demanda crece de forma significativa.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB para pesos; en 4 bits, alrededor de 2-2,5 GB, aunque no se confirman cuantizaciones publicadas para este checkpoint.
- GPU recomendadas: para BF16 y contexto largo, A100 40/80 GB o H100; para contexto corto, una RTX 4090 (24 GB) es suficiente para los pesos en BF16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para contexto moderado en BF16, y en tarjetas de 4-6 GB si se cuantiza (no confirmado).
- Opciones de despliegue: vLLM 0.24.0 (recomendado por el autor), servidores OpenAI-compatible, TGI (compatible con text-generation-inference segun tags); llama.cpp u Ollama no confirmados.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clairic-4b-clean | 4,02B | 262.144 | Extraccion JSON estructurada | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | ~4B | no disponible | Proposito general | no disponible | Hugging Face |
| Cloudflare/clairic | 27B | no disponible | Extraccion estructurada (profesor) | no disponible | Hugging Face |

La comparacion con el modelo base Qwen3-4B-Instruct-2507 es directa: clairic-4b-clean es un ajuste fino del mismo, por lo que comparte tamano y arquitectura pero difiere en especializacion y en la ventana de contexto configurada. Frente al profesor Cloudflare/clairic de 27B, clairic-4b-clean ofrece un tamano mucho menor (4B frente a 27B) a costa de capacidad, segun la propia model card que lo usa como fuente de destilacion. No se dispone de datos de rendimiento comparativo entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta entrenado para extraccion JSON contra esquema; su rendimiento en tareas generales de texto puede degradarse respecto al modelo base.
- Idioma: solo se declara soporte de ingles; el uso en castellano u otros idiomas no esta validado.
- Riesgo de alucinacion: como todo modelo generativo, puede producir campos JSON con valores inventados o no presentes en el documento; se recomienda validacion posterior contra el esquema y contra la fuente.
- Corpus de entrenamiento muy reducido (104 documentos), lo que puede limitar la generalizacion a dominios y formatos no representados.
- Sin datos de benchmarks publicados, por lo que no es posible verificar empiricamente su calidad frente a alternativas.
- Modelo con cero descargas y cero likes en Hugging Face en el momento de la consulta; madurez y soporte de la comunidad no verificables.
- La licencia Apache 2.0 permite uso comercial, pero la model card atribuye el copyright a "Alibaba Cloud / contributors", lo que conviene revisar si se integra en produccion.
- El contexto de 262.144 tokens es una configuracion declarada; el consumo de memoria KV con contextos muy largos puede ser prohibitivo en GPUs de consumo.
- No se confirman cuantizaciones publicadas (GGUF, AWQ, GPTQ) para este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Humanlearning/clairic-4b-clean
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/interfaze-ai/system-one-extraction
- Profesor Cloudflare/clairic: https://huggingface.co/Cloudflare/clairic
- Desafio Interfaze System One Extraction: https://interfaze.ai/challenges/system-1-extraction-challenge-blr-2026
