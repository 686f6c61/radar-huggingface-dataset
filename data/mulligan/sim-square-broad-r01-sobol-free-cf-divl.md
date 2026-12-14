# mulligan/sim-square-broad-r01-sobol-free-cf-divl

## Resumen

`sim-square-broad-r01-sobol-free-cf-divl` es un agente basado en estado para robótica, publicado por la organización Mulligan en Hugging Face dentro de su campaña de simulación `sim-square-broad`. No es un modelo de lenguaje: es un agente de control (pipeline `robotics`) que combina un actor de difusión congelado, heredado del modelo `sim-square-broad-r01-sobol-with-cf-idql`, con un crítico distribucional DIVL (Distributional Inverse/Implicit Value Learning). El repositorio contiene cinco checkpoints, uno por semilla (seeds 1 a 5), entrenados hasta el paso 250001.

El modelo resuelve una tarea de manipulación simulada denominada `sim-square-broad`, dentro de la celda de campaña `square_broad_r1_sobol_with_cf_human_only`. Su relevancia es metodológica: forma parte de una comparativa sistemática de algoritmos de aprendizaje por refuerzo offline/por imitación (variantes con y sin crítico, con y sin *counterfactuals*, con distintos esquemas de muestreo como Sobol) evaluados en una rejilla común de estados iniciales. El tamaño del repositorio es de 1,4 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente de control con actor de difusión congelado y crítico distribucional DIVL |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: agente basado en estado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`), acompañado de `stats.json` y `release.json` |

## Arquitectura y entrenamiento

El agente es un *state-based agent*: recibe observaciones del estado del entorno simulado y produce acciones de control. El actor es un modelo de difusión que se mantiene congelado y proviene del checkpoint `sim-square-broad-r01-sobol-with-cf-idql`. Sobre ese actor se entrena un crítico distribucional DIVL, que estima la distribución de retornos en lugar de un valor escalar. El repositorio incluye `policy.pt` y `stats.json` por semilla.

El entrenamiento se realizó hasta el paso 250001 en cinco semillas independientes, con configuraciones de ejecución registradas en el repositorio de código de Mulligan (`release/run-configs/...__seed-N.json`). Los datos de entrenamiento proceden de tres conjuntos: `sim-square-broad-c00-teleop-sobol` (teleoperación), `sim-square-broad-c01-dagger-sobol-with-cf` (DAgger con *counterfactuals*) y `sim-square-broad-c01-sobol-policy-rollouts` (rollouts de política). No se especifican en la información disponible el número de transiciones, la composición exacta del dataset ni detalles de la función de pérdida o del proceso de optimización.

## Capacidades

- Control robótico en simulación para la tarea `sim-square-broad`.
- Política de acciones basada en estado (no procesa imágenes ni texto).
- Aprendizaje por refuerzo offline/por imitación con crítico distribucional DIVL.
- Evaluación reproducible mediante rejilla de estados iniciales *held-out*.
- Múltiples semillas para estimar varianza entre ejecuciones.
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni capacidades multilingües.

## Casos de uso

- Evaluación comparativa de algoritmos de RL: el checkpoint permite reproducir la comparativa entre variantes (con crítico DIVL frente a IDQL, con y sin *counterfactuals*) sobre la misma rejilla de estados iniciales, gracias a los cinco seeds y a las métricas registradas.
- Investigación en aprendizaje por imitación con datos de teleoperación: sirve como referencia para estudiar cómo un crítico distribucional mejora una política de difusión congelada entrenada con datos DAgger.
- Análisis de robustez y varianza: los cinco checkpoints permiten medir la dispersión de éxito entre semillas (tasas entre el 66,2 % y el 72,1 % en la evaluación publicada).
- Reproducción de experimentos: las configuraciones de ejecución y los hashes SHA-256 en `release.json` permiten reconstruir el entrenamiento en el repositorio de código de Mulligan.
- Línea base para nuevas campañas: cualquier método nuevo en la tarea `sim-square-broad` puede compararse contra estas tasas de éxito publicadas.
- Estudio de métodos de muestreo: la variante `sobol-with-cf` permite analizar el efecto del muestreo cuasi-aleatorio de Sobol combinado con *counterfactuals* en la recogida de datos.

## Benchmarks y rendimiento

Evaluación sobre rejilla de estados iniciales *held-out* (conjunto `sim-square-broad-r00-r03-eval`, N = 32 por semilla):

| Semilla | N | Éxitos | Tasa de éxito |
|---|---|---|---|
| seed-1 | 32 | 21115/30000 | 70,38 % |
| seed-2 | 32 | 19860/30000 | 66,20 % |
| seed-3 | 32 | 20998/30000 | 69,99 % |
| seed-4 | 32 | 21236/30000 | 70,79 % |
| seed-5 | 32 | 21629/30000 | 72,10 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa 1,4 GB, por lo que la inferencia de un checkpoint individual (una semilla) debería caber holgadamente en una GPU consumer.
- GPU recomendadas: no disponible; al ser un agente de control en simulación, la carga principal es la ejecución del entorno simulado, no la inferencia de la política.
- Compatibilidad con GPU consumer: previsiblemente sí (el tamaño de pesos es reducido), aunque no se especifican requisitos mínimos.
- Opciones de despliegue: carga directa con PyTorch (`policy.pt` es un pickle de PyTorch); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| `sim-square-broad-r01-sobol-free-cf-divl` (este) | Agente RL con actor de difusión + crítico DIVL | no disponible | no aplica | 66,2–72,1 % de éxito (5 seeds) | MIT |
| `sim-square-broad-r01-sobol-with-cf-idql` | Agente RL con actor de difusión + crítico IDQL (actor padre) | no disponible | no aplica | no disponible en la información | MIT (según el ecosistema Mulligan) |
| Otras variantes de la campaña `sim-square-broad` | Agentes RL de la misma campaña | no disponible | no aplica | no disponible | MIT |

La comparativa se limita a las variantes de la propia campaña de Mulligan, ya que no se han proporcionado datos de modelos externos comparables en la misma tarea.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto, imágenes ni audio, y no tiene capacidades generativas ni de razonamiento.
- El actor está congelado y proviene de otro checkpoint (`...-idql`); el rendimiento depende de la calidad de ese actor padre.
- Los `.pt` son pickles de PyTorch: solo deben cargarse en entornos de confianza, tal como advierte la propia model card.
- La evaluación se realiza en simulación (`sim-square-broad`); no hay evidencia de transferencia a robots reales.
- La varianza entre semillas es apreciable (66,2 % a 72,1 %), por lo que conviene reportar intervalos y no un único valor.
- No se detallan sesgos, límites de contexto ni restricciones de uso comercial más allá de la licencia MIT.
- Los datos de entrenamiento y las configuraciones de ejecución residen en el repositorio de código de Mulligan, no en el repositorio de Hugging Face; sin acceso a ese código no se puede reproducir el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r01-sobol-free-cf-divl
- Actor padre (IDQL): https://huggingface.co/mulligan/sim-square-broad-r01-sobol-with-cf-idql
- Organización Mulligan en Hugging Face: https://huggingface.co/mulligan
- Sitio del proyecto: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol
- Dataset DAgger con counterfactuals: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-sobol-with-cf
- Dataset de rollouts de política: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-sobol-policy-rollouts
