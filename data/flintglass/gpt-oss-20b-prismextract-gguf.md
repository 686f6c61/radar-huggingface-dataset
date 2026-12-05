# flintglass/GPT-OSS-20B-PrismExtract-GGUF

## Resumen

GPT-OSS-20B-PrismExtract es un ajuste fino del modelo GPT-OSS-20B de OpenAI, desarrollado por Flintglass Labs y especializado en extracción de datos estructurados mediante JSON Schema. El modelo parte de una arquitectura MoE (mezcla de expertos) con 20.914.757.184 parámetros totales y aproximadamente 3.600 millones de parámetros activos por token, lo que le permite mantener un coste de inferencia propio de un modelo de ~3,6B pese a su tamaño total.

La propuesta del modelo es resolver el problema de la extracción fiable de información desde texto libre hacia esquemas JSON estrictos, un caso de uso habitual en pipelines de datos, ETL y automatización de procesos. Según la model card, alcanza un 94,33% de exact match en validación y entre 96,14% y 96,54% en esquemas no vistos (out-of-distribution), además de un 100% en invariantes de JSON Schema y matemáticas, superando según el autor a GPT-OSS-120B y DeepSeek-V3.2 en esta tarea.

Esta ficha corresponde al repositorio de cuantizaciones GGUF, publicado bajo licencia Apache-2.0, con dos variantes (Q4_K_M y Q5_K_M) verificadas con llama.cpp y compatibles con Ollama y LM Studio. El modelo está orientado a inglés y a entornos de producción donde el cumplimiento estricto de esquemas es crítico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), base GPT-OSS-20B |
| Parametros totales | 20.914.757.184 (~20,9B) |
| Parametros activos | ~3,6B por token (MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de llama-server usa `-c 16384`) |
| Tipos de cuantizacion | Q4_K_M y Q5_K_M (GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (convertidos desde pesos BF16 fusionados) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura GPT-OSS-20B, un transformer con mezcla de expertos (MoE) de aproximadamente 20,9B parámetros totales y unos 3,6B activos por token. Esta configuración reduce el coste computacional de la inferencia respecto a un modelo denso del mismo tamaño total, manteniendo una capacidad de representación elevada. Sobre esta base, Flintglass Labs ha realizado un ajuste fino específico para extracción estructurada (PrismExtract), partiendo de pesos fusionados en BF16 y generando posteriormente las cuantizaciones GGUF con llama.cpp.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El foco del ajuste es la conformidad con JSON Schema: el modelo está optimizado para producir salidas que respeten restricciones de esquema y satisfagan invariantes matemáticas y estructurales. Las cuantizaciones publicadas fueron verificadas en vivo mediante `llama-cli`, lo que aporta cierta garantía de que los pesos cuantizados funcionan correctamente.

## Capacidades

- Extraccion de datos estructurados: genera JSON que cumple un JSON Schema proporcionado, con validacion estricta de tipos, campos requeridos y restricciones.
- Conformidad con esquemas no vistos: segun la model card, mantiene un exact match de 96,14%-96,54% en esquemas out-of-distribution.
- Invariantes de JSON Schema: alcanza el 100% en las pruebas de invariantes estructurales y matematicas reportadas.
- Generacion de texto conversacional: el pipeline es text-generation y el repositorio esta etiquetado como conversacional.
- Integracion con herramientas de inferencia local: soporta llama.cpp, Ollama y LM Studio mediante formato GGUF.
- Compatibilidad con endpoints: etiquetado como `endpoints_compatible`.
- Capacidades multilingues: limitadas al ingles segun los metadatos del repositorio.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling explicito ni modo de razonamiento extendido.

## Casos de uso

- Extraccion de entidades en pipelines ETL: el modelo recibe texto no estructurado (correos, contratos, tickets) y un JSON Schema, y devuelve un objeto JSON validado que puede insertarse directamente en una base de datos sin post-procesado manual.
- Enriquecimiento de registros CRM: a partir de notas libres de comerciales, se extraen campos estructurados (empresa, cargo, importe, fecha) conforme a un esquema fijo, reduciendo errores de parseo frente a modelos generativos genéricos.
- Procesamiento de documentos financieros: conversion de extractos o facturas en texto a estructuras JSON con campos tipados, aprovechando la conformidad estricta con el esquema para alimentar sistemas de contabilidad.
- Automatizacion de ingestion de datos en APIs: el modelo actua como capa de normalizacion que transforma entradas heterogeneas en payloads JSON que cumplen el contrato de una API interna.
- Extraccion de metadatos para busqueda y catalogacion: generacion de objetos JSON con titulo, autor, fecha y etiquetas a partir de documentos, para indexacion posterior.
- Validacion de formularios asistida: dado un formulario en texto libre, el modelo produce la representacion JSON conforme al esquema del formulario, facilitando la validacion automatica y la deteccion de campos incompletos.
- Despliegue en entornos con recursos limitados: al ser un MoE de 3,6B activos cuantizado a Q4_K_M (~15 GB), puede ejecutarse en una GPU de 16-24 GB o en equipos con memoria unificada, lo que permite procesar extracciones en local sin depender de APIs externas.

## Benchmarks y rendimiento

Resultados reportados en la model card del autor (no verificados de forma independiente):

| Benchmark | Resultado | Variacion |
|---|---|---|
| Validacion exact match (Val EM) | 94,33% | +2,66 |
| Esquema no visto OOD EM | 96,14% | +0,90 |
| Esquema no visto OOD EM (segunda metrica) | 96,54% | +0,90 |
| Invariantes JSON Schema y matematicas | 100,0% | No disponible |

El autor afirma que estos resultados superan a GPT-OSS-120B y DeepSeek-V3.2 en la tarea de extraccion estructurada. No se han publicado en la informacion disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: ~15 GB para Q4_K_M y ~16 GB para Q5_K_M.
- GPU recomendadas: 16-24 GB de VRAM para Q4_K_M (por ejemplo, RTX 4090, A10, L4); 24-32 GB para Q5_K_M (A100 40GB, RTX 3090/4090 con 24 GB, L40S).
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas para Q4_K_M; en equipos con memoria unificada (Apple Silicon, APUs) tambien es viable.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama, LM Studio; el ejemplo del autor usa `llama-server -hf ... -c 16384 -ngl 99 --port 8080`.
- Latencia y throughput: no disponibles en la informacion proporcionada; al tener ~3,6B parametros activos, el coste por token es inferior al de un modelo denso de 20B.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| GPT-OSS-20B-PrismExtract (este) | ~20,9B | ~3,6B | No disponible | Apache-2.0 | Extraccion JSON Schema |
| GPT-OSS-120B | ~120B | No disponible | No disponible | No disponible | Modelo generalista base |
| DeepSeek-V3.2 | No disponible | No disponible | No disponible | No disponible | Modelo generalista |

Segun el autor, PrismExtract supera a GPT-OSS-120B y DeepSeek-V3.2 en las metricas de extraccion estructurada reportadas (Val EM 94,33% y OOD EM 96,14%-96,54%), pese a tener un tamaño total mucho menor. No se dispone de datos de contexto ni de otros benchmarks para una comparacion completa.

## Limitaciones y advertencias

- Idioma: el modelo esta entrenado y etiquetado unicamente para ingles; su rendimiento en castellano u otros idiomas no esta documentado.
- Especializacion estrecha: el ajuste esta orientado a extraccion JSON Schema; su comportamiento en tareas generativas abiertas puede degradarse respecto al modelo base.
- Riesgo de alucinacion: aunque el modelo respeta invariantes de esquema, puede rellenar campos con valores plausibles pero incorrectos cuando el texto de entrada no contiene la informacion.
- Resultados no verificados: las metricas de la model card proceden del autor y no se han validado de forma independiente.
- Longitud de contexto: no se especifica en la informacion disponible; el ejemplo de despliegue usa 16.384 tokens, por lo que contextos mayores deben validarse empiricamente.
- Cuantizacion: Q4_K_M puede introducir perdida de precision frente a BF16; para maxima fidelidad se recomienda Q5_K_M o los pesos originales.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base GPT-OSS-20B de OpenAI por si imponen restricciones adicionales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de adopcion ni de validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/GPT-OSS-20B-PrismExtract-GGUF
- Modelo base (PrismExtract): https://huggingface.co/flintglass/GPT-OSS-20B-PrismExtract
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
