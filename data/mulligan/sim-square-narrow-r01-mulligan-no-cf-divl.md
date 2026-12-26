# mulligan/sim-square-narrow-r01-mulligan-no-cf-divl

## Resumen

`sim-square-narrow-r01-mulligan-no-cf-divl` es un agente robotico basado en estado (state-based) publicado por el usuario `mulligan` dentro del proyecto Mulligan (arXiv:2610.05882). Resuelve la tarea simulada `sim-square-narrow`, un entorno de manipulacion robotica, combinando un actor de difusion congelado heredado del modelo `sim-square-narrow-r01-mulligan-no-cf-idql` con un critico distribucional del algoritmo DIVL. Se trata por tanto de un modelo de politica para aprendizaje por refuerzo offline, no de un modelo de lenguaje.

El repositorio de 1,4 GB contiene cinco checkpoints, uno por semilla (seeds 1 a 5), todos en el paso de entrenamiento 150001, junto con `policy.pt` y `stats.json`. La evaluacion sobre una rejilla de estados iniciales no vista reporta tasas de exito de entre el 91,5 % y el 93,6 % (7324-7486 exitos sobre 8000 rollouts por semilla) frente a la variante `idql` de referencia.

Su relevancia radica en que documenta de forma reproducible una ablacion concreta (variante `no-cf`, sin componente de dislike o "counterfactual") dentro de una campana experimental mas amplia, con datasets de teleoperacion, DAgger y rollouts de politica publicados abiertamente bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion congelado (difusion policy) mas critico distribucional DIVL; agente basado en estado (state-based) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entorno de control con observaciones de estado, sin ventana de contexto textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de control robotico, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickles (`.pt`), con `policy.pt` y `stats.json`; SHA-256 de cada archivo en `release.json` |

## Arquitectura y entrenamiento

El modelo emplea un actor de difusion procedente del checkpoint `sim-square-narrow-r01-mulligan-no-cf-idql`, mantenido congelado durante esta fase, y sustituye el critico por un critico distribucional del algoritmo DIVL. El prefijo `divl` en el identificador indica ese esquema; el sufijo `no-cf` corresponde a la variante de la campana sin el componente `cf`. No se especifican en la informacion disponible dimensiones de red, numero de capas ni horas de entrenamiento.

El entrenamiento se realiza en el paso 150001 para cada una de las cinco semillas publicadas (seeds 1 a 5), con configuraciones de ejecucion referenciadas en el repositorio de codigo (`release/run-configs/sim-square-narrow-r01-mulligan-no-cf-divl__seed-N.json`). Los datos de entrenamiento son tres datasets de la organizacion `mulligan`: `sim-square-narrow-c00-teleop-sobol` (teleoperacion), `sim-square-narrow-c01-dagger-mulligan-no-cf` (rollouts DAgger) y `sim-square-narrow-c01-sobol-policy-rollouts` (rollouts de politica generados con SOBOL). No se reporta el numero total de transiciones consumidas.

## Capacidades

- Control de politica en el entorno simulado `sim-square-narrow` a partir de observaciones de estado.
- Generacion de acciones mediante un actor de difusion congelado, con un critico DIVL asociado para evaluacion de valor.
- Entrenamiento offline/por refuerzo con datos mixtos de teleoperacion, DAgger y rollouts de politica.
- Reproduccion multi-semilla: cinco checkpoints independientes para analizar varianza entre inicializaciones.
- No dispone de generacion de texto, codigo, matematicas, vision, tool calling, capacidad de agentes conversacionales ni soporte multilingue, dado que es un modelo de control robotico.
- Trazabilidad completa de artefactos: hashes SHA-256 en `release.json` y configuraciones de ejecucion publicadas.

## Casos de uso

- Evaluacion reproducible de politicas de manipulacion: el modelo sirve como punto de comparacion frente a la variante `idql` en la rejilla de estados iniciales no vistos, con 8000 rollouts por semilla para estimar la tasa de exito con baja varianza.
- Investigacion en aprendizaje por refuerzo offline: permite estudiar el efecto de sustituir un critico por un critico distribucional DIVL manteniendo el actor congelado, aislando el impacto de esa decision de diseno.
- Analisis de robustez entre semillas: los cinco checkpoints permiten cuantificar la dispersion del rendimiento (del 91,5 % al 93,6 % de exito) entre inicializaciones del mismo algoritmo.
- Generacion de datos sinteticos de entrenamiento: los rollouts de las politicas entrenadas pueden reutilizarse como datos adicionales en pipelines DAgger, como ya se hace en el dataset `sim-square-narrow-c01-sobol-policy-rollouts`.
- Benchmark de infraestructura de simulacion: sirve para medir throughput de rollouts y coste de evaluacion de politicas de difusion en entornos de control.
- Base para transferencia a escenarios reales: el entorno `sim-square-narrow` (estrecho, con obstaculos) es un escenario tipico de preentrenamiento simulado antes de trasladar politicas a manipuladores fisicos.

## Benchmarks y rendimiento

Evaluacion sobre la rejilla de estados iniciales no vista del dataset `sim-square-narrow-r00-r03-eval`, con 8000 rollouts por semilla:

| Semilla | N (estados iniciales) | Exitos | Tasa de exito |
|---|---|---|---|
| seed-1 | 32 | 7324/8000 | 91,55 % |
| seed-2 | 32 | 7467/8000 | 93,34 % |
| seed-3 | 32 | 7387/8000 | 92,34 % |
| seed-4 | 32 | 7486/8000 | 93,58 % |
| seed-5 | 32 | 7410/8000 | 92,63 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,4 GB e incluye cinco checkpoints, por lo que el checkpoint individual es de tamano moderado, pero no se especifican parametros ni huella de memoria en GPU.
- GPU recomendadas: no disponible. Al ser un actor de difusion para entornos simulados, es previsible que pueda ejecutarse en GPU consumer, pero no hay datos publicados que lo confirmen.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: carga directa de los ficheros `.pt` con PyTorch; el repositorio de codigo del proyecto (github.com/ankile/mulligan) contiene las recetas de inferencia y reentrenamiento. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Componente | Licencia | Exitos en evaluacion |
|---|---|---|---|---|
| `sim-square-narrow-r01-mulligan-no-cf-divl` (este) | sim-square-narrow | Actor de difusion congelado + critico DIVL | MIT | 7324-7486/8000 por semilla |
| `sim-square-narrow-r01-mulligan-no-cf-idql` | sim-square-narrow | Actor de difusion de referencia (IDQL) | MIT | no disponible en esta ficha |
| Otros agentes de la campana Mulligan (armas no-cf, distintas rondas) | sim-square-narrow | Variantes de critico y datos | MIT | no disponible |

No se dispone de datos de alternativas ajenas al proyecto Mulligan en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especifico de simulacion: entrenado para la tarea `sim-square-narrow` en un entorno simulado; no hay evidencia de generalizacion a otros entornos o a robots fisicos.
- Sin capacidades de lenguaje: no sirve para tareas de texto, codigo, vision o agentes conversacionales.
- Sesgos: al depender de datos de teleoperacion humana y rollouts de politica, puede heredar sesgos de la politica de recoleccion; no se documenta analisis de sesgos.
- Riesgo de sobreajuste a la rejilla de evaluacion: los resultados provienen de estados iniciales de una rejilla concreta (32 semillas iniciales por checkpoint) y no de distribuciones fuera de dominio.
- Licencia MIT permisiva para uso comercial, pero los ficheros `.pt` son PyTorch pickles y la propia model card advierte de cargarlos solo en entornos de confianza por riesgo de ejecucion de codigo arbitrario.
- Varianza entre semillas de aproximadamente dos puntos porcentuales en la tasa de exito, lo que debe tenerse en cuenta al comparar configuraciones.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no existe validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r01-mulligan-no-cf-divl
- Proyecto Mulligan: https://mulligan.page
- Paper: https://arxiv.org/abs/2610.05882
- Codigo: https://github.com/ankile/mulligan
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Checkpoint de referencia del actor: https://huggingface.co/mulligan/sim-square-narrow-r01-mulligan-no-cf-idql
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Dataset de teleoperacion: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-sobol
- Dataset DAgger: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-mulligan-no-cf
- Dataset de rollouts de politica: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-sobol-policy-rollouts
- Organizacion en Hugging Face: https://huggingface.co/mulligan
