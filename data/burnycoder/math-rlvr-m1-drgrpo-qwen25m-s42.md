# BurnyCoder/math-rlvr-m1-drgrpo-qwen25m-s42

## Resumen

math-rlvr-m1-drgrpo-qwen25m-s42 es un ajuste fino (finetune) del modelo Qwen/Qwen2.5-Math-1.5B, desarrollado por el usuario BurnyCoder como parte de un proyecto de investigación sobre entrenamiento de modelos de lenguaje para matemáticas (repositorio training-llms-for-math). El modelo aplica RLVR (Reinforcement Learning with Verifiable Rewards) combinado con la variante de pérdida Dr. GRPO, una corrección del algoritmo GRPO que elimina sesgos de longitud y de normalización en las recompensas, y utiliza una recompensa de tipo true_math. El entrenamiento se realizó con LoRA de rango 16 y alpha 32 sobre todas las capas lineales de atención y MLP, excluyendo lm_head.

El modelo hereda la arquitectura y el tamaño del Qwen2.5-Math-1.5B original: un transformer decoder de aproximadamente 1.500 millones de parámetros, orientado específicamente a razonamiento matemático. La relevancia de esta ficha radica en que documenta un experimento reproducible de RLVR sobre un modelo matemático compacto, con hiperparámetros y metodología publicados, lo que lo hace útil para investigadores que quieran replicar o comparar variantes de GRPO.

No obstante, conviene señalar desde el principio que el autor no ha publicado resultados de evaluación (la model card indica "Evaluation pending") ni datos sobre idiomas, benchmarks o rendimiento. El repositorio ocupa 0,1 GB, lo que sugiere que los pesos publicados corresponden probablemente solo al adaptador LoRA y no al modelo completo fusionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (derivada de Qwen2.5-Math-1.5B) |
| Parametros totales | ~1.500 millones (modelo base); adaptador LoRA de rango 16 sobre capas lineales de atención y MLP |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base, no confirmada) |
| Tipos de cuantizacion | no disponible (los pesos publicados son safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-Math-1.5B |
| Metodo de entrenamiento | RLVR con pérdida Dr. GRPO y recompensa true_math |
| Configuracion LoRA | r=16, alpha=32, todas las capas lineales de atención y MLP, sin lm_head |
| Hiperparametros | LR 2e-05, seed 42, num_iterations 2 |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Math-1.5B, un transformer decoder de ~1,5 mil millones de parámetros especializado en matemáticas. Sobre esa base se aplica un ajuste con LoRA (r=16, alpha=32) en todas las capas lineales de atención y MLP, excluyendo la cabeza de lenguaje (lm_head). El paradigma de entrenamiento es RLVR (Reinforcement Learning with Verifiable Rewards), en el que las recompensas se calculan a partir de la verificación automática de la respuesta final (recompensa true_math), sin necesidad de un modelo de recompensa aprendido.

La pérdida utilizada es Dr. GRPO (loss_type=dr_grpo), una variante de GRPO que elimina la normalización por desviación estándar de las recompensas (scale_rewards=none) y fija beta=0, con el objetivo de corregir sesgos de longitud y de dificultad en la señal de ventaja. El entrenamiento se configura con dos iteraciones (num_iterations=2), tasa de aprendizaje 2e-05 y semilla 42, y se identifica como "Run 06" (Stage B, Main Method) dentro del repositorio training-llms-for-math del autor.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases adicionales de SFT o DPO. Tampoco se detalla ninguna innovación técnica más allá de la propia elección de Dr. GRPO como método principal.

## Capacidades

- Generación de texto y razonamiento matemático: hereda la especialización del modelo base Qwen2.5-Math-1.5B en resolución de problemas matemáticos, presumiblemente reforzada por el entrenamiento RLVR.
- Razonamiento de varios pasos: el paradigma RLVR con verificación de respuesta final está diseñado para fomentar cadenas de razonamiento que conduzcan a soluciones correctas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso autónomo: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; no se documentan idiomas soportados.
- Capacidades especiales (modo thinking, visión, audio): no disponible; no se documentan.
- Generación de código: no disponible; no se documenta explícitamente, aunque el modelo base Qwen2.5-Math tiene cierta capacidad de código matemático no confirmada para este finetune.

## Casos de uso

- Investigación en RLVR: el modelo sirve como punto de partida reproducible para comparar variantes de GRPO (Dr. GRPO frente a GRPO estándar) en tareas matemáticas verificables, gracias a que el autor publica hiperparámetros, semilla y configuración de LoRA.
- Evaluación de técnicas de corrección de sesgo en RL: al usar scale_rewards=none y beta=0, permite estudiar el efecto de eliminar la normalización por desviación estándar en la estabilidad del entrenamiento y en la longitud de las respuestas generadas.
- Generación de soluciones matemáticas paso a paso: puede emplearse para producir razonamientos detallados en problemas de aritmética, álgebra o cálculo, aprovechando la especialización del modelo base y el ajuste con recompensa verificable.
- Fine-tuning educativo: como adaptador LoRA de pequeño tamaño (repositorio de 0,1 GB), es adecuado para experimentar con ajustes posteriores sobre el modelo base en entornos con recursos limitados.
- Benchmarking de modelos matemáticos pequeños: útil para medir el impacto de RLVR en modelos de ~1,5B parámetros frente a alternativas del mismo tamaño, siempre que se realicen las evaluaciones pendientes.
- Reproducción de experimentos: al estar integrado en el repositorio training-llms-for-math con configuración explícita (Run 06, Stage B), facilita la replicación del pipeline de entrenamiento en otros modelos base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente "Evaluation pending" en la sección de resultados de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de ~1,5B parámetros en FP16 se estiman del orden de 3-4 GB de VRAM solo para los pesos, cifra orientativa no confirmada por el autor.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, el modelo base cabría en GPUs consumer, pero no se documenta.
- Compatibilidad con GPU consumer: no confirmada; el tamaño del modelo base (~1,5B) sugiere que podría ejecutarse en GPUs consumer con suficiente VRAM, pero no hay datos del autor.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; al publicarse en safetensors como adaptador LoRA, requeriría fusionarse con el modelo base o cargarse con PEFT, pero no se documenta el procedimiento.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| math-rlvr-m1-drgrpo-qwen25m-s42 | ~1,5B (base) + LoRA | no disponible | RLVR + Dr. GRPO | MIT | Hugging Face (adaptador) |
| Qwen/Qwen2.5-Math-1.5B | ~1,5B | no disponible en esta ficha | SFT/base matemático | no disponible en esta ficha | Hugging Face |
| Otros finetunes RLVR de Qwen2.5-Math-1.5B | ~1,5B | no disponible | RLVR/GRPO | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Ausencia de evaluación publicada: la model card indica "Evaluation pending", por lo que no hay evidencia empírica del rendimiento del modelo frente a su base.
- Sesgos conocidos: no documentados por el autor; al derivar de Qwen2.5-Math, podría heredar sesgos del corpus de entrenamiento original, pero no se especifica.
- Riesgo de alucinación: no evaluado; en tareas matemáticas, el riesgo de razonamientos plausibles pero incorrectos es relevante y no se ha medido.
- Limitaciones de contexto e idioma: no se documentan la longitud de contexto efectiva ni los idiomas soportados para este finetune.
- Restricciones de licencia: licencia MIT, lo que permite uso comercial y modificación, pero conviene verificar la licencia del modelo base Qwen2.5-Math-1.5B, no incluida en la información proporcionada.
- Formato del artefacto: el repositorio de 0,1 GB sugiere que solo se publican los pesos del adaptador LoRA; su uso requiere el modelo base y un paso de fusión o carga con PEFT, no documentado.
- Reproducibilidad limitada: aunque se publican semilla e hiperparámetros, no se detallan el dataset, el número de tokens ni el pipeline completo de evaluación.
- Uso en producción: sin benchmarks ni evaluación de robustez, no se recomienda desplegarlo en producción sin una validación previa propia.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/math-rlvr-m1-drgrpo-qwen25m-s42
- Repositorio del proyecto: https://github.com/BurnyCoder/training-llms-for-math
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B
