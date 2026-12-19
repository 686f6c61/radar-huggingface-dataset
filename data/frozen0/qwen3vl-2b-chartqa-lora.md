# frozen0/qwen3vl-2b-chartqa-lora

## Resumen

`frozen0/qwen3vl-2b-chartqa-lora` es un adaptador LoRA sobre el modelo multimodal `Qwen/Qwen3-VL-2B-Instruct` de Qwen (Alibaba), especializado en convertir imagenes de graficos en tablas de datos estructuradas y en responder preguntas sobre esos graficos. Lo publica el usuario frozen0 y forma parte del proyecto "Charts for blind readers", una herramienta que extrae graficos de documentos PDF y genera informes accesibles (tablas HTML y resumenes en estilo locucion) para lectores de pantalla.

El adaptador no modifica el modelo base: anade 17,4 millones de parametros entrenables sobre las proyecciones q/k/v/o/gate/up/down del bloque de lenguaje, manteniendo congelado el tower de vision. El resultado principal es una mejora sustancial en la tarea de chart-to-table (RMS-F1 de 64,8 a 89,5 sobre 300 graficos del test de ChartQA), sin mejora significativa en razonamiento sobre preguntas (79,3 a 79,9 de accuracy relajada sobre 2.500 preguntas).

Es relevante porque demuestra que un ajuste LoRA barato (3,9 horas en una A10G, unos 5 dolares) sobre un modelo de 2B parametros puede resolver una tarea concreta de accesibilidad con calidad utilizable, y porque publica todos los resultados, predicciones y configuracion de entrenamiento de forma reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen3-VL-2B-Instruct; transformer multimodal con tower de vision congelado |
| Parametros totales | 17,4 M parametros entrenables en el adaptador (el modelo base Qwen3-VL-2B-Instruct no se incluye en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | GPL-3.0 (el modelo base es Apache-2.0) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA; tamano del repo 0,1 GB) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-VL-2B-Instruct`, un modelo vision-language de 2.000 millones de parametros. La configuracion LoRA usa r = 16, alpha = 32 y dropout 0,05 sobre las proyecciones q/k/v/o/gate/up/down exclusivamente del modelo de lenguaje; el tower de vision permanece congelado. La perdida se calcula solo sobre los tokens de respuesta (prompt e imagen enmascarados).

El entrenamiento uso 23.999 ejemplos del split de entrenamiento de ChartQA: 12.000 ejemplos de chart-to-table y 12.000 preguntas muestreadas con semilla 0 (se descarto un ejemplo vacio). El checkpoint se selecciono sobre 200 ejemplos de validacion (val loss de 0,156 a 0,147). Se entreno con AdamW, learning rate 1e-4, schedule coseno, 3% de warmup, bf16, batch 1 con acumulacion de 16, una epoca (1.500 pasos) y semilla 0. El coste fue de aproximadamente 3,9 horas en una NVIDIA A10G (Modal), unos 5 dolares. El uso recomendado es con los mismos prompts de entrenamiento (`table_prompt()` y `qa_prompt()`) y decodificacion greedy.

## Capacidades

- Conversion de imagenes de graficos a tablas de datos (chart-to-table), con RMS-F1 de 89,5 en el test de ChartQA.
- Respuesta a preguntas sobre graficos (chart QA) con accuracy relajada de 79,9, practicamente identica al modelo base sin adaptador.
- Generacion de resumenes en estilo locucion sobre el contenido del grafico, heredada del modelo base.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Integracion con el CLI del proyecto `chartreader` para procesar PDFs completos y generar informes HTML accesibles.
- No se documenta soporte de tool calling, agentes o modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Accesibilidad para lectores de pantalla: el adaptador convierte graficos extraidos de PDFs en tablas HTML que los lectores de pantalla pueden recorrer, y el proyecto genera ademas resumenes hablados. Es el caso de uso principal para el que fue entrenado.
- Extraccion de datos de informes financieros o de mercado: dado que ChartQA incluye graficos de Statista y Pew, el adaptador puede recuperar series numericas de graficos de informes en formato tabular para su posterior analisis.
- Digitalizacion de graficos en articulos cientificos o prensa: conversion de figuras a tablas editables para reutilizar los datos en hojas de calculo o bases de datos.
- Automatizacion de auditoria documental: procesamiento por lotes de PDFs con el CLI `chartreader` para extraer todos los graficos de un documento y volcarlos a un informe HTML.
- Generacion de descripciones alternativas para contenido editorial: combinando la tabla extraida con el resumen del modelo base para producir texto alternativo de figuras en webs o publicaciones.
- Prototipado rapido de pipelines de vision-lenguaje: al ser un adaptador LoRA de 0,1 GB, permite evaluar el comportamiento de Qwen3-VL-2B en tareas de lectura de graficos sin reentrenar el modelo completo.

## Benchmarks y rendimiento

Resultados sobre el test de ChartQA, con los mismos prompts, semillas e identificadores que la linea base zero-shot:

| Metrica | Zero-shot | Adaptador | Delta |
|---|---:|---:|---:|
| Chart-to-table RMS-F1 (metrica DePlot), 300 graficos | 64,8 | 89,5 | +24,7 (IC bootstrap 95%: +20,2 a +29,1) |
| Chart-to-table F1 ignorando "%" | 70,1 | 89,7 | +19,6 |
| Question answering, accuracy relajada, 2.500 preguntas | 79,3 | 79,9 | +0,6 (no significativo, McNemar z = 1,17) |

Los graficos con puntuacion de tabla 0 cayeron de 68 a 4. El autor senala explicitamente que la mejora se concentra en la lectura de tablas y no en el razonamiento sobre preguntas.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 0,1 GB; el modelo base Qwen3-VL-2B-Instruct en bf16 requiere aproximadamente 4-5 GB de VRAM, y menos con cuantizacion de 8 o 4 bits (estimacion orientativa, no publicada en la informacion disponible).
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA A10G; para inferencia son suficientes GPUs consumer con 8 GB o mas.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 12 GB, RTX 4070 o RTX 4090, dependiendo de la cuantizacion del modelo base.
- Opciones de despliegue: PEFT + Transformers (carga documentada en la model card con `AutoModelForImageTextToText` y `PeftModel`), o el CLI `chartreader`. No se documentan integraciones con vLLM, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El autor recomienda decodificacion greedy con los prompts de entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento chart-to-table | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| frozen0/qwen3vl-2b-chartqa-lora | Adaptador de 17,4 M sobre base de 2B | No disponible | RMS-F1 89,5 en ChartQA | GPL-3.0 | Hugging Face |
| Qwen/Qwen3-VL-2B-Instruct (base) | 2B | No disponible | RMS-F1 64,8 en ChartQA | Apache-2.0 | Hugging Face |
| Modelos de chart-to-table especializados tipo DePlot | No disponible | No disponible | Referencia de la metrica RMS-F1 | No disponible | No disponible |

La comparativa mas directa es frente al propio modelo base: el adaptador mejora el RMS-F1 en 24,7 puntos sin degradar el QA. No se dispone de datos de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Las tablas generadas siguen el estilo de ChartQA: la primera columna suele titularse "Characteristic", las filas pueden aparecer ordenadas de mas reciente a mas antigua y el simbolo "%" se coloca en la cabecera de la columna en lugar de en las celdas.
- El adaptador solo se entreno con graficos de ChartQA (mayoritariamente Statista y Pew); otros estilos de grafico no han sido probados.
- Los resumentes generados por el modelo base con el adaptador pueden describir tendencias de forma incorrecta; el autor advierte de que no deben usarse para tomar decisiones sin verificar la fuente.
- La mejora en question answering no es estadisticamente significativa: el adaptador lee tablas mejor, pero no razona mejor.
- Solo soporta ingles.
- La licencia GPL-3.0 (heredada de los datos de entrenamiento de ChartQA) es restrictiva para uso comercial o integracion en productos propietarios; el modelo base es Apache-2.0.
- Riesgo de alucinacion en la extraccion de valores numericos de graficos no vistos durante el entrenamiento, dado el dominio limitado del dataset.
- El adaptador no es un modelo autonomo: requiere descargar y cargar el modelo base Qwen3-VL-2B-Instruct.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/frozen0/qwen3vl-2b-chartqa-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Repositorio del proyecto "Charts for blind readers": https://github.com/MohamedAmineBayar1/charts-for-blind-readers
- Resultados y predicciones: https://github.com/MohamedAmineBayar1/charts-for-blind-readers/tree/main/results
- Dataset ChartQA (HuggingFaceM4): https://huggingface.co/datasets/HuggingFaceM4/ChartQA
- Dataset ChartQA (ahmed-masry): https://huggingface.co/datasets/ahmed-masry/ChartQA
