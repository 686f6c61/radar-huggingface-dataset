# BurnyCoder/math-rlvr-m2-dapo-qwen25m-s42

## Resumen

math-rlvr-m2-dapo-qwen25m-s42 es un ajuste fino (fine-tuning) del modelo Qwen2.5-Math-1.5B, desarrollado por el usuario BurnyCoder como parte de su proyecto de investigación training-llms-for-math. El modelo aplica aprendizaje por refuerzo con verificación de recompensa (RLVR, Reinforcement Learning with Verifiable Rewards) mediante el algoritmo DAPO (Decoupled Clip and Dynamic sAmpling Policy Optimization) sobre una base especializada en matemáticas. El objetivo es mejorar la capacidad de razonamiento matemático del modelo base mediante señales de recompensa verificables, en lugar de depender exclusivamente de supervisión humana o preferencias.

Se trata de un ajuste LoRA (r=16, alpha=32) aplicado sobre todas las capas lineales de atención y MLP, excluyendo la cabeza de lenguaje (lm_head). El entrenamiento corresponde a la "Run 07" (Stage C, Main Method) del repositorio del autor, con semilla 42, tasa de aprendizaje 2e-05 y 2 iteraciones. La relevancia de este modelo es principalmente experimental: documenta una receta concreta de RLVR con DAPO sobre un modelo pequeño (1.5B parámetros) especializado en matemáticas, lo que lo hace útil para estudiar dinámicas de entrenamiento y reproducibilidad en entornos con recursos limitados.

El repositorio tiene un tamaño de 0.1 GB, coherente con un adaptador LoRA más que con pesos completos, aunque la model card no especifica explícitamente si se distribuyen los pesos fusionados o solo el adaptador. No se han publicado resultados de evaluación ("Evaluation pending"), por lo que el rendimiento real del modelo no está documentado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-Math-1.5B) con ajuste LoRA |
| Parámetros totales | 1.5B (modelo base); parámetros del adaptador LoRA no disponibles |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5-Math-1.5B, no confirmada en la model card) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (la model card no los declara) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Math-1.5B, un transformer decoder-only de 1.5 mil millones de parámetros especializado en matemáticas. Sobre esa base se aplica un ajuste LoRA con rango 16 y alpha 32 sobre todas las capas lineales de atención y MLP, excluyendo lm_head. El paradigma de entrenamiento es RLVR (Reinforcement Learning with Verifiable Rewards) con la pérdida DAPO y una recompensa de tipo "true_math", es decir, verificación de corrección matemática como señal de recompensa.

La configuración DAPO empleada incluye varias modificaciones respecto a la referencia: media por token (token-mean), Clip-Higher con valor 0.28, enmascaramiento y modelado de respuestas excesivamente largas (overlong mask + shaping), filtrado de grupos (filter_groups) y rollouts emparejados (matched rollouts). El entrenamiento se realizó con semilla 42, tasa de aprendizaje 2e-05 y 2 iteraciones. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases adicionales de SFT o DPO.

## Capacidades

- Generación de texto y razonamiento matemático, heredadas del modelo base Qwen2.5-Math-1.5B y potencialmente reforzadas mediante RLVR.
- Resolución de problemas matemáticos con verificación de recompensa durante el entrenamiento (el modelo fue optimizado para producir respuestas correctas verificables).
- Razonamiento multi-paso orientado a problemas de matemáticas.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes ni de visión, audio u otras modalidades.
- Capacidades multilingües no documentadas en la model card.

## Casos de uso

- Investigación en RLVR: el modelo sirve como banco de pruebas reproducible para estudiar el efecto del algoritmo DAPO sobre un modelo pequeño especializado en matemáticas, con una receta concreta (semilla, LR, iteraciones) documentada.
- Reproducción de experimentos: al estar vinculado a la "Run 07" del repositorio training-llms-for-math, permite replicar y comparar resultados con otras runs del mismo proyecto.
- Generación de soluciones matemáticas paso a paso: útil para prototipar asistentes de resolución de problemas donde la corrección es verificable automáticamente.
- Evaluación de técnicas de ajuste LoRA: el adaptador (r=16, alpha=32) sobre atención y MLP permite estudiar el impacto del rango y la cobertura de capas en tareas de razonamiento.
- Docencia e investigación académica: modelo ligero (1.5B) que cabe en hardware modesto para experimentos de fine-tuning y evaluación de razonamiento matemático.
- Base para ablaciones: punto de partida para comparar DAPO frente a otros algoritmos de RL (PPO, GRPO) sobre el mismo modelo base en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente "Evaluation pending".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 1.5B en precisión completa se requiere aproximadamente 3 GB de VRAM, y en cuantización de 8 bits alrededor de 1.5-2 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas; por tamaño, el modelo base es ejecutable en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, previsiblemente, dado el tamaño de 1.5B, aunque no hay confirmación oficial.
- Opciones de despliegue: no documentadas; al ser safetensors compatible con transformers, podría cargarse con vLLM, TGI o llama.cpp previa conversión, pero no hay instrucciones del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| math-rlvr-m2-dapo-qwen25m-s42 | 1.5B (base) | No disponible | Matemáticas (RLVR + DAPO) | MIT | Hugging Face |
| Qwen2.5-Math-1.5B | 1.5B | No disponible en esta ficha | Matemáticas | No disponible en esta ficha | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1.5B | No disponible en esta ficha | Razonamiento matemático | No disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento del modelo para establecer una comparación cuantitativa con las alternativas.

## Limitaciones y advertencias

- Ausencia total de evaluación publicada: no hay benchmarks ni métricas que permitan validar la mejora frente al modelo base.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar razonamientos matemáticos plausibles pero incorrectos, especialmente fuera de la distribución de entrenamiento.
- Sesgos: no documentados por el autor; se heredan los del modelo base Qwen2.5-Math-1.5B.
- Idiomas: la model card no declara idiomas soportados, por lo que el comportamiento multilingüe es incierto.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni documentación sobre el proceso de entrenamiento completo.
- Contexto: no se confirma la longitud de contexto efectiva tras el ajuste.
- Trazabilidad limitada: la información sobre dataset, número de tokens y detalles del reward "true_math" es escasa, lo que dificulta la reproducibilidad completa.
- Modelo experimental: pensado para investigación, no para producción sin validación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/math-rlvr-m2-dapo-qwen25m-s42
- Repositorio del proyecto: https://github.com/BurnyCoder/training-llms-for-math
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B
