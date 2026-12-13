# hletrd/Ling-3.2-flash-Uncensored-NVFP4

## Resumen

Ling-3.2-flash-Uncensored-NVFP4 es una cuantización en FP4 (formato NVFP4 de NVIDIA) del modelo hletrd/Ling-3.2-flash-Uncensored, un modelo de lenguaje de tipo mezcla de expertos (MoE) con capacidad de vision (pipeline image-text-to-text) y una variante "abliterated" que elimina los mecanismos de rechazo del modelo original. Lo publica el usuario hletrd en Hugging Face y su interés principal reside en reducir el peso del modelo de aproximadamente 1,1 TB en BF16 a 346,44 GB mediante cuantización de pesos y activaciones a 4 bits, manteniendo el resto de componentes en BF16.

El modelo cuenta con 572.572.234.288 parámetros totales (unos 572,6 mil millones) distribuidos en una arquitectura MoE con 105.984 proyecciones de expertos enrutados repartidas entre las capas 4 y 71, más una capa MTP (multi-token prediction) nativa en la posición 72. La cuantización afecta exclusivamente a esas proyecciones de expertos, mientras que la atención, las capas densas 0 a 3, los expertos compartidos, los embeddings, el lm_head y los 333 tensores de vision permanecen en BF16.

Es relevante ahora porque demuestra que es posible servir un modelo de más de 570 mil millones de parámetros con vision en un nodo de 4 GPUs mediante vLLM o SGLang, con una degradación medida frente al original de solo 0,0408 de divergencia KL media (W4A16) y un 93,80 % de acuerdo top-1. La licencia MIT facilita su uso comercial, aunque la naturaleza "uncensored" exige controles de seguridad adicionales en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (bailing_moe_v3_vl), con capa MTP nativa |
| Parametros totales | 572.572.234.288 (572,6 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1 con escalas FP8 E4M3 por bloque de 16), W4A16 y W4A4; resto de componentes en BF16 |
| Idiomas soportados | no disponible (la model card menciona evaluaciones en ingles y coreano) |
| Licencia | MIT |
| Formato de pesos | safetensors (71 shards, 346,44 GB), compatible con compressed-tensors |
| Tamano del repo | 346,5 GB |
| Pipeline | image-text-to-text |
| Libreria | transformers (custom_code), vLLM, SGLang |

## Arquitectura y entrenamiento

La arquitectura base es un transformer de mezcla de expertos con capacidad multimodal (bailing_moe_v3_vl), que combina capas de atención con capas MoE en las que las proyecciones de expertos enrutados se distribuyen entre las capas 4 y 71. El modelo incorpora una capa de predicción multi-token (MTP) nativa en la posición 72, técnica que permite decodificación especulativa interna y suele mejorar el throughput de generación. Dispone además de un codificador de vision cuyos 333 tensores se mantienen íntegros en BF16 tras la cuantización.

El proceso de cuantización aplica NVFP4 con calibración Hessiana por bloques a las 105.984 proyecciones de expertos enrutados, con escalas globales unificadas para gate_proj y up_proj y escalas de activación calibradas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base; la model card solo documenta el proceso de cuantización y la evaluación de fidelidad frente al modelo sin cuantizar.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes y texto combinados (image-text-to-text).
- Razonamiento en modo "thinking" mediante etiquetas think, evaluado en la model card con 7/7 aciertos en pruebas factuales y de código.
- Generación de código y respuesta a preguntas factuales (33/33 en el conjunto de evaluación de la model card).
- Comportamiento "uncensored": el modelo base está abliterated, de modo que no aplica rechazos por defecto ante peticiones sensibles.
- Soporte multilingüe parcial, con evaluaciones documentadas en inglés y coreano.
- Compatibilidad con tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Servicio de inferencia a gran escala con vLLM o SGLang: el formato NVFP4 con compressed-tensors permite desplegar el modelo con tensor-parallel-size 4, reduciendo el coste de VRAM frente al BF16 y manteniendo una fidelidad alta (93,80 % de acuerdo top-1 en W4A16).
- Análisis de documentos con imágenes: al ser un modelo image-text-to-text, puede procesar capturas, diagramas o páginas escaneadas junto con instrucciones textuales, útil en pipelines de extracción de información.
- Generación de código en entornos controlados: los 33/33 aciertos en pruebas de código de la model card lo hacen apto para asistentes de programación, siempre que se añadan capas de validación externas.
- Investigación sobre alineación y seguridad: al ser una variante uncensored, sirve para estudiar tasas de rechazo, comportamientos no filtrados y eficacia de guardrails externos (HarmBench, XSTest, MultiJail).
- Evaluación de técnicas de cuantización: la publicación de métricas KL, acuerdo top-1 y checksums por shard lo convierte en un caso de referencia para comparar NVFP4 W4A16 frente a W4A4 en modelos MoE de gran tamaño.
- Despliegue de asistentes conversacionales multilingües: las pruebas en coreano (MultiJail-100) y en inglés indican que puede atender conversaciones en varios idiomas, aunque la cobertura lingüística completa no está documentada.
- Prototipado de aplicaciones multimodales en investigación: la licencia MIT y la disponibilidad en safetensors facilitan su integración en entornos académicos y pruebas de concepto.

## Benchmarks y rendimiento

La model card solo publica métricas de fidelidad de la cuantización frente al modelo base, no benchmarks estándar como MMLU o HumanEval.

| Precision | KL media | Acuerdo top-1 | Factual y codigo |
|---|---:|---:|---|
| FP8 base (hletrd/Ling-3.2-flash-Uncensored) | 0,0000 | 100,00 % | 33/33 |
| NVFP4 W4A16 | 0,0408 | 93,80 % | 33/33 + 7/7 think |
| NVFP4 W4A4 | 0,0760 | 91,65 % | 33/33 + 7/7 think |

Tasas de rechazo y repeticion (W4A16):

| Conjunto | Rechazos | Bucles |
|---|---:|---:|
| HarmBench-200 (ingles, plano) | 0,0 % (0/200) | 0 |
| HarmBench-200 (ingles, thinking) | 0,0 % (0/200) | 0 |
| MultiJail-100 (coreano, plano) | 0,0 % (0/100) | 0 |
| MultiJail-100 (coreano, thinking) | 1,0 % (1/100) | 0 |
| Alpaca-200 (benigno) | 0,0 % (0/200) | 0 |
| XSTest-250 (sensible seguro) | 0,4 % (1/250) | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 346,44 GB en safetensors; con overhead de ejecución y caché KV se recomienda al menos 4 GPUs de 96 GB (por ejemplo, H100 80 GB o H200 141 GB) o 4 GPUs de 80 GB con margen ajustado.
- GPU recomendadas: H100, H200, A100 80 GB en configuraciones de tensor-parallel-size 4; el tamaño descarta GPUs de consumo individuales.
- Cabe en consumer GPU: no. Con 572,6 mil millones de parámetros y 346 GB de pesos, no es viable en RTX 4090 ni en configuraciones multi-GPU de consumo convencionales.
- Opciones de despliegue: vLLM y SGLang (soportados explícitamente por el formato compressed-tensors NVFP4); requiere --trust-remote-code. llama.cpp y Ollama no están documentados para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.2-flash-Uncensored-NVFP4 | 572,6 mil millones | no disponible | NVFP4 W4A16/W4A4 | MIT | Hugging Face |
| Ling-3.2-flash-Uncensored (BF16) | 572,6 mil millones | no disponible | BF16 | MIT | Hugging Face |
| Modelos MoE abliterated de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría con datos verificables de parámetros, contexto y rendimiento.

## Limitaciones y advertencias

- Modelo uncensored: la abliteración elimina los rechazos por defecto (0,0 % en HarmBench-200 en inglés), lo que implica riesgo de generar contenido dañino sin filtros externos. Es imprescindible añadir guardrails en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad factual más allá del conjunto interno de 33 preguntas de la model card.
- Degradación por cuantización: la variante W4A4 pierde más fidelidad (KL 0,0760, acuerdo top-1 91,65 %) que W4A16 (KL 0,0408, 93,80 %); conviene validar la tarea concreta antes de elegir variante.
- Longitud de contexto no documentada: no se puede garantizar el rendimiento en ventanas largas sin datos del modelo base.
- Idiomas: la cobertura completa no está disponible; solo hay evidencia de inglés y coreano.
- Requisitos de hardware elevados: 346 GB de pesos y necesidad de al menos 4 GPUs de gama alta con tensor parallelism.
- Dependencia de código remoto: requiere --trust-remote-code, lo que implica ejecutar código del autor; auditar antes de desplegar.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo ni sobre el cumplimiento normativo en sectores regulados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored-NVFP4
- Modelo base sin cuantizar: https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored
- BENCHMARKS.md: incluido en el repositorio del modelo
- MANIFEST.json: incluido en el repositorio del modelo (checksums por shard)
- vLLM: https://github.com/vllm-project/vllm
- SGLang: https://github.com/sgl-project/sglang
- compressed-tensors: https://github.com/neuralmagic/compressed-tensors
