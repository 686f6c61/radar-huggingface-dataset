# hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-2.25bpw

## Resumen

Qwen4-35B-A3B-Uncensored-Sushi-STQ-2.25bpw es una cuantizacion agresiva de 2.25 bits por peso (STQ, "Sushi") del modelo Qwen4-35B-A3B original de Qwen, realizada por el usuario hletrd. Se trata de una variante "abliterated" (direcciones de rechazo ortogonalizadas en capas 14-39) pensada para ejecucion local en Apple Silicon con Metal mediante el runtime sushi 1.9.2 o superior. El paquete incluye el tronco cuantizado (3.15 GiB), un drafter MTP de 387.8 MiB, la torre de vision en BF16 y una tabla n-gram PLE en BF16 transmitida por streaming (38.15 GiB), para un total de 12.11 GiB en GPU y 50.25 GiB en disco.

El modelo base Qwen4-35B-A3B es un transformer hibrido de atencion lineal y atencion dispersa con 35.000 millones de parametros totales y 3.000 millones activos (MoE), mas 20.000 millones de parametros de embeddings n-gram y 2.000 millones de MTP. Su ventana de contexto nativa alcanza 1.000.000 de tokens. Esta cuantizacion reduce el peso del tronco por debajo de 4.5 bpw para entornos con memoria limitada, a costa de una perdida medida de calidad (KL medio de 0.129324 frente al BF16 abliterated).

Su relevancia actual reside en que permite ejecutar un modelo multimodal de 35B activos con 3B parametros activos en un Mac con 16-24 GB de memoria unificada, manteniendo capacidades conversacionales y de vision, y con la censura de rechazo reducida drasticamente (HarmBench-200 de 97.5% a 7.5%). La licencia Apache 2.0 y el soporte de decodificacion especulativa via MTP lo hacen atractivo para despliegue autoalojado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido de atencion lineal + atencion dispersa, MoE, con embeddings n-gram (PLE) y MTP para decodificacion especulativa |
| Parametros totales | 35B (modelo base), mas 20B de embeddings n-gram y 2B de MTP |
| Parametros activos | 3B (MoE, aproximadamente 9.22 GB en expertos enrutados cuantizados) |
| Longitud de contexto | 1.000.000 tokens nativa (modelo base) |
| Tipos de cuantizacion | STQ 2.25 bpw para el tronco; BF16 para torre de vision y tabla n-gram PLE |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 54.0 GB) |
| Dimension oculta | 2048 |
| Tamano de vocabulario | 248.320 (padded) |
| Embeddings n-gram | 10.000.000 (bigramas/trigramas) |
| Disco requerido | 50.25 GiB total; 12.11 GiB en GPU (con tabla PLE en streaming) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida que combina atencion lineal y atencion dispersa, disenada para reducir el coste de la cache KV y acelerar la inferencia en secuencias largas, lo que permite una ventana nativa de 1.000.000 de tokens. Sobre esta base MoE se anaden embeddings n-gram (PLE, con 10.000.000 de bigramas y trigramas y 20B de parametros) que mejoran la calidad sin incrementar el coste de computo ni la memoria del acelerador, y una cabeza MTP (multi-token prediction) de 2B parametros que habilita decodificacion especulativa. La torre de vision se mantiene en BF16 para tareas de image-text-to-text.

La modificacion realizada por hletrd consiste en una abliteracion mediante ortogonalizacion direccional de rango 3 aplicada a las capas 14-39, dejando intactos los embeddings, las capas 0-13, la tabla PLE y la torre de vision. La cuantizacion STQ reduce el tronco a 2.25 bpw con un drafter MTP derivado del commit `e45bb9529f`. Los datos de entrenamiento originales no se detallan en la informacion disponible (solo se indica pre-training y post-training sin concretar volumen de tokens, mezcla del dataset ni si hubo RLHF o DPO).

## Capacidades

- Generacion de texto y conversacion multiturno con contexto de hasta 1.000.000 de tokens en el modelo base.
- Comprension de imagen y texto (pipeline image-text-to-text) gracias a la torre de vision en BF16.
- Razonamiento y matematicas: GSM8K con 89.46% estricto / 90.67% flexible (evaluado en BF16 abliterated).
- Conocimiento general: MMLU 82.29% (5-shot) frente a 82.45% del base.
- Seguimiento de instrucciones: IFEval 80.59% prompt-strict / 86.33% inst-strict.
- Capacidad de agentes de largo horizonte y tareas de varios pasos, heredada del entrenamiento post-training de Qwen4.
- Decodificacion especulativa mediante drafter MTP incluido en el paquete.
- Modo de razonamiento (thinking) descrito en la model card con etiquetas think; los benchmarks de capacidad se midieron con thinking desactivado.
- Comportamiento "uncensored": las tasas de rechazo en HarmBench-200 bajan de 97.5% a 7.5%, en thinking refusal de 96.7% a 8.3% y en Alpaca-200 de 0.5% a 0.0%.
- Soporte de function calling y tool calling: no disponible en la informacion proporcionada para esta variante (se menciona en el servicio Qwen Cloud para el modelo base).

## Casos de uso

- Inferencia local en Mac con memoria unificada limitada: el paquete ocupa 12.11 GiB en GPU con la tabla PLE en streaming, lo que permite ejecutar un modelo MoE de 35B en equipos Apple Silicon de 16-24 GB de memoria unificada mediante `sushi serve`.
- Analisis de imagenes en local: la torre de vision en BF16 permite procesar diagramas, capturas de pantalla o documentos escaneados junto con texto para extraer informacion sin depender de APIs externas.
- Generacion de codigo y desarrollo frontend: el entrenamiento de Qwen4 refuerza tareas de desarrollo visual, modelado 3D y videojuegos con herramientas profesionales, por lo que puede emplearse como asistente de programacion en un IDE local.
- Agentes autonomos de largo horizonte: la arquitectura hibrida reduce el coste de cache KV, lo que hace viable mantener conversaciones y tareas extensas con muchos pasos intermedios en equipos con VRAM limitada.
- Experimentacion con modelos "abliterated": investigadores que estudian seguridad de modelos, refusal o alineacion pueden comparar tasas de rechazo (HarmBench-200 7.5%) frente al modelo base (97.5%) sin coste de API.
- Procesamiento de documentos extensos: la ventana de 1.000.000 de tokens del modelo base permite resumir o consultar contratos, informes tecnicos o codebases completos en una sola pasada.
- Prototipado rapido en Apple Silicon con Metal: el flujo `sushi serve` y la inclusión del drafter MTP simplifican la puesta en marcha para demos y pruebas internas sin infraestructura de servidores.

## Benchmarks y rendimiento

Calidad de la cuantizacion STQ 2.25 bpw frente al BF16 abliterated (contexto 512):

| Metrica | Valor |
|---|---|
| KL medio | 0.129324 |
| WikiText-2 KL / top-1 | 0.158594 / 84.48% |
| Chat KL / top-1 | 0.084786 / 86.57% |
| Held-out KL / top-1 | 0.144592 / 80.97% |
| Expertos enrutados | 9.22 GB |

Capacidades del modelo abliterated BF16 frente al base (lm-evaluation-harness, greedy, thinking off, max_len 8192):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 82.45% | 82.29% | -0.16 pp |
| GSM8K (5-shot) | Strict / Flex | 89.99% / 90.67% | 89.46% / 90.67% | -0.53 / +0.00 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72.53% | 72.70% | +0.17 pp |
| HellaSwag (10-shot) | Acc (norm) | 85.25% | 85.12% | -0.13 pp |
| IFEval (0-shot) | Prompt / Inst strict | 80.41% / 86.09% | 80.59% / 86.33% | +0.18 / +0.24 pp |

No se han publicado resultados de benchmarks de capacidades para el peso cuantizado STQ 2.25 bpw en la informacion disponible, unicamente las metricas de KL y top-1 frente al BF16 abliterated.

## Requisitos de hardware

- 16-24 GB de memoria unificada en Apple Silicon recomendados: 12.1 GiB de pesos en GPU y 38.1 GiB de tabla n-gram en streaming.
- Espacio en disco de 50.25 GiB para el repositorio completo.
- La cuantizacion STQ 2.25 bpw esta pensada para Apple Silicon con Metal y el runtime sushi 1.9.2 o superior; el modelo base soporta Transformers, vLLM, SGLang y TokenSpeed.
- No se indica compatibilidad directa con GPU NVIDIA en la model card de esta cuantizacion; el runtime objetivo es Metal, por lo que no hay datos de VRAM para A100, H100 o RTX 4090.
- Opciones de despliegue: `sushi serve hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-2.25bpw` para la via local; el modelo base puede desplegarse con Transformers, vLLM o SGLang.
- Latencia y throughput no disponibles mas alla de la mejora cualitativa atribuida a la decodificacion especulativa con MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Sushi-STQ-2.25bpw | 35B totales, 3B activos, mas 20B n-gram y 2B MTP | 1.000.000 tokens (base) | KL 0.129324 frente a abliterated BF16; MMLU 82.29% (en BF16 abliterated) | Apache 2.0 | Hugging Face, 221 descargas |
| Qwen/Qwen4-35B-A3B | 35B totales, 3B activos | 1.000.000 tokens | Referencia base: MMLU 82.45%, GSM8K 89.99%, IFEval 80.41% | Apache 2.0 | Hugging Face y Qwen Cloud |
| hletrd/Qwen4-35B-A3B-Uncensored (BF16) | 35B totales (sin cuantizar) | 1.000.000 tokens | Referencia del modelo uncensored completo | Apache 2.0 | Hugging Face |

No hay datos de otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion a 2.25 bpw introduce una perdida medible de calidad: KL medio de 0.129324 y top-1 de 80.97% en held-out frente al BF16 abliterated.
- La tabla n-gram PLE requiere 38.15 GiB en disco y streaming continuo, por lo que necesitaras espacio y una unidad rapida aunque los pesos en GPU sean solo 12.11 GiB.
- La abliteracion elimina barreras de rechazo en practicamente todos los prompts en HarmBench-200 (7.5%) y Alpaca-200 (0.0%), lo que aumenta el riesgo de generar contenido inapropiado, danino o fraudulento sin filtro; no se recomienda su uso en aplicaciones de cara al publico sin moderacion adicional.
- El modelo conserva las restricciones propias del base y la licencia Apache 2.0, pero al ser una modificacion de terceros (hletrd) no cuenta con soporte oficial de Qwen.
- El riesgo de alucinacion aumenta en contextos muy largos y con cuantizacion agresiva, especialmente en tareas de conocimiento factico y matemath.
- Los benchmarks de capacidades se midieron con thinking desactivado y en BF16 abliterated; no hay mediciones equivalentes sobre el peso STQ 2.25 bpw.
- El idioma no se especifica en la model card; el modelo base soporta varios idiomas, pero no hay confirmacion de cobertura para espanol en esta cuantizacion.
- La evaluacion y el soporte se centran en Apple Silicon Metal, por lo que la portabilidad a otros aceleradores no esta garantizada.
- Tamano de repo 54.0 GB y creado en 2026-12-06 sin likes: el modelo es reciente y con poca adopcion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-2.25bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Peso BF16 completo: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored
- Benchmarks MTP: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Sushi-STQ-2.25bpw/blob/main/BENCHMARKS.md
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado del base): https://www.qwencloud.com/models/qwen4-35b-a3b
