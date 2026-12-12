# IteraCompute/IteraCoder-4B-Adaptive-MXFP4

## Resumen

IteraCoder-4B-Adaptive-MXFP4 es una compilación cuantizada en OCP MXFP4 del modelo IteraCoder-4B-Adaptive, desarrollado por IteraCompute. Se trata de un modelo de 4.660 millones de parámetros derivado de la familia Qwen3.5, orientado a tareas de programación, uso de herramientas y razonamiento adaptativo, con capacidad multimodal de entrada imagen-texto. Esta versión concreta aplica cuantización de precisión mixta mediante la librería `compressed-tensors`, reduciendo el peso en safetensors de 8,68 GiB (BF16) a 3,80 GiB, un 56,2 % menos.

El modelo incorpora un mecanismo de razonamiento adaptativo que ajusta el esfuerzo de cómputo según la complejidad de la tarea, con etiquetas think que permiten modos rápidos o profundos. Mantiene en BF16 nativo los subsistemas críticos —el codificador visual de 24 bloques, las puertas recurrentes Gated-DeltaNet y los tensores de decodificación especulativa MTP—, de modo que solo las capas lineales se cuantizan a 4 bits.

Su relevancia radica en que ofrece un equilibrio poco habitual: un modelo compacto de 4B con capacidades de agente y tool-use, desplegable en una única GPU de 8 GB o superior, y con soporte cruzado de proveedor (NVIDIA Blackwell, RTX 30/40 y Hopper mediante Marlin, y AMD ROCm). Esto lo hace adecuado para entornos de desarrollo con hardware modesto o heterogéneo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención y capas recurrentes Gated-DeltaNet, más codificador visual ViT de 24 bloques y módulo MTP de decodificación especulativa (familia qwen3_5) |
| Parametros totales | 4.659.865.088 (4,66 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | OCP MXFP4 (group_size=32, escalas E8M0 con criterio MSE); pesos lineales a 4 bits, resto en BF16 nativo |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), 1 shard, 938 tensores |

## Arquitectura y entrenamiento

El modelo parte de IteraCoder-4B-Adaptive, construido sobre la arquitectura qwen3_5. Combina capas de atención con capas recurrentes Gated-DeltaNet, un codificador visual de 24 bloques para entrada imagen-texto y un módulo MTP (multi-token prediction) que habilita decodificación especulativa. El ajuste se realizó sobre el dataset IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO, que combina SFT y ORPO para alinear el comportamiento de agente y el uso de herramientas.

Esta compilación MXFP4 aplica cuantización de precisión mixta: cuantiza únicamente las capas lineales (1,76 GiB en 4 bits) y preserva en BF16 nativo 2,04 GiB correspondientes a los 297 tensores `model.visual.*`, los 15 tensores `mtp.*`, las puertas recurrentes de Gated-DeltaNet (`in_proj_a/b`, `conv1d`, `A_log`, `dt_bias`), embeddings y normalizaciones. El resultado registra un SQNR medio de 18,974 dB, con telemetría por capa en `quantization-run.json`.

## Capacidades

- Generación de texto y razonamiento adaptativo con etiquetas think, ajustando el esfuerzo entre modos rápidos y profundos.
- Generación y comprensión de código, con orientación específica a tareas de SWE-agent.
- Uso de herramientas y function calling, con una tasa de acierto del 100 % en la tarea de tool-use reportada.
- Razonamiento multi-paso y comportamiento de agente para flujos automatizados.
- Procesamiento de entrada imagen-texto mediante el codificador visual de 24 bloques.
- Decodificación especulativa nativa a través del módulo MTP.
- Capacidades multilingües limitadas a inglés y chino.

## Casos de uso

- Agente de resolución de incidencias en repositorios: el modelo puede recibir un issue, inspeccionar contexto de código y proponer parches dentro de un bucle multi-paso, apoyándose en su entrenamiento SWE-agent y en el tool-use verificado.
- Asistente de programación en IDE con presupuesto de latencia ajustable: el modo rápido de razonamiento adaptativo reduce un 32,6 % el cómputo en tareas de un solo paso y mejora la precisión del 57,1 % al 85,7 %, lo que permite respuestas ágiles en autocompletado.
- Automatización de pipelines CI/CD: integrado vía tool calling, puede interpretar fallos de build o tests, consultar logs y generar correcciones candidatas antes de la revisión humana.
- Despliegue en estaciones de trabajo con GPU de consumo: al ocupar 3,80 GiB en MXFP4, cabe en tarjetas de 8 GB (RTX 5060 Ti, 5070, 5080, 5090, B200) y en RTX 30/40 y Hopper mediante Marlin, lo que facilita prototipos locales sin clúster.
- Procesamiento de documentación técnica con capturas: el pipeline image-text-to-text permite extraer información de diagramas o pantallazos junto al texto para generar explicaciones o código asociado.
- Servicio de inferencia multi-proveedor: al ser compatible con vLLM en Blackwell, Marlin y ROCm, permite estandarizar un mismo checkpoint en flotas con GPUs NVIDIA y AMD sin recompilar.
- Generación de tests y documentación en inglés o chino: útil en equipos bilingües que mantienen bases de código con documentación en ambos idiomas.

## Benchmarks y rendimiento

| Benchmark | IteraCoder-4B-Adaptive-MXFP4 | Qwen3.5-4B (base) |
|---|---|---|
| 36-task deterministic pass@1 (max_new_tokens=512) | 52,8 % | 41,7 % |
| Tool-use | 100,0 % | no disponible |
| Eficiencia adaptativa (reducción global de cómputo) | -15,6 % | referencia |
| Eficiencia en tareas fast de un solo paso | -32,6 % | referencia |
| Precisión en modo fast | 85,7 % | 57,1 % |
| Aceleración de latencia | 1,12× | referencia |
| SQNR medio (cuantización) | 18,974 dB | no aplica |

Los datos corresponden a la model card del autor. No se han publicado resultados desagregados por benchmark estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 3,80 GiB de pesos en MXFP4 más overhead de activaciones y caché KV; práctico en GPUs de 8 GB o más.
- GPU recomendadas: NVIDIA Blackwell (RTX 5060 Ti, 5070, 5080, 5090, B200); RTX 30/40 y Hopper mediante kernels Marlin; AMD con ROCm.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB en adelante.
- Opciones de despliegue: vLLM (soporte nativo de compressed-tensors y MXFP4), con variantes Marlin para arquitecturas no Blackwell.
- Latencia y throughput: la model card reporta una aceleración de 1,12× frente al modelo base gracias al razonamiento adaptativo; no se detallan tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | SQNR | Licencia | Hardware objetivo |
|---|---|---|---|---|---|---|
| IteraCoder-4B-Adaptive-MXFP4 | 4,66 B | MXFP4 (group_size=32, E8M0) | 3,80 GiB | 18,974 dB | apache-2.0 | Blackwell, RTX 30/40, Hopper Marlin, ROCm |
| IteraCoder-4B-Adaptive-NVFP4 | 4,66 B | NVFP4 (group_size=16, FP8-E4M3) | 3,91 GiB | 20,456 dB | apache-2.0 | NVIDIA Blackwell |
| IteraCoder-4B-Adaptive (BF16) | 4,66 B | BF16 | 8,68 GiB | referencia | apache-2.0 | GPU de 12-16 GB o más |
| Qwen3.5-4B (base) | no disponible | BF16 | no disponible | no aplica | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas: solo inglés y chino; el rendimiento en castellano no está garantizado ni evaluado.
- La cuantización MXFP4 introduce una pérdida de fidelidad de pesos (SQNR 18,974 dB) inferior a la variante NVFP4 (20,456 dB); si la precisión es crítica y se dispone de Blackwell, conviene evaluar NVFP4.
- Riesgo de alucinación inherente a modelos de 4B, especialmente en razonamiento multi-paso largo o contextos de código extensos.
- No se especifica la longitud de contexto soportada, lo que dificulta planificar su uso en repositorios grandes.
- El soporte de decodificación especulativa MTP depende de que el runtime (vLLM) lo habilite; en otros motores puede no aprovecharse.
- Aunque la licencia es apache-2.0, conviene revisar las condiciones de los datos de entrenamiento y del modelo base Qwen3.5 antes de un uso comercial a gran escala.
- El número de descargas (34) y la ausencia de likes indican una adopción todavía muy limitada; la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-4B-Adaptive-MXFP4
- Modelo base BF16: https://huggingface.co/IteraCompute/IteraCoder-4B-Adaptive
- Variante NVFP4: https://huggingface.co/IteraCompute/IteraCoder-4B-Adaptive-NVFP4
- Colección de la familia: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-release-family-08b-2b-4b-6b18fca94c0b2c3f98c28deb
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Sitio del autor: https://iteracompute.com/models/
- Asistente de escritorio IteraBot: https://iteracompute.com/harness/
