# eac123/olmo-hybrid-7b-aoc-stage1

## Resumen

Olmo-Hybrid-7B AoC solver stage 1 es un adaptador LoRA entrenado mediante aprendizaje por refuerzo (GRPO) sobre el modelo base allenai/Olmo-Hybrid-7B, desarrollado por el usuario eac123. Su objetivo es resolver problemas de programación del calendario Advent of Code (AoC), una colección de retos algorítmicos publicados anualmente entre 2015 y 2024. El adaptador se entrena con recompensas ejecutadas en un entorno aislado (sandbox), lo que permite al modelo aprender a producir código que no solo compile, sino que supere los casos de prueba reales.

Se trata de la primera etapa de un pipeline de RL que culmina en el checkpoint v3 del mismo autor; este stage 1 se publica únicamente con fines de comparación y reproducibilidad, y el propio autor recomienda usar v3 en su lugar. El adaptador tiene un rango LoRA de 16 y alpha de 32, aplicado sobre las proyecciones q/k/v/g/o/gate/up/down del transformer, y se entrenó durante 3 horas en una única GPU H100.

La relevancia de esta ficha es doble: por un lado, documenta una técnica concreta de RL con recompensas verificables (execution-based rewards) aplicada a un modelo abierto; por otro, sirve como referencia de cómo un adaptador pequeño (0,2 GB) puede mejorar sustancialmente el rendimiento en una tarea de código especializada respecto al modelo base de 7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer híbrido allenai/Olmo-Hybrid-7B |
| Parametros totales | No disponible (adaptador LoRA, repo de 0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre allenai/Olmo-Hybrid-7B, un modelo de 7B parámetros con arquitectura híbrida (combinación de atención y componentes de estado recurrente, según la línea Olmo Hybrid de AI2). El adaptador LoRA emplea rango r = 16 y alpha = 32, y se aplica sobre las proyecciones q, k, v, g, o, gate, up y down. El checkpoint base fijado es la revisión `4f1cc566f9fdf3ce68da2ab6a788a83d89896dcf`.

El entrenamiento consistió en 3 horas en una GPU H100 con RL estilo GRPO, usando recompensas basadas en ejecución en sandbox y un turno de reintento con feedback. El dataset comprendió 1.107 tareas: 450 puzles de Advent of Code de 2015-2024 (excluyendo los reservados para evaluación), 17 puzles de internacionalización y 640 puzles generados y verificados. La innovación principal es el bucle de RL con recompensa ejecutable: el modelo genera código, se ejecuta en un entorno controlado y la señal de recompensa proviene del resultado de los tests, con un reintento que incorpora feedback del fallo anterior.

## Capacidades

- Generación de código en el contexto de resolución de puzles algorítmicos (Advent of Code).
- Razonamiento multi-paso con reintento: el modelo puede corregir su solución tras recibir feedback de ejecución.
- Aprendizaje por refuerzo con recompensas verificables (execution-based rewards), orientado a código correcto y ejecutable.
- Capacidad de transferencia limitada a familias de puzles generados (2,6% pass@1 en la familia reservada).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible explícitamente, aunque el bucle de reintento con feedback sugiere un uso agéntico básico.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: modo de reintento con feedback; no se documentan vision, audio ni modo thinking.

## Casos de uso

- Evaluación de técnicas de RL con recompensas ejecutables: sirve como referencia reproducible para investigadores que quieran comparar GRPO con recompensas basadas en sandbox frente a otros métodos de ajuste.
- Reproducción de experimentos: al publicarse el checkpoint intermedio, permite reproducir la curva de mejora entre el modelo base, el stage 1 y el v3.
- Generación de soluciones para puzles algorítmicos: el modelo puede producir código para retos tipo Advent of Code, con una tasa de acierto pass@1 del 32,3% en el conjunto reservado.
- Bucle de corrección automática: el reintento con feedback permite integrarlo en pipelines que ejecutan el código generado y reinyectan el error para una segunda pasada.
- Estudio de transferencia de dominio: útil para medir cuánto generaliza el RL sobre una familia de puzles a otra familia no vista (2,6% pass@1).
- Docencia y formación en RL aplicado a código: como ejemplo práctico de adaptador LoRA pequeño con mejora medible sobre el modelo base.

## Benchmarks y rendimiento

| Metrica | Base 7B | Stage 1 | v3 |
|---|---|---|---|
| Held-out AoC (41 puzles), pass@1 | 14,3% | 32,3% | 35,7% |
| Held-out AoC, tras un reintento | 17,1% | 35,1% | 39,3% |
| Held-out familia generada (transferencia), pass@1 | 0,0% | 2,6% | 10,4% |
| AoC 2026 días resueltos (64 muestras, filtro y voto) | 1, 3 | 1, 2, 3 | 1, 2, 3 |

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA ocupa 0,2 GB, pero la inferencia requiere cargar el modelo base de 7B; con cuantización de 4 bits se estiman en torno a 5-6 GB, y en FP16 alrededor de 14-16 GB (estimación orientativa, no confirmada en la información).
- GPU recomendadas: H100 (usada en entrenamiento), A100 40/80 GB para FP16, RTX 4090 24 GB para FP16 ajustado o cuantización.
- Cabe en GPU de consumo: sí, con cuantización de 4 bits en GPUs de 8 GB o más; en FP16 requiere 16 GB o más.
- Opciones de despliegue: PEFT + Transformers (carga del adaptador sobre el modelo base), vLLM con soporte de adaptadores LoRA, llama.cpp/Ollama si se fusiona el adaptador y se convierte a GGUF, TGI con adaptadores.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento AoC (pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Olmo-Hybrid-7B AoC stage 1 | 7B + LoRA | No disponible | 32,3% (held-out) | Apache 2.0 | Hugging Face |
| Olmo-Hybrid-7B AoC v3 | 7B + LoRA | No disponible | 35,7% (held-out) | Apache 2.0 | Hugging Face |
| Olmo-Hybrid-7B (base) | 7B | No disponible | 14,3% (held-out) | Apache 2.0 | Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El propio autor recomienda usar el checkpoint v3 en lugar de este stage 1; este último se mantiene solo por comparación y reproducibilidad.
- Rendimiento bajo en transferencia a familias de puzles no vistas (2,6% pass@1), lo que indica poca generalización fuera del dominio de entrenamiento.
- El repositorio no contiene texto ni entradas de los puzles de Advent of Code; Advent of Code es (c) Eric Wastl, lo que impone restricciones sobre el uso de sus enunciados.
- Riesgo de alucinación y de generar código que compile pero no supere los tests; el entrenamiento con recompensas ejecutables mitiga parcialmente este riesgo, pero no lo elimina.
- Idiomas soportados no documentados; el foco es código y puzles algorítmicos, no conversación general.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero conviene verificar la licencia del modelo base y de los datos de entrenamiento.
- No hay información sobre sesgos, contexto máximo ni cuantizaciones validadas para este adaptador.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/eac123/olmo-hybrid-7b-aoc-stage1
- Checkpoint recomendado v3: https://huggingface.co/eac123/olmo-hybrid-7b-aoc-v3
- Modelo base: https://huggingface.co/allenai/Olmo-Hybrid-7B
- Advent of Code: https://adventofcode.com/
