# mulligan/sim-square-broad-r03-mulligan-divl

## Resumen

`sim-square-broad-r03-mulligan-divl` es un agente de control roboticos basado en estado (state-based), publicado por el proyecto Mulligan dentro de su campana de experimentacion `sim-square-broad`. No es un modelo de lenguaje: es una politica de aprendizaje por refuerzo para una tarea de manipulacion en simulacion, empaquetada con el formato de artefactos de PyTorch (`policy.pt`, `stats.json`). El repositorio ocupa 1,4 GB y contiene cinco checkpoints, uno por semilla (seed-1 a seed-5), todos en el paso de entrenamiento 250001.

Tecnicamente, el modelo combina dos piezas: un actor de difusion congelado, heredado del modelo padre `sim-square-broad-r03-mulligan-idql`, y un critico distribucional entrenado con DIVL (Distributional Implicit Value Learning). Es decir, esta ficha corresponde al brazo "mulligan" de la ronda R3 de la celda `square_broad_r3_mulligan_with_cf_human_only`, y su interes radica en que aísla el efecto de sustituir el critico por una variante distribucional manteniendo el actor fijo, lo que permite comparar recetas de aprendizaje por refuerzo bajo un mismo actor.

La relevancia es acotada y de nicho: sirve como referencia reproducible para investigacion en RL aplicado a robotica, con evaluacion publica sobre una malla de estados iniciales retenidos y datos de rollouts enlazados. No hay informacion sobre idiomas, contexto ni cuantizacion porque el concepto no aplica a este tipo de artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente state-based con actor de difusion congelado y critico distribucional DIVL |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; politica de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch, sin versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`, pickle de PyTorch) y `stats.json` |

## Arquitectura y entrenamiento

El agente se compone de un actor de difusion congelado, tomado del checkpoint `sim-square-broad-r03-mulligan-idql`, y un critico distribucional DIVL entrenado en esta ronda. La formulacion DIVL sustituye el critico escalar habitual por una representacion de la distribucion de retornos, lo que en la practica cambia la senal de aprendizaje sin tocar la politica generadora de acciones. El estado de entrenamiento reportado es el paso 250001 para las cinco semillas.

El entrenamiento se apoya en una mezcla de datos de teleoperacion y de rollouts de politica, con iteraciones de DAgger: `sim-square-broad-c00-teleop-sobol` (teleoperacion inicial), `sim-square-broad-c01-dagger-mulligan` y `sim-square-broad-c01-sobol-policy-rollouts`, `sim-square-broad-c02-dagger-mulligan` y `sim-square-broad-c02-mulligan-policy-rollouts`, y `sim-square-broad-c03-dagger-mulligan` y `sim-square-broad-c03-mulligan-policy-rollouts`. No se especifican en la informacion disponible el numero de tokens, el volumen de transiciones ni la composicion exacta del dataset. Cada checkpoint tiene su configuracion de ejecucion asociada en `release/run-configs/` dentro del repositorio de codigo de Mulligan, que permite reproducir el reentrenamiento. La integridad de los ficheros se documenta con SHA-256 en `release.json`.

## Capacidades

- Control roboticos state-based para la tarea de simulacion `sim-square-broad`.
- Generacion de acciones mediante un actor de difusion congelado, con muestreo estocastico de la politica.
- Estimacion distribucional del valor por parte del critico DIVL (util para analisis de riesgo y de retornos, no para ejecucion en produccion).
- Reproducibilidad multi-semilla: cinco checkpoints independientes con la misma receta.
- Evaluacion estandarizada sobre una malla de estados iniciales retenidos, con resultados por rollout publicados.
- No soporta tool calling, function calling, razonamiento multi-paso en lenguaje natural, vision, audio ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Investigacion en aprendizaje por refuerzo: usar los cinco checkpoints para medir varianza entre semillas de una misma receta y estimar la robustez del critico DIVL frente a alternativas.
- Reproduccion de experimentos: las configuraciones en `release/run-configs/` permiten reentrenar cada checkpoint y comparar curvas de aprendizaje con el modelo padre IDQL.
- Ablacion de criticos: al mantener el actor congelado, el modelo aísla el efecto del critico distribucional, lo que facilita comparaciones controladas en publicaciones.
- Analisis de distribucion de retornos: el critico DIVL permite estudiar no solo el valor esperado sino la dispersion de retornos en estados concretos de la tarea.
- Generacion de datos sinteticos de rollout: los datasets de policy rollouts asociados sirven para aumentar corpus de entrenamiento de otras politicas en el mismo entorno.
- Benchmarking interno de pipelines de robotica en simulacion: sirve como referencia base antes de transferir a un entorno real o a una tarea relacionada.
- Docencia y divulgacion: ejemplo completo y reproducible de un pipeline DAgger + actor de difusion + critico distribucional con evaluacion publica.

## Benchmarks y rendimiento

Evaluacion sobre malla de estados iniciales retenidos (dataset `sim-square-broad-r00-r03-eval`), N = 32 por semilla:

| Semilla | N | Exitos | Tasa de exito |
|---|---|---|---|
| seed-1 | 32 | 25578/30000 | 85,26 % |
| seed-2 | 32 | 25604/30000 | 85,35 % |
| seed-3 | 32 | 26827/30000 | 89,42 % |
| seed-4 | 32 | 25920/30000 | 86,40 % |
| seed-5 | 32 | 25599/30000 | 85,33 % |

La semilla 3 destaca aproximadamente 3-4 puntos porcentuales por encima del resto, lo que sugiere una varianza no despreciable entre ejecuciones. No se han publicado en la informacion disponible resultados de benchmarks frente a modelos comparables (MMLU, HumanEval, GSM8K u otros), ya que no aplican a este tipo de artefacto.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio pesa 1,4 GB en total, lo que sugiere checkpoints pequenos, pero no se detalla el tamano por checkpoint ni la arquitectura de red.
- GPU recomendadas: no disponible. Por el perfil de la tarea (simulacion, politica state-based) es probable que quepa en GPU de consumo, pero no hay datos que lo confirmen.
- GPU de consumo: no confirmado; sin especificaciones de parametros no puede afirmarse.
- Opciones de despliegue: carga directa con PyTorch (`policy.pt` es un pickle de PyTorch; debe cargarse solo en entornos de confianza). No hay versiones para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sim-square-broad-r03-mulligan-divl (este) | no disponible | no aplica | 85,3-89,4 % de exito en eval retenida | MIT | Hugging Face |
| sim-square-broad-r03-mulligan-idql (padre) | no disponible | no aplica | no disponible en esta ficha | MIT (presumible, no confirmado) | Hugging Face |
| Otros brazos de la campana R3 | no disponible | no aplica | no disponible | no disponible | Hugging Face (organizacion mulligan) |

La comparacion natural es con el modelo padre IDQL, del que procede el actor congelado, y con los demas brazos de la misma celda de campana. No se dispone en la informacion proporcionada de sus cifras de evaluacion, por lo que la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Dominio muy restringido: solo la tarea `sim-square-broad` en simulacion; no hay evidencia de transferencia a robot real ni a otras tareas.
- Varianza entre semillas de hasta ~4 puntos porcentuales en tasa de exito, relevante para cualquier conclusion sobre mejoras.
- El actor esta congelado: el modelo no mejora la politica, solo el critico; no debe presentarse como una politica nueva.
- `policy.pt` es un pickle de PyTorch y puede ejecutar codigo arbitrario al deserializarse; cargarlo solo en entornos de confianza y verificar los SHA-256 de `release.json`.
- No hay datos de sesgos, alucinacion ni limitaciones linguisticas porque no es un modelo generativo de texto.
- Licencia MIT: permite uso comercial, pero conviene revisar las licencias de los datasets enlazados y del codigo de Mulligan antes de un despliegue productivo.
- Ausencia de especificaciones de arquitectura (capas, dimensiones, numero de parametros) limita la planificacion de recursos.
- Cero descargas y cero likes en el momento de la consulta: no hay validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r03-mulligan-divl
- Modelo padre (actor congelado): https://huggingface.co/mulligan/sim-square-broad-r03-mulligan-idql
- Organizacion Mulligan en Hugging Face: https://huggingface.co/mulligan
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Dataset de teleoperacion: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol
- Dataset DAgger c01: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-mulligan
- Dataset de rollouts c01: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-sobol-policy-rollouts
- Dataset DAgger c02: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-dagger-mulligan
- Dataset de rollouts c02: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-mulligan-policy-rollouts
- Dataset DAgger c03: https://huggingface.co/datasets/mulligan/sim-square-broad-c03-dagger-mulligan
- Dataset de rollouts c03: https://huggingface.co/datasets/mulligan/sim-square-broad-c03-mulligan-policy-rollouts
- Sitio del proyecto: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
