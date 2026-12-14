# LucyShashank/grpo-paper_base_grpo-qwen2.5-1.5b-instruct-dapo_math_17k

## Resumen

`LucyShashank/grpo-paper_base_grpo-qwen2.5-1.5b-instruct-dapo_math_17k` es un checkpoint experimental publicado por el usuario LucyShashank en Hugging Face, resultado de aplicar GRPO (Group Relative Policy Optimization) con el framework GRPO-Composer sobre el modelo base Qwen2.5-1.5B-Instruct. El entrenamiento se realizó con RLVR (Reinforcement Learning with Verifiable Rewards) sobre el dataset matemático `dapo_math_17k` y finalizó las 258 iteraciones previstas, lo que lo convierte en un artefacto de investigación reproducible para estudiar técnicas de RL aplicadas a modelos pequeños.

El modelo conserva la arquitectura Qwen2 (transformer denso de 1.777 millones de parámetros) y el tokenizador del checkpoint base, por lo que es directamente cargable con `AutoModelForCausalLM.from_pretrained` o vLLM. Su relevancia es metodológica: documenta métricas paso a paso (pérdida de política, KL, entropía, recompensas de validación) y sirve como referencia para experimentos de RLVR con modelos de 1,5B en tareas de matemáticas.

No es un modelo destinado a producción: el autor no proporciona licencia explícita, no declara idiomas soportados y el rendimiento reportado en la validación matemática es bajo (accuracy media@1 de 0,1057), lo que sugiere que el ajuste de RL no ha mejorado de forma sustancial las capacidades aritméticas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2) |
| Parametros totales | 1.777.088.000 (1,78B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (heredada de Qwen2.5-1.5B-Instruct; no declarada en la ficha) |
| Tipos de cuantizacion | No disponible (checkpoint en bfloat16; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (merged bfloat16), config.json, tokenizer.json |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer denso de 1,78B parámetros con el tokenizador estándar de Qwen2.5. Sobre esa base se aplicó GRPO (Group Relative Policy Optimization) mediante el framework GRPO-Composer, integrado con verl y con el esquema de recompensas verificables RLVR sobre el preset de dataset `dapo_math_17k`. El entrenamiento completó 258 de 258 pasos, con un registro completo de métricas en `training_metrics.csv` y estado de reanudación en `_composer_resume/`.

Las métricas finales reportadas incluyen entropía del actor de 0,523, pérdida KL de 0,0164, pérdida de policy gradient de 0,000143 y una recompensa media de validación en `math_dapo` de -0,7885. La accuracy media@1 en validación matemática es de 0,1057, un valor bajo que sugiere que el ajuste de RL no ha producido una mejora sustancial en la resolución de problemas matemáticos respecto al comportamiento esperable del modelo base. No se declara número de tokens de entrenamiento, composición detallada del dataset ni uso de DPO/RLHF adicional.

## Capacidades

- Generación de texto conversacional heredada de Qwen2.5-1.5B-Instruct (chat multi-turno con plantilla de Qwen).
- Razonamiento y resolución de problemas matemáticos (objetivo declarado del entrenamiento con `dapo_math_17k`), aunque el rendimiento medido en validación es bajo.
- Generación de código y matemáticas básicas, en línea con las capacidades del modelo base.
- Soporte de tool calling / function calling: no disponible de forma explícita en la ficha (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita.
- Capacidades multilingües: no declaradas; el modelo base Qwen2.5 soporta múltiples idiomas, pero la ficha no lo confirma.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en RLVR: reproducir o comparar experimentos de GRPO sobre modelos pequeños usando el checkpoint y las métricas registradas en `training_metrics.csv`.
- Análisis de dinámica de entrenamiento: estudiar la evolución de entropía, KL y recompensa a lo largo de los 258 pasos para calibrar hiperparámetros de GRPO.
- Fine-tuning posterior: usar el checkpoint como punto de partida para nuevos experimentos de RL o SFT sobre tareas matemáticas, aprovechando el estado de reanudación en `_composer_resume/`.
- Evaluación comparativa de métodos de RL: contrastar GRPO frente a otras variantes (PPO, DAPO) sobre el mismo preset `dapo_math_17k` y el mismo modelo base.
- Prototipado de pipelines de generación conversacional en entornos de investigación con recursos limitados, dado el tamaño de 1,78B parámetros.
- Generación de código y asistencia técnica básica en demos internas, siempre que se valide el comportamiento cualitativo antes de exponerlo a usuarios.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| `val-core/math_dapo/acc/mean@1` | 0,105747 |
| `val-aux/math_dapo/reward/mean@1` | -0,788506 |
| `val-aux/math_dapo/score/mean@1` | -0,788506 |
| `actor/entropy` | 0,523191 |
| `actor/kl_loss` | 0,016443 |
| `actor/pg_loss` | 0,000142895 |
| `actor/reg_term` | 0,00822152 |
| `critic/score/mean` | -0,84375 |
| `response_length/mean` | 631,16 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 3,5-4 GB para los pesos (1,78B × 2 bytes) más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: aproximadamente 2 GB; en 4 bits: aproximadamente 1-1,5 GB (no se publican variantes cuantizadas oficiales).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para bfloat16; RTX 3060/4060, RTX 4090, A100, H100 son suficientes y sobradas para este tamaño.
- Cabe en GPU de consumo: sí, en RTX 3060 12GB, RTX 4060 Ti 16GB, RTX 4090 y superiores; también en GPUs de 8 GB con cuantización.
- Opciones de despliegue: transformers (`AutoModelForCausalLM.from_pretrained`), vLLM, text-generation-inference (el repo incluye el tag `text-generation-inference` y `endpoints_compatible`); no se publican GGUF ni Ollama, aunque pueden generarse a partir de los safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `LucyShashank/grpo-paper_base_grpo-qwen2.5-1.5b-instruct-dapo_math_17k` | 1,78B | No disponible | acc@1 math_dapo: 0,1057 | No disponible | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1,54B | 32K (según ficha oficial de Qwen) | No comparable directamente (no RLVR) | Apache 2.0 (según Qwen) | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,78B | 32K (según ficha oficial) | No disponible en esta ficha | MIT (según DeepSeek) | Hugging Face |

La comparativa se limita a modelos de la misma familia y tamaño; no se dispone de datos de benchmarks del modelo evaluado frente a estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia del checkpoint, lo que impide confirmar si el uso comercial está permitido. El modelo base Qwen2.5-1.5B-Instruct suele publicarse bajo Apache 2.0, pero la ficha de este derivado no lo confirma.
- Rendimiento matemático bajo en validación: accuracy media@1 de 0,1057 y recompensa media negativa (-0,7885), lo que indica que el ajuste de RL no ha producido mejoras claras y puede degradar el comportamiento del modelo base en tareas fuera del dominio entrenado.
- Riesgo de alucinación: heredado del modelo base; sin evaluación específica de fidelidad factual en la ficha.
- Idiomas no declarados: no se confirma el soporte multilingüe del checkpoint ajustado, aunque el modelo base lo soporta.
- Sesgos conocidos: no documentados en la ficha; se heredan los del modelo base Qwen2.5-1.5B-Instruct.
- Contexto no declarado: la longitud de contexto no figura en la ficha; debe asumirse la del modelo base, pero conviene verificarla antes de usarlo en producción.
- Checkpoint de investigación: el autor lo describe como sincronización automática de GRPO-Composer, sin validación cualitativa publicada ni evaluación en tareas generales.
- Tamaño del repositorio elevado (92,4 GB) por incluir estado de reanudación y métricas; no es un artefacto optimizado para despliegue.
- Etiquetas think: la ficha no menciona etiquetas think ni modo de razonamiento explícito; no debe asumirse su presencia.

## Enlaces

- Hugging Face: https://huggingface.co/LucyShashank/grpo-paper_base_grpo-qwen2.5-1.5b-instruct-dapo_math_17k
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio del autor en Hugging Face: https://huggingface.co/LucyShashank
- No se han encontrado en la búsqueda web papers, blogs, repositorios de código ni demos adicionales asociados a este checkpoint.
