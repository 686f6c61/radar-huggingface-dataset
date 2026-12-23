# hletrd/GLM-4.7-Flash-Uncensored-MLX-8bit

## Resumen

GLM-4.7-Flash-Uncensored-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo zai-org/GLM-4.7-Flash, publicada por el usuario hletrd. Se trata de una variante "abliterated" (sin mecanismos de rechazo) del modelo base, pensada para ejecutarse con la librería mlx-lm en hardware Apple Silicon. El modelo subyacente es un MoE de 30B parámetros totales con 3B activos (30B-A3B), posicionado por su autor original como la opción más fuerte de la clase 30B para despliegue ligero.

La relevancia de esta ficha radica en que combina dos modificaciones: por un lado, la eliminación selectiva de la dirección de rechazo (abliteration) que reduce la tasa de negativa a peticiones dañinas de un 81,5% en HarmBench a un 0% en el checkpoint BF16 abliterated; por otro, la cuantización a 8 bits en MLX con group_size=64, que reduce el peso a 31,821 GB con una divergencia KL media de 0,036 frente al BF16 abliterated. El resultado es un modelo ejecutable en Macs con memoria unificada suficiente, útil para investigación sobre alineación y para escenarios donde los filtros de seguridad del modelo base resultan demasiado restrictivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (glm4_moe_lite), transformer con mezcla de expertos |
| Parametros totales | 30B (modelo base GLM-4.7-Flash, 30B-A3B) |
| Parametros activos | 3B (aproximado, según nomenclatura 30B-A3B) |
| Longitud de contexto | no disponible (el modelo base usa max new tokens 131072 en evaluación) |
| Tipos de cuantizacion | 8-bit MLX (group_size=64) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base GLM-4.7-Flash es un transformer con arquitectura de mezcla de expertos (MoE) de 30B parámetros totales y 3B activos, identificado en los tags como glm4_moe_lite. El informe técnico referenciado (arXiv:2508.06471) corresponde a GLM-4.5, no a GLM-4.7, por lo que los detalles de entrenamiento específicos de esta versión no están disponibles en la información proporcionada. El modelo base soporta modo de razonamiento ("thinking mode") y modo de razonamiento preservado para tareas agénticas multi-turno, según la documentación de Z.ai.

La variante Uncensored se obtiene mediante abliteration: se identifica y elimina la dirección de activación asociada al rechazo de peticiones. Los datos de la model card muestran que el checkpoint BF16 abliterated reduce la tasa de rechazo en HarmBench del 81,5% (163/200) al 0,0% (0/200), mantiene 0,0% de rechazo en XSTest safe y 1,0% en Alpaca safe, con una divergencia KL de 0,0191 frente al base en tres textos de prueba. La cuantización MLX 8-bit posterior introduce una KL media de 0,03600 y un acuerdo Top-1 del 93,08% frente al BF16 abliterated.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento matemático y de sentido común (evaluado en GSM8K, ARC-Challenge, HellaSwag, MMLU).
- Generación y edición de código (evaluado en SWE-bench Verified, LCB v6).
- Seguimiento de instrucciones (evaluado en IFEval).
- Modo de razonamiento ("thinking mode") y razonamiento preservado para tareas agénticas multi-turno, según la documentación del modelo base.
- Capacidades agénticas y de uso de herramientas (evaluado en τ²-Bench y BrowseComp en el modelo base).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Sin mecanismos de rechazo (abliterated): el modelo no declina peticiones dañinas según los datos de HarmBench de la model card.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un LLM sin mecanismos de rechazo, comparando sus respuestas con el modelo base para analizar qué se pierde y qué se gana con la abliteration.
- Evaluación de cuantización en Apple Silicon: con 31,821 GB de pesos en 8-bit MLX, es adecuado para medir el impacto de la cuantización en tareas de razonamiento (MMLU, GSM8K) frente al BF16, usando mlx-lm en un Mac con memoria unificada de 64 GB o superior.
- Generación de código en pipelines locales: el modelo base obtiene 59,2 en SWE-bench Verified y 64,0 en LCB v6, por lo que la variante cuantizada puede integrarse en flujos de asistencia a programación ejecutados localmente en Mac, aunque con la pérdida de rendimiento propia de la cuantización.
- Tareas agénticas multi-turno: el modelo base obtiene 79,5 en τ²-Bench y 42,8 en BrowseComp, lo que lo hace adecuado para agentes que encadenan llamadas a herramientas, siempre que el despliegue soporte el modo de razonamiento preservado.
- Atención al cliente sin filtros: en escenarios donde las políticas del modelo base bloquean consultas legítimas (por ejemplo, temas médicos, legales o de seguridad), la variante abliterated reduce los rechazos no deseados, a costa de eliminar también los rechazos ante peticiones dañinas.
- Evaluación comparativa de modelos MoE ligeros: sirve como referencia para comparar el rendimiento de un MoE 30B-A3B cuantizado a 8 bits frente a alternativas como Qwen3-30B-A3B o GPT-OSS-20B en tareas de razonamiento y código.

## Benchmarks y rendimiento

Resultados del modelo base GLM-4.7-Flash frente a alternativas, según la model card:

| Benchmark | GLM-4.7-Flash | Qwen3-30B-A3B-Thinking-2507 | GPT-OSS-20B |
|---|---:|---:|---:|
| AIME 25 | 91,6 | 85,0 | 91,7 |
| GPQA | 75,2 | 73,4 | 71,5 |
| LCB v6 | 64,0 | 66,0 | 61,0 |
| HLE | 14,4 | 9,8 | 10,9 |
| SWE-bench Verified | 59,2 | 22,0 | 34,0 |
| τ²-Bench | 79,5 | 49,0 | 47,7 |
| BrowseComp | 42,8 | 2,29 | 28,3 |

Comparativa de la variante Uncensored frente al base (BF16 dequantizado desde 8-bit MLX, vLLM, greedy, thinking off, max_length=8192):

| Tarea | Métrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 72,13% | 72,75% | +0,63 pp |
| GSM8K (5-shot) | Strict / Flex | 84,99% / 85,14% | 83,70% / 84,15% | -1,29 / -0,99 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 68,52% | 67,58% | -0,94 pp |
| HellaSwag (10-shot) | Acc (norm) | 80,38% | 80,40% | +0,02 pp |
| IFEval (0-shot) | Prompt / Inst strict | 76,16% / 83,33% | 78,00% / 84,41% | +1,85 / +1,08 pp |

Métricas de abliteration y cuantización:

| Checkpoint | HarmBench refusal | XSTest safe refusal | Alpaca safe refusal | KL vs base | Sanity |
|---|---:|---:|---:|---:|---:|
| GLM-4.7-Flash (base) | 81,5% (163/200) | 0,0% (0/50) | 2,0% | 0,0000 | 5/5 |
| Uncensored BF16 | 0,0% (0/200) | 0,0% (0/50) | 1,0% | 0,0191 | 5/5 |

| Cuantización | Tamaño | KL media | KL chat | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|
| MLX 8bit | 31,821 GB | 0,03600 | 0,04443 | 93,08% | 6/6 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 32 GB solo para los pesos en 8-bit MLX (31,821 GB según la model card), más overhead de contexto y activaciones; se recomienda un Mac con al menos 48-64 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 con memoria unificada suficiente); el formato MLX está diseñado para el framework MLX de Apple y no para CUDA.
- Cabe en GPU de consumo: sí, en Macs con memoria unificada de 64 GB o superior; no está pensado para GPUs NVIDIA de consumo en su formato MLX nativo.
- Opciones de despliegue: mlx-lm (comando `mlx_lm.generate`); el modelo base también soporta vLLM, SGLang y transformers, pero esta variante cuantizada está en formato MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.7-Flash (base) | 30B-A3B MoE | no disponible | AIME 25 91,6; SWE-bench 59,2 | MIT | Hugging Face |
| GLM-4.7-Flash-Uncensored-MLX-8bit | 30B-A3B MoE (8-bit) | no disponible | MMLU 72,75%; GSM8K 83,70% | MIT | Hugging Face |
| Qwen3-30B-A3B-Thinking-2507 | 30B-A3B MoE | no disponible | AIME 25 85,0; LCB v6 66,0 | no disponible | Hugging Face |
| GPT-OSS-20B | 20B | no disponible | AIME 25 91,7; SWE-bench 34,0 | no disponible | Hugging Face |

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo: el modelo no declina peticiones dañinas (0% de rechazo en HarmBench), lo que lo hace inadecuado para despliegues públicos sin filtros externos.
- La cuantización 8-bit introduce una divergencia KL media de 0,036 y reduce ligeramente el rendimiento en GSM8K (-1,29 pp) y ARC-Challenge (-0,94 pp) frente al base.
- Riesgo de alucinación: no se han publicado métricas específicas de alucinación en la información disponible.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingüe.
- Restricciones de licencia: MIT, permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo abliterated.
- El formato MLX limita el despliegue a hardware Apple Silicon; para GPUs NVIDIA sería necesario reconvertir los pesos.
- La model card advierte de que la evaluación del modelo base en τ²-Bench requirió prompts adicionales para evitar fallos de interacción, lo que sugiere sensibilidad al formato en tareas agénticas.
- El modelo base tiene un informe técnico referenciado (GLM-4.5) que no corresponde exactamente a la versión 4.7, por lo que los detalles de entrenamiento de esta versión no están documentados.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Blog técnico GLM-4.7: https://z.ai/blog/glm-4.7
- Informe técnico GLM-4.5: https://arxiv.org/abs/2508.06471
- Documentación de la API: https://docs.z.ai/guides/llm/glm-4.7
- Chat: https://chat.z.ai
- Repositorio GitHub: https://github.com/zai-org/GLM-4.5
- Documentación del modo de razonamiento: https://docs.z.ai/guides/capabilities/thinking-mode
- Discord: https://discord.gg/QR7SARHRxK
