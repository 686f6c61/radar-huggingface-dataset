# askthesultans/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de arquitectura MoE (Mixture of Experts) desarrollado por Qwen (Alibaba) y publicado bajo licencia Apache-2.0. Este repositorio concreto, `askthesultans/Qwen4-35B-A3B-GGUF`, no contiene el modelo original sino dos cuantizaciones GGUF (Q8_0 y Q4_K_M) generadas por un tercero (Sam Sultan) a partir de los pesos oficiales en BF16, con verificacion de perdida de calidad y notas de despliegue en GPUs AMD bajo ROCm. Es, por tanto, una distribucion de conveniencia para usuarios de `llama.cpp`.

El nombre comercial sugiere 35B de parametros totales con 3B activos por token, pero el recuento real de parametros en los safetensors del modelo base asciende a 56.376.690.560 (unos 56,4B), dato que conviene tener en cuenta al planificar VRAM y almacenamiento. El repositorio ocupa 96,1 GB e incluye unicamente el modelo de lenguaje: no se distribuyen el codificador de vision (`mmproj`) ni los pesos de prediccion multi-token (`MTP`).

La relevancia de esta ficha radica en que documenta una ruta practica para ejecutar un MoE de gran tamano en hardware de consumo profesional (2x Radeon AI PRO R9700 de 32 GB) y en que aporta mediciones reproducibles de perplejidad y divergencia KL frente a una referencia en CPU, algo poco habitual en repositorios de cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (identificador GGUF `qwen4exp`, soporte `qwen4_moe` en llama.cpp); incluye metadatos `attention.indexer`, `ple` (Per-Layer Embeddings) y `hyper_connection` |
| Parametros totales | 56.376.690.560 (segun safetensors del modelo base); la nomenclatura comercial indica 35B |
| Parametros activos | 3B (segun nomenclatura A3B; no verificado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (60,0 GB / 55,9 GiB) y Q4_K_M (36,1 GB / 33,6 GiB); conversion intermedia BF16 (112,8 GiB, no subida) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (912 tensores en la conversion BF16); plantilla de chat incluida sin modificar del modelo upstream |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) cuya implementacion en `llama.cpp` se identifica como `qwen4exp` / `qwen4_moe`. Los metadatos del GGUF revelan tres componentes estructurales destacables: un `attention.indexer` (mecanismo de indexado de atencion, presumiblemente para atencion dispersa o eficiente), tablas `ple` (Per-Layer Embeddings, embeddings por capa con una tabla n-gram de gran tamano) y `hyper_connection` (conexiones residuales o de salto hiperbolicas o de tipo hyper-connections). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO.

El proceso de cuantizacion documentado es transparente y minimalista: conversion directa de los safetensors BF16 oficiales mediante `convert_hf_to_gguf.py`, seguida de `llama-quantize` a Q8_0 y Q4_K_M sin matriz de importancia (imatrix) ni otras modificaciones de pesos. La verificacion se realizo en 2x AMD Radeon AI PRO R9700 (gfx1201, ROCm 7.2.1) con `-ngl 99 -sm layer -fa on`. Un detalle tecnico relevante es que la tabla `ple` se mantiene mapeada en disco bajo el modo `--lazy-mode auto` de llama.cpp, lo que reduce la presion sobre VRAM y permite que ambas cuantizaciones quepan en 64 GB de VRAM total.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla de chat upstream intacta.
- Razonamiento y respuesta multi-turno (el tag `conversational` aparece en el repositorio).
- Capacidades de vision: no disponibles en este repositorio (el `mmproj` no se incluye); estarian presentes en el modelo base.
- Prediccion multi-token (MTP): no incluida en esta distribucion.
- Tool calling / function calling: no confirmado en la informacion disponible; depende del modelo base.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking: no confirmado en la informacion disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo AMD: el repositorio esta verificado en ROCm 7.2.1 sobre RDNA4, por lo que es adecuado para equipos con 2x Radeon AI PRO R9700 (64 GB) o una unica GPU de 48-64 GB, usando `llama.cpp` con `-ngl 99 -sm layer -fa on`.
- Prototipado de asistentes conversacionales: la plantilla de chat upstream y el tag `conversational` permiten montar un chatbot multi-turno con llama.cpp u Ollama (siempre que la build soporte `qwen4exp`).
- Evaluacion de calidad de cuantizaciones: los datos de perplejidad y KLD publicados permiten decidir entre Q8_0 (perdida despreciable) y Q4_K_M (+1,75% de perplejidad) segun el presupuesto de VRAM.
- Investigacion sobre arquitecturas MoE con atencion indexada: los metadatos `attention.indexer`, `ple` y `hyper_connection` hacen de este GGUF un objeto de estudio util para analizar el comportamiento de dichos componentes bajo cuantizacion.
- Servicio de inferencia en entornos con VRAM limitada: Q4_K_M (36,1 GB) cabe en 2x 24 GB o una GPU de 48 GB, lo que permite servir el modelo en nodos de gama media-alta.
- Auditoria de seguridad de artefactos GGUF: el repositorio documenta el escaneo con GGUF Radar 0.1.8 (resultado CLEAN) y los hashes sha256, un flujo replicable para pipelines de validacion de modelos descargados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Si se aportan metricas de perplejidad y divergencia KL:

| Medicion | Q8_0 | Q4_K_M |
|---|---|---|
| Perplejidad wikitext-2 (ctx 2048, 144 chunks) | 6,6110 ± 0,0442 | 6,7267 ± 0,0449 |
| Delta de perplejidad vs Q8_0 | baseline | +1,75% |
| KLD ROCm vs CPU BF16 (20 chunks) | 0,0223 ± 0,0005 | 0,1061 ± 0,0017 |
| Coincidencia de top token | 94,20 ± 0,16% | 86,76 ± 0,24% |
| Ratio PPL(Q)/PPL(base) | 0,9993 ± 0,0018 | 1,0176 ± 0,0041 |

Referencias en CPU: BF16 PPL 6,5292 ± 0,1179; Q8_0 PPL 6,5275 ± 0,1179. La comparacion ROCm Q8_0 vs CPU Q8_0 aisla el redondeo del backend (KLD 0,0195, ratio 0,9995), lo que indica que el backend ROCm introduce una desviacion minima.

## Requisitos de hardware

- VRAM estimada: Q8_0 requiere 60,0 GB en disco y encaja en 2x 32 GB o una GPU de 64+ GB; Q4_K_M requiere 36,1 GB y encaja en 2x 24 GB o una GPU de 48 GB. La tabla `ple` puede permanecer mapeada en disco con `--lazy-mode auto`, reduciendo el consumo efectivo de VRAM.
- GPU verificadas: 2x AMD Radeon AI PRO R9700 (gfx1201, ROCm 7.2.1). No se probo CDNA ni otras arquitecturas.
- GPU teoricamente compatibles: cualquier backend de `llama.cpp` (ROCm, CUDA, Vulkan, Metal, CPU) con soporte `qwen4exp`; en NVIDIA, una RTX 4090 (24 GB) no basta para Q4_K_M en una sola tarjeta.
- Cabe en GPU de consumo: no en tarjetas de 24 GB o menos; si en configuraciones multi-GPU de 2x 24 GB (Q4_K_M) o 2x 32 GB (Q8_0).
- Opciones de despliegue: `llama.cpp` (build reciente con `qwen4_moe`), y herramientas que lo integren (Ollama, llama-cpp-python) siempre que actualicen el runtime. vLLM y TGI no estan confirmados para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este GGUF) | 56,4B totales / 3B activos | no disponible | Apache-2.0 | GGUF Q8_0, Q4_K_M | Verificado en ROCm; sin vision ni MTP |
| Qwen4-35B-A3B (upstream BF16) | 56,4B totales / 3B activos | no disponible | Apache-2.0 | safetensors BF16 | Incluye vision y MTP; requiere ~112,8 GiB |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables de modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El repositorio no incluye el codificador de vision (`mmproj`) ni los pesos MTP: no es posible usar el modelo para tareas multimodales ni de prediccion multi-token con esta distribucion.
- Requiere una build de `llama.cpp` con soporte `qwen4exp`/`qwen4_moe`; builds antiguas y herramientas que las empaqueten fallaran al cargar el modelo.
- La nomenclatura "35B" no coincide con el recuento real de safetensors (56,4B); planificar almacenamiento y VRAM con el dato real.
- Q4_K_M introduce un incremento de perplejidad del 1,75% y una coincidencia de top token del 86,76% frente a BF16; aceptable para chat, pero a valorar en tareas de alta precision.
- No se han publicado datos de sesgos, alucinacion, rendimiento multilingue ni benchmarks estandar en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero el autor del repositorio no esta afiliado a Qwen, Alibaba ni AMD; la responsabilidad de validacion recae en el usuario.
- El escaneo de seguridad (GGUF Radar, 5 dic 2026, CLEAN) es una comprobacion puntual, no una garantia; se recomienda verificar los sha256 y ejecutar el modelo en aislamiento.
- Solo se probo en RDNA4 con ROCm 7.2.1; el comportamiento en CDNA, CUDA o Metal no esta verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/askthesultans/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Scripts y logs de conversion: https://github.com/getsamsultan/rdna4-local-ai-lab
- Herramienta de escaneo GGUF Radar: `pip install gguf-radar` (referencia en la model card)
