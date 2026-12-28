# mulligan/sim-square-broad-r00-baseline-idql

## Resumen

`mulligan/sim-square-broad-r00-baseline-idql` es un agente de control robótico basado en estado (no en vision ni lenguaje) publicado por el proyecto Mulligan para la tarea de simulación `sim-square-broad`. Implementa el algoritmo IDQL: un actor de difusión que genera acciones continuas y un crítico escalar de tipo IQL (offline RL) que guía la selección de acciones. Forma parte de una campaña de evaluación reproducible en la que cada variante se compara con la misma rejilla de estados iniciales.

El repositorio contiene cinco checkpoints (`seed-1` a `seed-5`), uno por semilla de entrenamiento, con un paso de entrenamiento de 250001, junto con normalizadores en `stats.json`. El tamaño del repositorio es de 1,4 GB y la licencia es MIT.

Su relevancia es metodológica: sirve como línea base ("arm: baseline", modelo de ronda R0) para medir el efecto de intervenciones posteriores (rondas R01–R03, políticas de rollouts automáticos) dentro del benchmark `sim-square-broad`, con resultados de éxito reproducibles y trazables en la evaluación enlazada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusión + crítico escalar IQL (IDQL, offline RL) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (política basada en estado, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch `policy.pt`) |
| Idiomas soportados | no disponible (modelo de robótica, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`), normalizadores en `stats.json` |

## Arquitectura y entrenamiento

El modelo es un agente IDQL (Implicit Diffusion Q-Learning): un actor de difusión que modela la distribución de acciones dadas por el estado y un crítico Q escalar IQL. El proceso de selección de acciones usa el crítico para filtrar acciones muestreadas por la difusión. Es un esquema de aprendizaje por refuerzo offline, sin interacción con el entorno durante el entrenamiento.

El entrenamiento se realizó sobre el dataset `mulligan/sim-square-broad-c00-teleop-baseline`, derivado de datos de teleoperación para la tarea `sim-square-broad`. Se entrenaron cinco semillas (1 a 5) de forma independiente hasta el paso 250001, con configuraciones de ejecución publicadas en el repositorio de código (`release/run-configs/sim-square-broad-r00-baseline-idql__seed-N.json`). No se especifican en la información disponible el número de tokens (no aplica), la composición detallada del dataset ni el uso de RLHF/DPO.

## Capacidades

- Generación de acciones continuas de control robótico a partir del estado del entorno en la tarea `sim-square-broad`.
- Aprendizaje por refuerzo offline (IDQL) con política de difusión guiada por crítico IQL.
- Evaluación reproducible en una rejilla de estados iniciales retenidos ("held-out initial-state grid").
- Múltiples semillas para cuantificar varianza de entrenamiento e inferencia.
- Referenciable como línea base para generación de rollouts automáticos (datasets `c01-auto-bc-n1-shared-policy-rollouts` y `c01-auto-iql-n32-policy-rollouts`).
- Sin soporte de tool calling, agentes conversacionales, visión, audio, ni multilingüe: es una política de control, no un modelo de lenguaje.

## Casos de uso

- Evaluación de políticas offline en simulación: se carga `policy.pt` de cada semilla y se ejecuta la tarea `sim-square-broad` sobre la rejilla de estados iniciales referenciada, comparando la tasa de éxito con el resto de variantes de la campaña.
- Línea base de ablaciones de offline RL: sirve para medir el efecto de cambios en el crítico IQL o en la difusión del actor frente al esquema `baseline` en la misma configuración de datos.
- Generación de datasets de rollouts para entrenamiento posterior: sus ejecuciones alimentan datasets como `sim-square-broad-c01-auto-iql-n32-policy-rollouts`, útiles para estudiar aprendizaje por imitación o iteraciones de offline RL.
- Análisis de robustez entre semillas: con cinco checkpoints entrenados até el paso 250001 se puede medir la dispersión la varianza de éxito entre corridas (por ejemplo, 14688/30000 a 16092/30000 según semilla).
- Integración en el servicio Policy Arena: publicación de los checkpoints para que terceros reproduzcan evaluaciones estandarizadas de la campaña Mulligan.
- Investigación de métodos de control de robots en entornos simulados con estado observable, como referencia de algoritmo de difusión para acciones continuas.

## Benchmarks y rendimiento

| Evaluación | Semilla | N | Éxitos |
|---|---|---|---|
| sim-square-broad-r00-r03-eval | seed-1 | 1 | 15028/30000 |
| sim-square-broad-r00-r03-eval | seed-1 | 32 | 14654/30000 |
| sim-square-broad-r00-r03-eval | seed-2 | 1 | 16092/30000 |
| sim-square-broad-r00-r03-eval | seed-2 | 32 | 15550/30000 |
| sim-square-broad-r00-r03-eval | seed-3 | 1 | 14688/30000 |
| sim-square-broad-r00-r03-eval | seed-3 | 32 | 14125/30000 |
| sim-square-broad-r00-r03-eval | seed-4 | 1 | 15457/30000 |
| sim-square-broad-r00-r03-eval | seed-4 | 32 | 14637/30000 |
| sim-square-broad-r00-r03-eval | seed-5 | 1 | 15073/30000 |
| sim-square-broad-r00-r03-eval | seed-5 | 32 | 14676/30000 |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K; el modelo no es de lenguaje. La métrica publicada es la tasa de éxito en la rejilla de evaluación de la tarea, con valores entre aproximadamente 47,1 % y 53,6 % según semilla y N.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el repo pesa 1,4 GB con cinco checkpoints, lo que sugiere un modelo pequeño, pero no se confirma el tamaño por checkpoint.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: presumiblemente sí (por el tamaño del repo), pero no se proporciona confirmación ni requisitos específicos.
- Opciones de despliegue: inferencia directa con PyTorch (`.pt`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; dependen del número de pasos de difusión del actor, parámetro no indicado.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Datos de rendimiento |
|---|---|---|---|---|
| mulligan/sim-square-broad-r00-baseline-idql | IDQL (difusión + IQL) | no aplica | MIT | Sí (ver tabla anterior) |
| Resto de variantes de la campaña Mulligan (rondas R01–R03) | Ibíd., intervenciones posteriores | no aplica | MIT | Referenciadas en datasets asociados |
| Otros agentes offline RL para `sim-square-broad` | — | — | — | no disponible |

No se dispone en la información proporcionada de modelos comparables equivalentes fuera de la campaña Mulligan; la comparación natural es frente a otras variantes de la propia campaña.

## Limitaciones y advertencias

- Modelo basado en estado: no acepta imágenes ni texto; no es aplicable a tareas con percepción visual directa.
- Específico de la tarea `sim-square-broad` y del dataset de teleoperación `sim-square-broad-c00-teleop-baseline`: el rendimiento fuera de esa distribución no está garantizado.
- La tasa de éxito publicada es moderada (en torno al 47–53 % en la rejilla evaluada), con variabilidad entre semillas.
- Los archivos `.pt` son pickles de PyTorch; la propia model card advierte que solo deben cargarse en entornos de confianza por razones de seguridad.
- No hay información sobre sesgos ni alucinaciones (no aplica), ni sobre restricciones adicionales de uso comercial más allá de la licencia MIT.
- No se documentan limitaciones de generalización, requisitos de entorno ni procedimiento de reproducción dentro de la información disponible más allá del repositorio de código.

## Enlaces

- Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r00-baseline-idql
- Paper: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Sitio del proyecto: https://mulligan.page
- Policy Arena: https://arena.mulligan.page
- Organización de datasets: https://huggingface.co/mulligan
- Dataset de entrenamiento: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline
- Evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Rollouts BC: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-auto-bc-n1-shared-policy-rollouts
- Rollouts IQL: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-auto-iql-n32-policy-rollouts
