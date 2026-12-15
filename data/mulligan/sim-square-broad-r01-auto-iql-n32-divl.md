# mulligan/sim-square-broad-r01-auto-iql-n32-divl

## Resumen

`mulligan/sim-square-broad-r01-auto-iql-n32-divl` es un agente de control robótico basado en estado (state-based) publicado por la organización Mulligan dentro de su campaña de experimentos `sim-square-broad`. No es un modelo de lenguaje: es una política (policy) entrenada offline para la tarea de simulación `sim-square-broad`, con un actor de difusión congelado heredado del checkpoint `sim-square-broad-r01-auto-iql-n32-idql` y un crítico distribucional DIVL (Distributional Implicit Value Learning). El repositorio incluye cinco checkpoints, uno por semilla (seeds 1 a 5), todos en el paso de entrenamiento 250001.

El modelo se enmarca en un flujo de trabajo de aprendizaje por refuerzo offline (offline RL) combinado con imitación: los datos de entrenamiento provienen de un dataset de teleoperación (`sim-square-broad-c00-teleop-baseline`) y de rollouts generados por una política automática IQL (`sim-square-broad-c01-auto-iql-n32-policy-rollouts`). La relevancia es de nicho: sirve como referencia reproducible para investigar cómo un crítico distribucional DIVL mejora sobre un actor congelado en tareas de manipulación simulada, con evaluaciones registradas en Policy Arena.

El tamaño del repositorio es de 1,4 GB, con pesos en formato PyTorch (`.pt`) y metadatos en `stats.json` y `release.json`. La licencia es MIT y el pipeline declarado es `robotics`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusión (diffusion actor) congelado + crítico distribucional DIVL; agente state-based |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de secuencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`), acompañado de `stats.json` y `release.json` |

## Arquitectura y entrenamiento

El agente combina un actor de difusión congelado —procedente del modelo `sim-square-broad-r01-auto-iql-n32-idql`— con un crítico distribucional DIVL entrenado en esta ronda. El crítico DIVL modela la distribución del retorno (en lugar de un valor escalar esperado), lo que en offline RL suele reducir el sesgo de sobreestimación y mejorar la estabilidad del aprendizaje con datos fuera de distribución. El actor no se actualiza en esta ronda: el entrenamiento se centra en el crítico y en la política derivada de él.

Los datos de entrenamiento son dos datasets de la organización Mulligan: `sim-square-broad-c00-teleop-baseline` (teleoperación base) y `sim-square-broad-c01-auto-iql-n32-policy-rollouts` (rollouts de una política IQL automática con N=32). Se entrenaron cinco semillas independientes (seeds 1 a 5) hasta el paso 250001, con configuraciones de ejecución registradas en `release/run-configs/` del repositorio de código de Mulligan. No se dispone de información sobre el número de tokens, composición exacta del dataset ni detalles de la función de pérdida o hiperparámetros del crítico.

## Capacidades

- Control robótico en simulación para la tarea `sim-square-broad` (manipulación tipo "square" en entorno amplio).
- Toma de decisiones a partir de observaciones de estado (state-based), no de imágenes ni texto.
- Política estocástica basada en actor de difusión, adecuada para exploración y diversidad de acciones.
- Evaluación reproducible mediante cuadrícula de estados iniciales reservados (held-out initial-state grid) con N=32 por semilla.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingües.
- No tiene modo de razonamiento explícito ni capacidades de visión, audio o generación de texto.

## Casos de uso

- Investigación en offline RL: el modelo sirve como punto de comparación para estudiar el efecto de un crítico distribucional DIVL frente a críticos escalares sobre un actor congelado en una tarea de manipulación simulada.
- Reproducción de experimentos: los cinco checkpoints por semilla y las configuraciones de ejecución permiten replicar los resultados de la campaña `square_broad_r1_auto_iql_n32` y analizar varianza entre semillas.
- Evaluación comparativa en Policy Arena: el modelo está pensado para publicarse y compararse en la arena de evaluaciones de Mulligan, con métricas de éxito por rollout.
- Generación de datos sintéticos de rollouts: la política puede ejecutarse en el simulador para producir trayectorias adicionales que alimenten rondas posteriores de entrenamiento offline.
- Análisis de robustez entre semillas: con tasas de éxito que oscilan entre 15831/30000 y 17610/30000 según la semilla, es útil para estudiar la sensibilidad del método a la inicialización.
- Línea base para métodos de offline-to-online RL: al tener actor congelado y crítico entrenado por separado, facilita aislar el efecto de cada componente en experimentos de continuación.
- Docencia y formación en RL robótico: ejemplo concreto y reproducible de un pipeline teleop + rollouts + crítico distribucional con licencia MIT.

## Benchmarks y rendimiento

Evaluación sobre cuadrícula de estados iniciales reservados (`sim-square-broad-r00-r03-eval`), N=32 por semilla:

| Semilla | N | Éxitos / Total | Tasa de éxito |
|---|---|---|---|
| seed-1 | 32 | 15831/30000 | 52,77 % |
| seed-2 | 32 | 15953/30000 | 53,18 % |
| seed-3 | 32 | 17610/30000 | 58,70 % |
| seed-4 | 32 | 16645/30000 | 55,48 % |
| seed-5 | 32 | 16757/30000 | 55,86 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio pesa 1,4 GB e incluye cinco checkpoints, por lo que cada checkpoint individual es sustancialmente menor.
- GPU recomendadas: no disponible. Al ser una política state-based de simulación, es probable que quepa en GPU consumer, pero no hay datos confirmados.
- Cabe en GPU consumer: no confirmado; el tamaño reducido del repositorio sugiere que sí, pero no se especifica.
- Opciones de despliegue: carga directa de los `.pt` con PyTorch en un entorno de confianza (la model card advierte que son pickles de PyTorch). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mulligan/sim-square-broad-r01-auto-iql-n32-divl` (este) | Actor de difusión congelado + crítico DIVL | no disponible | no disponible | MIT | Hugging Face |
| `mulligan/sim-square-broad-r01-auto-iql-n32-idql` | Actor de difusión + crítico IDQL (modelo padre del actor) | no disponible | no disponible | MIT (según organización) | Hugging Face |
| Otros agentes de la campaña `sim-square-broad` (rondas R0/R3) | Políticas offline RL para la misma tarea | no disponible | no disponible | MIT (según organización) | Hugging Face / Policy Arena |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos comparables en la información proporcionada; la comparación se limita a la relación de dependencia (el actor proviene de `sim-square-broad-r01-auto-iql-n32-idql`) y a la pertenencia a la misma campaña de evaluación.

## Limitaciones y advertencias

- Modelo de nicho: solo aplica a la tarea `sim-square-broad` en simulación; no es transferible a otras tareas sin reentrenamiento.
- Sin capacidades de lenguaje, visión ni audio; no debe evaluarse con benchmarks de LLM.
- Los `.pt` son pickles de PyTorch y deben cargarse únicamente en entornos de confianza, según advierte la propia model card.
- Varianza entre semillas notable: la tasa de éxito va del 52,77 % al 58,70 %, por lo que conviene reportar media y desviación, no un único checkpoint.
- No hay información sobre sesgos, alucinación (no aplica en el sentido de LLM) ni restricciones de uso comercial más allá de la licencia MIT.
- No se especifican requisitos de hardware, latencia ni throughput, lo que dificulta planificar despliegues en producción.
- El crítico DIVL se entrena sobre datos offline; el rendimiento fuera de la distribución de estados iniciales de la cuadrícula de evaluación no está garantizado.
- No se documentan hiperparámetros ni detalles del dataset de entrenamiento en la model card; hay que consultar el repositorio de código de Mulligan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r01-auto-iql-n32-divl
- Modelo padre (actor congelado): https://huggingface.co/mulligan/sim-square-broad-r01-auto-iql-n32-idql
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline
- Dataset de rollouts IQL: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-auto-iql-n32-policy-rollouts
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Organización Mulligan en Hugging Face: https://huggingface.co/mulligan
- Sitio de Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
