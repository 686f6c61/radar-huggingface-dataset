# mulligan/sim-square-narrow-r03-mulligan-repair-no-r3roll-idql

## Resumen

El modelo `mulligan/sim-square-narrow-r03-mulligan-repair-no-r3roll-idql` es un agente de aprendizaje por refuerzo offline para robótica denominado IDQL, entrenado sobre la tarea de simulación `sim-square-narrow` del framework Mulligan. Lo publica el usuario `mulligan` en el marco del proyecto Mulligan (arXiv:2610.05882), que estudia estrategias de reparación iterativa de políticas mediante datos de intervención y rollouts. El problema que resuelve es aprender una política de control a partir de conjuntos de datos heterogéneos (teleoperación, DAgger y rollouts de políticas previas) sin interacción adicional en el entorno.

Se trata de un modelo de políticas de control continuo de tipo *diffusion actor* con un crítico escalar basado en Implicit Q-Learning (IQL), es decir, un agente IDQL en el sentido de Hansen-Estruch et al. No es un modelo de lenguaje, sino un checkpoint de PyTorch (`policy.pt`) acompañado de normalizadores (`stats.json`) que mapean observaciones del estado del entorno a acciones. El repositorio incluye cinco semillas (1 a 5), lo que permite evaluar la varianza del entrenamiento. Su relevancia radica en que forma parte de una campaña experimental reproducible (campaña `square_narrow_r3_mulligan_with_cf_human_only_no_c03_rollouts`) cuyos datos, configuraciones y evaluaciones están publicados de forma abierta.

La arquitectura es un actor de difusión con crítico escalar IQL, entrenado hasta el paso 150001. No se dispone de datos sobre el número de parámetros, la longitud de contexto ni los idiomas soportados, ya que el modelo opera sobre vectores de estado y acciones continuas en lugar de texto. La licencia es MIT, lo que facilita su reutilización y estudio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | IDQL: actor de difusión (diffusion policy) con crítico escalar IQL |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada basada en estado, no en tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`, pickles de PyTorch) y `stats.json` con normalizadores |
| Tarea | `sim-square-narrow` |
| Ronda del modelo | R3 |
| Brazo experimental | `mulligan-no-c03-rollouts` |
| Celda de campaña | `square_narrow_r3_mulligan_with_cf_human_only_no_c03_rollouts` |
| Semillas incluidas | 1, 2, 3, 4, 5 (una carpeta por semilla) |
| Paso de entrenamiento | 150001 |
| Tamaño del repositorio | 1.4 GB |
| Pipeline | robotics |

## Arquitectura y entrenamiento

El agente sigue el esquema IDQL (Implicit Q-Learning with Diffusion policy): un actor generativo de difusión que modela la distribución de acciones condicionada al estado y un crítico escalar Q entrenado con IQL para evitar consultar acciones fuera de la distribución del conjunto de datos. En inferencia, el actor genera muestras de acción mediante el proceso de difusión y el crítico selecciona entre ellas la de mayor valor estimado. Esta combinación es habitual en aprendizaje por refuerzo offline porque evita el sesgo de sobreestimación de los métodos de Q-learning directo y permite aprender de datos heterogéneos sin exploración en línea.

El entrenamiento utiliza seis conjuntos de datos de la organización `mulligan`, que cubren distintas fases de la campaña: teleoperación (`sim-square-narrow-c00-teleop-sobol`), datos DAgger en las iteraciones c01, c02 y c03 (`sim-square-narrow-c01-dagger-mulligan`, `sim-square-narrow-c02-dagger-mulligan`, `sim-square-narrow-c03-dagger-mulligan`) y rollouts de políticas previas (`sim-square-narrow-c01-sobol-policy-rollouts`, `sim-square-narrow-c02-mulligan-policy-rollouts`). El brazo `no-c03-rollouts` indica que esta variante no incluye rollouts de la iteración c03. Se entrenaron cinco semillas independientes hasta el paso 150001, y cada checkpoint tiene su configuración de ejecución publicada en el repositorio de código (`release/run-configs/...__seed-N.json`). No se dispone de información sobre el número total de tokens, la composición exacta del dataset ni la existencia de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Control robótico continuo en la tarea `sim-square-narrow`, orientado a manipulación en simulación con espacio de acciones continuo.
- Modelado generativo de la política mediante difusión condicionada al estado.
- Selección de acciones guiada por un crítico escalar Q (IQL).
- Aprendizaje por refuerzo offline a partir de datos heterogéneos (teleoperación, DAgger y rollouts de políticas previas).
- Evaluación multi-semilla con cinco checkpoints independientes para estimar varianza.
- Normalización de entradas y salidas mediante `stats.json`.
- No soporta tool calling, agentes multi-paso, razonamiento simbólico, visión, audio ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Reproducción experimental en investigación: cargar los cinco checkpoints (semillas 1-5) y evaluar la robustez de la política en el entorno `sim-square-narrow` para validar los resultados del artículo arXiv:2610.05882.
- Línea base para métodos de aprendizaje por refuerzo offline: usar este agente IDQL como referencia frente a variantes con o sin rollouts de c03, permitiendo aislar el efecto de esos datos.
- Estudio de reparación de políticas: analizar cómo los datos DAgger y de rollouts de iteraciones previas mejoran la política en el marco de la campaña `square_narrow_r3_mulligan_with_cf_human_only_no_c03_rollouts`.
- Evaluación en el Policy Arena: subir o consultar las métricas en `arena.mulligan.page` para comparar este brazo con otras variantes de la campaña.
- Reentrenamiento con recetas: utilizar las configuraciones de ejecución del repositorio de código de Mulligan para reproducir cada semilla desde los conjuntos de datos publicados.
- Análisis de la influencia de datos de intervención humana: comparar el brazo `mulligan-no-c03-rollouts` con otros brazos que sí incluyen rollouts de c03 para cuantificar el impacto de la intervención humana en el rendimiento final.
- Docencia y prototipado: estudiar un pipeline completo de RL offline (datos heterogéneos, actor de difusión, crítico IQL, evaluación multi-semilla) con código y checkpoints abiertos bajo licencia MIT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de éxito, recompensas ni comparaciones numéricas; únicamente remite al Policy Arena (`arena.mulligan.page`) y al conjunto de evaluación `mulligan/sim-square-narrow-r00-r03-eval` para consultar las evaluaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 1.4 GB, lo que incluye los cinco checkpoints y los normalizadores, pero no se detalla el tamaño por checkpoint.
- GPU recomendadas: no disponible en la información proporcionada. Al ser un agente de difusión para robótica de estado continuo, es esperable que quepa en GPU de consumo, pero no hay datos confirmados.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; el tamaño de 1.4 GB para cinco semillas sugiere checkpoints pequeños, aunque no se especifica.
- Opciones de despliegue: carga directa de los checkpoints de PyTorch (`.pt`) con el código del repositorio `github.com/ankile/mulligan`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.
- Nota de seguridad: los archivos `.pt` son pickles de PyTorch y deben cargarse solo en un entorno de confianza, según advierte la propia model card.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mulligan/sim-square-narrow-r03-mulligan-repair-no-r3roll-idql | IDQL (actor difusión + crítico IQL) | sim-square-narrow | no disponible | no disponible | MIT | Hugging Face |
| Otros brazos de Mulligan (misma campaña R3) | IDQL y variantes | sim-square-narrow | no disponible | no disponible | MIT | Hugging Face (organización `mulligan`) |
| Políticas SoBol de la campaña (`c01-sobol-policy-rollouts`) | Políticas base de la campaña | sim-square-narrow | no disponible | no disponible | MIT | Datasets en Hugging Face |

No se dispone de comparaciones numéricas publicadas entre estos brazos en la información proporcionada; las alternativas más directas son las otras variantes de la misma campaña experimental del proyecto Mulligan, cuyas evaluaciones se consultan en el Policy Arena.

## Limitaciones y advertencias

- Modelo específico de una única tarea (`sim-square-narrow`); no es generalizable a otras tareas sin reentrenamiento.
- No es un modelo de lenguaje: no procesa texto, no tiene capacidades multilingües ni de razonamiento simbólico.
- No se han publicado métricas de rendimiento en la model card; el rendimiento debe verificarse en el Policy Arena o en el conjunto de evaluación `sim-square-narrow-r00-r03-eval`.
- Los checkpoints están en formato pickle de PyTorch; cargarlos únicamente en entornos de confianza por riesgo de ejecución de código arbitrario.
- El brazo excluye los rollouts de c03 (`no-c03-rollouts`), por lo que su comportamiento puede diferir del de otras variantes de la campaña que sí los incluyen.
- Licencia MIT: permite uso comercial y modificación, pero se recomienda conservar el aviso de copyright y la atribución.
- No se dispone de información sobre sesgos, dominios de validez fuera de la simulación ni sobre transferencia a robots reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r03-mulligan-repair-no-r3roll-idql
- Artículo: https://arxiv.org/abs/2610.05882
- Proyecto Mulligan: https://mulligan.page
- Repositorio de código: https://github.com/ankile/mulligan
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Datasets de entrenamiento:
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-sobol
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-mulligan
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-sobol-policy-rollouts
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-dagger-mulligan
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-mulligan-policy-rollouts
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-dagger-mulligan
