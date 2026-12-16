# CloudGoat/Samothrace-4B

## Resumen

Samothrace-4B es un experimento de investigación de CloudGoat sobre el modelo base Qwen/Qwen3.5-4B. La idea central es convertir el transformer en un modelo de profundidad recurrente: las capas 8 a 19 (tres bloques compuestos por 3 capas Gated DeltaNet y 1 capa de atención completa) se ejecutan dos veces (K=2) mientras que las capas 0-7 y 20-31 se ejecutan una sola vez. La segunda pasada incorpora su propio adaptador LoRA (r=16) y una puerta aprendida por canal, inicializada a cero, de modo que con a=0 el modelo es bit-idéntico al Qwen3.5-4B original.

El repositorio publica únicamente la parte entrenable (11,4 millones de parámetros en fp32): los pesos base se descargan de Qwen/Qwen3.5-4B. El ajuste se realizó mediante SFT sobre 10,0 millones de tokens repartidos entre matemáticas, código y agentes con tool calling, con un presupuesto de 7,5 horas en 2× T4 de Kaggle. Es relevante como prueba de concepto de recurrent depth aplicada a un modelo híbrido DeltaNet/atención y porque publica el código de inferencia completo (modeling_samothrace.py y samothrace_inference.py) para reproducir el bucle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer sobre Qwen3.5-4B (híbrida Gated DeltaNet + atención completa), con bucle en capas 8-19 (K=2) |
| Parametros totales | 4B (base Qwen3.5-4B) + 11,4 M entrenables (LoRA r=16 y puerta por canal) |
| Parametros activos | No es MoE |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible (el adaptador se publica en fp32; la base en el formato de Qwen3.5-4B) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (samothrace_k2_adapter.safetensors) + config JSON; los pesos base se descargan de Qwen/Qwen3.5-4B |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, una arquitectura híbrida con capas Gated DeltaNet (atención lineal recurrente) y capas de atención completa. Samothrace repite las capas 8-19, que forman tres bloques de 3× Gated DeltaNet + 1× atención completa, aplicando una segunda pasada con un LoRA propio (r=16) y una puerta por canal a ∈ R^2560 inicializada a cero: h ← h + a ⊙ (Core(h; W + ΔW₂) − h). El bucle añade ranuras propias de KV y de estado recurrente para la segunda pasada y cuesta aproximadamente 1,4× el coste de un forward de Qwen3.5-4B por token (equivalente a 44 capas de 32).

El entrenamiento es SFT puro sobre 10,0 millones de tokens y 3.418 muestras de hasta 6.144 tokens: 3,0 M de matemáticas (DAPO-Math-17k destilado con Qwen3-235B-A22B-Thinking), 3,5 M de código (Qwen3.5-27B-DeepCoder-SFT y hardtests-sft-qwen3.5-27b) y 3,5 M de agentes (Nemotron-SFT-Agentic-v2, tool calling multi-paso e interacción). El valor de K se muestrea por muestra (K=2 en el 35 %, K=3 en el 65 %) y en el 20 % de las muestras K=3 se aplica una KL de consistencia entre atajos KL(p_K3 ‖ p_K2). Optimizador AdamW, lr de LoRA 2e-4, lr de la puerta 3e-3, schedule coseno, fp16 con loss scaling, atención por chunks de query y checkpointing de activaciones por capa. La media final de |a| es 0,092.

## Capacidades

- Generación de texto con modo pensamiento (thinking mode) sobre el modelo base Qwen3.5-4B.
- Razonamiento matemático: resolución de problemas tipo MATH-500 con presupuesto de pensamiento configurable.
- Generación de código: HumanEval pass@1 del 87,2 % con K=2 y decodificación greedy.
- Tool calling y agentes multi-paso, entrenado explícitamente con Nemotron-SFT-Agentic-v2.
- Razonamiento interactivo en entornos de agente (interactive agent) con pérdida held-out de 0,469 frente a 0,671 en K=1.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Investigación sobre recurrent depth: el repositorio incluye el código completo del bucle, la puerta y las cachés KV/DeltaNet, lo que permite reproducir y extender el experimento sobre otros modelos híbridos.
- Resolución de problemas matemáticos con presupuesto de cómputo controlado: el modelo reduce el número medio de tokens generados en MATH-500 de 2.347 a 1.980 manteniendo una precisión superior (42,4 % frente a 23,6 %), útil en pipelines donde el coste por consulta está acotado.
- Generación de código asistida en entornos de desarrollo: con 87,2 % de pass@1 en HumanEval y una media de 518 tokens generados (frente a 1.166 en la base), encaja en autocompletado y generación de funciones con latencia contenida.
- Agentes con tool calling en flujos multi-paso: el entrenamiento con Nemotron-SFT-Agentic-v2 reduce la pérdida held-out de 0,704 a 0,581, lo que lo hace apto para prototipos de agentes que encadenan llamadas a herramientas.
- Evaluación comparativa de arquitecturas: sirve como control experimental para medir cuánto de la mejora proviene del bucle frente al SFT, aunque el autor advierte de que falta el control LoRA sin bucle.
- Despliegue en hardware modesto para prototipado: el adaptador ocupa solo 11,4 M de parámetros y el modelo se entrenó en 2× T4, por lo que la inferencia cabe en GPUs de consumo con la cuantización adecuada de la base.
- Estudio de eficiencia de decodificación: el coste de 1,4× por token frente a la base permite analizar el compromiso entre profundidad efectiva y throughput en modelos híbridos.

## Benchmarks y rendimiento

| Benchmark | K=1 (base Qwen3.5-4B) | K=2 (Samothrace-4B-Preview) | K=3 |
|---|---|---|---|
| MATH-500 (n=144) | 23,6 % | 42,4 % | 39,6 % |
| HumanEval (n=164, pass@1) | 85,4 % | 87,2 % | 86,0 % |
| Tokens medios generados, MATH-500 | 2.347 | 1.980 | 2.011 |
| Tokens medios generados, HumanEval | 1.166 | 518 | 553 |

Configuración: decodificación greedy, thinking mode, presupuesto de 2.048 tokens de pensamiento con budget forcing y hasta 384 tokens de respuesta. MATH-500 es un subconjunto aleatorio de 144 problemas; HumanEval está completo. El autor advierte de que la ganancia K=1→K=2 mezcla el efecto del SFT con el del bucle, que no se ha ejecutado un control LoRA sin bucle con el mismo presupuesto y que el tope de 2.048 tokens trunca la mayoría de las soluciones de MATH-500, por lo que los números absolutos quedan muy por debajo de los de Qwen3.5-4B con presupuesto completo. No hay resultados de AIME, LiveCodeBench ni BFCL.

Pérdida held-out sobre la distribución de SFT (K=1 / K=2 / K=3): matemáticas 0,297 / 0,248 / 0,246; código DeepCoder 0,390 / 0,299 / 0,292; código hardtests 0,883 / 0,676 / 0,657; tool calling de agente 0,704 / 0,581 / 0,574; agente interactivo 0,671 / 0,469 / 0,460.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 4B parámetros en la base, la inferencia en fp16 requiere del orden de 8-10 GB de VRAM más las ranuras adicionales de KV y estado recurrente de la segunda pasada; el adaptador en fp32 añade unos 46 MB.
- GPU recomendadas: no se especifican. El entrenamiento se realizó en 2× T4 (16 GB cada una) con DDP, atención por chunks y checkpointing de activaciones, lo que indica que la inferencia cabe en GPUs de consumo de gama media-alta.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3090/4090 (24 GB) y en GPUs de 12-16 GB con cuantización de la base.
- Opciones de despliegue: el repositorio proporciona un cargador propio (samothrace_inference.py) sobre transformers con soporte de Qwen3.5; se recomienda flash-linear-attention en GPU. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la decodificación cuesta aproximadamente 1,4× un forward de Qwen3.5-4B por token (44 de 32 capas de cómputo). No se publican cifras absolutas de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Samothrace-4B (K=2) | 4B + 11,4 M adaptador | No disponible | 42,4 % (n=144, tope 2.048) | 87,2 % | Apache-2.0 | Hugging Face (adaptador) |
| Qwen3.5-4B (base, K=1) | 4B | No disponible | 23,6 % (mismo presupuesto) | 85,4 % | Apache-2.0 | Hugging Face |
| Samothrace-4B (K=3) | 4B + adaptador | No disponible | 39,6 % | 86,0 % | Apache-2.0 | No publicado como release |

No se dispone de datos de otros modelos comparables de 4B en la información proporcionada.

## Limitaciones y advertencias

- Lanzamiento de investigación: no hay ajuste de seguridad más allá del modelo base.
- Evaluado sobre subconjuntos pequeños y con un presupuesto de pensamiento corto (2.048 tokens); no hay cifras de AIME, LiveCodeBench ni BFCL.
- La etapa de RL (GRPO) no se ha aplicado.
- La comparación K=1→K=2 mezcla el efecto del SFT con el del bucle; falta un control LoRA sin bucle con el mismo presupuesto.
- El tope de 2.048 tokens trunca la mayoría de las soluciones de MATH-500, por lo que los números absolutos no son comparables con los de Qwen3.5-4B a presupuesto completo.
- K=3 se entrenó conjuntamente pero no superó a K=2, por lo que la configuración publicada es K=2.
- El repositorio solo contiene el adaptador; es obligatorio descargar Qwen/Qwen3.5-4B y usar el código de inferencia incluido, que no es compatible con servidores estándar sin adaptación.
- El coste de decodificación es aproximadamente 1,4× el de la base y el bucle añade ranuras propias de KV y estado recurrente.
- Idiomas soportados y sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Qwen3.5-4B impone sus propias condiciones, que deben verificarse.

## Enlaces

- Hugging Face: https://huggingface.co/CloudGoat/Samothrace-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset DAPO-Math-17k (destilado): https://huggingface.co/datasets/Yang-Zhou/DAPO-Math-17k-Qwen3-235B-A22B-Thinking-2507-rejection-distill
- Dataset Qwen3.5-27B-DeepCoder-SFT: https://huggingface.co/datasets/zake7749/Qwen3.5-27B-DeepCoder-SFT
- Dataset hardtests-sft-qwen3.5-27b: https://huggingface.co/datasets/ZhuofengLi/hardtests-sft-qwen3.5-27b
- Dataset Nemotron-SFT-Agentic-v2: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Agentic-v2
- Librería flash-linear-attention: no disponible como enlace en la información proporcionada
