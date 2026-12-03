# flintglass/PrismCode-35B-A3B

## Resumen

PrismCode-35B-A3B es un ajuste fino (fine-tuning) del modelo MoE Qwen/Qwen3.6-35B-A3B, desarrollado por el usuario flintglass y publicado bajo licencia Apache-2.0. Se trata de un especialista en generación de código Python, entrenado con refuerzo por verificación de ejecución (RLVR) mediante GRPO, cuyo objetivo es mejorar la corrección funcional del código generado frente a los tests estrictos de EvalPlus. El modelo mantiene la arquitectura MoE del modelo base, con 35.951.822.704 parámetros totales y unos 3B parámetros activos por token, lo que le permite una velocidad de inferencia propia de un modelo de clase 3B.

La propuesta de valor es concreta: mejoras marginales pero verificadas en HumanEval+ (89,63% frente a 89,02% del base) y MBPP+ (78,57% frente a 78,04%), con una reducción del 15% en tokens generados en MBPP+, lo que abarata la inferencia en producción. El entrenamiento se realizó con PPO-Clipped GRPO (r=32, 20 pasos, 8 rollouts por prompt) y una recompensa basada en la ejecución aislada de tests unitarios en subproceso.

Es relevante para equipos que necesitan un modelo de código con licencia permisiva, velocidad de un 3B activo y un rendimiento en EvalPlus Strict ligeramente superior al base, sin penalización en longitud de respuesta. El modelo está orientado a inglés y a generación de texto conversacional, con soporte de plantilla de chat y modo sin razonamiento explícito (`enable_thinking=False`).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe) |
| Parametros totales | 35.951.822.704 |
| Parametros activos | ~3B (clase 3B activa, según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M y Q6_K (repo separado); bfloat16 en transformers |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF (repo de cuantizaciones) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del base Qwen/Qwen3.6-35B-A3B: un transformer con mezcla de expertos, 35.951.822.704 parámetros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional de inferencia a niveles de un modelo denso de 3B. El pipeline declarado es text-generation y el tag de arquitectura es qwen3_5_moe, con soporte de image-text-to-text en los tags de Hugging Face (aunque la model card no detalla capacidades de visión).

El ajuste se realizó con On-Policy PPO-Clipped GRPO, con r=32, 20 pasos de entrenamiento y K=8 rollouts por prompt. La recompensa es una ejecución aislada de tests unitarios en subproceso, sin penalización por acortamiento de tokens, lo que explica que el modelo reduzca longitud de salida en MBPP+ (-15%) sin perder precisión. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición del dataset más allá de la naturaleza de código Python y EvalPlus.

## Capacidades

- Generación de código Python, con foco en corrección funcional verificada por tests unitarios (EvalPlus strict).
- Razonamiento de código y resolución de problemas algorítmicos (HumanEval+, MBPP+).
- Generación de texto conversacional con plantilla de chat (`apply_chat_template`).
- Modo sin razonamiento explícito mediante `enable_thinking=False`, útil para respuestas directas de código.
- Soporte de decodificación greedy (`temperature=0.0`, `do_sample=False`) validado en la evaluación.
- Capacidades multilingües: limitadas a inglés según el campo `language`.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles en la información proporcionada (aunque el tag image-text-to-text aparece en Hugging Face).

## Casos de uso

- Generación de funciones Python en pipelines de CI/CD: el modelo produce código verificado contra tests estrictos, con 89,63% en HumanEval+ y 78,57% en MBPP+, adecuado para autocompletar y generar tests en repositorios.
- Asistente de código en IDE: con velocidad de clase 3B activa y modo `enable_thinking=False`, ofrece respuestas rápidas y directas para autocompletado y refactorización.
- Generación de tests unitarios: su entrenamiento con recompensa de ejecución de tests lo hace adecuado para producir casos de prueba que se ejecutan en subproceso y validan código existente.
- Reparación de código (code repair): la reducción del 15% en tokens en MBPP+ indica respuestas más concisas, útil en bucles de corrección automática donde el coste por iteración importa.
- Evaluación y benchmarking interno: sirve como modelo de referencia de código Python con licencia Apache-2.0 para comparar contra otros modelos en EvalPlus Strict.
- Despliegue en hardware consumer: las cuantizaciones GGUF Q4_K_M y Q6_K permiten ejecución local en GPUs de gama alta consumer para tareas de generación de código.
- Integración en flujos RAG y agentes del stack Flintglass Prism: el modelo forma parte de una colección de agentes y RAG open source, por lo que encaja en pipelines de recuperación y generación de código.

## Benchmarks y rendimiento

Resultados verificados con decodificación greedy (`temperature=0.0`, `enable_thinking=False`) sobre EvalPlus strict (542 tareas):

| Benchmark | Tareas | Base Qwen3.6-35B-A3B | PrismCode-35B-A3B | Delta | Tokens medios (base -> PrismCode) |
|---|---:|---:|---:|---:|---:|
| HumanEval+ (EvalPlus strict) | 164 | 89,02% (146/164) | 89,63% (147/164) | +0,61 pts | 271,2 -> 263,3 (-3%) |
| MBPP+ (EvalPlus strict) | 378 | 78,04% (295/378) | 78,57% (297/378) | +0,53 pts | 178,9 -> 152,4 (-15%) |
| EvalPlus macro average | 542 | 83,53% | 84,10% | +0,57 pts | — |
| EvalPlus micro average | 542 | 81,37% (441/542) | 81,92% (444/542) | +0,55 pts | — |

No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 72 GB de pesos (tamaño del repo 71,9 GB), por lo que requiere múltiples GPUs o una GPU de 80 GB con margen limitado.
- Cuantización Q4_K_M: reduce el peso a aproximadamente 20-22 GB, apta para una RTX 4090 (24 GB) o A6000 (48 GB).
- Cuantización Q6_K: aproximadamente 28-30 GB, requiere A100 40 GB, A6000 48 GB o H100.
- GPU recomendadas: A100 80 GB o H100 para bfloat16; RTX 4090, A6000 o L40S para cuantizaciones GGUF.
- Cabe en GPU consumer: sí, con cuantización Q4_K_M en RTX 4090 (24 GB) o superiores.
- Opciones de despliegue: transformers (validado en la model card), llama.cpp/Ollama mediante los GGUF publicados, y vLLM/TGI si el soporte de la arquitectura qwen3_5_moe está disponible (no confirmado en la información).
- Latencia y throughput estimados: no disponibles; la ventaja de velocidad se deriva de los ~3B parámetros activos y de la reducción del 15% de tokens en MBPP+.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | EvalPlus strict (macro) | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| PrismCode-35B-A3B | 35,95B | ~3B | no disponible | 84,10% | Apache-2.0 | Hugging Face + GGUF |
| Qwen/Qwen3.6-35B-A3B (base) | 35,95B | ~3B | no disponible | 83,53% | Apache-2.0 | Hugging Face |
| Otros especialistas en código de clase 3B activa | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada; la comparación directa solo es posible contra el modelo base.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste está orientado a Python y a EvalPlus; el rendimiento en otros lenguajes de programación no está verificado.
- Idioma: el campo `language` solo declara inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Mejoras marginales: las ganancias sobre el base son de +0,55 a +0,61 puntos, dentro del ruido estadístico de 542 tareas; no debe esperarse una mejora sustancial.
- Riesgo de alucinación: como todo modelo generativo de código, puede producir APIs inexistentes o código sintácticamente válido pero funcionalmente incorrecto fuera de los tests de EvalPlus.
- Sesgos: no se documentan análisis de sesgo en la información disponible.
- Contexto: la longitud de contexto no está declarada en la ficha; conviene verificar en la model card del base antes de usarlo en conversaciones largas.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Qwen3.6-35B-A3B debe cumplir también su propia licencia Apache-2.0.
- Advertencia de procedencia: el autor es un usuario individual (flintglass) y el modelo tiene 157 descargas y 0 likes en el momento de la consulta; no hay validación independiente de los resultados más allá de la model card.
- El tag image-text-to-text sugiere capacidades multimodales heredadas del base, pero no se documentan en la model card; no asumir visión sin verificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismCode-35B-A3B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismCode-35B-A3B-GGUF
- Colección Flintglass Prism Open-Source Agent & RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
