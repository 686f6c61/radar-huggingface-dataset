# huawei-csl/Qwen3.6-35B-A3B-MACaQ-R-GGUF

## Resumen

Qwen3.6-35B-A3B-MACaQ-R-GGUF es una cuantización en formato GGUF del modelo Qwen3.6-35B-A3B, publicada por el grupo de investigación huawei-csl. No se trata de un modelo entrenado desde cero, sino de una versión refinada del modelo base de Qwen mediante la técnica MACaQ-R (Mixed-precision Adaptive Calibration-aware Quantization, en su variante refinada), descrita en el paper arXiv:2611.10649. El resultado es un único fichero GGUF de 22,36 GB con cuantización Q4_K_XL, cargable directamente con llama.cpp.

El modelo subyacente es un transformer de tipo mixture-of-experts (MoE) con 34.660.610.688 parámetros totales, del que solo una fracción se activa por token (el sufijo A3B indica aproximadamente 3.000 millones de parámetros activos). Esta arquitectura permite un rendimiento cercano a modelos densos de mayor tamaño con un coste de cómputo por token mucho menor, lo que resulta especialmente atractivo para despliegue en hardware de gama alta de consumo.

La relevancia de esta ficha concreta reside en la mejora de calidad de la cuantización: MACaQ-R reduce la divergencia KL respecto a FP16 de 0,015731 (Unsloth UD-Q4_K_XL) a 0,013367 con idéntico tamaño de fichero, manteniendo la licencia Apache 2.0 y la compatibilidad con el ecosistema llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), modelo base Qwen3.6-35B-A3B |
| Parametros totales | 34.660.610.688 (34,66 B) |
| Parametros activos | aproximadamente 3 B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_XL (único pack publicado, 22,36 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base original en safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer de mezcla de expertos con 34,66 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token. La model card de esta cuantización no proporciona detalles sobre el dataset de entrenamiento, el número de tokens procesados ni si se aplicaron fases de RLHF o DPO; esa información corresponde al modelo original de Qwen y no se reproduce aquí.

La innovación técnica de esta publicación es el método MACaQ-R, un esquema de cuantización de precisión mixta con calibración adaptativa que asigna distintos niveles de precisión a los pesos según su sensibilidad. Según la model card, el resultado es una divergencia KL frente a FP16 de 0,013367, frente a 0,015731 de la cuantización Unsloth UD-Q4_K_XL de idéntico tamaño (22,36 GB). Esta versión no incluye el bloque de predicción MTP (multi-token prediction) del modelo base, por lo que no se beneficia de decodificación especulativa integrada.

## Capacidades

- Generación de texto conversacional y de propósito general, heredadas del modelo base Qwen3.6.
- Razonamiento multi-paso y matemáticas, según las capacidades del modelo original (no verificadas en esta cuantización).
- Generación de código, sujeta a las capacidades del modelo base.
- Compatibilidad con endpoints HTTP mediante `llama serve` para integración en servicios.
- Ejecución local con llama.cpp en CPU, GPU o modo mixto.
- No dispone de visión, audio ni otras modalidades según la información disponible.
- Soporte de tool calling y comportamiento de agente: no disponible en la información proporcionada para esta cuantización.
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue local de un MoE de 35 B en estaciones de trabajo con una sola GPU de 24 GB: el fichero Q4_K_XL de 22,36 GB cabe ajustadamente en VRAM, permitiendo inferencia sin offloading parcial.
- Servicio de generación de texto autoalojado: mediante `llama serve` se expone una API HTTP compatible con clientes OpenAI, útil para prototipos y entornos con requisitos de soberanía del dato.
- Evaluación de técnicas de cuantización: el par de ficheros comparables (MACaQ-R frente a Unsloth UD-Q4_K_XL) permite reproducir la comparativa de divergencia KL en pipelines de investigación.
- Asistentes conversacionales de larga duración: la arquitectura MoE reduce el coste por token, lo que abarata conversaciones multi-turno en comparación con un modelo denso de tamaño equivalente.
- Generación de código en entornos de desarrollo con GPU de consumo: el tamaño del fichero permite ejecutarlo en una RTX 4090 o similar, integrándolo en editores y herramientas CLI.
- Fine-tuning ligero o destilación sobre la versión cuantizada: aunque limitado, sirve como referencia de calidad para comparar el impacto de la cuantización antes de adoptar el modelo en producción.
- Investigación sobre eficiencia energética: comparar throughput y consumo de un MoE con 3 B activos frente a modelos densos de 30 B en el mismo hardware.

## Benchmarks y rendimiento

La model card solo publica la métrica de calidad de cuantización (divergencia KL frente a FP16):

| Modelo | Tamano GGUF | KL respecto a FP16 (menor es mejor) |
|---|---:|---:|
| Unsloth UD-Q4_K_XL | 22,36 GB | 0,015731 |
| MACaQ-R Q4_K_XL | 22,36 GB | 0,013367 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 22,4 GB para cargar el fichero completo en GPU; con overhead de contexto y caché KV se recomienda al menos 24 GB para contexto moderado.
- GPU recomendadas: RTX 4090 (24 GB), RTX 5090, A100 40/80 GB, H100. En GPUs de 16 GB o menos es necesario offloading parcial a CPU, con la consiguiente pérdida de throughput.
- Cabe en GPU de consumo: sí, en RTX 4090 y modelos con 24 GB o más; en tarjetas de 16 GB solo con offloading.
- Opciones de despliegue: llama.cpp (`llama cli`, `llama serve`), y por compatibilidad de formato GGUF, servidores basados en llama.cpp como Ollama o llama-cpp-python. vLLM y TGI no se mencionan en la información disponible para este fichero.
- Latencia y throughput: no disponibles. Al ser un MoE con aproximadamente 3 B activos, se espera un throughput por token notablemente superior al de un denso de 35 B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-MACaQ-R (esta ficha) | 34,66 B totales / ~3 B activos | no disponible | Apache 2.0 | GGUF Q4_K_XL | KL 0,013367 |
| Qwen3.6-35B-A3B (Unsloth UD-Q4_K_XL) | 34,66 B totales / ~3 B activos | no disponible | Apache 2.0 | GGUF Q4_K_XL | KL 0,015731 |
| Qwen3.6-35B-A3B (original FP16) | 34,66 B totales / ~3 B activos | no disponible | Apache 2.0 | safetensors | Referencia de calidad |

No se dispone de datos de benchmarks de tareas para comparar con alternativas de otros fabricantes; la comparativa se limita a la calidad de cuantización publicada.

## Limitaciones y advertencias

- Es una cuantización Q4_K_XL: introduce una pérdida de calidad medible (KL 0,013367) respecto a FP16, aceptable para la mayoría de usos pero no ideal para tareas de altísima precisión numérica.
- No incluye el bloque MTP del modelo base, por lo que no se beneficia de decodificación especulativa y el throughput puede ser inferior al de otras distribuciones que sí lo conservan.
- Solo se publica un pack de cuantización (Q4_K_XL); no hay alternativas Q2, Q3, Q5, Q6 u Q8 en este repositorio.
- Sesgos conocidos: no documentados en la información disponible; deben evaluarse a partir del modelo base Qwen3.6-35B-A3B.
- Riesgo de alucinación: no cuantificado en la información disponible; es inherente a los modelos generativos y debe mitigarse con verificación externa.
- Idiomas soportados y limitaciones de contexto: no disponibles en la model card.
- Licencia Apache 2.0: permite uso comercial y modificación, con obligación de conservar el aviso de licencia y el fichero LICENSE.
- La model card incluye una petición de star al repositorio de GitHub del proyecto; es una solicitud del autor, no un requisito técnico ni de licencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/huawei-csl/Qwen3.6-35B-A3B-MACaQ-R-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Paper de MACaQ: https://arxiv.org/abs/2611.10649
- Repositorio MACaQ en GitHub: https://github.com/huawei-csl/MACaQ
- Guía MACaQ-R para llama.cpp: https://github.com/huawei-csl/MACaQ/tree/main/llamacpp#macaq-r
- GitHub CLI (mencionado en la model card): https://cli.github.com/
