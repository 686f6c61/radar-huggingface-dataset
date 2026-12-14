# mulligan/sim-square-narrow-r01-sobol-free-cf-divl

## Resumen

`mulligan/sim-square-narrow-r01-sobol-free-cf-divl` es un agente de control para robótica basado en estado (state-based), publicado por la organizacion Mulligan como parte de su plataforma de entrenamiento y evaluacion de politicas. El modelo corresponde a la tarea simulada `sim-square-narrow`, en su ronda R1 y brazo `sobol-with-cf`, y combina un actor de difusion congelado heredado del checkpoint `sim-square-narrow-r01-sobol-with-cf-idql` con un critico distribucional DIVL (Distributional Implicit Q-Learning) entrenado en esta ronda.

El repositorio pesa 1,4 GB e incluye cinco checkpoints (uno por semilla, de `seed-1` a `seed-5`), junto con `policy.pt` y `stats.json`. No es un modelo de lenguaje: no procesa texto ni imagenes, sino observaciones de estado de un entorno de simulacion para producir acciones de control. Su relevancia radica en que forma parte de una campana reproducible de evaluacion de algoritmos de aprendizaje por refuerzo offline/online (IDQL, DIVL, DAgger, teleoperacion) con resultados publicados por semilla sobre una rejilla de estados iniciales reservada.

La informacion disponible no incluye detalles sobre la arquitectura interna de la red (capas, dimensiones, tipo de difusion) ni sobre el numero de parametros, por lo que esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente de control state-based con actor de difusion congelado y critico distribucional DIVL (detalles de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica: modelo de control, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`), acompanado de `stats.json` y `release.json` con hashes SHA-256 |

## Arquitectura y entrenamiento

El modelo es un agente de aprendizaje por refuerzo para la tarea `sim-square-narrow`. Segun la model card, el actor es un actor de difusion congelado procedente del checkpoint `sim-square-narrow-r01-sobol-with-cf-idql`, mientras que en esta ronda se entrena un critico distribucional DIVL. El agente se entrena durante 150.001 pasos en la celda de campana `square_narrow_r1_sobol_with_cf_human_only`, con cinco semillas independientes (1 a 5), cada una en su propia carpeta.

Los datos de entrenamiento provienen de tres conjuntos: `sim-square-narrow-c00-teleop-sobol` (teleoperacion), `sim-square-narrow-c01-dagger-sobol-with-cf` (DAgger con correcciones) y `sim-square-narrow-c01-sobol-policy-rollouts` (rollouts de politica). No se especifica el numero total de transiciones ni la composicion exacta del dataset. La evaluacion se realiza sobre una rejilla de estados iniciales reservada (`sim-square-narrow-r00-r03-eval`), con 32 estados iniciales y 8000 rollouts por semilla.

## Capacidades

- Control de politica en el entorno simulado `sim-square-narrow` a partir de observaciones de estado.
- Aprendizaje por refuerzo offline/online combinando datos de teleoperacion, DAgger y rollouts de politica.
- Critico distribucional DIVL para estimacion de valor y mejora de politica.
- Evaluacion reproducible por semilla con resultados agregados sobre rejilla de estados iniciales.
- No soporta generacion de texto, vision, audio, tool calling ni razonamiento multi-paso en el sentido de un LLM.

## Casos de uso

- Investigacion en aprendizaje por refuerzo offline: el modelo sirve como referencia reproducible para comparar DIVL frente a IDQL y otras variantes en la misma tarea y campana.
- Evaluacion comparativa de algoritmos: los cinco checkpoints por semilla permiten medir varianza entre semillas y establecer intervalos de confianza en la tasa de exito.
- Entrenamiento de politicas con datos de teleoperacion y DAgger: el pipeline de datos asociado (`c00-teleop-sobol`, `c01-dagger-sobol-with-cf`) puede reutilizarse para reproducir o extender el entrenamiento.
- Benchmarking de entornos de simulacion robotica: la tarea `sim-square-narrow` y su rejilla de evaluacion sirven para validar nuevos metodos de RL en un entorno controlado.
- Estudio de criticos distribucionales: el componente DIVL permite analizar como la estimacion distribucional de valor afecta a la politica congelada del actor de difusion.
- Reproduccion de experimentos: las configuraciones de ejecucion (`release/run-configs/...`) y los hashes SHA-256 en `release.json` permiten auditar y replicar cada checkpoint.

## Benchmarks y rendimiento

Resultados de evaluacion sobre la rejilla reservada `sim-square-narrow-r00-r03-eval` (32 estados iniciales, 8000 rollouts por semilla):

| Semilla | N (estados iniciales) | Exitos |
|---|---|---|
| seed-1 | 32 | 7161/8000 |
| seed-2 | 32 | 7431/8000 |
| seed-3 | 32 | 7347/8000 |
| seed-4 | 32 | 7257/8000 |
| seed-5 | 32 | 7398/8000 |

La tasa de exito por semilla se situa entre el 89,5 % y el 92,9 %. No se han publicado resultados de benchmarks adicionales ni comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio completo ocupa 1,4 GB, pero no se detalla el tamano de un unico checkpoint ni de la red.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el modelo es un agente de control de simulacion, por lo que la inferencia es ligera en comparacion con LLM, pero no se aportan cifras.
- Opciones de despliegue: carga mediante PyTorch (`.pt`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| `sim-square-narrow-r01-sobol-with-cf-divl` (este) | Agente RL state-based (DIVL) | no disponible | no aplica | 7161-7431/8000 por semilla | MIT |
| `sim-square-narrow-r01-sobol-with-cf-idql` | Agente RL state-based (IDQL), actor origen | no disponible | no aplica | no disponible en esta ficha | MIT (segun organizacion) |
| Otras variantes de la campana Mulligan `sim-square-narrow` | Agentes RL | no disponible | no aplica | no disponible | MIT |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas externas a la campana Mulligan.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no aplica (no es un modelo generativo de lenguaje).
- Limitaciones de contexto o idioma: no aplica; el modelo opera sobre observaciones de estado de un entorno simulado concreto.
- Restricciones de licencia: MIT, permite uso comercial y modificacion con atribucion; no obstante, los `.pt` son pickles de PyTorch y la propia model card advierte de cargarlos solo en entornos de confianza.
- Caveats para produccion: el modelo esta entrenado para la tarea `sim-square-narrow` en simulacion; no hay evidencia de transferencia a robot real. Los resultados dependen de la rejilla de evaluacion concreta y de la campana de datos asociada.
- El modelo no incluye capacidades de lenguaje, vision ni tool calling; no debe confundirse con un LLM.

## Enlaces

- Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r01-sobol-with-cf-divl
- Actor origen (IDQL): https://huggingface.co/mulligan/sim-square-narrow-r01-sobol-with-cf-idql
- Organizacion Mulligan en Hugging Face: https://huggingface.co/mulligan
- Plataforma Mulligan: https://mulligan.page
- Policy Arena: https://arena.mulligan.page
- Dataset teleoperacion: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-sobol
- Dataset DAgger: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-sobol-with-cf
- Dataset rollouts: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-sobol-policy-rollouts
- Dataset evaluacion: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
