# mulligan/sim-square-broad-r03-mulligan-idql

## Resumen
`sim-square-broad-r03-mulligan-idql` es un agente de robótica basado en estado (*state-based*) que resuelve la tarea de manipulación simulada `sim-square-broad` dentro del proyecto de investigación Mulligan (arXiv:2610.05882). Lo desarrolla el usuario/organización `mulligan` y se publica en Hugging Face bajo licencia MIT, con un tamaño de repositorio de 1,4 GB. Se trata de un agente **IDQL (Implicit Q-Learning + Diffusion Policy)**: un actor de difusión entrenado junto a un crítico escalar IQL mediante aprendizaje por imitación y refuerzo offline.

El modelo no es un LLM: no procesa texto ni lenguaje, sino observaciones del estado del entorno y produce acciones para un robot en simulación. Su interés radica en que documenta una ronda concreta (R3) del *campaign cell* `square_broad_r3_mulligan_with_cf_human_only`, con cinco semillas independientes evaluadas sobre una rejilla de estados iniciales reservados (*held-out*), lo que permite estudiar robustez y varianza entre semillas en una tarea de manipulación.

La relevancia actual se debe a la metodología (diffusion policy + refuerzo offline con críticas IQL, entrenado con datos de teleoperación SOBOL y DAgger), a la disponibilidad pública de checkpoints, configuraciones de entrenamiento y datasets de rollouts, y a una tasa de éxito evaluada entre 84,6% y 89,1% según semilla (25368 a 26727 éxitos sobre 30000 episodios).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | IDQL: actor de difusión (diffusion policy) con crítico escalar IQL; estado puro (state-based), sin visión por defecto |
| Parámetros totales | no disponible (el repo pesa 1,4 GB y contiene 5 checkpoints `policy.pt` más archivos derivados) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica / no disponible (política de horizonte finito, sin ventana de contexto) |
| Tipos de cuantización | no disponible (checkpoint PyTorch en coma flotante; no se publican versiones GGUF/int8/int4) |
| Idiomas soportados | no disponible (modelo no lingüístico) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (`policy.pt`, pickles de PyTorch) y `stats.json` para normalizadores; hashes SHA-256 en `release.json` |

Otros datos técnicos relevantes del repo:

| Campo | Valor |
|---|---|
| Tarea | `sim-square-broad` |
| Ronda del modelo | R3 |
| Brazo (*arm*) | mulligan |
| Campaign cell | `square_broad_r3_mulligan_with_cf_human_only` |
| Semillas | 1, 2, 3, 4, 5 (una carpeta `seed-X` por semilla) |
| Paso de entrenamiento | 250001 |
| Pipeline (HF) | robotics |
| Descargas / likes | 0 / 0 |
| Creado / actualizado | 2026-09-29 / 2026-12-25 |

## Arquitectura y entrenamiento
El agente sigue el paradigma **IDQL** (*Implicit Q-Learning with Diffusion Policy*): un actor generativo de difusión, que modela la distribución de acciones condicionada al estado, y un crítico escalar entrenado con Q-learning implícito para desplegar la política de manera *offline*. El actor está guardado en `policy.pt` (peso PyTorch) junto con `stats.json`, que contiene los normalizadores de observaciones y acciones.

El entrenamiento combina datos de teleoperación (dataset `sim-square-broad-c00-teleop-sobol`, generado con planificación SOBOL) con rondas sucesivas de *Dataset Aggregation* (DAgger) y rollouts de política. En concreto, los datos de entrenamiento declarados son:

- `sim-square-broad-c00-teleop-sobol` (teleoperación base, planificación Sobol).
- `sim-square-broad-c01-dagger-mulligan` y `sim-square-broad-c01-sobol-policy-rollouts`.
- `sim-square-broad-c02-dagger-mulligan` y `sim-square-broad-c02-mulligan-policy-rollouts`.
- `sim-square-broad-c03-dagger-mulligan` y `sim-square-broad-c03-mulligan-policy-rollouts`.

El checkpoint reportado corresponde al paso 250001 y se publican cinco semillas (1 a 5), cada una con su carpeta `seed-*` y su configuración de entrenamiento asociada (`release/run-configs/sim-square-broad-r03-mulligan-idql__seed-*.json`). La innovación distintiva de esta campaña es el uso del *critic* de IQL para filtrar/guía la selección de acciones del actor de difusión en un entorno de robótica simulado, dentro de un marco sistemático (Mulligan) de comparación de rondas y récipes de entrenamiento. No se dispone de información adicional sobre composición del dataset, número de tokens (no aplica), ni detalles de RLHF/DPO.

## Capacidades
- Control robótico de manipulación *state-based* en el entorno simulado `sim-square-broad`: genera acciones continuas a partir de observaciones de estado.
- Planificación de secuencia de acciones mediante actor de difusión (generación de trayectorias de acción multimodal).
- Selección de acciones guiada por crítico IQL (valor escalar) para despliegue offline.
- Reentrenamiento reproducible: configuraciones de entrenamiento publicadas en el repo Mulligan y datasets abiertos para reentrenar cada semilla.
- Robustez por semilla: cinco checkpoints entrenados con semillas distintas, útiles para evaluar varianza.
- Evaluación abierta: resultados por episodio en el dataset `sim-square-broad-r00-r03-eval`.
- No soporta: texto, visión, tool calling, agentes conversacionales, multilingüismo, ni capacidades multimodales (no disponibles o no aplicables).

## Casos de uso
- **Reentrenamiento y reproducibilidad de políticas de manipulación**: usar los datasets SOBOL + DAgger + rollouts y las configuraciones `release/run-configs/...json` para reproducir cada una de las cinco semillas y validar el protocolo de entrenamiento.
- **Investigación en refuerzo offline**: emplear el agente IDQL como *baseline* en experimentos con crítico IQL + diffusion policy frente a otros métodos (por ejemplo, BC puro o TD3+BC) usando la misma tarea `sim-square-broad`.
- **Despliegue en simulación de una policy entrenada con DAgger**: cargar `policy.pt` y `stats.json` en el simulador para evaluar el control en la rejilla de estados iniciales reservados (`sim-square-broad-r00-r03-eval`).
- **Análisis de varianza entre semillas**: comparar las cinco policies para medir sensibilidad al seed y robustez antes de fijar una política candidata para producción en entornos simulados.
- **Generación de nuevos datos de política** (rollouts propios): usar los checkpoints para muestrear trayectorias y documentar el rendimiento por estado inicial, extendiendo el `c03-...-mulligan-policy-rollouts` con nuevos escenarios.
- **Currículo en robótica**: integrar la policy en un pipeline de entrenamiento iterativo tipo DAgger junto a datos de teleoperación para mejorar cobertura del espacio de estados.
- **Validación de métricas de éxito en per-step** accediendo al dataset de evaluación y comparando las tasas por semilla (84,6%–89,1% de éxito).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en el formato habitual (MMLU, HumanEval, GSM8K, etc.), al tratarse de un modelo de robótica. La evaluación disponible es la del entorno `sim-square-broad` sobre una rejilla de estados iniciales reservados:

| Semilla | Dataset de evaluación | Episodios (N) | Éxitos | Tasa de éxito |
|---|---|---|---|---|
| seed-1 | sim-square-broad-r00-r03-eval | 30000 | 25547 | 85,16% |
| seed-2 | sim-square-broad-r00-r03-eval | 30000 | 25555 | 85,18% |
| seed-3 | sim-square-broad-r00-r03-eval | 30000 | 26727 | 89,09% |
| seed-4 | sim-square-broad-r00-r03-eval | 30000 | 25849 | 86,16% |
| seed-5 | sim-square-broad-r00-r03-eval | 30000 | 25368 | 84,56% |

Resumen: tasa media aproximada de 86,03%, con rango 84,56%–89,09% y desviación entre semillas de ~2,0 puntos porcentuales. No se ofrecen benchmarks de comparación con otros métodos en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible explícitamente. El tamaño del repositorio es 1,4 GB incluyendo los 5 checkpoints; cada checkpoint individual (`policy.pt`) debe ser un orden de magnitud menor, por lo que es plausible su ejecución en GPU de consumo, pero no confirmado.
- GPU recomendadas: no disponible en la documentación. Para entrenamiento de políticas de difusión de este tipo es habitual el uso de A100, H100 o RTX 4090; no hay datos confirmados para esta ficha.
- Cabe en GPU de consumo: no confirmado. Dado el tamaño del repo y la naturaleza *state-based* del agente, es esperable que entren en GPUs de consumo medias/altas, pero debe validarse.
- Opciones de despliegue: el checkpoint es un archivo `policy.pt` de PyTorch, cargable con `torch.load` en un entorno de confianza. Se requiere el código Mulligan (repositorio en GitHub) para la inferencia y la integración con el simulador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo no lingüístico).
- Latencia y throughput: no disponibles. No se reportan pasos por segundo ni tiempos por episodio.

## Comparativa con modelos similares
No se dispone de datos numéricos de otros agentes comparables en la información proporcionada. La propia metodología Mulligan define otras celdas experimentales (por ejemplo, brazos de comparación y datos de SOBOL frente a Mulligan) pero no se han obtenido sus métricas en la búsqueda. A continuación se comparan aspectos cualitativos conocidos frente a alternativas metodológicas estándar:

| Modelo / Método | Paradigma | Tarea | Tasa de éxito reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sim-square-broad-r03-mulligan-idql (este) | IDQL (diffusion actor + IQL critic) | sim-square-broad | 84,56%–89,09% (5 semillas) | MIT | Checkpoints y datasets públicos en HF |
| BC (comportamiento clonado con actor de difusión) | Imitación supervisada | misma tarea | no disponible | no disponible | no disponible |
| SOBOL policy rollouts (brazo de referencia del proyecto) | Planificación SOBOL + política | misma tarea | no disponible | no disponible | Datasets públicos; checkpoints no referenciados |
| DAgger rollout baselines (proyecto Mulligan) | Imitación iterativa DAgger | misma tarea | no disponible | no disponible | Datasets públicos; checkpoints no referenciados |

Comparativa respecto a LLMs (no aplicable): los modelos basados en transformer de lenguaje (por ejemplo, Llama, Qwen, Mistral) no compiten en esta tarea; no existe solapamiento de categoría con agentes robóticos en HF. Por ello la comparativa se limita a las alternativas metodológicas del propio proyecto, cuyas métricas no están disponibles en la información recibida.

## Limitaciones y advertencias
- **Dependencia del simulador y de los datos**: la política está entrenada para la tarea concreta `sim-square-broad` del simulador; no se garantiza transferencia a robots reales ni a otras tareas.
- **Sensibilidad a la semilla**: la variabilidad observada entre semillas (~4,5 puntos porcentuales entre la mejor y la peor) implica que la elección del checkpoint debe basarse en validación y no en un único resultado.
- **Riesgo de sobreajuste al estado inicial**: la evaluación se realiza sobre una rejilla *held-out* con 30.000 episodios; no hay información sobre generalización fuera de esa distribución.
- **Checkpoint en formato pickle**: el autor advierte explícitamente de que los archivos `.pt` son pickles de PyTorch y deben cargarse únicamente en un entorno de confianza (riesgo de ejecución de código al deserializar).
- **Falta de especificaciones técnicas**: no se publican parámetros totales, arquitectura de red detallada, cuantizaciones ni requisitos de hardware; la planificación de cómputo debe inferirse del tamaño del repo (1,4 GB) y de las configuraciones de entrenamiento.
- **Ausencia de métricas comparativas**: no hay benchmarks públicos con los que comparar directamente; los resultados no pueden situarse frente a políticas alternativas sin ejecutar las configuraciones del proyecto Mulligan.
- **Restricciones de licencia**: MIT permite uso comercial y modificación, pero no exime de las advertencias de security al cargar `policy.pt` ni de atribución si se redistribuye.
- **Idiomas no disponibles y no aplicables**: el modelo no es lingüístico, por lo que no tiene sesgos de idioma, pero tampoco capacidad de interacción en lenguaje natural.
- **Estabilidad de entrenamiento**: no se documentan las curvas de entrenamiento, ni se reportan métricas de crítica (Q-valor) o robustez frente a perturbaciones.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r03-mulligan-idql
- Paper: https://arxiv.org/abs/2610.05882 (arXiv:2610.05882)
- Código: https://github.com/ankile/mulligan
- Proyecto Mulligan: https://mulligan.page
- Panel de evaluaciones (Policy Arena): https://arena.mulligan.page
- Organización de datasets en Hugging Face: https://huggingface.co/mulligan
- Datasets de entrenamiento citados:
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-mulligan
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c01-sobol-policy-rollouts
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c02-dagger-mulligan
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c02-mulligan-policy-rollouts
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c03-dagger-mulligan
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c03-mulligan-policy-rollouts
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Configuraciones de entrenamiento (en el repositorio de código, ruta `release/run-configs/`): https://github.com/ankile/mulligan
