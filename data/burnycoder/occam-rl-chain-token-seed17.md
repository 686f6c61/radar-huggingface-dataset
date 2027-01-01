# BurnyCoder/occam-rl-chain-token-seed17

## Resumen

BurnyCoder/occam-rl-chain-token-seed17 es un adaptador LoRA de razonamiento por refuerzo entrenado sobre el modelo base Qwen/Qwen3.5-0.8B. Lo desarrolla el usuario BurnyCoder como parte de un estudio experimental de "navaja de Occam" aplicada al razonamiento encadenado: el objetivo es que el modelo resuelva sumas encadenadas de cuatro términos mostrando pasos intermedios mínimos y una respuesta etiquetada. El proyecto explora si la recompensa por concisión penaliza la verbosidad sin sacrificar la exactitud aritmética.

El adaptador se entrenó con PEFT (LoRA) y reinforcement learning guiado por un juez LLM, completando 64 actualizaciones en 61,3 minutos con un mínimo de 4084 MiB de VRAM libre. El repositorio pesa 0,1 GB y la licencia del adaptador y del modelo base es Apache 2.0. Es relevante ahora como ejemplo metodológico y reproducible de entrenamiento por RL con recompensas compuestas (corrección + brevedad), no tanto como modelo de producción generalista.

Su alcance es muy limitado: es un experimento semilla (seed 17) centrado en una tarea aritmética concreta, no un modelo base multiuso. Aun así, los datos publicados muestran 255/256 de precisión estricta en cuatro términos y una documentación inusualmente detallada de fallos del juez y varianza de recompensa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-0.8B (transformer de 0,8B) |
| Parametros totales | 0,8B en el modelo base; tamano del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base Qwen3.5-0.8B declara 0 respuestas exhaustas el contexto en 256 muestras) |
| Tipos de cuantizacion | No disponible (pesos safetensors del adaptador; el modelo base admite cuantizacion estandar, no especificada) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, biblioteca `peft`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado con `peft` sobre Qwen/Qwen3.5-0.8B, un transformer pequeño de la familia Qwen. El entrenamiento usa reinforcement learning con un juez LLM cuyas salidas se parsean para asignar recompensa. La tarea objetivo es "Chain Sum · Token length": sumas encadenadas de cuatro términos (por ejemplo, `51 - 11 + 37 + 14 = 91`) con formato de pasos intermedios y etiqueta `<answer>` (etiqueta answer) más token de fin `im_end`.

Datos concretos del entrenamiento publicados por el autor: 64 actualizaciones en 61,3 minutos, mínimo de 4084 MiB de memoria GPU libre, 0 respuestas que agotaron el contexto, 255/256 respuestas con envío válido y 238/256 con el último entero correcto. Se cambiaron 192 tensores. La recompensa de bonus por brevedad varió en 64/64 grupos, con bonus pagado en 177/256 muestras y 237/256 respuestas correctas. El juez produjo 16/70 llamadas inválidas, afectando a 50/227 muestras candidatas elegibles tras reutilizar juicios idénticos dentro de una pregunta.

## Capacidades

- Generación de texto con razonamiento aritmético en pasos encadenados y formato estructurado de respuesta.
- Resolución de sumas encadenadas de cuatro términos con precisión estricta de 255/256 en evaluación.
- Salida controlada con etiqueta `<answer>` (etiqueta answer) y token `im_end`, útil para parseo.
- Capacidad de razonamiento multi-paso en el dominio aritmético restringido del entrenamiento.
- No se documenta soporte de tool calling, función calling, agentes, visión, audio ni modo thinking.
- Capacidades multilingües no verificadas ni documentadas en la información disponible.

## Casos de uso

- Demostración educativa de RL para modelos pequeños: el adaptador y su protocolo reproducible sirven para enseñar cómo entrenar un LoRA de 0,8B con un juez LLM y recompensa compuesta (corrección + brevedad).
- Evaluación de fallos del juez LLM: los registros del experimento (16/70 llamadas inválidas, parsing sensible a líneas en blanco) se usan para estudiar fiabilidad de recompensas en RL.
- Generación de datos sintéticos de tablas de verdad aritméticas para validar parsers de respuestas etiquetadas.
- Laboratorio de reducción de verbosidad en cadenas de razonamiento: el estudio compara la penalización por longitud frente a entrenamiento solo por corrección (diferencia de 18,21 a 10,60 puntos porcentuales según los checks post hoc).
- Validación de pipelines de evaluación de modelos en Hugging Face: el adaptador es un caso controlado para probar librerías `peft` y carga de adaptadores sobre un base model.
- Investigación académica sobre la navaja de Occam en RL: reproduce un experimento de 64 pasos con coste reducido (GR = 0 en 64/64).
- No es adecuado para atención al cliente, generación de código, QA abierto ni despliegue generalista.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precisión estricta en cuatro términos | 255/256 |
| Respuestas con envío válido | 255/256 |
| Último entero correcto (diagnóstico laxo) | 238/256 |
| Grupos con recompensa variable | 64/64 |
| GR mayor que 0 | 64/64 |
| Bonus pagado | 177/256 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas anteriores corresponden al propio protocolo del experimento.

## Requisitos de hardware

- Cabe en GPU de consumo moderada: el entrenamiento registró un mínimo de 4084 MiB de VRAM libre con el modelo base de 0,8B y LoRA activado.
- GPU recomendadas para inferencia: cualquier GPU con 6-8 GB de VRAM, como RTX 3060, RTX 4060, RTX 4070 o superior; también funciona en CPU por el tamaño del modelo.
- Despliegue: se carga como adaptador PEFT sobre Qwen/Qwen3.5-0.8B; compatible con transformers + peft, y opciones como llama.cpp, Ollama o vLLM tras fusión y conversión del adaptador (no documentadas por el autor).
- Latencia y throughput: no disponibles.
- Para cuantización a 4 bit, se estima del orden de 1-2 GB de VRAM (estimación general para 0,8B; no documentada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BurnyCoder/occam-rl-chain-token-seed17 | 0,8B base + LoRA | No disponible | 255/256 en tarea de 4 términos | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (modelo base) | 0,8B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Otros adaptadores RL de 0,8B de tarea aritmética | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos oficiales frente a modelos de la misma categoría; la única referencia robusta es el modelo base sobre el que se aplica el adaptador.

## Limitaciones y advertencias

- Alcance muy restringido: tarea de suma encadenada de cuatro términos; no está validado fuera de ese dominio.
- El juez LLM produjo 16/70 llamadas inválidas (más del 20 %) y falló al parsear 4/30 pares por una línea en blanco, lo que introduce ruido en la recompensa.
- Riesgo de alucinación no evaluado fuera del dominio aritmético.
- Idiomas soportados no documentados; el entrenamiento se realizó con respuestas en formato tipo código y etiquetas, sin evidencia multilingüe.
- Limitaciones de licencia: Apache 2.0 permite uso comercial, pero el autor no garantiza calidad de producción.
- Es una semilla (seed 17) exploratoria; la varianza de recompensa por brevedad persiste en 8/64 grupos tras filtrar por correctas.
- El bonus por brevedad se pagó en 177/256 respuestas, lo que modifica el comportamiento hacia respuestas más cortas, no necesariamente más generales.
- La revisión del autor advierte que los checks post hoc no cambian las puntuaciones registradas.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/occam-rl-chain-token-seed17
- Protocolo (amendment-005-chain-sum): https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/amendment-005-chain-sum.md
- Comparativas (experiment.md): https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/experiments/chain/experiment.md
- Registros del adaptador: https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/tree/main/results/chain/token
- Checks independientes y limitaciones (2026-12-27): https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/reviews/2026-12-27-evidence.md
- Revisión (2026-12-29): https://github.com/BurnyCoder/occams-razor-reinforcement-learning-llm-as-a-judge/blob/main/reports/reviews/2026-12-29-review.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
