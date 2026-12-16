# mcemri/commenv-task-lab-t2

## Resumen

`mcemri/commenv-task-lab-t2` es un conjunto de checkpoints de investigación derivados de Qwen/Qwen3-4B, entrenados mediante aprendizaje por refuerzo (GRPO) para que tres instancias del modelo colaboren como un equipo en una tarea de optimización de hiperparámetros. El escenario consiste en tres copias del modelo que deben ajustar conjuntamente una red neuronal pequeña: cada agente dispone de 3 resultados iniciales de combinaciones de hiperparámetros (extraídos de las tablas de barrido de FCNet del repositorio Syne Tune) y puede entrenar hasta 3 combinaciones más, una por turno, comunicándose con los otros dos agentes a través de un tablero compartido durante un máximo de seis turnos para identificar la mejor combinación.

El modelo parte del checkpoint final de `mcemri/commenv-e1-t2-combined` (entrenado previamente en puzles lógicos divididos, primero en solitario y luego en equipo) y se somete a 30 pasos adicionales de RL. En 400 rondas reservadas, la precisión al nombrar la mejor combinación pasa del 15% inicial al 39%, 54% y 60% tras 10, 20 y 30 pasos respectivamente; la tasa de equipos donde los tres agentes aciertan sube del 10% al 58%.

Es relevante como artefacto de investigación sobre comunicación y coordinación multiagente en modelos de lenguaje, no como producto listo para producción. La model card advierte explícitamente que son checkpoints de investigación y que parte de la mejora proviene de conocer las tablas de barrido empleadas, no solo de la capacidad de coordinación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3-4B) |
| Parametros totales | 4B (modelo base Qwen3-4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors en precision completa del export) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (Transformers) en `export/global_step_{10,20,30}/policy` (8,8 GB cada uno); checkpoints del trainer en `ckpt/global_step_{10,20,30}` (4 shards, 22,5 GB cada uno) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen/Qwen3-4B, un transformer decoder-only de 4.000 millones de parámetros. El entrenamiento añadido consiste en 30 pasos de GRPO (Group Relative Policy Optimization) sobre un entorno multiagente simulado: tres copias del modelo colaboran en una tarea de selección de hiperparámetros. Cada ronda presenta 27 combinaciones de tres ajustes extraídas de las tablas de barrido de FCNet (Syne Tune blackbox repository), de modo que evaluar una combinación es una consulta a tabla. Cada agente recibe 3 resultados iniciales y puede evaluar 3 combinaciones más (una por turno); solo el agente que ejecuta una combinación ve su resultado. Los agentes se comunican mediante un tablero compartido durante hasta seis turnos y cada uno debe nombrar la mejor combinación.

El punto de partida es el checkpoint final de `mcemri/commenv-e1-t2-combined`, entrenado previamente en puzles lógicos divididos, primero en solitario y después en equipo. La model card señala dos caveats importantes: las rondas de evaluación reservadas son nuevas pero se construyen con las mismas cuatro tablas de barrido que las de entrenamiento (una regla fija ajustada sobre las rondas de entrenamiento acierta el 39% sin ejecutar nada), y en 400 rondas generadas con tablas nunca vistas (NAS-Bench-201, elecciones de arquitectura) la precisión pasa del 21% al 45%. Además, el equipo no aprendió a dividir el trabajo: sus nueve ejecuciones cubren de media 4,5 combinaciones distintas no probadas. Veinte pasos adicionales (global_step 40 y 50) no mejoraron el resultado: 58% y 60% en las rondas reservadas, 44% y 42% en las tablas no vistas.

## Capacidades

- Generación de texto y razonamiento heredados de Qwen3-4B (capacidades del base model, no evaluadas específicamente en esta ficha).
- Coordinación multiagente mediante un tablero compartido: tres instancias del modelo negocian y comparten información sobre resultados de experimentos.
- Selección de hiperparámetros en tareas de barrido tabular (FCNet, NAS-Bench-201): el modelo propone y evalúa combinaciones y nombra la mejor.
- Razonamiento multi-turno acotado a seis turnos de conversación en el tablero compartido.
- Soporte de tool calling / function calling: no disponible en la información proporcionada (heredado potencialmente de Qwen3-4B, no verificado para estos checkpoints).
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible explícitamente para estos checkpoints; el base model Qwen3-4B lo soporta.

## Casos de uso

- Investigación en coordinación multiagente: usar los tres checkpoints exportados como política de agentes en un entorno de tablero compartido para estudiar protocolos de comunicación, división del trabajo y consenso, comparando con la línea base sin entrenamiento RL (15% de acierto frente al 60%).
- Estudio de generalización en RL: evaluar los checkpoints en tablas de barrido no vistas (NAS-Bench-201) para medir cuánto del rendimiento proviene de memorizar las tablas de entrenamiento frente a la capacidad real de coordinación (45% frente al 39% de una regla fija).
- Reproducción de experimentos de GRPO: los checkpoints del trainer (`ckpt/global_step_{10,20,30}`, con estado del optimizador) permiten continuar el entrenamiento y reproducir la curva de aprendizaje reportada (15% → 39% → 54% → 60%).
- Análisis de eficiencia de muestreo en equipos de agentes: medir cuántas combinaciones distintas cubren las nueve ejecuciones del equipo (4,5 de media) para diagnosticar fallos de división del trabajo y diseñar recompensas que la fomenten.
- Benchmark de comunicación emergente: comparar el comportamiento de estos checkpoints con el modelo base Qwen3-4B sin ajuste en el mismo entorno para aislar el efecto del entrenamiento RL sobre el protocolo de comunicación en el tablero.
- Docencia y divulgación sobre RL multiagente: servir como ejemplo reproducible y de tamaño manejable (4B) de un pipeline completo de GRPO con recompensa basada en tareas de optimización tabular.

## Benchmarks y rendimiento

| Metrica | Antes del run | Step 10 | Step 20 | Step 30 | Step 40 | Step 50 |
|---|---|---|---|---|---|---|
| Acierto al nombrar la mejor combinacion (400 rondas reservadas, mismas tablas) | 15% | 39% | 54% | 60% | 58% | 60% |
| Equipos donde los tres agentes aciertan (mismas tablas) | 10% | no disponible | no disponible | 58% | no disponible | no disponible |
| Acierto en 400 rondas con tablas no vistas (NAS-Bench-201) | 21% | no disponible | no disponible | 45% | 44% | 42% |
| Regla fija ajustada en entrenamiento, sin ejecutar nada (mismas tablas) | 39% | — | — | — | — | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos exportados ocupan 8,8 GB en safetensors (precisión del export, probablemente bf16 para 4B parámetros). En cuantización de 4 bits cabría en torno a 2,5-3 GB, aunque no se distribuyen versiones cuantizadas oficiales.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o RTX 4090 24 GB para inferencia en precisión completa del export; para el entrenamiento con estado del optimizador (22,5 GB por checkpoint en 4 shards) se recomienda al menos una GPU de 40 GB.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y potencialmente en GPUs de 12-16 GB si se cuantiza a 4/8 bits con herramientas de la comunidad (no verificadas para este checkpoint).
- Opciones de despliegue: Transformers (`AutoModelForCausalLM.from_pretrained` con `subfolder="export/global_step_30/policy"`) es el método documentado. vLLM, llama.cpp, Ollama y TGI no están verificados en la información proporcionada, aunque al ser pesos safetensors de Qwen3-4B deberían ser compatibles con vLLM y TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mcemri/commenv-task-lab-t2 (step 30) | 4B | no disponible | 60% en tablas vistas, 45% en no vistas | Apache-2.0 | Hugging Face, checkpoints de investigación |
| Qwen/Qwen3-4B (base) | 4B | no disponible | no evaluado en esta tarea; punto de partida del entrenamiento | Apache-2.0 | Hugging Face |
| mcemri/commenv-e1-t2-combined (checkpoint previo) | 4B | no disponible | 15% en tablas vistas antes de este run; 21% en no vistas | Apache-2.0 | Hugging Face |
| Regla fija ajustada en entrenamiento | — | — | 39% en tablas vistas sin ejecutar nada | — | — |

No se dispone de datos de modelos comparables de la misma categoría (RL multiagente sobre Qwen3-4B) en la información proporcionada.

## Limitaciones y advertencias

- Checkpoints de investigación, no un producto: la model card lo indica explícitamente; no están pensados para uso en producción.
- Sesgo de las tablas de entrenamiento: las rondas reservadas usan las mismas cuatro tablas de barrido que las de entrenamiento; una regla fija sin ejecutar nada acierta el 39%, por lo que parte de la mejora reportada (60%) proviene de conocer las tablas, no de coordinación real.
- Generalización limitada: en tablas no vistas (NAS-Bench-201) el acierto cae al 45% (frente al 21% inicial), muy por debajo del 60% en tablas vistas.
- El equipo no aprende a dividir el trabajo: las nueve ejecuciones cubren de media solo 4,5 combinaciones distintas no probadas, lo que indica redundancia en la exploración.
- Saturación del entrenamiento: veinte pasos adicionales (40 y 50) no mejoran el rendimiento e incluso lo degradan ligeramente en tablas no vistas (44% y 42%).
- Riesgo de alucinación: no evaluado en la información proporcionada; al ser un modelo de 4B ajustado con RL sobre una tarea concreta, no se garantiza el comportamiento fuera del entorno de entrenamiento.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo es un artefacto de investigación sin garantías de calidad.
- Idiomas soportados: no disponibles; la tarea de entrenamiento es en inglés (tablero compartido y consignas), por lo que el comportamiento multilingüe no está verificado.
- Los archivos `trainer_state.pt` no están incluidos en los checkpoints del trainer, lo que puede complicar la reanudación exacta del entrenamiento.

## Enlaces

- [Hugging Face: mcemri/commenv-task-lab-t2](https://huggingface.co/mcemri/commenv-task-lab-t2)
- [Modelo base: Qwen/Qwen3-4B](https://huggingface.co/Qwen/Qwen3-4B)
- [Checkpoint previo: mcemri/commenv-e1-t2-combined](https://huggingface.co/mcemri/commenv-e1-t2-combined)
- [Syne Tune blackbox repository (tablas de barrido FCNet)](https://github.com/automl/SyneTune) (referenciado en la model card)
