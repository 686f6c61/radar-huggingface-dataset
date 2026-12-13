# mopdEvaluation/Qwen3.5-4B-GRPO-ALFWorld

## Resumen

Qwen3.5-4B-GRPO-ALFWorld es un ajuste fino del modelo base Qwen3.5-4B de Alibaba, publicado por el perfil mopdEvaluation. Se trata de un modelo multimodal de tipo image-text-to-text entrenado con GRPO (Group Relative Policy Optimization) sobre el entorno ALFWorld, un benchmark de tareas de agente basado en texto que simula un hogar doméstico. El resultado es un modelo especializado en razonamiento multi-paso y ejecución de acciones dentro de entornos interactivos, partiendo de la base generalista de Qwen3.5.

El modelo base Qwen3.5-4B emplea una arquitectura híbrida que combina Gated DeltaNet (atención lineal) con Gated Attention y capas feed-forward densas, organizadas en 32 capas con una dimensión oculta de 2560. Integra un codificador visual y fue preentrenado con fusión temprana de tokens multimodales, lo que le permite procesar imágenes y texto de forma conjunta. El ajuste con GRPO sobre ALFWorld lo orienta hacia tareas de agente con recompensas verificables.

Con 4.659.865.088 parámetros y una ventana de contexto nativa de 262.144 tokens (extensible hasta 1.010.000), este checkpoint es relevante para investigadores que trabajan en agentes basados en RL, evaluación de razonamiento encadenado y despliegue de modelos multimodales de tamaño medio en hardware asequible. La licencia Apache 2.0 facilita su uso comercial y su integración en pipelines de investigación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet (atención lineal) + Gated Attention + FFN densa; LM causal con codificador visual |
| Parámetros totales | 4.659.865.088 (aproximadamente 4B) |
| Parámetros activos | No aplica (no es MoE en este tamaño; el layout descrito es denso con atención híbrida) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 |
| Tipos de cuantización | No disponible (el repo contiene safetensors en precisión original; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | 201 idiomas y dialectos según la model card del base; no se detalla lista específica para este fine-tune |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B presenta un layout híbrido de 32 capas organizado como 8 bloques de la forma 3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN). Las capas Gated DeltaNet usan 32 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128; las capas Gated Attention usan 16 cabezas para Q y 4 para KV con dimensión 256 y RoPE de 64 dimensiones. La FFN tiene dimensión intermedia 9216, el embedding de tokens es de 248.320 (con padding) y la salida LM está atada al embedding. Incluye entrenamiento con Multi-Token Prediction (MTP) multi-paso.

El preentrenamiento del base combina texto e imágenes con fusión temprana de tokens multimodales y, según la model card, alcanza paridad con Qwen3 en razonamiento, código, agentes y comprensión visual. El post-entrenamiento incluye RL a escala con entornos multi-agente. Este checkpoint concreto aplica GRPO sobre ALFWorld: el modelo recibe observaciones textuales del entorno doméstico, genera acciones y se optimiza mediante recompensas basadas en la consecución de tareas. No se detalla en la información disponible el número de tokens de entrenamiento del fine-tune, la composición exacta del dataset ni hiperparámetros de GRPO.

## Capacidades

- Generación de texto y razonamiento multi-paso, incluyendo cadenas de pensamiento (etiquetas think) heredadas del base.
- Comprensión de imágenes y texto conjuntamente (pipeline image-text-to-text), gracias al codificador visual del base.
- Ejecución de tareas de agente en entornos interactivos: el fine-tune con GRPO sobre ALFWorld lo entrena para interpretar observaciones, planificar y emitir acciones válidas.
- Razonamiento encadenado orientado a recompensas verificables, útil para tareas donde el éxito se puede comprobar automáticamente.
- Capacidades multilingües amplias (201 idiomas y dialectos en el base).
- Soporte de tool calling / function calling heredado de la familia Qwen3.5 (no verificado específicamente en este checkpoint).
- Capacidad de manejar contextos muy largos (262K nativos), útil para historiales de interacción extensos.
- Entrenamiento con MTP (Multi-Token Prediction), que puede acelerar la decodificación especulativa en inferencia.

## Casos de uso

- Investigación en agentes RL: evaluar y reproducir experimentos de GRPO sobre ALFWorld, comparando curvas de recompensa y tasas de éxito con otros checkpoints del mismo entorno.
- Benchmarking de razonamiento encadenado: usar el modelo como referencia para medir la capacidad de planificación multi-paso en tareas domésticas simuladas y analizar dónde falla la cadena de acciones.
- Desarrollo de asistentes para entornos simulados: integrar el modelo en simuladores de hogar o de logística para generar secuencias de acciones válidas a partir de observaciones textuales.
- Evaluación de robustez multimodal: aprovechar el codificador visual del base para probar cómo afecta la entrada de imágenes a las decisiones del agente en tareas que combinan percepción y acción.
- Generación de datos sintéticos de trayectorias: usar el modelo para producir rollouts de acciones en ALFWorld que sirvan como datos de entrenamiento para modelos más pequeños o para análisis de políticas.
- Estudio de generalización de RL: comparar el comportamiento de este checkpoint con el base sin fine-tune para aislar el efecto del entrenamiento con GRPO en tareas fuera de distribución.
- Despliegue en investigación con contexto largo: procesar historiales de interacción de decenas de miles de tokens en tareas de agente sin truncamiento, gracias a la ventana de 262K tokens.

## Benchmarks y rendimiento

La model card del base incluye resultados de benchmarks de lenguaje para Qwen3.5-4B. Se reproducen a continuación los valores disponibles en la información proporcionada (no se dispone de resultados específicos del fine-tune GRPO-ALFWorld):

| Benchmark | Qwen3.5-4B | Qwen3.5-9B | Qwen3-30BA3B-Thinking-2507 | Qwen3-Next-80B-A3B-Thinking | GPT-OSS-20B | GPT-OSS-120B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 79.1 | 82.5 | 80.9 | 82.7 | 74.8 | 80.8 |
| MMLU-Redux | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto |

No se han publicado en la información disponible resultados de benchmarks específicos del checkpoint GRPO-ALFWorld (tasas de éxito en ALFWorld, curvas de recompensa ni métricas de agente).

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 9,3 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 16-24 GB para contextos moderados.
- En cuantización de 8 bits: alrededor de 5 GB de pesos; en 4 bits: alrededor de 2,5-3 GB, aunque no se distribuyen variantes cuantizadas oficiales en el repo.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en producción con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para FP16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en FP16 con contexto limitado; en GPUs de 8-12 GB requiere cuantización.
- Opciones de despliegue: transformers, vLLM, SGLang y KTransformers según la model card del base; llama.cpp/Ollama no están confirmados para esta arquitectura híbrida.
- Latencia y throughput: no disponibles en la información proporcionada. La arquitectura híbrida con atención lineal busca reducir el coste de contextos largos, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Qwen3.5-4B-GRPO-ALFWorld (este) | 4,66B | 262K (ext. 1,01M) | Apache 2.0 | Agente RL sobre ALFWorld, multimodal |
| Qwen3.5-4B-Base | 4B | 262K (ext. 1,01M) | Apache 2.0 | Base generalista multimodal |
| Qwen3.5-9B | 9B | no disponible en el extracto | Apache 2.0 (presumible) | Base generalista multimodal de mayor tamaño |
| GPT-OSS-20B | 20B | no disponible | no disponible | Modelo generalista de referencia en la tabla del base |

La comparación directa con alternativas especializadas en ALFWorld no está disponible en la información proporcionada. El checkpoint se distingue del base por el ajuste con GRPO, no por cambios arquitectónicos.

## Limitaciones y advertencias

- Especialización estrecha: el fine-tune con GRPO sobre ALFWorld puede degradar el rendimiento generalista del base en tareas ajenas al entorno de agente; conviene evaluarlo antes de usarlo fuera de ese dominio.
- Sesgos: no se documentan análisis de sesgo específicos para este checkpoint; hereda los del base Qwen3.5, no cuantificados en la información disponible.
- Riesgo de alucinación: presente como en cualquier LM; en tareas de agente puede manifestarse como acciones inválidas o planes que no se corresponden con el estado del entorno.
- Idiomas: aunque el base soporta 201 idiomas, no se verifica que el fine-tune conserve esa cobertura; el entrenamiento en ALFWorld es predominantemente en inglés.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el checkpoint tiene 0 descargas y 0 likes, sin validación comunitaria.
- No se distribuyen cuantizaciones oficiales; el despliegue en hardware limitado requiere cuantizar manualmente, con riesgo de degradar el comportamiento del agente.
- La información sobre hiperparámetros de GRPO, dataset de entrenamiento y métricas de éxito en ALFWorld no está disponible, lo que dificulta la reproducibilidad.
- El pipeline declarado es image-text-to-text, pero el entrenamiento en ALFWorld es textual; el uso multimodal no está validado en este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mopdEvaluation/Qwen3.5-4B-GRPO-ALFWorld
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Licencia: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
