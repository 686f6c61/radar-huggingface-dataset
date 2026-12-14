# mulligan/sim-square-broad-r00-sobol-first100-idql

## Resumen

`mulligan/sim-square-broad-r00-sobol-first100-idql` es un agente de control robótico basado en estado (state-based) publicado por la organización Mulligan dentro de su proyecto de evaluación de políticas de robótica. Implementa el algoritmo IDQL (Implicit Q-Learning con actor de difusión) y está entrenado para la tarea de simulación `sim-square-broad`, correspondiente a la ronda R0 y al brazo experimental `sobol-first100`. No es un modelo de lenguaje: es un checkpoint de política (policy) que mapea observaciones del entorno a acciones de control.

El repositorio contiene cinco checkpoints independientes, uno por semilla (seeds 1 a 5), entrenados hasta el paso 250 001 sobre el dataset `sim-square-broad-c00-teleop-sobol-first100`. Cada checkpoint se distribuye como `policy.pt` (pickle de PyTorch) junto con `stats.json` para la normalización de observaciones y acciones. El tamaño total del repositorio es de 1,4 GB.

Su relevancia es acotada pero clara: forma parte de una campaña reproducible y auditable de evaluación de algoritmos de aprendizaje por refuerzo offline en robótica, con trazabilidad de hashes SHA-256 en `release.json` y configuración de ejecución publicada en el repositorio de código de Mulligan. Está pensado para investigadores que comparan políticas en el entorno `sim-square-broad` bajo la licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IDQL: actor de difusión con crítico IQL escalar (política de control robótico, no transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de control por paso) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`policy.pt`) + `stats.json` |

## Arquitectura y entrenamiento

El agente sigue el esquema IDQL: un actor generativo de difusión que modela la distribución de acciones y un crítico escalar entrenado con Implicit Q-Learning (IQL) para evitar consultar acciones fuera del dataset. La política se condiciona sobre el estado del entorno y produce acciones normalizadas mediante los parámetros almacenados en `stats.json`. El entrenamiento se realizó durante 250 001 pasos sobre el dataset de teleoperación `sim-square-broad-c00-teleop-sobol-first100`, con cinco semillas independientes que constituyen cinco réplicas del mismo experimento.

La campaña pertenece a la ronda R0 y al brazo `sobol-first100`, dentro de la celda `square_broad_r0_first100_sobol`. No se proporcionan en la información disponible detalles sobre el número de tokens (no aplica), composición del dataset, uso de RLHF/DPO (no aplica en RL offline) ni innovaciones técnicas adicionales más allá del propio algoritmo IDQL. La reproducibilidad se apoya en configuraciones de ejecución (`release/run-configs/...`) y en el registro de hashes SHA-256 de cada fichero en `release.json`.

## Capacidades

- Control robótico continuo basado en estado para la tarea `sim-square-broad`.
- Generación de acciones mediante un actor de difusión condicionado al estado.
- Evaluación de valor implícita mediante crítico IQL escalar.
- Ejecución determinista por semilla: cinco checkpoints entrenados de forma independiente (seeds 1 a 5).
- Normalización de observaciones y acciones incluida en `stats.json`.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbólico ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking), visión ni audio.

## Casos de uso

- Evaluación comparativa de algoritmos de RL offline: los cinco checkpoints por semilla permiten medir varianza entre ejecuciones y comparar IDQL frente a otras políticas en la misma tarea `sim-square-broad`.
- Reproducción de experimentos en robótica simulada: las configuraciones de ejecución y los hashes SHA-256 permiten reconstruir exactamente el entrenamiento y verificar la integridad de los artefactos.
- Línea base para investigación en políticas de difusión: el par actor de difusión + crítico IQL sirve como referencia para estudiar estabilidad y calidad de acción en tareas de manipulación simulada.
- Integración en pipelines de evaluación automatizada: los checkpoints pueden cargarse en un entorno de simulación para generar métricas de éxito por episodio y alimentar tableros como Policy Arena.
- Estudio de robustez entre semillas: al disponer de cinco réplicas, es posible analizar sensibilidad a la inicialización y a la selección de datos del brazo `sobol-first100`.
- Docencia y formación en RL offline: el repositorio ofrece un ejemplo completo y pequeño (1,4 GB) de política IDQL con normalizadores y trazabilidad, adecuado para prácticas de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio (1,4 GB) incluye cinco checkpoints, por lo que cada `policy.pt` individual es sustancialmente menor, pero no se especifica la cifra exacta.
- GPU recomendadas: no disponible; al ser una política de control de tamaño moderado, es probable que quepa en GPU consumer, aunque no se confirma en la información proporcionada.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: carga directa en PyTorch (`policy.pt` + `stats.json`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye políticas comparables de la misma campaña ni de otros autores con métricas que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Es una política específica para la tarea `sim-square-broad`; no generaliza a otras tareas ni entornos sin reentrenamiento.
- Los ficheros `.pt` son pickles de PyTorch: deben cargarse únicamente en entornos de confianza por riesgo de ejecución de código arbitrario.
- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento, código ni multilingüismo.
- No se publican métricas de rendimiento ni curvas de entrenamiento en la información disponible, lo que impide evaluar su calidad sin ejecutar la evaluación.
- El número de descargas y likes es cero en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- La licencia MIT permite uso comercial, pero no se ofrecen garantías sobre el comportamiento de la política fuera del entorno simulado.
- La fecha de creación (2026-09-28) y actualización (2026-10-05) son posteriores a la mayoría de referencias habituales; conviene verificar la vigencia de los enlaces del proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r00-sobol-first100-idql
- Organización Mulligan en Hugging Face: https://huggingface.co/mulligan
- Dataset de entrenamiento: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol-first100
- Dataset de evaluación referenciado: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
