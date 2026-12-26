# mulligan/sim-square-broad-r01-sobol-with-cf-idql

## Resumen

`sim-square-broad-r01-sobol-with-cf-idql` es un agente de aprendizaje por refuerzo offline para robótica, publicado por el usuario mulligan dentro del proyecto Mulligan (arXiv:2610.05882, código en GitHub). Resuelve el problema de derivar una política de control a partir de datos de demostración y de rollouts en el entorno simulado `sim-square-broad`, combinando un actor de difusión con un crítico escalar IQL (Implicit Q-Learning), el esquema conocido como IDQL.

El repositorio contiene cinco checkpoints independientes, uno por semilla (seed-1 a seed-5), todos en el paso de entrenamiento 250001, y ocupa 1,4 GB. Es un modelo basado en estado (state-based), no en píxeles: consume el vector de observaciones del entorno y produce acciones de control. Se entrenó con tres conjuntos de datos del propio proyecto: teleoperación con planificación Sobol, DAgger con Sobol y *counterfactuals*, y rollouts de política.

Su relevancia es metodológica: forma parte de una campaña de evaluación reproducible y sistemática de agentes IDQL en un mismo entorno simulado, con configuraciones de ejecución publicadas y normalizadores (`stats.json`) incluidos, lo que permite reproducir el entrenamiento y comparar variantes (arm) dentro de la misma celda de campaña `square_broad_r1_sobol_with_cf_human_only`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion + critico escalar IQL (IDQL), basado en estado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (agente de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch checkpoint (`policy.pt`) y `stats.json` con normalizadores |

Metadatos adicionales del repositorio: tarea `sim-square-broad`, ronda de modelo R1, brazo `sobol-with-cf`, semillas 1 a 5, paso de entrenamiento 250001, tamaño del repo 1,4 GB, pipeline `robotics`, SHA-256 de cada fichero en `release.json`.

## Arquitectura y entrenamiento

El agente sigue el esquema IDQL: un actor generativo de difusión que modela la distribución de acciones y un crítico escalar entrenado con IQL para puntuar candidatos. En inferencia se muestrean acciones del actor y se seleccionan según el valor estimado por el crítico. El modelo es state-based, por lo que trabaja sobre observaciones vectoriales del simulador y no sobre imágenes.

El entrenamiento se realizó sobre tres datasets del proyecto: `sim-square-broad-c00-teleop-sobol` (teleoperación con muestreo Sobol), `sim-square-broad-c01-dagger-sobol-with-cf` (agregación de datos con DAgger, Sobol y *counterfactuals*) y `sim-square-broad-c01-sobol-policy-rollouts` (rollouts de la política). No se especifican en la información disponible el número de tokens, transiciones ni la composición exacta del dataset, ni si hubo etapas adicionales de ajuste. Las configuraciones de entrenamiento (`release/run-configs/...__seed-N.json`) residen en el repositorio de código de Mulligan y permiten reentrenar cada checkpoint.

## Capacidades

- Generación de acciones de control continuas para la tarea simulada `sim-square-broad`.
- Aprendizaje offline por refuerzo con selección de acciones basada en crítico (IDQL).
- Uso de datos heterogéneos: teleoperación, DAgger y rollouts de política.
- Checkpoints múltiples por semilla para evaluar varianza de entrenamiento.
- Evaluación reproducible mediante normalizadores (`stats.json`) y configuraciones publicadas.
- No soporta tool calling, agentes multi-paso, visión, audio ni capacidades multilingües.
- No dispone de modo de razonamiento (etiquetas think ni equivalentes).

## Casos de uso

- Planificación de manipulación en simulación: usar el checkpoint como política para ejecutar la tarea `sim-square-broad` en el simulador y medir la tasa de éxito bajo distintas semillas.
- Investigación en offline RL: comparar el brazo `sobol-with-cf` con otras configuraciones de la campaña dentro de la misma celda de evaluación.
- Reproducción de experimentos: reentrenar cada semilla con las configuraciones publicadas en el repositorio de código y verificar que se recuperan los resultados.
- Destilación o despliegue sim-to-real en fases tempranas: como base state-based para inicializar políticas en entornos con observaciones vectoriales equivalentes, previa validación en el simulador.
- Evaluación comparativa de algoritmos IQL frente a otros métodos del proyecto: usando los mismos datasets (teleoperación y DAgger) y el mismo pipeline de evaluación.
- Análisis de robustez por semilla: cuantificar la dispersión de resultados entre seed-1 y seed-5 para decidir cuántas ejecuciones son necesarias en producción simulada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio referencia `sim-square-broad-r00-r03-eval` como dataset de evaluación asociado, pero no se incluyen métricas numéricas en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentación; el repo completo ocupa 1,4 GB, pero el tamaño de un checkpoint individual no se detalla.
- GPU recomendadas: no disponible.
- Capacidad en GPU de consumo: no confirmada; por el tamaño del repositorio es plausible que un checkpoint individual quepa en GPU de consumo, pero no hay datos que lo acrediten.
- Opciones de despliegue: inferencia con PyTorch (carga de `policy.pt` en entorno confiable, ya que son pickles); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un agente de control).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `mulligan/sim-square-broad-r01-sobol-with-cf-idql` | IDQL, state-based, actor de difusión | no disponible | no aplica | no disponible | MIT | abierto en Hugging Face |
| Otros brazos del proyecto Mulligan | IDQL con variantes de datos/configuración | no disponible | no aplica | no disponible en esta ficha | MIT | abierto en Hugging Face |
| Otros métodos offline RL | no disponible en la información proporcionada | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos comparativos concretos con alternativas externas en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo específico para la tarea y el simulador `sim-square-broad`; no generaliza a otros entornos sin reentrenar.
- Modelo state-based: no acepta imágenes ni texto.
- No es un modelo de lenguaje: no tiene contexto, idiomas ni cuantizaciones.
- Los checkpoints `.pt` son pickles de PyTorch; deben cargarse únicamente en entornos confiables (advertencia explícita del autor).
- No hay métricas de rendimiento publicadas en la model card; la idoneidad del agente no está cuantificada aquí.
- Licencia MIT: permite uso comercial y modificación con atribución, pero conviene revisar las condiciones de los datasets de origen.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de acciones fuera de distribución si el entorno de despliegue difiere del de entrenamiento.
- Se recomienda validar con las cinco semillas antes de extrapolar resultados, dado que no se documenta la varianza.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r01-sobol-with-cf-idql
- Proyecto Mulligan: https://mulligan.page
- Paper (arXiv:2610.05882): https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Evaluaciones (Policy Arena): https://arena.mulligan.page
- Organización de datasets: https://huggingface.co/mulligan
- Dataset teleoperación Sobol: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol
- Dataset DAgger con counterfactuals: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-sobol-with-cf
- Dataset rollouts de política: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-sobol-policy-rollouts
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
