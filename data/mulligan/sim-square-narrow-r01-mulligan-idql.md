# mulligan/sim-square-narrow-r01-mulligan-idql

## Resumen

`sim-square-narrow-r01-mulligan-idql` es un agente de control robótico basado en estado (state-based) para la tarea de simulación `sim-square-narrow`, publicado por el proyecto Mulligan. No es un modelo de lenguaje: se trata de un checkpoint de política (policy) entrenado con el algoritmo IDQL, que combina un actor de difusión con un crítico IQL escalar. El artefacto principal es `policy.pt` (checkpoint de PyTorch) junto con `stats.json` para normalización de observaciones y acciones.

El modelo se publica como parte de una campaña de evaluación reproducible: incluye cinco semillas (seeds 1 a 5), cada una en su propia carpeta, todas entrenadas hasta el paso 150001. La relevancia actual radica en su carácter de referencia reproducible para investigación en aprendizaje por refuerzo offline y online (IDQL, DAgger, rollouts de política), con evaluaciones abiertas en Policy Arena y datasets de entrenamiento y evaluación publicados en la organización `mulligan` de Hugging Face.

El repositorio ocupa 1,4 GB y se distribuye bajo licencia MIT. No se proporcionan datos sobre arquitectura de red, número de parámetros, longitud de contexto ni idiomas, ya que no aplican al tipo de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusión con crítico IQL escalar (IDQL, Implicit Q-Learning con política de difusión); detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de política robótica basado en estado, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch checkpoint (`policy.pt`) y normalizadores en `stats.json`; metadatos de integridad en `release.json` (SHA-256) |
| Tarea | sim-square-narrow |
| Ronda del modelo | R1 |
| Brazo (arm) | mulligan |
| Celda de campaña | `square_narrow_r1_mulligan_with_cf_human_only` |
| Semillas | 1, 2, 3, 4, 5 (una carpeta por semilla) |
| Paso de entrenamiento | 150001 |
| Tamano del repositorio | 1,4 GB |

## Arquitectura y entrenamiento

El modelo implementa IDQL (Implicit Q-Learning con Diffusion Policy): un actor generativo basado en difusión que modela la distribución de acciones y un crítico Q escalar entrenado con IQL para evitar la sobreestimación fuera de la distribución de datos. El agente opera sobre observaciones de estado (no sobre píxeles ni texto), lo que lo hace adecuado para entornos simulados con representación de estado completa.

El entrenamiento se realizó sobre tres datasets publicados por el proyecto: `sim-square-narrow-c00-teleop-sobol` (teleoperación), `sim-square-narrow-c01-dagger-mulligan` (datos de DAgger) y `sim-square-narrow-c01-sobol-policy-rollouts` (rollouts de política). Se entrenaron cinco semillas independientes hasta el paso 150001, con configuraciones de ejecución referenciadas en el repositorio de código de Mulligan (`release/run-configs/...`). No se dispone de información sobre el número total de tokens, composición exacta del dataset ni si hubo etapas de RLHF/DPO (no aplicables en este dominio).

## Capacidades

- Control robótico basado en estado para la tarea `sim-square-narrow` en simulación.
- Generación de acciones mediante política de difusión condicionada por el estado observado.
- Evaluación reproducible con cinco semillas independientes y checkpoints por semilla.
- Integración con el ecosistema Mulligan (Policy Arena para evaluaciones, datasets en la organización `mulligan`).
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo de razonamiento (thinking), visión, audio ni otras capacidades multimodales.

## Casos de uso

- Investigación en aprendizaje por refuerzo offline: el checkpoint sirve como referencia reproducible para comparar algoritmos IDQL frente a otras políticas en la tarea `sim-square-narrow`, gracias a las cinco semillas publicadas y a las evaluaciones abiertas.
- Evaluación comparativa en Policy Arena: los resultados por semilla (entre 7359 y 7604 éxitos sobre 8000 rollouts) permiten situar el modelo frente a otros brazos de la campaña y medir la varianza entre semillas.
- Reproducción de experimentos: las configuraciones de ejecución referenciadas en el repositorio de Mulligan permiten reentrenar cada checkpoint y verificar los resultados publicados.
- Desarrollo de pipelines de DAgger: el modelo puede usarse como política inicial en bucles de DAgger para generar rollouts y ampliar datasets de entrenamiento, dado que uno de los datasets de entrenamiento proviene precisamente de DAgger.
- Análisis de robustez y varianza: al disponer de cinco semillas con rendimientos diferenciados (7359 a 7604 éxitos), es posible estudiar la sensibilidad del algoritmo IDQL a la inicialización y a la estocasticidad del entrenamiento.
- Base para transferencia o fine-tuning en tareas de manipulación estrecha: la tarea `sim-square-narrow` (manipulación en espacio reducido) puede servir como punto de partida para políticas en entornos con restricciones geométricas similares, aunque no se documenta transferencia a entornos reales.

## Benchmarks y rendimiento

Evaluación sobre grid de estados iniciales held-out, con resultados por semilla en el dataset `sim-square-narrow-r00-r03-eval`:

| Semilla | Dataset de evaluación | N | Éxitos |
|---|---|---|---|
| seed-1 | sim-square-narrow-r00-r03-eval | 1 | 7552/8000 (94,4 %) |
| seed-2 | sim-square-narrow-r00-r03-eval | 1 | 7359/8000 (92,0 %) |
| seed-3 | sim-square-narrow-r00-r03-eval | 1 | 7437/8000 (93,0 %) |
| seed-4 | sim-square-narrow-r00-r03-eval | 1 | 7400/8000 (92,5 %) |
| seed-5 | sim-square-narrow-r00-r03-eval | 1 | 7604/8000 (95,1 %) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo de política robótica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 1,4 GB e incluye cinco checkpoints, por lo que cada checkpoint individual es sustancialmente menor, pero no se detalla el tamaño por archivo.
- GPU recomendadas: no disponible. Al ser un modelo de política basado en estado con actor de difusión, es probable que pueda ejecutarse en GPU de consumo, pero no se confirma en la documentación.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante PyTorch (`policy.pt` es un pickle de PyTorch; la model card advierte de cargarlo solo en entornos de confianza). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El proyecto Mulligan publica otros brazos y rondas de la misma campaña (por ejemplo, la ronda R0/R3 referenciada en el dataset de evaluación `sim-square-narrow-r00-r03-eval`), pero no se detallan sus especificaciones ni resultados en la información disponible.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sim-square-narrow-r01-mulligan-idql | no disponible | no aplica | 92,0–95,1 % de éxito (5 semillas) | MIT | Hugging Face |
| Otros brazos de la campaña Mulligan | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser un modelo de política entrenado con datos de teleoperación y DAgger, puede heredar sesgos de las demostraciones humanas, pero no se documenta.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje; en su lugar, existe riesgo de acciones fuera de distribución si el estado observado se aleja del soporte de los datos de entrenamiento.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto ni tiene ventana de contexto.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución y sin garantía. No obstante, los archivos `.pt` son pickles de PyTorch y la model card advierte explícitamente de cargarlos solo en entornos de confianza por riesgo de ejecución de código arbitrario.
- Caveats para producción: el modelo está entrenado y evaluado únicamente en simulación (`sim-square-narrow`); no hay evidencia de transferencia a robots reales. El rendimiento varía entre semillas (7359 a 7604 éxitos sobre 8000), por lo que conviene seleccionar checkpoint y validar en el entorno objetivo. Las configuraciones de ejecución y recetas de reentrenamiento están en el repositorio de código de Mulligan, no en el repositorio de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r01-mulligan-idql
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización Mulligan en Hugging Face: https://huggingface.co/mulligan
- Dataset de entrenamiento (teleoperación): https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-sobol
- Dataset de entrenamiento (DAgger): https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-mulligan
- Dataset de entrenamiento (rollouts de política): https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-sobol-policy-rollouts
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
