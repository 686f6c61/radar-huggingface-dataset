# mulligan/sim-square-narrow-r01-mulligan-divl

## Resumen

`sim-square-narrow-r01-mulligan-divl` es un agente de control robotico basado en estado (state-based) desarrollado por el proyecto Mulligan, orientado a la tarea de simulacion `sim-square-narrow`. No es un modelo de lenguaje: es una politica de aprendizaje por refuerzo compuesta por un actor de difusion congelado, heredado de un checkpoint previo entrenado con IDQL, y un critico distribucional DIVL (Distributional Implicit Value Learning). El artefacto publicado incluye el fichero `policy.pt` y las estadisticas de normalizacion `stats.json`.

El modelo se enmarca en una campana de evaluacion comparativa (Policy Arena) con cinco semillas independientes (1 a 5), cada una en su propia carpeta, y un paso de entrenamiento comun de 150001. Los datos de entrenamiento combinan teleoperacion (SOBOL), agregacion de datos tipo DAgger y rollouts de politica, lo que sugiere un pipeline de aprendizaje por imitacion iterativo con correccion de errores.

Su relevancia es acotada pero clara: sirve como referencia reproducible de un agente RL para una tarea de manipulacion en simulacion, con resultados de exito publicados por semilla y trazabilidad completa de configuraciones de ejecucion y hashes SHA-256. El repositorio ocupa 1,4 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion (politica) + critico distribucional DIVL; agente de RL state-based |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre observaciones de estado) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch, no se documentan formatos cuantizados) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`) y `stats.json` |

## Arquitectura y entrenamiento

La politica combina un actor de difusion congelado, procedente del modelo `sim-square-narrow-r01-mulligan-idql`, con un critico DIVL de naturaleza distribucional. El actor genera acciones mediante un proceso de difusion condicionado por el estado; el critico estima la distribucion de retornos y se emplea para guiar la mejora de la politica. Al mantener el actor congelado, el entrenamiento de esta ronda se concentra en el critico y en el procedimiento de extraccion de politica asociado a DIVL.

Los datos de entrenamiento provienen de tres fuentes: teleoperacion con planificacion SOBOL (`sim-square-narrow-c00-teleop-sobol`), agregacion DAgger especifica de Mulligan (`sim-square-narrow-c01-dagger-mulligan`) y rollouts de politica SOBOL (`sim-square-narrow-c01-sobol-policy-rollouts`). Se entrenaron cinco semillas con configuraciones de ejecucion publicadas en el repositorio de codigo de Mulligan, todas hasta el paso 150001. La model card no detalla el numero de transiciones, la composicion exacta por fuente ni si hubo etapas de RLHF o DPO (no aplicables en este dominio).

## Capacidades

- Control de politica para la tarea de simulacion `sim-square-narrow`, con observaciones basadas en estado (no en imagen).
- Generacion de acciones mediante actor de difusion con multiples pasos de muestreo.
- Estimacion de valor distribucional a traves del critico DIVL.
- Reproducibilidad por semilla: cinco checkpoints independientes con configuracion de ejecucion trazable.
- Evaluacion sobre una rejilla de estados iniciales reservados (held-out), con resultados por rollout en un dataset enlazado.
- No soporta tool calling, function calling, agentes multi-paso linguisticos ni capacidades multilingues.
- No dispone de modo de razonamiento explicito ni de vision o audio.

## Casos de uso

- Investigacion en aprendizaje por refuerzo offline: el checkpoint sirve como linea base reproducible para comparar variantes de critico (DIVL frente a IDQL) bajo el mismo actor congelado y el mismo conjunto de datos.
- Reproduccion de experimentos: las cinco semillas y sus configuraciones permiten replicar la varianza entre ejecuciones y validar la estabilidad del metodo.
- Evaluacion comparativa en simulacion: util para alimentar un banco de pruebas tipo Policy Arena con una tasa de exito medida sobre 8000 rollouts por semilla.
- Generacion de datos sinteticos de politica: los rollouts del agente pueden reutilizarse como datos de entrenamiento para rondas posteriores de DAgger.
- Estudio de metodos de extraccion de politica: al mantener el actor congelado, permite aislar el efecto del critico distribucional en la calidad final de la politica.
- Docencia y divulgacion: ejemplo completo y ligero (1,4 GB) de un pipeline de RL con teleoperacion, DAgger y evaluacion por semillas para cursos de robotica o aprendizaje por refuerzo.
- Analisis de robustez ante condiciones iniciales: la rejilla held-out permite estudiar la sensibilidad del agente a variaciones en el estado de partida.

## Benchmarks y rendimiento

Resultados de evaluacion publicados en la model card (rejilla de estados iniciales held-out, 8000 rollouts por semilla):

| Semilla | N (estados iniciales) | Exitos | Tasa de exito |
|---|---|---|---|
| seed-1 | 32 | 7577/8000 | 94,71 % |
| seed-2 | 32 | 7379/8000 | 92,24 % |
| seed-3 | 32 | 7405/8000 | 92,56 % |
| seed-4 | 32 | 7473/8000 | 93,41 % |
| seed-5 | 32 | 7576/8000 | 94,70 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no son aplicables a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 1,4 GB, por lo que un unico checkpoint deberia caber holgadamente en GPUs de consumo, aunque el tamano exacto de `policy.pt` no se especifica.
- GPU recomendadas: no disponible. Por el perfil del modelo, una GPU de consumo moderna (por ejemplo, RTX 3090 o RTX 4090) deberia ser suficiente para inferencia de un solo checkpoint.
- Cabe en GPU de consumo: probablemente si, dado el tamano del repositorio, aunque no se confirma en la documentacion.
- Opciones de despliegue: carga directa con PyTorch (`policy.pt` es un pickle de PyTorch; debe cargarse solo en entornos de confianza). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sim-square-narrow-r01-mulligan-divl` (este) | no disponible | no aplica | 92,24-94,71 % de exito en 8000 rollouts por semilla | MIT | Hugging Face |
| `sim-square-narrow-r01-mulligan-idql` | no disponible | no aplica | no disponible en la informacion proporcionada | no disponible | Hugging Face |
| Otros agentes de la campana Mulligan (rondas r00-r03) | no disponible | no aplica | evaluados en `sim-square-narrow-r00-r03-eval` | no disponible | Hugging Face |

La comparacion directa con el modelo IDQL del que hereda el actor no puede cuantificarse porque la model card no incluye sus resultados de evaluacion. No se dispone de datos de alternativas externas a la campana Mulligan.

## Limitaciones y advertencias

- Modelo especifico de una unica tarea (`sim-square-narrow`) y de un unico simulador; no generaliza a otros entornos sin reentrenamiento.
- Agente state-based: no procesa imagenes ni lenguaje natural, por lo que no sirve como modelo multimodal ni como asistente conversacional.
- Riesgo de sobreajuste a la distribucion de estados iniciales de la rejilla de evaluacion; el rendimiento fuera de ella no esta documentado.
- Los ficheros `.pt` son pickles de PyTorch y pueden ejecutar codigo arbitrario al cargarse; deben abrirse solo en entornos de confianza.
- No se documentan sesgos, pero al derivar de teleoperacion humana pueden heredarse sesgos de las demostraciones del operador.
- La licencia MIT permite uso comercial, pero el modelo depende de un simulador y de datasets cuyo regimen de licencia no se detalla en la informacion disponible.
- Varianza entre semillas de hasta 2,5 puntos porcentuales en tasa de exito; conviene evaluar varias semillas antes de desplegar.
- Sin informacion sobre latencia, requisitos de GPU ni proceso de exportacion a formatos de inferencia optimizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r01-mulligan-divl
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organizacion en Hugging Face: https://huggingface.co/mulligan
- Modelo base del actor (IDQL): https://huggingface.co/mulligan/sim-square-narrow-r01-mulligan-idql
- Dataset de teleoperacion: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-sobol
- Dataset DAgger: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-mulligan
- Dataset de rollouts de politica: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-sobol-policy-rollouts
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
