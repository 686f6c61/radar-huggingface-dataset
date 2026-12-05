# logos42/hibs-jeep

## Resumen

Hibs Jeep es un modelo de investigación de tipo encoder-decoder de aproximadamente 300 millones de parámetros, publicado por el usuario logos42 en Hugging Face. Su particularidad es que combina un encoder de texto bidireccional de estilo JEPA (Joint-Embedding Predictive Architecture) con un planificador latente de cuatro pasos y un decoder causal, una arquitectura poco habitual en modelos de generación de código. Está pensado para la generación de funciones cortas y para la emisión de trazas de llamadas a herramientas (tool calls) en formato JSON.

El modelo se entrenó mediante SFT sobre pares instrucción-código y esquemas de herramientas, seguido de una fase de RL con recompensa verificable (RLOO/GRPO) basada en la ejecución de tests unitarios. A pesar de este pipeline, los resultados son muy limitados: HumanEval y MBPP obtienen 0 de acierto, y solo funciona de forma razonable en tareas cortas dentro de la distribución de entrenamiento (alrededor del 91 % tras RL en las tareas vistas, pero solo 1 de 9 en tareas retenidas).

Es relevante ahora como artefacto de investigación sobre planificación latente y RL con señal verificable, no como modelo de producción. Su ventana de prompt es de 512 tokens y la de generación de 256 tokens, con vocabulario GPT-2 BPE de 50 257 entradas. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder con encoder JEPA bidireccional, planificador latente (K=4) y decoder causal con cross-attention |
| Parametros totales | ~300M (156,97M entrenables durante SFT: decoder + planner + LoRA r=32 del encoder) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens de prompt (ventana de entrada) + 256 tokens de objetivo (generación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, code |
| Licencia | apache-2.0 |
| Formato de pesos | .pth (checkpoint PyTorch con pesos y configuración) |

## Arquitectura y entrenamiento

La arquitectura consta de tres bloques. Un encoder de texto JEPA de 12 capas, dimensión 768, 12 cabezas, bidireccional y con positional embeddings sinusoidales de 512 posiciones, que procesa el prompt. Un planificador latente de 4 pasos, 768 dimensiones y 8 cabezas, que hace cross-attention sobre la representación del prompt, aplica una actualización MLP residual en cada paso y normaliza L2 el estado en cada iteración para evitar deriva. Finalmente, un decoder causal de 12 capas, 768 dimensiones y 12 cabezas con cross-attention, que atiende a la memoria compuesta por los 4 tokens de plan más hasta 512 tokens del prompt. El vocabulario es GPT-2 BPE (50 257) con embedding de salida atado.

El entrenamiento se realizó en varias fases: SFT dominado por código (23 893 pares, 29 865 pasos), SFT con ventana de 512 (32 893 pares, 65 784 pasos), SFT del planificador (65 784 pasos), SFT largo con 6 épocas adicionales (98 676 pasos) y una fase de RL con RLOO/GRPO (800 pasos) sobre 11 tareas verificables con recompensa basada en tests unitarios (1.0 si pasa los tests, +0.1 si el código parsea), sin modelo de recompensa ni crítico. Los datos provienen de iamtarun/python_code_instructions_18k_alpaca, NousResearch/hermes-function-calling-v1, glaiveai/glaive-function-calling-v2 y un subconjunto filtrado por código de teknium/OpenHermes-2.5.

## Capacidades

- Generación de texto y código para funciones cortas dentro de la distribución de entrenamiento (por ejemplo, reverse_string, is_prime, sum_list).
- Emisión de JSON de llamadas a funciones con una tasa de formato válido de aproximadamente el 50 %.
- Planificación latente multi-paso mediante el planificador normalizado de 4 pasos.
- Razonamiento latente inyectado como memoria adicional de cross-attention en el decoder.
- Soporte de prompts con esquemas de herramientas en formato JSON dentro de la ventana de 512 tokens.
- Capacidades multilingües limitadas a inglés y código.
- No dispone de modo thinking explícito ni de capacidades de visión o audio.

## Casos de uso

- Investigación sobre planificación latente: el planificador de 4 pasos con normalización L2 permite estudiar cómo afecta la memoria de plan a la generación, comparándolo con decoders que solo atienden a features de encoder.
- Experimentos de RL con recompensa verificable: el pipeline RLOO/GRPO con tests unitarios sirve como base reproducible para investigar señales de recompensa sin modelo de recompensa.
- Generación de funciones triviales en entornos controlados: tareas cortas y bien delimitadas (invertir cadenas, comprobar primos, sumar listas) donde el modelo alcanza hasta un 91 % tras RL en tareas vistas.
- Prototipado de emisión de JSON de tool calls: útil para estudiar la tasa de formato válido (~50 %) en pipelines de agentes, aunque no para selección fiable de función.
- Estudio de generalización fuera de distribución: el modelo ofrece una curva de generalización medible (0,909 en train11 frente a 0,100 en holdout9) útil para analizar sobreajuste.
- Docencia y experimentación con arquitecturas JEPA aplicadas a texto: el código en textjepa/ y el ejemplo mínimo permiten reproducir el pipeline en CPU o GPU modesta.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| HumanEval pass@1 (164) | 0 / 164 |
| MBPP pass@1 (100) | 0 / 100 |
| 20 tareas simples in-domain (estricto) | 8 / 20 (40 %) |
| 20 tareas in-domain (renombrado de función permitido) | 11 / 20 (55 %) |
| Tasa de formato JSON de tool call | 0,50 |
| Precisión de selección de herramienta (dado esquema) | 0 / 4 |

Curva de generalización:

| Checkpoint | train11 | holdout9 | HumanEval |
|---|---|---|---|
| planner SFT | 0,182 | 0,000 | 0/60 |
| long SFT (10 ep) | 0,500 | 0,000 | 0/60 |
| + RL 800 pasos | 0,909 | 0,100 | 0/60 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en fp32 (300M parámetros), menos de 1 GB en fp16; el checkpoint .pth ocupa 0,6 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en GTX 1650, RTX 3060, RTX 4090 y similares.
- Opciones de despliegue: carga directa con PyTorch y transformers (tokenizer GPT-2); no hay integración publicada con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hibs Jeep | ~300M | 512 + 256 | 0/164 | Apache 2.0 | Hugging Face |
| CodeT5+ 220M | 220M | 512 | ~12 % (referencia pública) | Apache 2.0 | Hugging Face |
| StarCoder2-3B | 3B | 16 384 | ~30 % (referencia pública) | BigCode OpenRAIL-M | Hugging Face |

No se dispone de comparativas directas publicadas por el autor. Los valores de referencia de CodeT5+ y StarCoder2-3B son orientativos y no provienen de la información proporcionada.

## Limitaciones y advertencias

- No resuelve benchmarks estándar de algoritmos: HumanEval y MBPP son 0.
- Solo genera código correcto para tareas cortas dentro de la distribución de entrenamiento.
- Alta sensibilidad a la formulación del prompt; pequeñas variaciones degradan la salida.
- Emite JSON de llamadas a funciones pero no selecciona de forma fiable la función correcta (0/4).
- Generalización muy débil fuera de las tareas vistas (1/9 en holdout, sensible al muestreo).
- Ante prompts simbólicos o prefijos de código largos, recurre a plantillas memorizadas.
- Riesgo elevado de alucinación en código fuera de dominio.
- Es un artefacto de investigación, no un modelo de producción.
- Licencia Apache 2.0 permite uso comercial, pero el rendimiento real desaconseja cualquier despliegue productivo.
- Idiomas limitados a inglés y código; no hay soporte de castellano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/logos42/hibs-jeep
- Dataset iamtarun/python_code_instructions_18k_alpaca: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Dataset glaiveai/glaive-function-calling-v2: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
- Dataset teknium/OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Tokenizer GPT-2: https://huggingface.co/gpt2
