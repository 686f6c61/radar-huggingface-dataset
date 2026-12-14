# mulligan/sim-square-broad-r00-baseline-first100-divl

## Resumen

`sim-square-broad-r00-baseline-first100-divl` es un agente de control robotico basado en estado publicado por mulligan como parte del proyecto Mulligan, un banco de pruebas de politicas de aprendizaje por refuerzo para tareas de manipulacion simulada. No es un modelo de lenguaje: es un checkpoint de politica entrenada para la tarea `sim-square-broad`, con una arquitectura compuesta por un actor de difusion congelado (heredado del checkpoint idql del mismo autor) y un critico DIVL de tipo distribucional. Se distribuye como ficheros `policy.pt` y `stats.json` por semilla, con cinco semillas independientes (1 a 5) en el repositorio.

El modelo resuelve el problema de aprender una politica de control a partir de datos de teleoperacion (dataset `sim-square-broad-c00-teleop-baseline-first100`) y se evalua sobre una rejilla de estados iniciales reservados. Su relevancia es acotada pero clara para quien investiga RL offline y evaluacion reproducible de politicas: publica resultados por rollout, configuraciones de ejecucion por semilla y hashes de integridad, lo que permite auditar y reproducir el entrenamiento. El checkpoint corresponde al paso de entrenamiento 250001 y al brazo `baseline-first100` de la campana `square_broad_r0_first100_baseline_uniform`.

El tamano del repositorio es de 1,4 GB, coherente con cinco carpetas de checkpoint y artefactos de evaluacion. La licencia es MIT. No hay informacion sobre arquitectura de red concreta (numero de capas, dimensiones), parametros totales, contexto ni idiomas, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion congelado (heredado de `sim-square-broad-r00-baseline-first100-idql`) mas critico DIVL distribucional |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (agente de control basado en estado, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos PyTorch `.pt`) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`) mas `stats.json` por semilla |
| Tarea | `sim-square-broad` |
| Ronda del modelo | R0 |
| Brazo | `baseline-first100` |
| Celda de campana | `square_broad_r0_first100_baseline_uniform` |
| Semillas incluidas | 1, 2, 3, 4, 5 (una carpeta por semilla) |
| Paso de entrenamiento | 250001 |
| Dataset de entrenamiento | `mulligan/sim-square-broad-c00-teleop-baseline-first100` |
| Tamano del repositorio | 1,4 GB |

## Arquitectura y entrenamiento

La model card describe el modelo como un agente basado en estado con el actor de difusion del modelo padre congelado y un critico DIVL (Distributional Implicit Value Learning) que aporta la senal de valor. El actor procede del checkpoint `sim-square-broad-r00-baseline-first100-idql`, de modo que este release se centra en el entrenamiento del critico sobre una politica fija, no en el aprendizaje conjunto de actor y critico. No se detalla el numero de capas, la dimension de las representaciones ni el tipo de encoder de estado; esa informacion no esta disponible en la model card.

El entrenamiento se realizo sobre el dataset de teleoperacion `sim-square-broad-c00-teleop-baseline-first100`, con cinco ejecuciones independientes (semillas 1 a 5) y 250001 pasos de entrenamiento. Cada semilla tiene su propia configuracion de ejecucion referenciada en `release/run-configs/` dentro del repositorio de codigo de Mulligan, y las recetas permiten reentrenar cada checkpoint. No se especifica el numero de transiciones del dataset, la composicion exacta ni si hubo etapas de ajuste adicionales; tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal, que no aplican a este tipo de modelo. La integridad de los ficheros se verifica mediante SHA-256 registrado en `release.json`.

## Capacidades

- Control de politica para la tarea de manipulacion simulada `sim-square-broad`, a partir de observaciones de estado.
- Generacion de acciones mediante un actor de difusion congelado, con el critico DIVL actuando como componente de evaluacion de valor.
- Evaluacion reproducible: cada semilla incluye resultados de rollout sobre una rejilla de estados iniciales reservados.
- Reproducibilidad de entrenamiento mediante configuraciones de ejecucion por semilla y recetas en el repositorio de codigo.
- Verificacion de integridad de artefactos mediante hashes SHA-256 en `release.json`.
- No soporta tool calling, function calling, razonamiento multi-paso en lenguaje natural, vision, audio ni capacidades multilingues; no es un modelo generativo de texto.

## Casos de uso

- Investigacion en RL offline: usar el checkpoint como linea base (`baseline-first100`) para comparar variantes de critico o de actor en la tarea `sim-square-broad`, con cinco semillas que permiten estimar varianza entre ejecuciones.
- Reproduccion de experimentos: cargar las configuraciones de `release/run-configs/` y las recetas de Mulligan para reentrenar exactamente cada semilla y contrastar los resultados publicados.
- Evaluacion estandarizada de politicas: emplear la rejilla de estados iniciales reservados del dataset `sim-square-broad-r00-r03-eval` para medir tasas de exito de forma comparable entre modelos.
- Analisis de estabilidad entre semillas: los resultados publicados (5788, 6214, 5506, 5849 y 6632 exitos sobre 30000 rollouts) permiten estudiar la dispersion del rendimiento y detectar semillas anomalas.
- Estudio de criticos distribucionales: al mantener el actor congelado, el checkpoint aísla el efecto del critico DIVL, lo que facilita experimentos controlados sobre la funcion de valor.
- Integracion en pipelines de simulacion robotica: desplegar la politica en el entorno simulado correspondiente para generar trayectorias y datos sinteticos adicionales con fines de analisis.
- Auditoria de artefactos: verificar la cadena de procedencia (SHA-256, configuraciones, dataset referenciado) antes de reutilizar el checkpoint en un entorno de investigacion.

## Benchmarks y rendimiento

Los unicos datos de evaluacion publicados son los exitos por semilla sobre la rejilla de estados iniciales reservados del dataset `sim-square-broad-r00-r03-eval` (N = 32 por semilla, 30000 rollouts por semilla).

| Semilla | N | Exitos / rollouts | Tasa de exito |
|---|---|---|---|
| seed-1 | 32 | 5788 / 30000 | 19,29 % |
| seed-2 | 32 | 6214 / 30000 | 20,71 % |
| seed-3 | 32 | 5506 / 30000 | 18,35 % |
| seed-4 | 32 | 5849 / 30000 | 19,50 % |
| seed-5 | 32 | 6632 / 30000 | 22,11 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,4 GB e incluye cinco checkpoints; el peso de un unico checkpoint es una fraccion de ese total, pero la model card no desglosa el tamano por fichero.
- GPU recomendadas: no disponibles. Al tratarse de una politica de control de baja dimension con actor de difusion, es probable que quepa en GPU consumer, pero no hay datos publicados que lo confirmen.
- Compatibilidad con GPU consumer: no confirmada en la informacion disponible.
- Opciones de despliegue: carga mediante PyTorch (ficheros `.pt`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Semillas | Exitos medios publicados | Licencia |
|---|---|---|---|---|---|
| `sim-square-broad-r00-baseline-first100-divl` (este) | Actor de difusion congelado + critico DIVL | `sim-square-broad` | 5 | 19,99 % (media de las cinco semillas) | MIT |
| `sim-square-broad-r00-baseline-first100-idql` | Actor de difusion (modelo padre) | `sim-square-broad` | no disponible | no disponible | MIT |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada; la comparativa con alternativas externas al proyecto Mulligan queda como no disponible.

## Limitaciones y advertencias

- Modelo especifico de una unica tarea (`sim-square-broad`) en entorno simulado; no generaliza a otras tareas ni a robotica real sin validacion adicional.
- Las tasas de exito son bajas (entre 18,35 % y 22,11 % por semilla), lo que refleja un brazo de linea base y no un modelo de produccion.
- Alta variabilidad entre semillas (hasta casi 4 puntos porcentuales de diferencia), relevante para cualquier conclusion basada en una sola ejecucion.
- No es un modelo de lenguaje: no admite prompts, tool calling ni razonamiento en lenguaje natural; las expectativas de uso deben ajustarse a control de politica.
- Los ficheros `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza, tal como advierte la propia model card.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de contexto o idioma porque no aplican al tipo de modelo; cualquier evaluacion de sesgo requeriria analisis especifico del entorno simulado.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte; la responsabilidad de validacion recae en el usuario.
- Para produccion, la falta de datos sobre latencia, requisitos de GPU y robustez fuera de la rejilla de evaluacion es un caveat importante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r00-baseline-first100-divl
- Modelo padre (actor congelado): https://huggingface.co/mulligan/sim-square-broad-r00-baseline-first100-idql
- Dataset de entrenamiento: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline-first100
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Organizacion Mulligan en Hugging Face: https://huggingface.co/mulligan
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
