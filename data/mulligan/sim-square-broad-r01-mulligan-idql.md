# mulligan/sim-square-broad-r01-mulligan-idql

## Resumen

`mulligan/sim-square-broad-r01-mulligan-idql` es un agente de control robótico basado en estados (state-based) entrenado con IDQL (Implicit Q-Learning con actor de difusión) para la tarea de simulación `sim-square-broad` del proyecto Mulligan (arXiv:2610.05882). Lo publica la organización `mulligan` y forma parte de la ronda R1 de la campaña `square_broad_r1_mulligan_with_cf_human_only`, con cinco semillas de entrenamiento (seed-1 a seed-5) en checkpoints independientes.

El checkpoint contiene un actor de difusión junto con un crítico escalar IQL (`policy.pt`, pickle de PyTorch) y los normalizadores en `stats.json`. No es un modelo de lenguaje: no procesa texto ni imágenes, sino observaciones de estado del entorno y produce acciones de control. El repositorio ocupa 1,4 GB e incluye un directorio por semilla, cada uno con su configuración de ejecución asociada en el repositorio de código.

Su relevancia radica en que expone de forma abierta tanto los pesos como las evaluaciones por rollout (30.000 episodios por semilla en una rejilla de estados iniciales reservada), lo que permite reproducir y comparar políticas offline/off-policy en una tarea de manipulación simulada con métricas de éxito explícitas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusión con crítico escalar IQL (IDQL, aprendizaje por refuerzo offline) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: política estado-acción, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`, pickle) y `stats.json` para normalizadores |

## Arquitectura y entrenamiento

El modelo es un agente IDQL: un actor de difusión que modela la distribución de acciones y un crítico escalar entrenado con IQL (Implicit Q-Learning). La política opera sobre observaciones de estado del entorno `sim-square-broad` y se acompaña de `stats.json` con los normalizadores de observaciones y acciones necesarios para la inferencia.

Se entrenó durante 250.001 pasos sobre tres conjuntos de datos publicados en la organización `mulligan`: `sim-square-broad-c00-teleop-sobol` (teleoperación), `sim-square-broad-c01-dagger-mulligan` (datos DAgger) y `sim-square-broad-c01-sobol-policy-rollouts` (rollouts de política). Se publican cinco semillas (1 a 5), cada una con su carpeta y su fichero de configuración de ejecución en el repositorio de código; las recetas de entrenamiento están en ese mismo repositorio. No se detallan en la información disponible el número de tokens, la composición exacta del dataset ni el uso de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Control robótico a partir de observaciones de estado en el entorno simulado `sim-square-broad`.
- Generación de acciones mediante muestreo de un actor de difusión condicionado al estado.
- Evaluación reproducible por semilla: cinco checkpoints independientes con métricas de éxito por rollout.
- Integración con el ecosistema de evaluación del proyecto Mulligan (Policy Arena) y con los datasets de entrenamiento y evaluación enlazados.
- Soporte de tool calling, agentes multi-paso, razonamiento, código, matemáticas, visión o audio: no disponible (no es un modelo de lenguaje ni multimodal).
- Capacidades multilingües: no disponible (no aplica).

## Casos de uso

- Evaluación comparativa de políticas offline: usar los cinco checkpoints como línea base IDQL en la tarea `sim-square-broad` y contrastar su tasa de éxito (entorno al 72–76 %) frente a otras variantes de la campaña.
- Investigación en aprendizaje por refuerzo offline: analizar la varianza entre semillas (21570 a 22732 éxitos sobre 30000) para estudiar la estabilidad del entrenamiento IDQL.
- Recetas reproducibles de DAgger más RL offline: partir de las configuraciones de ejecución del repositorio para reentrenar cada checkpoint con los datasets `teleop-sobol`, `dagger-mulligan` y `sobol-policy-rollouts`.
- Simulación de manipulación en bucle cerrado: desplegar la política dentro del simulador para generar rollouts y estudiar el comportamiento del actor de difusión ante estados iniciales variados.
- Análisis de curvas de aprendizaje por paso de entrenamiento: el checkpoint está fijado en el paso 250001, lo que permite fijar esa referencia al comparar con rondas posteriores (R0/R3 en la evaluación enlazada).
- Validación de infraestructura de evaluación: los resultados por rollout del dataset `sim-square-broad-r00-r03-eval` sirven para verificar pipelines de métricas antes de escalar a modelos más costosos.
- Selección de semilla para producción simulada: elegir el checkpoint con mayor tasa de éxito (seed-2, 22732/30000) como política de referencia en una tarea downstream dentro del mismo simulador.

## Benchmarks y rendimiento

Evaluación en rejilla de estados iniciales reservada, 30.000 episodios por semilla (dataset `sim-square-broad-r00-r03-eval`):

| Semilla | Éxitos | Total | Tasa de éxito |
|---|---|---|---|
| seed-1 | 21595 | 30000 | 71,98 % |
| seed-2 | 22732 | 30000 | 75,77 % |
| seed-3 | 21570 | 30000 | 71,90 % |
| seed-4 | 21580 | 30000 | 71,93 % |
| seed-5 | 21785 | 30000 | 72,62 % |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K, que no aplican) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio es de 1,4 GB repartido entre cinco semillas, por lo que cada checkpoint individual es sustancialmente menor.
- GPU recomendadas: no disponible; al tratarse de una política de estado para un simulador, la inferencia es ligera y no requiere GPU de centro de datos, aunque no hay datos oficiales.
- Cabe en GPU de consumo: no disponible de forma explícita; por el tamaño del checkpoint es razonable, pero sin cifras publicadas.
- Opciones de despliegue: carga directa del checkpoint PyTorch (`policy.pt`) en entorno de confianza; no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponible. Advertencia de seguridad: los ficheros `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza; el autor publica los SHA-256 de todos los ficheros en `release.json`.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Semillas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sim-square-broad-r01-mulligan-idql | IDQL (actor de difusión + crítico IQL) | sim-square-broad | 5 | MIT | Hugging Face + código Mulligan |
| Otras variantes de la campaña R1 (arm mulligan) | no disponible | sim-square-broad | no disponible | no disponible | referenciadas en Policy Arena |
| Rondas R0/R3 de la evaluación `sim-square-broad-r00-r03-eval` | no disponible | sim-square-broad | no disponible | no disponible | dataset de evaluación enlazado |

No se dispone de parámetros, contexto ni rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico de la tarea `sim-square-broad`: no generaliza fuera de ese entorno ni de su espacio de estados y acciones.
- Riesgo de sobreajuste a la distribución de los datasets de entrenamiento (`teleop-sobol`, `dagger-mulligan`, `sobol-policy-rollouts`); el rendimiento fuera de esa distribución no está documentado.
- Variabilidad entre semillas de aproximadamente 3,9 puntos porcentuales (71,90 % a 75,77 %); conviene evaluar antes de fijar una semilla.
- Los ficheros `.pt` son pickles de PyTorch: cargarlos únicamente en entornos de confianza y verificar los SHA-256 de `release.json`.
- Licencia MIT: permite uso comercial, pero no se documentan condiciones adicionales ni garantías.
- No hay información sobre sesgos, alucinación o limitaciones de idioma, ya que el modelo no procesa texto.
- No se documentan requisitos de hardware, latencia ni throughput oficiales; cualquier cifra de despliegue debe medirse en el entorno objetivo.
- Checkpoint fijado en el paso de entrenamiento 250001 de la ronda R1; no representa necesariamente el mejor punto de la curva de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r01-mulligan-idql
- Paper: https://arxiv.org/abs/2610.05882
- Proyecto Mulligan: https://mulligan.page
- Código: https://github.com/ankile/mulligan
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización de datasets: https://huggingface.co/mulligan
- Dataset de entrenamiento (teleoperación): https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol
- Dataset de entrenamiento (DAgger): https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-mulligan
- Dataset de entrenamiento (rollouts de política): https://huggingface.co/datasets/mulligan/sim-square-broad-c01-sobol-policy-rollouts
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
