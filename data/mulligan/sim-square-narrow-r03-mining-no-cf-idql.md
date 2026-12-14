# mulligan/sim-square-narrow-r03-mining-no-cf-idql

## Resumen

`mulligan/sim-square-narrow-r03-mining-no-cf-idql` es un agente de control robótico basado en estados, entrenado con el algoritmo IDQL (Implicit Q-Learning con actor de difusión) para la tarea de simulación `sim-square-narrow`. Lo publica la organización Mulligan dentro de su campaña de experimentos R3, en la variante `mulligan-no-cf` (sin *counterfactuals*) y con la celda de campaña `square_narrow_r3_mulligan_no_cf_human_only`. No es un modelo de lenguaje: es una política de aprendizaje por refuerzo offline que mapea observaciones del entorno a acciones de control.

El repositorio contiene cinco checkpoints (semillas 1 a 5) en formato PyTorch (`policy.pt`) junto con ficheros `stats.json` de normalización, con un tamaño total de 1,4 GB. Cada checkpoint corresponde al paso de entrenamiento 150001. El modelo se entrenó exclusivamente con datos de la tarea `sim-square-narrow`: una demostración de teleoperación (SOBOL) y varias rondas de datos DAgger y rollouts de política generados por los propios agentes de la campaña.

Su relevancia es acotada pero útil para la comunidad de RL offline robótico: sirve como referencia reproducible de una política IDQL con actor de difusión y crítico IQL escalar, con configuraciones de ejecución publicadas y evaluación enlazada en el conjunto `sim-square-narrow-r00-r03-eval`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusión con crítico IQL escalar (IDQL, agente basado en estados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en coma flotante; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`, pickle de PyTorch) y `stats.json` para normalizadores |
| Tarea | `sim-square-narrow` |
| Ronda de modelo | R3 |
| Brazo experimental | `mulligan-no-cf` |
| Celda de campaña | `square_narrow_r3_mulligan_no_cf_human_only` |
| Semillas | 1, 2, 3, 4 y 5 (una carpeta por semilla) |
| Paso de entrenamiento | 150001 |
| Tamano del repo | 1,4 GB |

## Arquitectura y entrenamiento

El agente sigue el esquema IDQL: un actor de difusión que modela la distribución de acciones y un crítico IQL escalar que estima el valor de las acciones sin necesidad de consultar políticas fuera de distribución. La política consume observaciones del estado del entorno (agente *state-based*, sin entrada visual) y produce acciones de control. El checkpoint `policy.pt` es un pickle de PyTorch y los normalizadores de observaciones y acciones se guardan en `stats.json`.

El entrenamiento se realizó sobre siete conjuntos de datos de la tarea `sim-square-narrow`: una demostración de teleoperación generada con muestreo SOBOL (`c00-teleop-sobol`), datos DAgger de la variante `mulligan-no-cf` en las rondas c01, c02 y c03, y rollouts de política de las rondas c01, c02 y c03 (en c01 con la variante SOBOL). No se documentan en la información disponible el número total de transiciones, la composición exacta del dataset ni detalles de hiperparámetros; las configuraciones de ejecución están en el repositorio de código de Mulligan y las recetas permiten reentrenar cada checkpoint. La procedencia de cada fichero se registra con SHA-256 en `release.json`.

## Capacidades

- Control robótico basado en estados para la tarea de simulación `sim-square-narrow`.
- Generación de acciones mediante un actor de difusión condicionado por la observación.
- Estimación de valor de acciones mediante crítico IQL escalar.
- Política entrenada con datos offline (teleoperación, DAgger y rollouts de política), sin necesidad de interacción en línea durante el entrenamiento.
- Cinco semillas independientes para evaluar varianza de entrenamiento.
- No dispone de capacidades de lenguaje, visión, tool calling, agentes conversacionales ni razonamiento multi-paso.

## Casos de uso

- Evaluación de algoritmos de RL offline: el checkpoint sirve como referencia reproducible de IDQL con actor de difusión en la tarea `sim-square-narrow`, comparable con otras variantes de la campaña R3 mediante el conjunto de evaluación `sim-square-narrow-r00-r03-eval`.
- Estudio de la variante `no-cf`: permite aislar el efecto de eliminar *counterfactuals* en el entrenamiento frente a otras celdas de la campaña, manteniendo el mismo presupuesto de paso (150001) y las mismas semillas.
- Análisis de varianza entre semillas: los cinco checkpoints (seed-1 a seed-5) permiten medir la dispersión de rendimiento de un mismo algoritmo y configuración.
- Reproducción de experimentos: las configuraciones de ejecución publicadas (`release/run-configs/...json`) y las recetas del repositorio de Mulligan permiten reentrenar cada checkpoint y verificar los resultados.
- Línea base para comparación de políticas: útil como punto de partida para comparar arquitecturas de actor (difusión frente a deterministas) o esquemas de crítico en la misma tarea.
- Integración en pipelines de simulación: el formato PyTorch y los normalizadores en JSON facilitan cargar la política en un bucle de evaluación en simulador para medir tasas de éxito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card enlaza el conjunto de evaluación `sim-square-narrow-r00-r03-eval` y el Policy Arena de Mulligan, pero no incluye métricas numéricas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,4 GB e incluye cinco checkpoints más normalizadores; el tamaño de un solo `policy.pt` no se detalla, pero una política de control basada en estados con actor de difusión suele ser ligera y cabe con holgura en GPU de consumo.
- GPU recomendadas: no disponible. Al no ser un modelo de lenguaje de gran tamaño, no se especifican GPU de datacenter (A100, H100) ni consumer (RTX 4090); cualquier GPU con soporte PyTorch debería ser suficiente para inferencia.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del repositorio y la naturaleza de la política, aunque no se documenta VRAM exacta.
- Opciones de despliegue: carga directa del checkpoint PyTorch (`policy.pt`) con los normalizadores de `stats.json` en un entorno de simulación. No se documentan servidores de inferencia (vLLM, TGI, llama.cpp, Ollama), que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de parámetros, contexto ni rendimiento de este modelo ni de alternativas comparables en la información proporcionada. Como referencia cualitativa, dentro de la propia campaña de Mulligan existen otras variantes de la misma tarea y ronda (por ejemplo, brazos con *counterfactuals* frente a `mulligan-no-cf`, o políticas SOBOL), pero no se han facilitado sus métricas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sim-square-narrow-r03-mining-no-cf-idql | no disponible | no aplica | no disponible | MIT | Hugging Face |
| Otras variantes de la campaña R3 de Mulligan | no disponible | no aplica | no disponible | no disponible | Hugging Face (organización mulligan) |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al ser una política entrenada con datos de teleoperación y DAgger de una tarea concreta, su comportamiento está limitado a la distribución de estados y acciones vista en esos datos.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de generalización pobre fuera de la distribución de entrenamiento en la tarea `sim-square-narrow`.
- Limitaciones de contexto o idioma: no aplica; no es un modelo de lenguaje ni procesa texto.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificación con atribución y aviso de licencia. No obstante, los ficheros `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza, según advierte la propia model card.
- Caveats para producción: el modelo está entrenado únicamente en simulación para la tarea `sim-square-narrow`; no hay evidencia en la información disponible de transferencia a robots reales ni de robustez ante perturbaciones. Las configuraciones de ejecución están en el repositorio de código de Mulligan, no en el repositorio de Hugging Face.
- El repositorio no incluye métricas de evaluación ni detalles de arquitectura (número de capas, dimensión de las redes, pasos de difusión), lo que dificulta la comparación directa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r03-mining-no-cf-idql
- Organización Mulligan en Hugging Face: https://huggingface.co/mulligan
- Sitio de Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Conjunto de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Datos de entrenamiento:
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-sobol
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-mulligan-no-cf
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-sobol-policy-rollouts
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-dagger-mulligan-no-cf
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-mulligan-policy-rollouts
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-dagger-mulligan-no-cf
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-mulligan-policy-rollouts
