# Beer-Gut-Boomer/Ornith-1.5-35B-A3B-Pascal-sm61-GGUF

## Resumen

Ornith-1.5-35B-A3B-Pascal-sm61-GGUF es una cuantización GGUF del modelo base ornith-ai/Ornith-1.5-35B-A3B, publicada por el usuario Beer-Gut-Boomer dentro de su proyecto "Pascal Factory". El modelo base es un transformer de arquitectura Mixture of Experts (MoE) con 35.505.251.456 parámetros totales y aproximadamente 3B parámetros activos, según indica el sufijo A3B de su nomenclatura. La cuantización está específicamente optimizada para GPUs con compute capability 6.1 (Pascal) mediante el soporte dp4a y CUDA 12.9.

La relevancia de esta ficha reside en su enfoque: permitir ejecutar un modelo MoE de 35B en hardware Pascal antiguo, incluyendo GPUs de tan solo 2 GB mediante técnicas de offload a VRAM/NVMe implementadas por la herramienta Strata. El autor aplica un pipeline de optimización de tres niveles que combina calibración I-Matrix en FP64, fine-tuning con DoRA y recuantización específica para sm_61, con el objetivo de preservar la precisión del modelo original en formatos Q4_K_M, Q6_K y Q8_0.

El repositorio tiene un tamaño de 92,7 GB y contiene tres cuantizaciones distintas. La licencia es Apache 2.0, lo que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; optimizada para sm_61 (Pascal) con dp4a |
| Parametros totales | 35.505.251.456 |
| Parametros activos | No disponible (el sufijo A3B sugiere ~3B, dato no confirmado en la informacion) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (20,58 GiB), Q6_K (30,22 GiB), Q8_0 (35,21 GiB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts con 35.505.251.456 parámetros totales. Los tags del repositorio mencionan componentes denominados "strata", "polystrata" y "SSM" (state space model), lo que sugiere una arquitectura híbrida que combina capas de atención con módulos SSM y capas MoE. No se dispone de información detallada sobre el número de capas, dimensión del modelo, número de expertos ni composición del dataset de entrenamiento del modelo original.

El proceso de cuantización realizado por Beer-Gut-Boomer aplica un pipeline denominado "Tier-3 · FP64 I-Matrix + DoRA -> Pascal Requant". Este consiste en: calibración de matrices de importancia (I-Matrix) acumulada en FP64, fine-tuning con DoRA (Weight-Decomposed Low-Rank Adaptation) en BF16 durante 250 pasos con rango 16 y alpha 32, fusión de los 220 pares de adaptadores en CUDA FP64, y una recuantización en una sola pasada específicamente formateada para sm_61 (Q4_K/Q4_1/Q6_K/Q8_0 con normas, routers y SSM en F32, sin BF16/F16/IQ*/Q3_K/Q5_K/F64). El autor indica que el modelo fue probado en la herramienta Strata (strata-poly, CUDA 12.9.86 sm_61) con GPUs desde una GT 1030 de 2 GB hasta una Quadro P6000 de 24 GB, con soporte de swap a NVMe y MoE indexado en GPU.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag "conversational").
- Razonamiento matemático: el modelo reporta 94,0% en GSM8K (N=200, 0-shot, Thinking OFF).
- Razonamiento de sentido común y conocimiento general: 91,5% en ARC-Challenge y 64,0% en MMLU-Pro.
- Generación de código: 86,0% pass@1 en HumanEval (N=50, 0-shot).
- Modo de razonamiento con "thinking" (mencionado en la model card como "Thinking OFF" en las pruebas, lo que implica que existe un modo Thinking ON).
- Ejecución en GPUs Pascal (sm_61) con instrucciones dp4a.
- Capacidad de ejecución con offload fuera de VRAM (out-of-VRAM MoE) mediante Strata.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia de un modelo MoE de 35B en hardware Pascal antiguo: la cuantización Q4_K_M de 20,58 GiB permite ejecutar el modelo en una Quadro P6000 de 24 GB, o incluso en GPUs de 2 GB mediante el offload a NVMe de Strata, haciendo viable el uso de modelos grandes en infraestructura legacy.
- Razonamiento matemático en producción con restricciones de hardware: el modelo obtiene 94,0% en GSM8K en modo Thinking OFF, lo que lo hace adecuado para tareas de resolución de problemas aritméticos en entornos donde no hay GPUs modernas disponibles.
- Generación de código en pipelines con GPUs Pascal: con 86,0% pass@1 en HumanEval, puede integrarse en asistentes de código para equipos que trabajan con estaciones de trabajo basadas en Quadro P6000.
- Investigación sobre cuantización y optimización de MoE: el repositorio documenta un pipeline reproducible (FP64 I-Matrix + DoRA + requantización sm_61) que sirve como referencia metodológica para estudiar el impacto de la cuantización en modelos MoE.
- Evaluación de arquitecturas híbridas SSM/MoE: los tags "strata", "polystrata" y "SSM" indican componentes híbridos que pueden interesar a investigadores que estudian alternativas a los transformers puros.
- Despliegue con endpoints compatibles: el tag "endpoints_compatible" sugiere compatibilidad con APIs de inferencia estándar, facilitando su integración en servicios de generación de texto.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (model-index), todos con N reducido, 0-shot, temperatura 0,0 y Thinking OFF. El autor indica que estos datos no están verificados.

| Benchmark | N | Resultado | Intervalo de confianza 95% (Wilson) | Referencia BF16 / Thinking |
|---|---|---|---|---|
| GSM8K (exact match) | 200 | 94,0% (188/200) | 89,8–96,5% | ~96,4–98,0% |
| ARC-Challenge (accuracy) | 200 | 91,5% (183/200) | 86,8–94,6% | Bajos 90% |
| MMLU-Pro (accuracy) | 100 | 64,0% (64/100) | 54,2–72,7% | 81,1–88,7% (Thinking ON / 5-shot CoT) |
| HumanEval (pass@1) | 50 | 86,0% (43/50) | 73,8–93,0% | ~94,5–95,7% |

Total agregado: 478/550 (86,9%).

Rendimiento de inferencia medido por el autor en una Quadro P6000 de 24 GB (r=3): 496,5 tokens/s en prefill y 58,5 tokens/s en decode, con un +57,5% de decode respecto a la configuración de control (37,11 tokens/s).

## Requisitos de hardware

- VRAM estimada para inferencia: 20,58 GiB para Q4_K_M, 30,22 GiB para Q6_K y 35,21 GiB para Q8_0. Con la herramienta Strata (out-of-VRAM MoE con swap a NVMe) el autor reporta ejecución desde GPUs de 2 GB (GT 1030) hasta 24 GB (Quadro P6000).
- GPU recomendadas: Quadro P6000 de 24 GB para Q4_K_M sin offload; el autor indica compatibilidad con GT 1030 (2 GB) mediante offload.
- Cabe en consumer GPU: para Q4_K_M sería necesario un offload parcial en GPUs de 24 GB o menos; la arquitectura está optimizada para sm_61, lo que excluye GPUs Ampere/Ada/Hopper sin recuantizar (por ejemplo, RTX 4090, A100, H100) salvo que se usen los pesos con soporte de retrocompatibilidad, dato no confirmado.
- Opciones de despliegue: GGUF compatible con llama.cpp y, presumiblemente, Ollama; el tag "endpoints_compatible" sugiere compatibilidad con servidores de endpoints. El autor usa la herramienta Strata (strata-poly, CUDA 12.9.86 sm_61).
- Latencia y throughput: 496,5 tokens/s prefill y 58,5 tokens/s decode en Quadro P6000 de 24 GB (r=3). Paridad de precisión entre tier de 8 GB (15 SMs) y 24 GB (30 SMs) reportada como prefix20 94,0% y exact 50,0%.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B (base, BF16) | 35,5B | No disponible | GSM8K ~96,4–98,0%, HumanEval ~94,5–95,7% | Apache 2.0 | ornith-ai/Ornith-1.5-35B-A3B |
| Ornith-1.5-35B-A3B-Pascal-sm61-GGUF (esta ficha) | 35,5B | No disponible | GSM8K 94,0%, HumanEval 86,0% (0-shot, Thinking OFF) | Apache 2.0 | Este repositorio |
| Q4_K_M / Q6_K / Q8_0 GGUF de terceros no identificados | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos alternativos de la misma categoría (MoE de ~35B optimizados para Pascal) en los datos proporcionados. La comparativa principal es frente a la versión BF16 del mismo modelo base, que muestra una retención de precisión tras la cuantización y el fine-tuning DoRA.

## Limitaciones y advertencias

- Los benchmarks tienen tamaños de muestra pequeños (N=100 a N=200) y el propio autor los marca como "verified": false, por lo que deben interpretarse como estimaciones con intervalos de confianza amplios.
- Existe una deriva en el formato de texto libre: el autor reporta que el exact_match frente al control es de solo 2/50 (4,0%) porque el MoE indexado en GPU cambia el orden de reducción en fp32 y el desempate del router, afectando al formato markdown (por ejemplo, "**Paris**" frente a "Paris"), aunque la precisión de tarea se mantiene en 86,9%.
- El modo Thinking OFF es el evaluado; no hay resultados publicados para Thinking ON en esta cuantización, y la comparación con referencias BF16 (Thinking ON) no es directa.
- La cuantización está optimizada exclusivamente para sm_61 (Pascal); su uso en GPUs más modernas puede no aprovechar las optimizaciones o requerir recuantización.
- No hay información sobre sesgos, idiomas soportados, riesgo de alucinación específico ni capacidades de tool calling del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de ornith-ai y la cuantización es de un tercero; conviene verificar los términos del modelo original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de comunidad que valide la reproducibilidad de los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Ornith-1.5-35B-A3B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Guía de arquitectura sm_61: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/index.html
- Suite completa sm_61: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Pipeline de entrenamiento FP64: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/training.html
- Espacio Strata (Pascal sm_61 Architecture Guide): https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide
