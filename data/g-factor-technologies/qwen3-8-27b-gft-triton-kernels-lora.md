# g-factor-technologies/Qwen3.8-27B-GFT-Triton-Kernels-LoRA

## Resumen

Qwen3.8-27B-GFT-Triton-Kernels-LoRA es un adaptador LoRA sobre el modelo base Qwen/Qwen3.8-27B, desarrollado por g-factor-technologies, cuyo objetivo es reescribir módulos de PyTorch como kernels de GPU en Triton. El adaptador no es un modelo autónomo: requiere cargar el modelo base Qwen3.8-27B (27 000 millones de parámetros) y aplicar encima los pesos LoRA de rango 8 que se distribuyen en este repositorio.

El entrenamiento se realizó en dos fases: primero un ajuste supervisado (SFT) sobre el dataset GFT-Triton-Kernels-SFT-H100-Verified, y después un entrenamiento por refuerzo en un entorno de compilación y evaluación real sobre una NVIDIA H100, usando GRPO y CISPO. El modelo resultante genera un bloque de código Python que define una clase `ModelNew` con kernels `@triton.jit`, evaluada con el benchmark KernelBench (niveles 1 y 2).

La relevancia del adaptador reside en su enfoque de verificación en hardware real: cada respuesta del modelo se compila, se ejecuta y se cronometra en una H100 antes de recibir recompensa durante el RL. Esto lo convierte en un caso práctico de RL con verificación física, aunque sus mejoras de rendimiento frente al modelo base son modestas y acotadas al nivel 1 de KernelBench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.8-27B |
| Parametros totales | No disponible (adaptador LoRA de 0,2 GB; el modelo base es de 27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16 384 tokens configurados en vLLM para la evaluacion |
| Tipos de cuantizacion | No disponible (la evaluacion se hizo con base en BF16) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), con copia compatible con vLLM en `vllm/` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 aplicado sobre Qwen3.8-27B, un transformer denso de 27 000 millones de parámetros. El repositorio incluye dos copias de los pesos: la raíz usa la nomenclatura `model.layers.*` para Transformers y PEFT, mientras que la carpeta `vllm/` usa `model.language_model.layers.*` para ser compatible con el servidor vLLM. Ambas copias son idénticas salvo por los nombres de tensor.

El entrenamiento consta de dos etapas. La primera es un ajuste supervisado sobre el dataset GFT-Triton-Kernels-SFT-H100-Verified, compuesto por pares de módulos PyTorch y sus equivalentes en Triton verificados en H100. La segunda etapa es un entrenamiento por refuerzo en un gimnasio de kernels de GPU: cada respuesta se compila, se valida numéricamente (FP32 con `atol = rtol = 1e-4` sobre 5 entradas aleatorias) y se cronometra (media de 100 ejecuciones con eventos CUDA) frente a PyTorch eager en la misma GPU. Se emplean GRPO y CISPO como algoritmos de RL, con recompensa basada en corrección y velocidad. El checkpoint final se seleccionó entre los pasos 100, 150, 200 y 300 según su puntuación en el propio benchmark.

## Capacidades

- Generación de kernels Triton: dado un módulo PyTorch con `get_inputs()` y `get_init_inputs()`, produce una clase `ModelNew` con `forward` implementado mediante `@triton.jit`.
- Fusión de operadores: orientado a los niveles 1 (operadores individuales) y 2 (secuencias de operadores a fusionar) de KernelBench.
- Razonamiento nativo de Qwen3.8: soporta el modo de razonamiento con `reasoning_effort="medium"`, que mejora la corrección pero no la velocidad.
- Generación de código en un único bloque delimitado: la salida esperada es un bloque Python cercado.
- Capacidades heredadas del modelo base (generación de texto, código general, matemáticas), aunque el adaptador está especializado en kernels.
- Soporte multilingüe limitado al inglés según la model card.
- No se documenta soporte de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Optimización de capas lentas en modelos de producción: se pasa el módulo PyTorch problemático al adaptador y se obtiene una versión Triton que puede sustituir a la original si supera la verificación numérica y de velocidad.
- Generación de kernels para investigación en HPC: útil para prototipar operadores fusionados (por ejemplo, activación + normalización) antes de escribirlos a mano en CUDA.
- Aumento de datos para entrenamiento de compiladores: las salidas correctas pueden servir como pares de entrenamiento para otros modelos o para `torch.compile`.
- Evaluación comparativa de estrategias de RL: el adaptador y su dataset asociado permiten reproducir un pipeline de RL con verificación en hardware real (compilación, tolerancia FP32 y cronometraje en H100).
- Docencia y divulgación sobre Triton: los ejemplos generados ilustran técnicas de tiling, fusión y gestión de memoria en kernels reales.
- Integración en flujos de auto-tuning: combinado con `torch.compile(mode="max-autotune")`, puede generar candidatos que se comparan contra el autotuner oficial.
- Exploración de KernelBench nivel 1: con 47 de 100 problemas correctos en modo greedy, es adecuado para tareas de operadores individuales, no para fusiones complejas de nivel 2.

## Benchmarks y rendimiento

Resultados en KernelBench (Triton, niveles 1 y 2, 200 problemas, temperatura 0, sin thinking, 8 192 tokens máximos, H100 80GB HBM3, PyTorch 2.9.1, Triton 3.5.1, CUDA 13.0):

| Metrica | Modelo base | Tras SFT | Adaptador (SFT + RL) |
|---|---|---|---|
| Ejecutado (L1 / L2) | 83 / 76 | 81 / 92 | 83 / 94 |
| Correcto (L1 / L2) | 31 / 12 | 43 / 9 | 47 / 12 |
| Correcto y mas rapido que eager (L1 / L2) | 8 / 6 | 13 / 3 | 15 / 4 |
| fast₀ (correccion) | 21,5 % | 26,0 % | 29,5 % |
| fast₁ | 7,0 % | 8,0 % | 9,5 % |
| fast₁.₅ | 5,0 % | 5,0 % | 6,0 % |
| fast₂ | 3,5 % | 4,5 % | 5,0 % |
| fast₁ frente a `torch.compile(max-autotune)` | 12,5 % | 15,0 % | 16,0 % |

Con razonamiento en nivel medio (`reasoning_effort="medium"`, temperatura 0,6, 8 192 tokens compartidos entre razonamiento y respuesta):

| Metrica | Sin thinking | Con thinking (medium) | Cambio (pp, IC 95 %) |
|---|---|---|---|
| Correcto | 29,5 % | 41,0 % | +11,5 [+6,0; +17,0] |
| Correcto (L1 / L2) | 47 / 12 | 59 / 23 | — |
| fast₁ vs eager | 9,5 % | 11,0 % | +1,5 [−2,5; +5,5] |
| fast₁ vs `torch.compile` | 16,0 % | 18,0 % | +2,0 [−1,5; +5,5] |
| Respuestas que agotan los 8 192 tokens | — | 56 de 200 | — |

El kernel correcto mediano corre a 0,98× de eager. Las mejoras de velocidad de 1 a 3 problemas están dentro del ruido. No se han publicado resultados de MMLU, HumanEval o GSM8K para este adaptador.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB, pero requiere cargar el modelo base Qwen3.8-27B en BF16 (aproximadamente 54 GB de VRAM).
- GPU recomendadas: NVIDIA H100 80GB (configuración usada en la evaluación), A100 80GB; en consumer, no cabe en RTX 4090 (24 GB) sin cuantización del modelo base.
- Con cuantización del base a 4 bits podría intentarse en GPUs de 24-32 GB, pero no se documenta ni se ha validado en la model card.
- Despliegue: vLLM con `--enable-lora --max-lora-rank 8 --max-model-len 16384`, indicando el módulo LoRA desde la carpeta `vllm/`. También es posible cargarlo con Transformers y PEFT usando la copia raíz.
- Latencia y throughput: no disponibles de forma agregada; la evaluación usa una respuesta greedy por problema con hasta 8 192 tokens nuevos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-GFT-Triton-Kernels-LoRA | LoRA sobre 27B | 16 384 (config. vLLM) | Kernels Triton, RL verificado en H100 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27B | No disponible | Modelo generalista | No disponible | Hugging Face |
| KernelBench (referencia del paper) | No aplica | No aplica | Benchmark de kernels CUDA en L40S | No aplica | GitHub / arXiv |

No se dispone de datos de otros adaptadores LoRA especializados en kernels Triton para una comparación directa.

## Limitaciones y advertencias

- El adaptador no es un modelo autónomo: sin el base Qwen3.8-27B no funciona.
- La mejora de velocidad frente a eager es pequeña (de 14 a 19 de 200 problemas); diferencias de 1 a 3 problemas están dentro del ruido estadístico.
- El nivel 2 no mejora en corrección (12 kernels correctos antes y después); el modelo rara vez produce fusiones reales.
- El checkpoint se eligió sobre el mismo benchmark que se reporta, lo que hace la cifra ligeramente optimista; los resultados provienen de una sola semilla.
- Con razonamiento, 56 de 200 respuestas agotan los 8 192 tokens antes de terminar; un presupuesto mayor probablemente subiría la puntuación.
- No se debe comparar directamente con el paper de KernelBench: este usó CUDA sobre L40S, con otros subconjuntos, intentos, baselines y tolerancias.
- Riesgo de alucinación de APIs de Triton o de parámetros de `@triton.jit`: la verificación numérica en producción es imprescindible.
- Idioma limitado al inglés según la model card.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B debe revisarse por separado.
- No se documentan sesgos específicos; hereda los del modelo base.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/g-factor-technologies/Qwen3.8-27B-GFT-Triton-Kernels-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de SFT: https://huggingface.co/datasets/g-factor-technologies/GFT-Triton-Kernels-SFT-H100-Verified
- KernelBench (repositorio): https://github.com/ScalingIntelligence/KernelBench
- Paper de KernelBench: https://arxiv.org/abs/2502.10517
- Articulo de fondo (CUDA vs. Triton, fusion, tiling, torch.compile): https://www.g-ftech.com/blog/gpu-kernels-cuda-triton-torch-compile-kernelbench
- Articulo de la parte 2 (SFT + RL en gimnasio de GPU): https://www.g-ftech.com/blog/triton-kernels-27b-sft-rl-gpu-gym-kernelbench
- Seccion de lectura de KernelBench (criterios de comparacion): https://www.g-ftech.com/blog/gpu-kernels-cuda-triton-torch-compile-kernelbench#reading-kernelbench
