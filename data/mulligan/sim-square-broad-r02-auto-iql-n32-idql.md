# mulligan/sim-square-broad-r02-auto-iql-n32-idql

## Resumen

`mulligan/sim-square-broad-r02-auto-iql-n32-idql` es un agente de control robótico basado en estado (no en imagen) entrenado con el algoritmo IDQL (Implicit Q-Learning con actor de difusión) sobre la tarea simulada `sim-square-broad`. Lo publica el proyecto Mulligan, un marco de investigación sobre aprendizaje por refuerzo offline y por imitación para robótica, asociado al artículo arXiv:2610.05882 y a un repositorio de código abierto.

El modelo resuelve el problema de aprender políticas de manipulación a partir de datos offline (teleoperación humana más rollouts de políticas previas) sin necesidad de interacción en línea con el entorno. En lugar de emitir texto o código, produce acciones de control a partir de observaciones del estado del entorno. Su relevancia radica en que forma parte de una campaña reproducible con múltiples semillas y evaluaciones abiertas en un "Policy Arena", lo que permite comparar variantes de receta de entrenamiento (en este caso, la variante `auto-iql-n32` en la ronda R2).

El repositorio pesa 1,4 GB e incluye cinco checkpoints (uno por semilla, `seed-1` a `seed-5`), cada uno con un fichero `policy.pt` (pesos PyTorch) y un `stats.json` con normalizadores. No es un modelo de lenguaje: no tiene parámetros de lenguaje, ventana de contexto ni capacidades multilingües.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Actor de difusión con crítico escalar IQL (IDQL, aprendizaje por refuerzo offline) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de política robótica basado en estado, no en secuencias de texto) |
| Tipos de cuantización | no disponible (checkpoints PyTorch en precisión nativa) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`, pickle) + `stats.json` con normalizadores |

## Arquitectura y entrenamiento

Se trata de un agente IDQL (*Implicit Q-Learning with Diffusion policy*): combina un crítico escalar estimado mediante Q-learning implícito offline (IQL) con un actor generativo de difusión que modela la distribución de acciones. La política opera sobre observaciones de estado del entorno simulado `sim-square-broad` y produce acciones de control; no hay codificador de lenguaje ni de visión en la información disponible.

El entrenamiento se realizó hasta el paso 250001 sobre tres conjuntos de datos: `sim-square-broad-c00-teleop-baseline` (teleoperación humana base) y dos conjuntos de rollouts de políticas (`c01` y `c02`, ambos `auto-iql-n32-policy-rollouts`). Se publican cinco semillas (1 a 5) con sus configuraciones de ejecución en el repositorio de código de Mulligan. La variante corresponde a la celda de campaña `square_broad_r2_auto_iql_n32`, dentro de la ronda R2 del proyecto. No se dispone de detalles sobre número de tokens, composición exacta de los datasets, ni si hubo etapas de ajuste adicionales más allá de lo indicado en la model card.

## Capacidades

- Control robótico basado en estado para la tarea simulada `sim-square-broad` (manipulación tipo "square" en entorno amplio).
- Política de acciones generada por actor de difusión, adecuada para tareas de manipulación con multimodalidad en la distribución de acciones.
- Aprendizaje por refuerzo offline: no requiere interacción en línea con el simulador durante el entrenamiento.
- Reproducibilidad mediante cinco semillas y configuraciones de ejecución publicadas.
- Evaluación abierta en el Policy Arena con rejilla de estados iniciales reservados.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión, tool calling, agentes multi-paso ni capacidades multilingües.

## Casos de uso

- Evaluación comparativa de recetas de RL offline: usar los cinco checkpoints para medir la varianza entre semillas y comparar la variante `auto-iql-n32` frente a otras celdas de la campaña Mulligan en el Policy Arena.
- Investigación en políticas de difusión para robótica: emplear el actor de difusión como línea base reproducible para estudiar el efecto del crítico IQL en la calidad de las acciones generadas.
- Reproducción de experimentos: retrenar cada checkpoint con las configuraciones publicadas en el repositorio de Mulligan para validar resultados de arXiv:2610.05882.
- Generación de datos sintéticos de política: desplegar la política en el simulador para producir rollouts que alimenten conjuntos de datos posteriores (como `c03-auto-iql-n32-policy-rollouts`).
- Análisis de robustez ante estados iniciales: aprovechar la rejilla de estados iniciales reservados de `sim-square-broad-r00-r03-eval` para estudiar la generalización de la política.
- Integración en pipelines de simulación a gran escala: cargar `policy.pt` y `stats.json` en un entorno de simulación controlado para ejecutar evaluaciones masivas (por ejemplo, 30000 rollouts por semilla, como en la evaluación publicada).

## Benchmarks y rendimiento

Resultados de evaluación publicados en la model card sobre la rejilla de estados iniciales reservados `sim-square-broad-r00-r03-eval` (N = 32 por semilla):

| Semilla | Dataset de evaluación | N | Éxitos |
|---|---|---|---|
| seed-1 | sim-square-broad-r00-r03-eval | 32 | 16735/30000 |
| seed-2 | sim-square-broad-r00-r03-eval | 32 | 16670/30000 |
| seed-3 | sim-square-broad-r00-r03-eval | 32 | 16813/30000 |
| seed-4 | sim-square-broad-r00-r03-eval | 32 | 18778/30000 |
| seed-5 | sim-square-broad-r00-r03-eval | 32 | 17369/30000 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 1,4 GB, por lo que un checkpoint individual (con `policy.pt` y `stats.json`) es previsiblemente pequeño, pero no se especifica el tamaño exacto de cada fichero.
- GPU recomendadas: no disponible. Al ser una política de robótica basada en estado, es probable que funcione en GPU consumer, pero no hay datos publicados.
- Compatibilidad con GPU consumer: no confirmada en la información disponible.
- Opciones de despliegue: carga directa de checkpoints PyTorch (`.pt`) en un entorno de simulación; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El propio proyecto Mulligan incluye otras celdas de campaña (por ejemplo, variantes de la ronda R2 con distintas recetas), pero no se detallan sus especificaciones ni resultados en la información disponible.

## Limitaciones y advertencias

- Modelo específico para la tarea simulada `sim-square-broad`; no es transferible sin más a otras tareas o entornos reales.
- No es un modelo de lenguaje: no tiene capacidades de texto, código, visión ni multilingüismo.
- Los ficheros `.pt` son pickles de PyTorch; la model card advierte explícitamente de cargarlos solo en entornos de confianza.
- El rendimiento depende de la calidad y cobertura de los datasets de entrenamiento (`c00`, `c01`, `c02`); no se documentan sesgos específicos.
- La varianza entre semillas es apreciable (de 16670 a 18778 éxitos sobre 30000), lo que debe tenerse en cuenta al interpretar resultados de una sola semilla.
- Licencia MIT: permite uso comercial, pero el modelo está pensado para investigación en simulación; no se documenta validación en hardware real.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r02-auto-iql-n32-idql
- Artículo: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Sitio del proyecto: https://mulligan.page
- Policy Arena: https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline
- Dataset de rollouts c01: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-auto-iql-n32-policy-rollouts
- Dataset de rollouts c02: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-auto-iql-n32-policy-rollouts
- Dataset de rollouts c03: https://huggingface.co/datasets/mulligan/sim-square-broad-c03-auto-iql-n32-policy-rollouts
