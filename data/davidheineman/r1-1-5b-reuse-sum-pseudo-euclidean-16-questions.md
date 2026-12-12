# davidheineman/r1-1.5b-reuse-sum-pseudo-euclidean-16-questions

## Resumen

`davidheineman/r1-1.5b-reuse-sum-pseudo-euclidean-16-questions` es un adaptador LoRA (PEFT) construido sobre el modelo destilado `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`. Lo desarrolla el usuario de Hugging Face davidheineman dentro de una línea de trabajo etiquetada como "science-of-rl-data", orientada al estudio del uso y la reutilización de datos en entrenamiento con refuerzo. El adaptador se presenta como un "teacher" LoRA final para una tarea concreta denominada "Sum pseudo euclidean", entrenado sobre 4.096 respuestas generadas a partir de un pool de 16 preguntas.

El interés de esta publicación no reside en un modelo de propósito general, sino en su valor como artefacto de investigación: permite reproducir y analizar cómo un adaptador pequeño aprende a resolver un conjunto muy reducido de problemas cuando se le exponen muchas respuestas repetidas. Es, por tanto, un objeto de estudio sobre dinámicas de reutilización de datos (data reuse) en RL, más que un modelo pensado para producción.

El repositorio es muy ligero (0,1 GB), coherente con un adaptador LoRA y no con pesos completos. No se han publicado datos sobre licencia, idiomas, contexto ni benchmarks, por lo que la ficha se limita a lo verificable en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Qwen2, base DeepSeek-R1-Distill-Qwen-1.5B) |
| Parametros totales | 1,5B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, valor exacto no publicado en esta ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`, un modelo destilado de la familia DeepSeek-R1 construido sobre la arquitectura Qwen2 (transformer decoder-only con atención causal estándar). El adaptador en sí es un LoRA de PEFT, es decir, matrices de bajo rango insertadas en determinadas capas del modelo base, lo que explica el reducido tamaño del repositorio (0,1 GB).

Según la model card, se trata de un "teacher" LoRA final para la tarea "Sum pseudo euclidean", entrenado con 4.096 respuestas y un pool de 16 preguntas. El entrenamiento se enmarca en la etiqueta "reinforcement-learning" y "science-of-rl-data", lo que sugiere un pipeline de RL o de generación de respuestas repetidas sobre un conjunto mínimo de problemas para estudiar la reutilización de datos. No se detallan el número de tokens de entrenamiento, la composición del dataset, el algoritmo de RL (PPO, GRPO, DPO, etc.), la configuración de hiperparámetros ni si hubo etapas de SFT o RLHF. Toda esa información figura como no disponible.

## Capacidades

- Generación de texto condicionada al adaptador, orientada específicamente a la tarea "Sum pseudo euclidean" definida por el autor.
- Razonamiento matemático y de tipo puzzle dentro del dominio concreto de entrenamiento (suma con métrica pseudo-euclídea), no verificado de forma independiente.
- Posible capacidad de razonamiento paso a paso heredada del modelo base DeepSeek-R1-Distill-Qwen-1.5B, que emplea etiquetas think para cadenas de pensamiento.
- Soporte de tool calling y function calling: no disponible de forma explícita en el adaptador; dependería del modelo base y no se documenta.
- Soporte de agentes y razonamiento multi-paso: no documentado para este adaptador.
- Capacidades multilingües: no documentadas; dependen del modelo base, pero el adaptador está especializado en una tarea concreta.
- Capacidades especiales (visión, audio, thinking mode): solo el posible thinking mode heredado del base; no hay visión ni audio.

## Casos de uso

- Investigación sobre reutilización de datos en RL: el adaptador sirve como "teacher" de referencia para estudiar cómo 4.096 respuestas sobre 16 preguntas afectan al aprendizaje, comparando con otras variantes de la misma serie.
- Reproducción de experimentos de science-of-rl-data: permite cargar el LoRA con PEFT y comparar curvas de aprendizaje o distribuciones de respuesta frente a otros adaptadores del mismo autor.
- Análisis de sobreajuste y memorización: al entrenarse sobre un pool de solo 16 preguntas, es útil para medir hasta qué punto el modelo memoriza frente a generalizar en tareas de suma con métrica pseudo-euclídea.
- Estudio de destilación de razonamiento: al partir de DeepSeek-R1-Distill-Qwen-1.5B, permite analizar cómo se transfiere el razonamiento con etiquetas think a una tarea matemática concreta mediante LoRA.
- Base para ablaciones controladas: investigadores pueden variar el número de preguntas del pool o el número de respuestas y comparar con este adaptador como línea base.
- Docencia y divulgación: ejemplo práctico y ligero (0,1 GB) de cómo entrenar y cargar un adaptador LoRA con PEFT sobre un modelo de 1,5B en hardware modesto.
- Evaluación de pipelines de RL: sirve como checkpoint intermedio o final para validar infraestructura de entrenamiento y evaluación antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,5B en fp16 requiere aproximadamente 3 GB; en cuantización de 8 bits, en torno a 1,5-2 GB; en 4 bits, alrededor de 1 GB. El adaptador LoRA añade un coste marginal (decenas de MB).
- GPU recomendadas: cualquier GPU consumer con 4-8 GB de VRAM es suficiente para el modelo base en fp16 o cuantizado; para mayor throughput, A100, H100 o RTX 4090.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070, RTX 4090 y similares; también en GPUs con 4 GB si se cuantiza.
- Opciones de despliegue: carga con `transformers` + `peft` (como indica la model card); para servir en producción se puede fusionar el adaptador con el base y usar vLLM o TGI; llama.cpp y Ollama requieren convertir el modelo fusionado a GGUF, no disponible directamente en el repo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán del hardware y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (r1-1.5b-reuse-sum-pseudo-euclidean-16-questions) | 1,5B (base) + LoRA | no disponible | LoRA de investigación | no disponible | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | no disponible en esta ficha | Modelo completo destilado | MIT (según el modelo base original, verificar) | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (típico en la familia Qwen2.5) | Modelo completo instruct | Apache 2.0 (verificar) | Hugging Face |
| Otros adaptadores de la serie davidheineman (variantes de pool/preguntas) | 1,5B (base) + LoRA | no disponible | LoRA de investigación | no disponible | Hugging Face |

La comparación con modelos completos de propósito general no es del todo justa: este adaptador está especializado en una única tarea y no se ha evaluado en benchmarks estándar. Los datos de contexto y licencia de las alternativas deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Especialización extrema: entrenado sobre un pool de 16 preguntas y la tarea "Sum pseudo euclidean"; no es un modelo de propósito general y su rendimiento fuera de ese dominio probablemente sea deficiente.
- Riesgo elevado de sobreajuste y memorización: 4.096 respuestas sobre 16 preguntas favorecen la memorización de soluciones concretas frente a la generalización.
- Licencia no disponible: no se especifica licencia del adaptador, lo que impide confirmar si se permite uso comercial; debe consultarse al autor antes de cualquier uso en producción.
- Idiomas no documentados: no hay información sobre cobertura lingüística del adaptador.
- Sesgos y alucinaciones: no evaluados; al heredar el modelo base, puede reproducir sesgos de DeepSeek-R1-Distill-Qwen-1.5B y generar razonamientos plausibles pero incorrectos, especialmente fuera del dominio de entrenamiento.
- Limitaciones de contexto: no se documenta la longitud de contexto efectiva del adaptador; se asume la del modelo base, pero no está confirmada.
- Uso en producción desaconsejado: es un artefacto de investigación (science-of-rl-data), sin benchmarks ni validación externa; no debería desplegarse en sistemas reales sin evaluación adicional.
- Dependencia del modelo base: el adaptador solo funciona junto con `deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B`; no es un modelo autónomo.
- Fecha de creación inusual (2026-12-11): conviene verificar la integridad y procedencia del repositorio antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidheineman/r1-1.5b-reuse-sum-pseudo-euclidean-16-questions
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Repositorio DeepSeek-R1 (referencia del modelo base): https://github.com/deepseek-ai/DeepSeek-R1
- Librería PEFT: https://github.com/huggingface/peft
- Librería Transformers: https://github.com/huggingface/transformers
