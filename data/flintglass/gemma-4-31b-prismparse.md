# flintglass/Gemma-4-31B-PrismParse

## Resumen

Flintglass Gemma-4-31B-PrismParse es un modelo de vision-lenguaje (VLM) especializado en OCR de documentos y extraccion de datos estructurados, desarrollado por Flintglass Labs. Parte del modelo base google/gemma-4-31b-it, un transformer multimodal nativo de Google con 31.273.086.512 parametros, y se distribuye bajo licencia Apache-2.0. El modelo resuelve el problema de convertir imagenes de documentos reales (facturas, tickets, tablas, formulas matematicas) en texto o JSON estructurado con alta fidelidad, una tarea donde los modelos generalistas suelen fallar en la serializacion de campos.

La relevancia del modelo reside en su ajuste fino especifico: mediante LoRA SFT en BF16 sobre 16.000 imagenes de documentos, consigue un salto de +35,23 puntos en la media macro de cinco benchmarks de OCR respecto al modelo base, con mejoras especialmente drasticas en extraccion de recibos (CORD-v2, +86,87 puntos) y facturas estructuradas (+69,02 puntos). Esto lo posiciona como una alternativa practica para pipelines de automatizacion documental que requieren salida JSON estricta.

El modelo mantiene las capacidades multimodales del Gemma-4 original (procesamiento de imagen y texto) y se ofrece tambien en formato GGUF cuantizado con un proyector de vision (`mmproj`) para despliegue en llama.cpp. No se han publicado datos sobre la longitud de contexto ni sobre el numero de tokens de entrenamiento del modelo base en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) derivado de google/gemma-4-31b-it; clase `Gemma4ForConditionalGeneration` |
| Parametros totales | 31.273.086.512 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M (18 GB), Q5_K_M (21 GB); BF16 para transformers |
| Idiomas soportados | en, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers), GGUF (llama.cpp) con `mmproj` de 1,2 GB |

## Arquitectura y entrenamiento

El modelo es un VLM nativo construido sobre google/gemma-4-31b-it, que combina un codificador de vision con un decoder de lenguaje en una arquitectura transformer multimodal. El ajuste se realizo mediante LoRA SFT en precision completa BF16 con DDP (r=32, alpha=64, learning rate 4e-5), sin saltos por NaN, y los adaptadores se fusionaron limpiamente en el modelo nativo `Gemma4ForConditionalGeneration`, preservando los configurados exactos del codificador de vision y del procesador originales.

El dataset de entrenamiento consta de 16.000 imagenes de documentos con fuga cero respecto al conjunto de evaluacion, orientadas a parsing comercial seguro: recibos, facturas, tablas HTML, matematicas LaTeX y DocVQA. No se especifica el numero total de tokens de entrenamiento ni si hubo fases de RLHF o DPO adicionales. La innovacion principal es la especializacion en serializacion estructurada (JSON estricto) y en la preservacion de la configuracion multimodal del modelo base, lo que permite mantener las capacidades generales del Gemma-4 mientras se mejora drasticamente la extraccion documental.

## Capacidades

- Generacion de texto y razonamiento multimodal sobre imagenes de documentos.
- OCR de documentos: extraccion de texto de recibos, facturas, tablas y formulas matematicas.
- Parsing estructurado: conversion de imagenes de documentos a JSON estricto con campos definidos (line items, subtotal, impuestos, total).
- Extraccion de tablas complejas a HTML (PubTabNet).
- Reconocimiento de matematicas impresas y manuscritas a LaTeX.
- Document visual question answering (DocVQA).
- Soporte de conversacion multi-turno mediante plantilla de chat (`apply_chat_template`).
- Capacidades multilingues segun la etiqueta `multilingual` del modelo base.
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Automatizacion de cuentas por pagar: el modelo procesa imagenes de facturas y devuelve JSON con line items, subtotal, impuestos y total, lo que permite integrar los datos directamente en un ERP sin intervencion manual. Su Field F1 de 70,98% en facturas estructuradas lo hace adecuado para este flujo.
- Digitalizacion de tickets de gastos: con un Field F1 de 88,16% en CORD-v2, el modelo extrae campos de recibos de compra para sistemas de reembolso o contabilidad automatizada.
- Extraccion de tablas de informes: convierte tablas complejas de PDFs e imagenes a HTML estructurado (Cell F1 de 89,09% en PubTabNet), util para migrar documentos escaneados a bases de datos.
- Conversion de formulas matematicas a LaTeX: con un 92,95% de similitud de edicion normalizada, sirve para digitalizar apuntes, papers y libros tecnicos con notacion matematica.
- Sistemas de RAG documental: el modelo puede responder preguntas sobre documentos escaneados (DocVQA, ANLS 94,78%) y alimentar indices vectoriales con texto extraido y estructurado.
- Verificacion de documentos en onboarding: extraccion de datos de identificadores, contratos o formularios escaneados para validacion automatizada en procesos KYC.
- Procesamiento por lotes en pipelines de CI/CD: al disponer de GGUF Q4_K_M de 18 GB y `mmproj` de 1,2 GB, puede desplegarse en llama.cpp para tareas de extraccion en servidores con GPU consumer o en entornos sin acceso a APIs externas.

## Benchmarks y rendimiento

Resultados verificados en BF16, temperature=0, mismos prompts y scripts deterministas, sobre 2.244 imagenes de documentos reales:

| Benchmark | Metrica | Imagenes | Base (google/gemma-4-31b-it) | PrismParse | Delta |
|---|---|---:|---:|---:|---:|
| Media macro (5 benchmarks) | Macro Primary | 2.244 | 51,96% | 87,19% | +35,23 pts |
| DocVQA | ANLS | 1.000 | 91,23% (6,7 tok) | 94,78% (6,0 tok) | +3,55 pts |
| LaTeX-OCR | Norm. Edit Sim | 568 | 79,55% | 92,95% | +13,40 pts |
| PubTabNet | Cell F1 | 500 | 85,78% | 89,09% | +3,31 pts |
| CORD-v2 | Field F1 | 100 | 1,29% | 88,16% | +86,87 pts |
| Invoices | Field F1 | 76 | 1,96% | 70,98% | +69,02 pts |

Comparativa dentro de la familia PrismParse:

| Modelo | Tamano Q4_K_M | Macro 5-Bench | DocVQA | LaTeX-OCR | PubTabNet | CORD-v2 | Invoices |
|---|---:|---:|---:|---:|---:|---:|---:|
| Gemma-4-E4B-PrismParse | 5,0 GB | 82,30% | 88,08% | 87,32% | 85,75% | 81,29% | 69,07% |
| Gemma-4-26B-A4B-PrismParse | 16 GB (4B act.) | 84,35% | 93,25% | 91,77% | 87,85% | 81,54% | 67,34% |
| Gemma-4-31B-PrismParse | 18 GB | 87,19% | 94,78% | 92,95% | 89,09% | 88,16% | 70,98% |

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 62,6 GB (tamano del repo en safetensors), por lo que requiere GPU de 80 GB (A100, H100) o multiples GPUs con `device_map="auto"`.
- VRAM en GGUF Q4_K_M: 18 GB de pesos mas el `mmproj` de 1,2 GB; cabe en GPUs consumer de 24 GB como RTX 4090 o RTX 3090.
- VRAM en GGUF Q5_K_M: 21 GB de pesos mas `mmproj`; ajustado en 24 GB, holgado en 32 GB o superiores.
- GPUs recomendadas: A100 80 GB o H100 para BF16; RTX 4090, RTX 3090 o RTX 5090 para cuantizaciones GGUF.
- Opciones de despliegue: transformers (`AutoModelForImageTextToText`), llama.cpp con `mmproj`, y presumiblemente Ollama o vLLM (no confirmado en la informacion disponible).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro OCR | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Gemma-4-31B-PrismParse | 31,27B | no disponible | 87,19% | Apache-2.0 | HF + GGUF |
| Gemma-4-26B-A4B-PrismParse | 26B (4B act.) | no disponible | 84,35% | Apache-2.0 | HF + GGUF |
| Gemma-4-E4B-PrismParse | no disponible | no disponible | 82,30% | Apache-2.0 | HF + GGUF |
| google/gemma-4-31b-it (base) | 31,27B | no disponible | 51,96% | Apache-2.0 | HF |

La comparativa se limita a la propia familia PrismParse y al modelo base, ya que no se dispone de datos de benchmarks de otros modelos de OCR documental en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en documentos; su rendimiento en tareas generales de vision o conversacion puede diferir del Gemma-4 base, aunque no se documenta degradacion.
- Riesgo de alucinacion en la extraccion de campos: los benchmarks muestran Field F1 de 70,98% en facturas, lo que implica que aproximadamente un 29% de los campos pueden ser incorrectos en ese dominio; se recomienda validacion posterior.
- Los resultados se han medido con prompts y scripts deterministas concretos; el rendimiento puede variar con otros prompts o resoluciones de imagen.
- La longitud de contexto no esta documentada, lo que limita la planificacion para documentos muy extensos o conversaciones largas.
- Idioma: aunque se etiqueta como multilingue, los benchmarks y el entrenamiento estan orientados al ingles; el rendimiento en castellano no esta verificado.
- Licencia Apache-2.0 permite uso comercial, pero se debe verificar la licencia del modelo base google/gemma-4-31b-it y sus terminos de uso.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que carece de validacion independiente de la comunidad.
- El repo ocupa 62,6 GB, lo que exige almacenamiento considerable para el despliegue en BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-31B-PrismParse
- GGUF verificado: https://huggingface.co/flintglass/Gemma-4-31B-PrismParse-GGUF
- Coleccion Flintglass Prism Open-Source Agent & RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/google/gemma-4-31b-it
- Gemma-4-E4B-PrismParse: https://huggingface.co/flintglass/Gemma-4-E4B-PrismParse
- Gemma-4-26B-A4B-PrismParse: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismParse
