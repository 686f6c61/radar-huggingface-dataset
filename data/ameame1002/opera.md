# Ameame1002/OPERA

## Resumen

OPERA (Orchestrated Planner-Executor Reasoning Architecture) es un framework de recuperación multi-salto guiada por razonamiento que combina una arquitectura multiagente Planner-Executor con entrenamiento mediante Multi-Agents Progressive Group Relative Policy Optimization (MAPGRPO). Lo desarrolla un equipo académico encabezado por Yu Liu y Zhiyuan Ma (entre otros autores), y fue aceptado en la AAAI 2026 Main Track con el artículo *"OPERA: A Reinforcement Learning–Enhanced Orchestrated Planner-Executor Architecture for Reasoning-Oriented Multi-Hop Retrieval"* (arXiv:2508.16438).

El modelo publicado en este repositorio no es un modelo monolítico, sino un conjunto de tres checkpoints de agente construidos como ajuste fino de modelos Qwen2.5-Instruct: un Plan Agent (sobre Qwen2.5-7B), un Analysis-Answer Agent (sobre Qwen2.5-7B) y un Rewrite Agent (sobre Qwen2.5-3B). Cada uno se distribuye en subcarpetas independientes dentro del repo.

La relevancia es fundamentalmente metodológica: OPERA propone un esquema de RL por grupos aplicado a agentes de razonamiento para tareas de QA multi-salto, y publica tanto los checkpoints como los logs de entrenamiento, los splits de test y los artefactos de evaluación. El repositorio pesa 36,6 GB en safetensors y está orientado únicamente a inglés.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen2.5-Instruct), desplegado como arquitectura multiagente Planner-Executor con tres checkpoints |
| Parametros totales | 7B (Plan Agent), 7B (Analysis-Answer Agent), 3B (Rewrite Agent); no se indica un total agregado de parámetros |
| Parametros activos | No aplica (modelos densos, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; pesos publicados en safetensors |
| Idiomas soportados | Ingles (en) |
| Licencia | Mixta: Apache-2.0 para los agentes 7B, Qwen Research License para el agente Rewrite 3B (licencia compuesta: mixed-apache-2.0-and-qwen-research) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

OPERA organiza la inferencia en tres roles especializados: un Plan Agent, que descompone la consulta multi-salto y orquesta las iteraciones de recuperación; un Analysis-Answer Agent, que analiza el contexto recuperado y produce la respuesta final; y un Rewrite Agent, que reformula la consulta para la siguiente iteración de búsqueda. Los tres checkpoints parten de Qwen2.5-7B-Instruct (Plan y Analysis-Answer) y Qwen2.5-3B-Instruct (Rewrite), con ventanas y tokenizadores heredados de esos modelos base.

El entrenamiento emplea MAPGRPO (Multi-Agents Progressive Group Relative Policy Optimization), una variante de GRPO con tamaño de grupo G = 8 y coeficiente KL β_KL = 0,04. Se entrenó sobre 8 GPU NVIDIA H20 de 96 GB. Hiperparámetros publicados: Plan con lr 1e-6, 10,55 épocas y 19.938 muestras; Analysis-Answer con lr 1e-6, 7 épocas y 30.000 muestras; Rewrite con lr 1,5e-6, 16 épocas y 12.570 muestras. El batch efectivo fue de 64 en los tres casos (bs 64, grad_accum 1). Plan y Analysis-Answer usan pesos por recompensa λ1/α, λ2/β y λ3/γ (0,4/0,3/0,3 y 0,25/0,65/0,1 respectivamente), y Rewrite usa una combinación ω1/ω2 de 0,9/0,1.

## Capacidades

- Descomposición de consultas multi-salto en subpreguntas (Plan Agent).
- Reformulación iterativa de consultas de recuperación (Rewrite Agent).
- Análisis y síntesis de contexto recuperado para generar la respuesta final (Analysis-Answer Agent).
- Razonamiento guiado por etapas con planificación explícita y ejecución secuencial.
- Orquestación de agentes en bucle: planificar, recuperar, reformular y responder.
- Generación de texto en inglés, orientada a tareas de QA y recuperación documental.
- Ajuste específico para combinarse con un corpus de recuperación (publicado en el dataset del proyecto).
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información proporcionada.

## Casos de uso

- **QA multi-salto sobre corpus documentales**: el Plan Agent descompone la pregunta original en una secuencia de subpreguntas y el Analysis-Answer Agent sintetiza los fragmentos recuperados; adecuado porque el modelo fue entrenado específicamente con recompensas de RL sobre 19.938 y 30.000 muestras de tareas de QA multi-salto.
- **Recuperación interactiva con reescritura de consultas**: el Rewrite Agent reformula la consulta a partir de los fragmentos no relevantes o parcialmente relevantes; su entrenamiento de 16 épocas sobre 12.570 muestras está orientado a maximizar la recuperación de documentos correctivos.
- **Asistentes de búsqueda en bases de conocimiento internas**: los tres agentes pueden conectarse a un sistema de recuperación propio sustituyendo el corpus de referencia por un índice privado, manteniendo los checkpoints sin reentrenar si el dominio es próximo.
- **Evaluación experimental de RL aplicada a agentes**: el repositorio incluye los logs por paso de MAPGRPO, los splits de test apareados y los resultados; útil para investigadores que quieran reproducir la dinámica de entrenamiento o comparar currículos de RL.
- **Pipelines de investigación sobre razonamiento con recompensas por componente**: los pesos λ1, λ2 y λ3 permiten estudiar el efecto de las distintas señales de recompensa en Plan y Analysis-Answer sin partir de cero.
- **Integración en entornos de experimentación con transformers**: los checkpoints se cargan de forma estándar mediante `AutoModelForCausalLM` y `AutoTokenizer` apuntando a las subcarpetas publicadas, compatible con el ecosistema Hugging Face y endpoints compatibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card menciona la existencia de un directorio `results/` con artefactos de evaluación y de `test/` con splits apareados, pero no incluye tablas numéricas de MMLU, HumanEval, GSM8K ni métricas de recuperación en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia (safetensors, sin cuantización): alrededor de 14–16 GB por cada agente de 7B en fp16/bf16, y alrededor de 6–7 GB para el agente de 3B. Los tres agentes en memoria simultáneamente superan los 30 GB.
- GPU recomendadas: los agentes de 7B caben holgadamente en una A100 de 40 GB u 80 GB, H100, L40S 48 GB o A10G 24 GB; el 3B cabe en tarjetas de 12–16 GB.
- GPU de consumo: los agentes de 7B caben en una RTX 4090 de 24 GB en bf16, o en tarjetas de 12–16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080) si se cuantizan.
- Opciones de despliegue: la model card muestra uso con `transformers` y `device_map="auto"`, y la etiqueta `endpoints_compatible` indica compatibilidad con endpoints de Hugging Face. No se documentan configuracións concretas para vLLM, llama.cpp, Ollama ni TGI, aunque los checkpoints safetensors son convertibles a otros formatos.
- Hardware de entrenamiento documentado: 8 × NVIDIA H20 de 96 GB por GPU, con batch efectivo 64 y G = 8.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OPERA (este repo) | 7B + 7B + 3B | No disponible | Multiagente Planner-Executor con MAPGRPO | Mixta Apache-2.0 y Qwen Research | Hugging Face (subcarpetas), 0 descargas, 0 likes |
| Qwen2.5-7B-Instruct (base) | 7B | No disponible en esta ficha | Modelo instruct generalista | Apache-2.0 | Hugging Face (Qwen) |
| Qwen2.5-3B-Instruct (base) | 3B | No disponible en esta ficha | Modelo instruct generalista | Qwen Research | Hugging Face (Qwen) |

No se ha encontrado en la información proporcionada una comparativa frente a otros frameworks de recuperación multi-salto o agentes RAG públicos; no disponible.

## Limitaciones y advertencias

- El modelo está entrenado y documentado únicamente en inglés; no hay evidencia de calidad multilingüe.
- La licencia es mixta: los agentes de 7B usan Apache-2.0, pero el Rewrite Agent de 3B está sujeto a la Qwen Research License, con restricciones para uso comercial que deben revisarse antes de desplegar el pipeline completo.
- Los checkpoints no funcionan de forma autónoma: requieren orquestación en bucle con un recuperador externo, por lo que el rendimiento final depende del índice de recuperación empleado.
- No se publican resultados de benchmarks en la información disponible, lo que impide verificar la calidad comparativa frente a alternativas; los números deben obtenerse del repositorio GitHub o del artículo.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 2026-12-30; no existe evidencia pública de uso en producción.
- No se documenta longitud de contexto de los checkpoints; debe consultarse la de los modelos base Qwen2.5 para dimensionar los pipelines.
- Riesgo de alucinación en respuestas finales: el Analysis-Answer Agent sintetiza fragmentos recuperados y no se documenta mecanismo de atribución o verificación estricta.
- Posible discrepancia en la metadata del repo: la etiqueta `base_model` lista solo `Qwen/Qwen2.5-3B-Instruct`, mientras que la model card declara también `Qwen/Qwen2.5-7B-Instruct` como base de los agentes de 7B.

## Enlaces

- [Hugging Face: Ameame1002/OPERA](https://huggingface.co/Ameame1002/OPERA)
- [Paper (arXiv:2508.16438)](https://arxiv.org/abs/2508.16438)
- [Project Page](https://ameame1.github.io/OPERA/)
- [GitHub: Ameame1/OPERA](https://github.com/Ameame1/OPERA)
- [Hugging Face Dataset: Ameame1002/OPERA](https://huggingface.co/datasets/Ameame1002/OPERA)
- [Modelo base: Qwen/Qwen2.5-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct)
- [Modelo base: Qwen/Qwen2.5-3B-Instruct](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct)
