# IteraCompute/IteraCoder-4B-v7

## Resumen
IteraCoder-4B-v7 es un ajuste fino (finetune) del modelo Qwen/Qwen3.5-4B, desarrollado por IteraCompute. Es un modelo multimodal de tipo image-text-to-text (pipeline `image-text-to-text`) orientado a generación de código, tool calling y razonamiento con modo de pensamiento (etiquetas think). Se distribuye bajo licencia Apache-2.0 y cuenta con 4.659.865.088 parámetros (aproximadamente 4,66 mil millones).

La versión v7 se construye de forma incremental sobre IteraCoder-4B-v6 mediante la receta denominada `hard_swe_distill_rlvr`, preservando de forma bit-exact los tensores del codificador de visión (`model.visual.*`) y la cabeza MTP (`mtp.*`) de la versión anterior. Su relevancia radica en la mejora significativa en benchmarks de código (HumanEval+ pasa del 53,66% al 85,40%) y en la reducción del uso de tokens de razonamiento (etiquetas think: -75,5% de media), lo que acelera la inferencia manteniendo una alta tasa de cierre de dichas etiquetas (98,2%).

El modelo está dirigido a desarrolladores y equipos que necesitan un modelo de 4B con capacidades de agentes, tool calling y razonamiento ajustable en entornos de producción con GPU de clase servidor o consumer de alta gama. Los idiomas explícitamente soportados en la model card son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Qwen/Qwen3.5-4B, con codificador de visión (model.visual.*) y cabeza MTP (speculative decoding) |
| Parametros totales | 4.659.865.088 (aproximadamente 4,66 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers, 9,3 GB en el repo) |

## Arquitectura y entrenamiento
IteraCoder-4B-v7 se construye sobre la línea Qwen/Qwen3.5-4B -> IteraCompute/IteraCoder-4B-v6 -> IteraCoder-4B-v7. La arquitectura es un transformer multimodal con un codificador de visión (`model.visual.*`) y una cabeza MTP (`mtp.*`) para decodificación especulativa. Todos los tensores del codificador de visión y de la cabeza MTP se copian sin modificaciones (bit-exact) desde la versión v6, lo que preserva las capacidades multimodales y de decodificación especulativa de la base.

El entrenamiento usa la receta `hard_swe_distill_rlvr` sobre el dataset `ds_v5_abstention_mix`, que incluye 1.525 pares de SFT y 577 pares de ORPO (con 72 pares de abstención en tool calling disjuntos del conjunto de evaluación), complementado con un pool online de KL-GRPO-RLVR v5. La mezcla de técnicas SFT + ORPO + RLVR (GRPO con regularización KL) apunta a mejorar el razonamiento y el uso de herramientas, reduciendo el número de tokens de razonamiento (etiquetas think) y aumentando la fiabilidad de cierre de las mismas.

## Capacidades
- Generación de código (HumanEval+ 85,40%), incluyendo resolución de problemas de programación.
- Razonamiento de múltiples pasos con modo de pensamiento (etiquetas think) activado por defecto (`enable_thinking=True`).
- Tool calling / function calling (BFCL v3 AST 86,69%), con soporte para abstención en llamadas irrelevantes (split irrelevance: 85,4%).
- Capacidades multimodales por pipeline `image-text-to-text`: procesamiento de imagen y texto combinados gracias al codificador de visión preservado.
- Soporte de agentes y tool use multi-paso, incentivado por los tags de RLVR/GRPO y ORPO.
- Capacidades multilingües limitadas a inglés y chino según la model card.
- Decodificación especulativa mediante la cabeza MTP (no modificada respecto a v6).
- Compatibilidad con vLLM (se han publicado resultados de evaluación con backend vLLM en bfloat16) y con `transformers`.

## Casos de uso
- Asistente de programación en IDE: el modelo resuelve problemas de código con una tasa de acierto de 85,40% en HumanEval+, útil para autocompletado y generación de funciones.
- Agentes con tool calling en producción: BFCL v3 de 86,69% permite construir agentes que invocan funciones externas (APIs, bases de datos) con abstención razonable en consultas irrelevantes.
- Pipelines de razonamiento con coste controlado: el modelo reduce un 75,5% el número de tokens de razonamiento respecto a la base, lo que abarata y acelera tareas de análisis paso a paso.
- Asistente multimodal para extracción de información de imagen más texto: el codificador de visión preservado permite consultas combinadas de imagen y texto (por ejemplo, descripción de diagramas acompañada de instrucciones de código).
- Evaluación automática de código en CI/CD: puede integrarse en pipelines para revisiones de PR, generación de tests y detección de errores usando tool calling.
- Chatbot técnico en inglés y chino: soporte bilingüe para equipos que trabajen con documentación o usuarios en esos idiomas.
- Sistemas de soporte con razonamiento explícito: el modo de pensamiento (etiquetas think) permite auditoría de decisiones, con un 98,2% de cierre fiable.

## Benchmarks y rendimiento
Los datos provienen de benchmarks de terceros evaluados con decodificación greedy determinista (`do_sample=False`, `max_new_tokens=4096`, `vllm_bfloat16` sobre NVIDIA A100-SXM4-80GB, `enable_thinking=True`).

| Benchmark | Tareas | Qwen/Qwen3.5-4B (base) | IteraCoder-4B-v7 | Delta | Avg think (base -> modelo) | Cierre etiqueta think |
|---|---|---|---|---|---|---|
| EvalPlus HumanEval+ | 164 | 53,66% | 85,40% | +31,74 pp | 2185,8 -> 535,9 tokens (-75,5%) | 62,8% -> 98,2% |
| BFCL v3 (Tool-Use AST) | 1240 | 86,45% | 86,69% | +0,24 pp | 160,0 -> 124,1 tokens (-22,4%) | 99,8% -> 99,8% |

Desglose por split de BFCL v3:

| Split | Base | IteraCoder-4B-v7 | Delta |
|---|---|---|---|
| simple | 90,2% | 89,0% | -1,2 pp |
| multiple | 92,0% | 91,0% | -1,0 pp |
| parallel | 84,0% | 82,5% | -1,5 pp |
| parallel_multiple | 82,5% | 83,5% | +1,0 pp |
| irrelevance | 80,8% | 85,4% | +4,6 pp |

No se han publicado resultados de MMLU, GSM8K ni de LiveCodeBench (este último está pendiente en la model card).

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; con 4,66 B parámetros, en bfloat16 se estima aproximadamente 9-10 GB de pesos (el repo ocupa 9,3 GB), más margen para la caché KV.
- GPU recomendadas: los resultados publicados se obtuvieron sobre NVIDIA A100-SXM4-80GB con vLLM en bfloat16. Por tamaño, el modelo es apto para GPUs consumer de gama alta (por ejemplo, RTX 4090 con 24 GB) en bfloat16; en GPUs de 8-16 GB se requerirá cuantización (no se publican cuantizaciones GGUF específicas).
- Cabe en GPU consumer: sí, previsiblemente en modelos con 16 GB o más en bfloat16.
- Opciones de despliegue: vLLM (verificado en benchmarks), `transformers` (librería oficial), y presumiblemente llama.cpp/Ollama mediante conversión a GGUF (no se han publicado cuantizaciones).
- Latencia y throughput estimados: no disponibles, aunque la reducción del 75,5% en tokens de razonamiento respecto a la base sugiere una mejora sustancial en latencia efectiva en tareas de razonamiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval+ | BFCL v3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| IteraCoder-4B-v7 | ~4,66 B | no disponible | 85,40% | 86,69% | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-4B | ~4 B (base) | no disponible | 53,66% | 86,45% | Apache-2.0 | Hugging Face |
| IteraCompute/IteraCoder-4B-v6 | ~4,66 B | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |
| IteraCompute/IteraCoder-27B-v4 | 27 B (según nombre) | no disponible | no disponible | no disponible | no disponible | Hugging Face (misma familia, mayor tamaño) |

No se dispone de datos comparativos con otros modelos de código de tamaño similar (por ejemplo, otros 3B-7B) en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos específicos en la model card; al estar entrenado principalmente en inglés y chino, el rendimiento en castellano no está garantizado.
- Riesgo de alucinación: el modelo hereda las limitaciones de su base Qwen/Qwen3.5-4B; no se ha documentado evaluación de alucinación.
- Limitación de longitud de contexto: no se indica la ventana de contexto soportada, dato crítico para aplicaciones de contexto largo.
- Cobertura de benchmarks limitada: solo se publican HumanEval+ y BFCL v3 de un turno; los splits multi-turno y LiveCodeBench pendientes de evaluar.
- Evaluación inbound: BFCL v3 multi-turno y LiveCodeBench no están evaluados todavía, por lo que el rendimiento en escenarios reales de agente puede diferir.
- Licencia Apache-2.0: permite uso comercial con atribución y sin restricciones fuertes; sin embargo, no se han publicado términos adicionales específicos de IteraCompute.
- Distribución: el modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica baja adopción comunitaria y validación externa limitada.
- Cuantizaciones: no se han publicado versiones cuantizadas (GGUF, FP8, NVFP4), aunque el ecosistema del autor incluye herramientas de cuantización para otros modelos.

## Enlaces
- Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-4B-v7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo previo (v6): https://huggingface.co/IteraCompute/IteraCoder-4B-v6
- Perfil del autor: https://huggingface.co/IteraCompute
- Plataforma del autor: https://iteracompute.com/
- Catálogo de modelos: https://iteracompute.com/models/
- Documentación de API: https://iteracompute.com/docs.html
- Repositorio de evaluación y pipeline: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Repositorio de cuantización: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Repositorio de agent skills: https://github.com/IteraCompute/agent-skills-mcp
- IteraBot (asistente de escritorio): https://iteracompute.com/harness/
- Releases de IteraBot: https://github.com/IteraCompute/IteraBot-Releases
- Dataset de benchmark HumanEval+: https://huggingface.co/datasets/evalplus/humanevalplus
- Benchmark BFCL: https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
