# mulligan/sim-square-narrow-r00-baseline-idql

## Resumen

`sim-square-narrow-r00-baseline-idql` es un agente de control robótico basado en IDQL (Implicit Q-Learning con actor de difusión) desarrollado por el proyecto Mulligan. No es un modelo de lenguaje: es una política de aprendizaje por refuerzo offline entrenada para la tarea de simulación `sim-square-narrow`, en la que un manipulador debe realizar una inserción o encaje en un entorno simulado estrecho. El repositorio contiene checkpoints de PyTorch (`policy.pt`) junto con ficheros `stats.json` de normalización, distribuidos en cinco semillas (seed-1 a seed-5) tras 150.001 pasos de entrenamiento.

El modelo resuelve el problema de aprender una política robusta a partir de datos de teleoperación (el dataset `sim-square-narrow-c00-teleop-baseline`) sin interacción adicional con el entorno. Su relevancia radica en que forma parte de una campaña experimental reproducible (ronda R0, brazo `baseline`) con evaluaciones públicas en el Policy Arena, lo que permite comparar variantes de algoritmo y de datos bajo un protocolo común. El tamaño del repositorio es de 1,4 GB y la licencia es MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Actor de difusión con crítico IQL escalar (IDQL, aprendizaje por refuerzo offline) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política estado-acción, no modelo de secuencia) |
| Tipos de cuantización | No disponible (checkpoint PyTorch en precisión de entrenamiento) |
| Idiomas soportados | No aplica |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`) y `stats.json`; metadatos SHA-256 en `release.json` |

## Arquitectura y entrenamiento

Se trata de un agente IDQL de tipo *state-based*: un actor de difusión que genera acciones a partir del estado observado, acompañado de un crítico IQL escalar que estima valores Q sin requerir política explícita en el objetivo de aprendizaje. El entrenamiento es offline, a partir del dataset de teleoperación `sim-square-narrow-c00-teleop-baseline`, y se ejecuta durante 150.001 pasos por semilla. Cada semilla dispone de su propio directorio (`seed-1` a `seed-5`) y de un fichero de configuración de ejecución en el repositorio de código de Mulligan.

La innovación técnica principal es el uso de un actor de difusión para modelar la distribución de acciones multimodales típica de datos de teleoperación, combinado con un crítico escalar que evita el coste de un crítico de doble cabeza o de un ensemble. El número de tokens de entrenamiento, la composición exacta del dataset y si hubo etapas de ajuste adicional no están disponibles en la información proporcionada.

## Capacidades

- Control robótico en simulación para la tarea `sim-square-narrow` (inserción en espacio estrecho).
- Generación de acciones continuas mediante muestreo de difusión condicionado al estado.
- Evaluación reproducible por semilla: cinco checkpoints independientes con resultados de éxito registrados.
- Integración con el ecosistema Mulligan: datasets de rollouts, configuraciones de ejecución y registro de procedencia con SHA-256.
- No dispone de generación de texto, razonamiento simbólico, código, visión, tool calling ni capacidades multilingües.

## Casos de uso

- **Benchmark de algoritmos de RL offline**: usar los cinco checkpoints como línea base (`baseline`) frente a variantes como `auto-bc` o `auto-iql` en la misma tarea, comparando tasas de éxito sobre la rejilla de estados iniciales reservada.
- **Investigación en actores de difusión para robótica**: analizar cómo se comporta un actor de difusión con crítico IQL escalar en tareas de inserción estrecha, midiendo la varianza entre semillas (de 5378/8000 a 6022/8000 éxitos según semilla y configuración de evaluación).
- **Generación de datos de rollouts para entrenamiento posterior**: los checkpoints alimentan datasets como `sim-square-narrow-c01-auto-iql-n32-policy-rollouts`, útiles para estudiar aprendizaje iterativo o *self-play* en simulación.
- **Validación de pipelines de evaluación**: el protocolo de evaluación (rejilla de estados iniciales reservada, N=1 y N=32) sirve para comprobar la reproducibilidad de un pipeline de RL antes de escalar a tareas más complejas.
- **Estudio de robustez entre semillas**: comparar el rendimiento de `seed-1` a `seed-5` permite cuantificar la sensibilidad del entrenamiento a la inicialización y calibrar el número de semillas necesario en experimentos similares.
- **Punto de partida para ajuste en tareas de manipulación**: reutilizar el actor de difusión y el crítico como inicialización para tareas de inserción relacionadas dentro del mismo simulador.

## Benchmarks y rendimiento

Evaluaciones sobre la rejilla de estados iniciales reservada del dataset `sim-square-narrow-r00-r03-eval` (éxitos sobre 8000 rollouts):

| Semilla | N | Éxitos |
|---|---|---|
| seed-1 | 1 | 5722/8000 |
| seed-1 | 32 | 5457/8000 |
| seed-2 | 1 | 5929/8000 |
| seed-2 | 32 | 5808/8000 |
| seed-3 | 1 | 6022/8000 |
| seed-3 | 32 | 5835/8000 |
| seed-4 | 1 | 5931/8000 |
| seed-4 | 32 | 5771/8000 |
| seed-5 | 1 | 5645/8000 |
| seed-5 | 32 | 5378/8000 |

La tasa de éxito oscila entre el 67,2 % (seed-5, N=32) y el 75,3 % (seed-3, N=1). No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explícita; el repositorio completo ocupa 1,4 GB, por lo que un único checkpoint de política de difusión cabe holgadamente en GPU de consumo.
- **GPU recomendadas**: cualquier GPU con soporte CUDA es suficiente para inferencia; para entrenamiento se recomienda una GPU dedicada (gama RTX o superior), aunque no se especifica el modelo exacto.
- **GPU de consumo**: sí, cabe en GPUs consumer (RTX 3060 o superiores) dado el tamaño reducido del checkpoint.
- **Opciones de despliegue**: carga directa del checkpoint PyTorch (`policy.pt`) en un entorno de simulación; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `sim-square-narrow-r00-baseline-idql` | Actor de difusión + crítico IQL | No disponible | No aplica | 67,2–75,3 % de éxito | MIT | Hugging Face |
| `sim-square-narrow-c01-auto-bc-n1-shared-policy-rollouts` | Política BC (variante del mismo proyecto) | No disponible | No aplica | No disponible en la información | MIT (según proyecto) | Hugging Face (dataset) |
| `sim-square-narrow-c01-auto-iql-n32-policy-rollouts` | Política IQL (variante del mismo proyecto) | No disponible | No aplica | No disponible en la información | MIT (según proyecto) | Hugging Face (dataset) |

No se dispone de comparativas con modelos externos al proyecto Mulligan en la información proporcionada.

## Limitaciones y advertencias

- **Alcance muy restringido**: el modelo solo está entrenado para la tarea `sim-square-narrow` en simulación; no generaliza a otras tareas ni a entornos reales sin reentrenamiento.
- **Dependencia del dataset de teleoperación**: el rendimiento está ligado a la distribución de `sim-square-narrow-c00-teleop-baseline`; cambios en la dinámica del simulador o en la rejilla de estados iniciales pueden degradar los resultados.
- **Varianza entre semillas**: la tasa de éxito varía más de 8 puntos porcentuales entre semillas, por lo que conviene reportar media y desviación en lugar de un único valor.
- **Checkpoints en formato pickle**: los ficheros `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza; se recomienda verificar los SHA-256 de `release.json`.
- **Sin documentación de sesgos ni de robustez fuera de distribución**: no hay información sobre comportamiento ante perturbaciones, ruido de observación o fallos de actuador.
- **Licencia MIT**: permite uso comercial, pero no se ofrece garantía ni soporte; el autor no publica condiciones adicionales en la model card.
- **Ausencia de benchmarks estándar**: no hay métricas comparables con literatura externa más allá de la tasa de éxito de la propia campaña.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r00-baseline-idql
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset de entrenamiento: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Dataset de rollouts BC: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-auto-bc-n1-shared-policy-rollouts
- Dataset de rollouts IQL: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-auto-iql-n32-policy-rollouts
