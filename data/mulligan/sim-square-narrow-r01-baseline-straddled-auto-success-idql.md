# mulligan/sim-square-narrow-r01-baseline-straddled-auto-success-idql

## Resumen

`mulligan/sim-square-narrow-r01-baseline-straddled-auto-success-idql` es un agente de control robotico basado en IDQL (Implicit Q-Learning con actor de difusion) publicado por el usuario mulligan dentro del proyecto Mulligan, asociado al preprint arXiv:2610.05882. No es un modelo de lenguaje: es una politica de robotica que opera sobre observaciones de estado (sin vision) en la tarea simulada `sim-square-narrow`, y forma parte de una campana de evaluacion reproducible con varios brazos y rondas.

El checkpoint corresponde a la ronda R1, brazo `baseline-straddled-auto-success`, celda de campana `square_narrow_r1_baseline_uniform_no_cf_straddled_auto_success`, entrenado hasta el paso 150001 y distribuido en cinco semillas (carpetas `seed-1` a `seed-5`). Cada semilla incluye un checkpoint PyTorch (`policy.pt`) y normalizadores (`stats.json`), con un total de 1,4 GB en el repositorio.

Su relevancia es metodologica: sirve como linea base reproducible para comparar politicas de imitacion y refuerzo offline en la tarea `sim-square-narrow` dentro de Policy Arena, con trazabilidad completa de datos de entrenamiento, configuraciones de ejecucion y hashes SHA-256 en `release.json`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IDQL: actor de difusion con critico escalar IQL (implicit Q-learning) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica estado-accion, no modelo de secuencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`, pickle) mas `stats.json` para normalizadores |

## Arquitectura y entrenamiento

El agente sigue el esquema IDQL: un actor generativo de difusion que modela la distribucion de acciones y un critico escalar entrenado con IQL (implicit Q-learning) para estimar valores Q sin necesidad de consultar acciones fuera del dataset. La politica es state-based, es decir, consume observaciones de estado del entorno simulado y no procesa imagenes ni texto. El entrenamiento se detuvo en el paso 150001 para cada una de las cinco semillas.

Los datos de entrenamiento provienen de tres datasets del proyecto: `sim-square-narrow-c00-teleop-baseline` (teleoperacion de referencia), `sim-square-narrow-c01-baseline-policy-rollouts` (rollouts de politica base) y `sim-square-narrow-c01-dagger-baseline` (datos agregados con DAgger). El brazo `baseline-straddled-auto-success` indica una configuracion de campana con etiquetado automatico de exito y muestreo "straddled" en la recoleccion. No se documentan en la informacion disponible el numero total de transiciones, la composicion exacta del dataset ni si se aplico RL offline adicional mas alla del critico IQL.

## Capacidades

- Generacion de acciones de control continuo para la tarea simulada `sim-square-narrow` a partir del estado del entorno.
- Aprendizaje por imitacion y refuerzo offline (actor de difusion + critico IQL).
- Politica determinista/muestreada por semilla: cinco checkpoints independientes para analizar varianza entre semillas.
- Integracion con el pipeline de evaluacion de Policy Arena y con los configs de ejecucion del repositorio Mulligan.
- No soporta tool calling, agentes multi-paso, vision, audio ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Investigacion en aprendizaje por imitacion: usar el checkpoint como linea base para comparar variantes de IDQL, IQL o metodos de difusion en la misma tarea y mismo presupuesto de pasos (150001).
- Evaluacion reproducible en simulacion: ejecutar las cinco semillas en Policy Arena para obtener intervalos de confianza sobre la tasa de exito en `sim-square-narrow`.
- Estudio de agregacion de datos: analizar el efecto de combinar teleoperacion, rollouts de politica y datos DAgger frente a usar solo teleoperacion.
- Referencia para ablaciones de etiquetado automatico de exito: comparar el brazo `baseline-straddled-auto-success` con otros brazos de la misma ronda R1.
- Prototipado de control continuo en entornos simulados con observaciones de estado de baja dimension, donde un actor de difusion evita el colapso de modos de las politicas deterministas.
- Docencia y formacion en RL offline: sirve como ejemplo completo y trazable de checkpoint, normalizadores, configs y hashes para reproducir un experimento de principio a fin.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de exito, curvas de aprendizaje ni comparaciones numericas; las evaluaciones se gestionan externamente en Policy Arena y en el dataset `sim-square-narrow-r00-r03-eval`, cuyos resultados no se detallan aqui.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 1,4 GB en total, pero incluye cinco semillas y normalizadores, por lo que el tamano de un checkpoint individual es menor; no se especifica la arquitectura del actor ni del critico.
- GPU recomendadas: no disponible. Al ser una politica de estado de baja dimension, es probable que pueda ejecutarse en CPU, pero no hay datos publicados que lo confirmen.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga directa del checkpoint PyTorch (`policy.pt`) con las configuraciones de ejecucion del repositorio `ankile/mulligan`. No hay exportaciones a GGUF, ONNX ni otros formatos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sim-square-narrow-r01-baseline-straddled-auto-success-idql` | IDQL (actor de difusion + critico IQL) | no disponible | no aplica | MIT | Hugging Face |
| Otros brazos de la ronda R1 de Mulligan | agentes de control para `sim-square-narrow` | no disponible | no aplica | MIT (segun proyecto) | organization `mulligan` en Hugging Face |
| `sim-square-narrow-r00-r03-eval` | dataset de evaluacion, no modelo | no aplica | no aplica | no disponible | Hugging Face |

No se dispone de informacion sobre modelos comparables de IDQL publicados con el mismo entorno y presupuesto de entrenamiento.

## Limitaciones y advertencias

- Es una politica especifica para una unica tarea (`sim-square-narrow`) y un unico entorno simulado; no generaliza a otras tareas sin reentrenamiento.
- Entrada basada en estado: no procesa vision ni lenguaje, por lo que no sirve para tareas que requieran percepccion visual directa.
- Los ficheros `.pt` son pickles de PyTorch; deben cargarse solo en entornos de confianza y verificando los SHA-256 de `release.json`.
- El estado "auto-success" indica etiquetado automatico de exito, lo que puede introducir sesgo en la asignacion de recompensas si el criterio de exito no coincide con el objetivo real.
- Rendimiento real y tasa de exito no estan documentados en la model card; no asumir resultados hasta consultar Policy Arena o ejecutar evaluacion propia.
- La licencia MIT permite uso comercial, pero la responsabilidad sobre el comportamiento del agente en entornos reales recae en el usuario.
- Existe riesgo de sobreajuste a la distribucion de datos de los tres datasets de entrenamiento, en particular por el uso de DAgger.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r01-baseline-straddled-auto-success-idql
- Preprint: https://arxiv.org/abs/2610.05882
- Codigo: https://github.com/ankile/mulligan
- Proyecto Mulligan: https://mulligan.page
- Policy Arena: https://arena.mulligan.page
- Organizacion en Hugging Face: https://huggingface.co/mulligan
- Dataset `sim-square-narrow-c00-teleop-baseline`: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Dataset `sim-square-narrow-c01-baseline-policy-rollouts`: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-baseline-policy-rollouts
- Dataset `sim-square-narrow-c01-dagger-baseline`: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-baseline
- Dataset de evaluacion `sim-square-narrow-r00-r03-eval`: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
