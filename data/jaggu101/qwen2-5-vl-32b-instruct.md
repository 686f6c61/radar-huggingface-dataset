# Jaggu101/Qwen2.5-VL-32B-Instruct

## Resumen

Qwen2.5-VL-32B-Instruct es un modelo multimodal de tipo vision-language (image-text-to-text) de 32.000 millones de parametros perteneciente a la familia Qwen2.5-VL, desarrollada por el equipo Qwen (Alibaba). El modelo combina un codificador visual ViT con un LLM Qwen2.5 y esta disenado para comprender imagenes, documentos, graficos y videos, ademas de generar texto, razonamiento, codigo y matematicas. La version 32B-Instruct ha sido reforzada mediante aprendizaje por refuerzo (RL) para mejorar sus capacidades matematicas y de resolucion de problemas.

El repositorio publicado bajo el identificador `Jaggu101/Qwen2.5-VL-32B-Instruct` es una copia o espejo del modelo oficial `Qwen/Qwen2.5-VL-32B-Instruct`, con licencia Apache 2.0 y pesos en formato safetensors. Su relevancia reside en que ofrece un equilibrio entre un modelo de 32B (desplegable en GPUs profesionales y, con cuantizacion, en consumer) y capacidades multimodales avanzadas: analisis de documentos, agente visual, localizacion de objetos con bounding boxes y comprension de videos de mas de una hora.

Los metadatos del Hub indican 33.452.718.336 parametros y un tamano de repositorio de 68,3 GB, coherente con pesos en precision bfloat16/float16. La model card oficial reporta la longitud de contexto del LLM subyacente Qwen2.5 (hasta 128K tokens), aunque el dato no aparece desglosado de forma explicita en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (ViT con window attention, SwiGLU y RMSNorm) + LLM Qwen2.5; mRoPE con alineacion temporal |
| Parametros totales | 33.452.718.336 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita en la informacion; el LLM Qwen2.5 subyacente soporta hasta 128K tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en (segun metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Qwen2.5-VL utiliza una arquitectura multimodal compuesta por un codificador visual ViT y un LLM Qwen2.5. El ViT incorpora window attention, SwiGLU y RMSNorm para alinear su estructura con la del LLM y acelerar tanto el entrenamiento como la inferencia. Para video, el modelo emplea resolucion dinamica extendida a la dimension temporal mediante muestreo dinamico de FPS y mRoPE actualizado con IDs y alineacion de tiempo absoluto, lo que permite comprender videos a distintas tasas de muestreo y localizar momentos concretos.

La model card indica que la version 32B-Instruct se ha reforzado con aprendizaje por refuerzo (RL) tras la formula original, mejorando matematicas, razonamiento logico y Q&A de conocimiento, ademas de ajustar el estilo de respuesta a preferencias humanas. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF/DPO de forma especifica. Los tags del repositorio incluyen referencias a dos articulos (arxiv:2309.00071 y arxiv:2502.13923).

## Capacidades

- Comprension visual de objetos, textos, graficos, iconos, layouts y diagramas dentro de imagenes.
- Comprension de videos de mas de una hora, con deteccion de eventos y localizacion de segmentos relevantes.
- Localizacion visual de objetos generando bounding boxes o puntos, con salida JSON estable para coordenadas y atributos.
- Generacion de salidas estructuradas para facturas, formularios, tablas y escaneos (util para finanzas y comercio).
- Razonamiento visual y matematico (MathVista, MathVision, MMMU) reforzado con RL.
- Capacidad agentica: uso de ordenador y telefono (computer use, phone use) con direccion dinamica de herramientas.
- Razonamiento de texto, matematicas y generacion de codigo (MMLU, MATH, MBPP, HumanEval).
- Capacidades multilingues limitadas segun metadatos (idioma declarado: en).

## Casos de uso

- Digitalizacion de facturas y formularios: el modelo genera salidas JSON estructuradas de escaneos, lo que facilita pipelines de extraccion en finanzas y comercio sin post-procesado complejo.
- Automatizacion de atencion al cliente con soporte visual: puede analizar capturas, fotos de productos o documentos aportados por el usuario y responder en conversaciones multi-turno.
- Agente visual de escritorio o movil: gracias a su capacidad agentica y de localizacion con bounding boxes, puede integrarse en flujos de computer use y phone use para automatizar tareas sobre interfaces graficas.
- Analisis de documentos extensos (DocVQA 94.8, InfoVQA 83.4): util para revisar contratos, informes o papers escaneados y extraer informacion estructurada.
- Revision de videos largos: el soporte de videos de mas de una hora y la localizacion temporal permiten resumir grabaciones, detectar eventos o buscar momentos concretos (CharadesSTA 54.2, LVBench 49.0).
- Generacion de codigo en produccion: con HumanEval 91.5 y MBPP 84.0, es adecuado para asistencia de codigo y pipelines de CI/CD que requieran razonamiento sobre capturas o diagramas.
- Tutoria matematica con imagenes: MathVista 74.7 y MathVision 40.0 permiten resolver problemas matematicos presentados como imagen o grafico.

## Benchmarks y rendimiento

### Vision

| Dataset | Qwen2.5-VL-72B | Qwen2-VL-72B | Qwen2.5-VL-32B |
|---|---|---|---|
| MMMU | 70.2 | 64.5 | 70 |
| MMMU Pro | 51.1 | 46.2 | 49.5 |
| MMStar | 70.8 | 68.3 | 69.5 |
| MathVista | 74.8 | 70.5 | 74.7 |
| MathVision | 38.1 | 25.9 | 40.0 |
| OCRBenchV2 | 61.5/63.7 | 47.8/46.1 | 57.2/59.1 |
| CC-OCR | 79.8 | 68.7 | 77.1 |
| DocVQA | 96.4 | 96.5 | 94.8 |
| InfoVQA | 87.3 | 84.5 | 83.4 |
| LVBench | 47.3 | - | 49.00 |
| CharadesSTA | 50.9 | - | 54.2 |
| VideoMME | 73.3/79.1 | 71.2/77.8 | 70.5/77.9 |
| MMBench-Video | 2.02 | 1.7 | 1.93 |
| AITZ | 83.2 | - | 83.1 |
| Android Control | 67.4/93.7 | 66.4/84.4 | 69.6/93.3 |
| ScreenSpot | 87.1 | - | 88.5 |
| ScreenSpot Pro | 43.6 | - | 39.4 |
| AndroidWorld | 35 | - | 22.0 |
| OSWorld | 8.83 | - | 5.92 |

### Texto

| Modelo | MMLU | MMLU-PRO | MATH | GPQA-diamond | MBPP | HumanEval |
|---|---|---|---|---|---|---|
| Qwen2.5-VL-32B | 78.4 | 68.8 | 82.2 | 46.0 | 84.0 | 91.5 |
| Mistral-Small-3.1-24B | 80.6 | 66.8 | 69.3 | 46.0 | 74.7 | 88.4 |
| Gemma3-27B-IT | 76.9 | 67.5 | 89 | 42.4 | 74.4 | 87.8 |
| GPT-4o-Mini | 82.0 | 61.7 | 70.2 | 39.4 | 84.8 | 87.2 |
| Claude-3.5-Haiku | 77.6 | 65.0 | 69.2 | 41.6 | 85.6 | 88.1 |

## Requisitos de hardware

- VRAM estimada: con 33.452.718.336 parametros, en bfloat16/float16 los pesos ocupan aproximadamente 67 GB, por lo que la inferencia sin cuantizacion requiere GPUs con 80 GB (o reparto multi-GPU).
- GPUs recomendadas: A100 80GB, H100 80GB para precision completa; con cuantizacion a 8 bits o 4 bits puede reducirse el requisito a rangos de 17-34 GB.
- Cabe en consumer GPU: con cuantizacion agresiva (4 bits) puede intentarse en GPUs de 24 GB como la RTX 4090, aunque los requisitos reales no estan documentados en la informacion proporcionada; la cuantizacion no aparece indicada como tipo soportado en el repo.
- Opciones de despliegue: Hugging Face Transformers (se recomienda instalar desde el codigo fuente por el `KeyError: 'qwen2_5_vl'`), accelerate; los tags indican compatibilidad con text-generation-inference y endpoints_compatible. Otras opciones (vLLM, llama.cpp, Ollama) no estan confirmadas para esta version en la informacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Licencia | MMMU | MATH | HumanEval | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Qwen2.5-VL-32B-Instruct | 33.452.718.336 | Multimodal VL+LLM | Apache 2.0 | 70 | 82.2 | 91.5 | Hugging Face / ModelScope |
| Qwen2-VL-72B-Instruct | 72B | Multimodal VL | Apache 2.0 (segun tag del repo oficial) | 64.5 | no disponible | no disponible | Hugging Face / ModelScope |
| Mistral-Small-3.1-24B | 24B | Multimodal | no disponible | no disponible | 69.3 | 88.4 | no disponible |
| Gemma3-27B-IT | 27B | Multimodal | no disponible | no disponible | 89 | 87.8 | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada; cabe esperar sesgos propios de modelos entrenados mayoritariamente en ingles.
- Riesgo de alucinacion: como todo modelo generativo de 32B, puede producir contenido incorrecto, especialmente en tareas de Q&A conocimiento y OCR con imagenes de baja calidad.
- Idiomas: los metadatos declaran solo `en`; el rendimiento multilingue (incluido castellano) no esta garantizado.
- Localizacion temporal y agentica: aunque el soporte de video/agente es destacable, los resultados en tareas como OSWorld (5.92) y AndroidWorld (22.0) son bajos, lo que limita su uso en automatizacion visual real de fondo.
- Originalidad del repositorio: el repo `Jaggu101/Qwen2.5-VL-32B-Instruct` tiene 0 descargas y 0 likes y parece un espejo del modelo oficial; se recomienda usar el repositorio oficial de Qwen para produccion.
- Licencia: Apache 2.0 permite uso comercial, con las obligaciones habituales de atribucion y aviso de cambios.
- Requisitos de infraestructura: 68,3 GB de repo y ~67 GB de pesos en fp16 implican costes de almacenamiento y memoria elevados.

## Enlaces

- Hugging Face (copia): https://huggingface.co/Jaggu101/Qwen2.5-VL-32B-Instruct
- Hugging Face (oficial): https://huggingface.co/Qwen/Qwen2.5-VL-32B-Instruct
- ModelScope (oficial): https://modelscope.cn/models/qwen/Qwen2.5-VL-32B-Instruct
- Blog de Qwen: https://qwenlm.github.io/blog/qwen2.5-vl/
- Repositorio GitHub: https://github.com/QwenLM/Qwen2.5-VL
- Chat de Qwen: https://chat.qwenlm.ai/
- Articulos citados: arxiv:2309.00071 y arxiv:2502.13923
