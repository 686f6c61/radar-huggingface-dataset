# flintglass/Gemma-4-31B-PrismExtract

## Resumen

Flintglass Gemma-4-31B-PrismExtract es un ajuste fino (fine-tune) del modelo multimodal `google/gemma-4-31b-it` de Google, desarrollado por el usuario flintglass. Su proposito es especializar al modelo base en una tarea muy concreta: la extraccion de objetos JSON estructurados a partir de documentos empresariales, respetando un JSON Schema proporcionado en el prompt y garantizando invariantes aritmeticos entre campos (por ejemplo, que subtotal mas impuestos sea igual al total). El modelo combina extraccion de texto y capacidad image-text-to-text heredada del base.

El modelo tiene 31.273.086.512 parametros (~31B) y se distribuye en formato safetensors BF16 con un repositorio de 62,6 GB. El entrenamiento se realizo mediante LoRA SFT de una sola epoca (r=32, alpha=64, lr=5e-5) sobre las proyecciones de atencion y densas de texto, preservando intactos los codificadores de vision y audio del modelo original, y posteriormente se fusiono en pesos BF16 limpios.

Su relevancia radica en que, segun la model card, supera en su tarea especifica a modelos mucho mayores como GPT-OSS-120B y DeepSeek-V3.2 en esquemas empresariales estrictamente no vistos durante el entrenamiento, con una licencia Apache-2.0 que permite uso comercial sin restricciones. Esta pensado para pipelines de extraccion de datos estructurados en entornos empresariales donde la validez estricta del JSON y la coherencia aritmetica son criticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Gemma 4; ajuste LoRA fusionado sobre atencion y proyecciones densas de texto |
| Parametros totales | 31.273.086.512 (~31B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (original); GGUF Q4_K_M (~18 GB) y Q5_K_M (~21 GB) en repositorio aparte |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-31b-it`, un transformer multimodal con capacidad de procesar texto e imagenes (pipeline image-text-to-text). El ajuste se realizo mediante LoRA SFT de una sola epoca en precision BF16, con rango r=32, alpha=64 y tasa de aprendizaje 5e-5, aplicado exclusivamente a las proyecciones de atencion y densas de texto. Los codificadores de vision y audio del modelo base se conservaron intactos, y los adaptadores se fusionaron en safetensors BF16 limpios.

El conjunto de entrenamiento es `flintglass/PrismExtract-Hard-Corpus`, con 3.547 ejemplos verificados de extraccion de esquemas, bajo licencia Apache-2.0. Segun la model card, el 95% de los esquemas del conjunto de test `hard_test_700` son estrictamente no vistos durante el entrenamiento, lo que permite medir generalizacion out-of-distribution (OOD). No se menciona uso de RLHF ni DPO; el metodo es SFT supervisado con LoRA. La innovacion principal es la especializacion en conformidad estricta con JSON Schema Draft-2020-12 y en invariantes aritmeticos entre campos, verificados programaticamente.

## Capacidades

- Extraccion de objetos JSON estructurados a partir de documentos de texto, respetando un JSON Schema proporcionado en el prompt.
- Conformidad estricta con JSON Schema Draft-2020-12 (validacion de tipos, campos requeridos y estructura).
- Verificacion de invariantes aritmeticos entre campos (por ejemplo, subtotal + impuestos = total).
- Salida de JSON crudo sin envoltorios ni texto adicional, segun la model card (100.0% raw JSON).
- Capacidad image-text-to-text heredada del modelo base (procesamiento de imagenes y texto), aunque el ajuste se centro en texto.
- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Modo sin thinking: la model card recomienda `enable_thinking=False` para la tarea de extraccion.
- Soporte multilingue limitado al ingles (tag `en`).

## Casos de uso

- Extraccion de datos de facturas: el modelo recibe el texto de una factura y un esquema con campos como proveedor, fecha y total, y devuelve un JSON valido con invariantes aritmeticos comprobados, lo que reduce la necesidad de post-procesado y validacion manual.
- Procesamiento de documentos financieros: extraccion de importes, impuestos y totales de estados de cuenta o recibos, aprovechando la verificacion de coherencia aritmetica entre campos para detectar errores de extraccion.
- Digitalizacion de formularios empresariales: conversion de formularios en texto a estructuras JSON conformes a un esquema definido por el cliente, util en flujos de onboarding o cumplimiento normativo.
- Pipelines de ingestion de datos: integracion en sistemas ETL donde cada documento debe mapearse a un esquema fijo y validarse contra Draft-2020-12 antes de persistirse en base de datos.
- Extraccion con esquemas no vistos: al generalizar a esquemas OOD (97,74% de exact match estricto en la model card), es adecuado para entornos donde los esquemas cambian con frecuencia y no se pueden reentrenar por cada nuevo formato.
- Automatizacion de back-office: extraccion de datos de contratos o pedidos en texto para alimentar sistemas ERP o CRM, con salida JSON cruda que se puede insertar directamente en APIs internas.
- Despliegue local en empresa: gracias a la licencia Apache-2.0 y a las cuantizaciones GGUF (Q4_K_M de ~18 GB), puede ejecutarse en infraestructura propia sin dependencia de APIs externas, util para datos sensibles.

## Benchmarks y rendimiento

Resultados de la model card sobre `PrismExtract-Hard` (1.000 documentos), con decodificacion greedy (`do_sample=False`, `enable_thinking=False`), comparando el modelo base y el ajustado:

| Split | Documentos | `google/gemma-4-31b-it` (base) | `Gemma-4-31B-PrismExtract` | Delta | Schema / Math / Raw JSON |
|---|---:|---:|---:|---:|---:|
| Validacion (`val_300`) | 300 | 87,33% | 96,33% | +9,00 pts | 100,0% / 100,0% / 100,0% |
| `PrismExtract-Hard` (`hard_test_700`) | 700 | 96,43% | 97,29% | +0,86 pts | 100,0% / 100,0% / 100,0% |
| Esquemas OOD estrictamente no vistos (95% de Hard) | 665 | 97,14% | 97,74% | +0,60 pts | 100,0% / 100,0% / 100,0% |

La model card afirma que supera a GPT-OSS-120B (96,00%) y DeepSeek-V3.2 (94,71%) en esquemas empresariales estrictamente no vistos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 62 GB de pesos, por lo que requiere al menos 64-80 GB de VRAM para cargar el modelo completo sin cuantizar.
- Cuantizacion GGUF Q4_K_M (~18 GB): cabe en GPUs consumer de 24 GB (RTX 3090, RTX 4090) con margen para contexto.
- Cuantizacion GGUF Q5_K_M (~21 GB): tambien viable en GPUs de 24 GB, con menos margen.
- GPUs recomendadas para BF16: A100 80 GB, H100 80 GB, o multiples GPUs con `device_map="auto"`.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` (segun el quickstart de la model card), llama.cpp / `llama-cli` para los GGUF (verificado por el autor), y potencialmente vLLM o TGI si soportan la arquitectura Gemma 4 (no confirmado en la informacion disponible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea (segun model card) | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Gemma-4-31B-PrismExtract | ~31B | no disponible | 97,74% OOD exact match estricto | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| GPT-OSS-120B | 120B | no disponible | 96,00% en esquemas no vistos | no disponible en la informacion | no disponible en la informacion |
| DeepSeek-V3.2 | no disponible (citado como 21x mayor) | no disponible | 94,71% en esquemas no vistos | no disponible en la informacion | no disponible en la informacion |
| google/gemma-4-31b-it (base) | ~31B | no disponible | 97,14% OOD exact match estricto | Apache-2.0 | Hugging Face |

La comparativa se basa exclusivamente en las cifras aportadas por la model card del autor; no se dispone de evaluaciones independientes.

## Limitaciones y advertencias

- El modelo esta especializado en extraccion JSON con esquema; su rendimiento en tareas generales de generacion o razonamiento puede haberse degradado respecto al base por el ajuste SFT.
- Solo soporta ingles (tag `en`); no se garantiza calidad en otros idiomas.
- Riesgo de alucinacion en campos no presentes en el documento: el modelo puede rellenar valores plausibles pero incorrectos, aunque los invariantes aritmeticos y la validacion de esquema mitigan parte del problema.
- Las cifras de benchmarks provienen del propio autor y no han sido verificadas de forma independiente; deben interpretarse con cautela.
- La longitud de contexto no se especifica en la informacion disponible, lo que limita la planificacion para documentos largos.
- El ajuste preserva los codificadores de vision y audio intactos, pero el entrenamiento se realizo solo sobre texto; el rendimiento en tareas multimodales no esta documentado.
- La licencia Apache-2.0 permite uso comercial sin restricciones, pero se recomienda revisar los terminos del modelo base Gemma 4 de Google por si existieran condiciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-31B-PrismExtract
- Modelo base: https://huggingface.co/google/gemma-4-31b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismExtract-Hard-Corpus
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Gemma-4-31B-PrismExtract-GGUF
- Modelo hermano PrismGuard: https://huggingface.co/flintglass/Gemma-4-31B-PrismGuard
- Modelo hermano PrismVerify: https://huggingface.co/flintglass/Gemma-4-31B-PrismVerify
