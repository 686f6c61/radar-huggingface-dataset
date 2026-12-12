# mulligan/sim-square-narrow-r02-auto-iql-n32-idql

## Resumen

`sim-square-narrow-r02-auto-iql-n32-idql` es un agente de control robotico basado en estado, no un modelo de lenguaje. Lo publica la organizacion Mulligan dentro de su plataforma de evaluacion de politicas de aprendizaje por refuerzo (Policy Arena) y corresponde a la tarea simulada `sim-square-narrow`, un escenario de manipulacion tipo Square del benchmark Robomimic en el que un brazo robotico debe insertar una pieza cuadrada en una ranura estrecha.

Tecnicamente es un agente IDQL (Implicit Diffusion Q-Learning): un actor de difusion que modela la distribucion de acciones y un critico escalar entrenado con Implicit Q-Learning para seleccionar las muestras de mayor valor. El checkpoint se distribuye como `policy.pt` (PyTorch) junto con `stats.json` para la normalizacion de observaciones y acciones, y se replica en cinco semillas independientes.

Es relevante como referencia reproducible de un pipeline de RL offline con generacion de datos por iteraciones sucesivas: la ronda R2 se entrena sobre teleoperacion base mas rollouts de politicas IQL anteriores (c01 y c02), y su evaluacion se publica por rollout en el dataset de evaluacion. El repositorio ocupa 1,4 GB y no incluye pesos en formato de modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IDQL: actor de difusion (generador de acciones) con critico escalar IQL |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (agente de control por paso, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch `policy.pt` sin variantes cuantizadas publicadas) |
| Idiomas soportados | no disponible (no procesa lenguaje; entrada de estado y salida de acciones) |
| Licencia | MIT |
| Formato de pesos | `policy.pt` (pickle de PyTorch) y `stats.json` (normalizadores) |

## Arquitectura y entrenamiento

El agente sigue el esquema IDQL: un actor de difusion que genera candidatas de accion a partir del estado y un critico Q entrenado con IQL que puntua esas candidatas; en inferencia se selecciona la accion con mayor valor estimado. La observacion es estado puro (no vision), segun la propia model card. El checkpoint publicado corresponde al paso de entrenamiento 150001 y se replica en cinco semillas (seed-1 a seed-5), cada una con su configuracion de ejecucion en `release/run-configs/`.

El entrenamiento es offline y por rondas: la ronda R2 parte del dataset de teleoperacion `sim-square-narrow-c00-teleop-baseline` y de los rollouts de politicas IQL de rondas anteriores (`c01` y `c02`, generados con 32 muestras N por el brazo `auto-iql-n32`). No se documentan en la informacion disponible el numero de transiciones, la composicion exacta del dataset ni hiperparametros como el numero de pasos de difusion.

## Capacidades

- Control robotico de manipulacion en simulacion para la tarea `sim-square-narrow` (insercion de pieza cuadrada en ranura estrecha).
- Politica de acciones continua a partir de observaciones de estado, sin vision ni lenguaje.
- Seleccion de acciones guiada por critico (Q-value) sobre muestras del actor de difusion.
- Reproducibilidad por semilla: cinco checkpoints independientes con configuracion de ejecucion publicada.
- Evaluacion trazable: resultados por rollout publicados en el dataset `sim-square-narrow-r00-r03-eval`.
- No soporta tool calling, function calling, agentes conversacionales ni capacidades multilingues.

## Casos de uso

- Investigacion en RL offline: servir de linea base reproducible para comparar variantes de IDQL, IQL o diffusion policies en una tarea de insercion concreta, usando las cinco semillas para medir varianza.
- Estudio de iteraciones de autoentrenamiento: analizar como los rollouts de politicas previas (c01, c02) afectan al rendimiento de la ronda R2 frente a la teleoperacion pura.
- Evaluacion estandarizada en Policy Arena: comparar este agente con otras celdas de la campana `square_narrow_r2_auto_iql_n32` bajo el mismo grid de estados iniciales.
- Reproduccion de experimentos: reentrenar cada checkpoint con las recetas del repositorio de codigo de Mulligan y las configuraciones de `release/run-configs/`.
- Analisis de robustez por semilla: estudiar la dispersion de tasas de exito entre seeds (de 6141/8000 a 6476/8000) para dimensionar la incertidumbre del metodo.
- Docencia y prototipado en robotica: ejemplo completo de pipeline datos-teleoperacion, entrenamiento offline, evaluacion por rollout y publicacion de artefactos verificables por SHA-256.

## Benchmarks y rendimiento

Evaluacion sobre grid de estados iniciales reservados (held-out), N=32 por semilla, segun la model card:

| Semilla | N | Exitos / total | Tasa de exito |
|---|---|---|---|
| seed-1 | 32 | 6388/8000 | 79,85 % |
| seed-2 | 32 | 6358/8000 | 79,48 % |
| seed-3 | 32 | 6476/8000 | 80,95 % |
| seed-4 | 32 | 6183/8000 | 77,29 % |
| seed-5 | 32 | 6141/8000 | 76,76 % |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio completo ocupa 1,4 GB, pero el tamano de cada `policy.pt` individual no se detalla.
- GPU recomendadas: no disponible; al ser un actor de difusion de estado, cabe previsiblemente en GPU de consumo, pero no hay datos publicados que lo confirmen.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: carga directa del checkpoint PyTorch (`policy.pt`) con los normalizadores de `stats.json`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Semillas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sim-square-narrow-r02-auto-iql-n32-idql (este) | IDQL (actor de difusion + critico IQL) | sim-square-narrow | 5 | MIT | Hugging Face, 0 descargas |
| Otras celdas de la campana `square_narrow_r2_auto_iql_n32` | Variantes del mismo brazo | sim-square-narrow | no disponible | no disponible | no disponible en la informacion proporcionada |
| Otras rondas (R0-R3) del mismo proyecto | Variantes de politica | sim-square-narrow | no disponible | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos de parametros, contexto ni rendimiento de las alternativas para una comparacion cuantitativa.

## Limitaciones y advertencias

- Especifico de una unica tarea y entorno simulado (`sim-square-narrow`); no es un modelo general y no transferira a otras tareas sin reentrenamiento.
- Entrada solo de estado: no procesa imagenes ni lenguaje, por lo que no sirve para escenarios con observacion visual.
- Riesgo de sobreajuste al dataset offline y a los rollouts de rondas previas; el rendimiento depende de la calidad y cobertura de `c00`, `c01` y `c02`.
- Dispersion entre semillas de aproximadamente 4 puntos porcentuales en tasa de exito; conviene reportar media y desviacion, no una sola semilla.
- Los ficheros `.pt` son pickles de PyTorch: cargarlos solo en entornos de confianza, como advierte el propio autor.
- Licencia MIT permite uso comercial, pero no hay garantias ni soporte; el modelo se publica como artefacto de investigacion.
- Sin descargas ni likes en el momento de la consulta: ecosistema de validacion minimo fuera del proyecto Mulligan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r02-auto-iql-n32-idql
- Plataforma Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organizacion en Hugging Face: https://huggingface.co/mulligan
- Dataset de teleoperacion base: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Rollouts IQL c01: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-auto-iql-n32-policy-rollouts
- Rollouts IQL c02: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-auto-iql-n32-policy-rollouts
- Rollouts IQL c03 (referenciado): https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-auto-iql-n32-policy-rollouts
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
