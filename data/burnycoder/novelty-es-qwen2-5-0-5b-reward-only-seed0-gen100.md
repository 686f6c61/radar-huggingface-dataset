# BurnyCoder/novelty-es-qwen2.5-0.5b-reward-only-seed0-gen100

## Resumen

Novelty ES continuation-seed0-gen100 (reward_only) es un ajuste fino del modelo Qwen2.5-0.5B-Instruct desarrollado por Libor "Burny" Burian en Hypercurious Lab. No se trata de un modelo de propósito general, sino de un checkpoint experimental de investigación entrenado mediante estrategias evolutivas (Evolution Strategies, ES) para resolver la tarea Countdown, un juego aritmético en el que hay que construir una expresión que alcance un número objetivo usando operaciones básicas sobre una serie de números dados. Este checkpoint concreto es el brazo de control "reward_only" (coeficiente de novedad γ = 0) de un estudio comparativo sobre si añadir un término de novedad al reward mejora el rendimiento.

El modelo parte de la arquitectura Qwen2 de 0,5 mil millones de parámetros y conserva su tokenizador y su ventana de contexto original. Su relevancia no reside en capacidades generales de generación, sino en que documenta de forma transparente un protocolo de entrenamiento con ES, con resultados medidos sobre un conjunto fresco de 2048 problemas y sobre el test original, y con un análisis post-hoc del efecto de la novedad. Es, por tanto, material útil para investigadores que estudien optimización evolutiva de LLM, no para despliegues de producción.

La model card es inusualmente detallada y honesta: declara que la hipótesis de mejora direccional no se sostuvo en esta semilla, que el intervalo pareado incluye el cero y que un único par de semillas no permite concluir si la novedad ayuda. El checkpoint se publica bajo licencia Apache 2.0 y con pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajustado con Evolution Strategies |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos en FP32 segun la model card |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only Qwen2 de aproximadamente 494 millones de parámetros, inicializado desde Qwen/Qwen2.5-0.5B-Instruct. El ajuste no emplea descenso de gradiente ni RLHF/DPO, sino Evolution Strategies: se perturba el vector de pesos con semillas fijas, se evalúa cada candidato sobre la tarea Countdown y se actualiza el coeficiente según la recompensa z-normalizada. Este checkpoint es el brazo de control "reward_only" (γ = 0), entrenado con las mismas semillas de perturbación, el mismo calendario de prompts y los mismos ajustes que el brazo "main", que sí incorpora un término de novedad.

El entrenamiento continúa desde el checkpoint FP32 de la generación 19 de cada brazo hasta un objetivo fijo de 100 generaciones, arrastrando el archivo de élites, los generadores de números aleatorios y los calendarios globales. La evaluación primaria se hace sobre un conjunto fresco de 2048 problemas que excluye todas las combinaciones de números anteriores; el test original queda como evaluación secundaria. La model card documenta una comprobación post-hoc de dosis: el término de novedad aportó de media un 0,28 % (máximo 1,32 %) de la norma de cada vector de coeficientes del brazo main, y el coseno entre los coeficientes de ambos brazos es 0,32 en la generación 100. La norma del término de novedad directo es solo el 0,5 % de la norma de la diferencia de coeficientes entre brazos, de modo que casi toda la divergencia procede de las puntuaciones de tarea divergentes.

## Capacidades

- Generación de texto conversacional heredada de Qwen2.5-0.5B-Instruct, aunque el ajuste con ES está orientado exclusivamente a la tarea Countdown.
- Resolución de problemas Countdown: construir expresiones aritméticas con sumas, restas, multiplicaciones y divisiones que alcancen un objetivo a partir de 3, 4 o 5 números.
- Producción de expresiones legales en formato corto: los brazos entrenados generan respuestas que respetan el formato de respuesta breve, a diferencia del modelo original, que a menudo agota el límite de tokens.
- Razonamiento aritmético limitado: la precisión exacta en problemas difíciles de cinco números se mantiene por debajo del 1 %.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking.
- Capacidades multilingües: no documentadas; el entrenamiento se centra en una tarea aritmética con formato de respuesta fijo.

## Casos de uso

- Investigación en optimización evolutiva de LLM: sirve como brazo de control reproducible para comparar el efecto de añadir un término de novedad al reward, con semillas y calendario idénticos al brazo main.
- Reproducción de experimentos de ES a escala: el checkpoint permite reanudar o auditar el protocolo descrito (generación 100, evaluación sobre conjunto fresco de 2048 problemas) sin reentrenar desde cero.
- Estudio de formatos de respuesta: útil para analizar cómo el ajuste con ES hace que el modelo abandone el límite de tokens y emita respuestas cortas y legales, un fenómeno medido en la model card (531 respuestas truncadas en el original frente a 0 en ambos brazos entrenados).
- Análisis de sesgo hacia la resta: la model card documenta que 150 de 158 respuestas correctas del brazo de control usan solo resta; el checkpoint permite estudiar este atajo algorítmico en detalle.
- Benchmarking de tareas aritméticas sintéticas: como referencia de precisión en Countdown con 3, 4 y 5 números para comparar con otros métodos de ajuste (RL, SFT, ES con novedad).
- Docencia y divulgación: ejemplo didáctico de cómo se diseña un experimento controlado con ES, con intervalos de confianza pareados y evaluación sobre conjuntos frescos frente a test original.

## Benchmarks y rendimiento

Resultados publicados en la model card. La precisión usa una respuesta greedy por problema; "Hard" es el split de cinco números; pass@1 y pass@8 usan el subconjunto fijo del test original.

| Condicion | Precision fresh greedy | Intervalo 95 % | Precision hard greedy | Pass@1 test original | Pass@8 test original | Estado |
|---|---|---|---|---|---|---|
| original | 0,24 % | 0,05 % - 0,49 % | 0,10 % | 0,12 % | 0,89 % | completo |
| main | 7,37 % | 6,25 % - 8,50 % | 0,39 % | 2,27 % | 10,66 % | completo |
| reward_only | 7,71 % | 6,54 % - 8,89 % | 0,88 % | 2,47 % | 11,95 % | completo |

Comprobación post-hoc de forma de respuesta sobre el conjunto fresco: 150 de 158 respuestas correctas del brazo de control usan solo resta, frente a 144 de 151 del brazo main. La búsqueda exhaustiva encuentra solución solo con resta en 759 de 2048 problemas; la precisión en esos problemas es del 20,69 % para reward_only y del 19,50 % para main, y en el resto cae al 0,08 % y 0,23 % respectivamente. En problemas sin solución solo con resta, el cambio respecto al checkpoint de generación 19 es de -1,86 pp [-2,64, -1,16] para reward_only y -1,40 pp [-2,17, -0,70] para main.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: en torno a 2 GB solo para pesos (494 M de parámetros), más overhead de activaciones y KV cache; cómodo en cualquier GPU consumer con 4 GB o más.
- En cuantización de 8 bits o 4 bits (si se generan pesos GGUF o se aplica bitsandbytes) cabría en GPUs integradas y en CPU, aunque no se publican pesos cuantizados en el repositorio.
- GPU recomendadas: cualquier RTX 3060/4060 o superior para FP32; A100/H100 no son necesarias para este tamaño, pero pueden usarse para evaluación por lotes a gran escala.
- Cabe en GPU consumer: sí, en todas las RTX modernas y en muchas GPUs de portátil con al menos 4 GB de VRAM.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp/Ollama si se convierten los pesos a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el tamaño del repo es de 1,0 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión Countdown fresh | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| novelty-es-qwen2.5-0.5b-reward-only-seed0-gen100 | 494 M | no disponible | 7,71 % | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct (original) | 494 M | no disponible | 0,24 % | Apache 2.0 | Hugging Face |
| Brazo main del mismo estudio (con novedad) | 494 M | no disponible | 7,37 % | Apache 2.0 | Hugging Face (mismo autor) |

La comparación relevante es interna al estudio: el brazo de control supera ligeramente al brazo con novedad en el conjunto fresco, pero el intervalo pareado incluye el cero y los autores no establecen una diferencia de rendimiento. No se dispone de comparación con otros modelos ajustados específicamente para Countdown en la información proporcionada.

## Limitaciones y advertencias

- La hipótesis principal del estudio no se sostuvo en esta semilla: el brazo con novedad no superó al de control, y el intervalo pareado incluye el cero.
- Es un experimento de una sola semilla; no permite concluir robustez entre semillas ni establecer si la novedad ayuda de forma sistemática.
- La precisión absoluta es baja: 7,71 % en el conjunto fresco y 0,88 % en problemas difíciles de cinco números.
- Fuerte sesgo hacia la resta: la mayoría de respuestas correctas usan solo esta operación, lo que sugiere un atajo algorítmico más que razonamiento aritmético general.
- El modelo original agotaba el límite de tokens en 531 de 2048 respuestas; los brazos entrenados no lo hacen, pero la comparación mezcla mejora aritmética con aprendizaje del formato de respuesta corta.
- No hay datos publicados sobre sesgos sociales, idiomas soportados ni comportamiento fuera de la tarea Countdown; no debe usarse como modelo conversacional de propósito general.
- Licencia Apache 2.0 permite uso comercial, pero el modelo es un artefacto de investigación sin garantías de calidad en producción.
- La model card menciona una ejecución interrumpida y una recuperación con plazo ampliado; el estado de inicialización del checkpoint de recuperación reescrito no puede verificarse actualmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/novelty-es-qwen2.5-0.5b-reward-only-seed0-gen100
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Paper ES at Scale: https://arxiv.org/abs/2509.24372
- Paper Beyond the Best Guess: https://arxiv.org/abs/2608.12679
- Paper de evaluación pass@k (Chen et al., 2021): https://arxiv.org/abs/2107.03374
- Paper adicional citado en los tags: https://arxiv.org/abs/2606.24994
