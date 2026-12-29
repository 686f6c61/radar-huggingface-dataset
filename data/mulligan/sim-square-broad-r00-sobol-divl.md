# mulligan/sim-square-broad-r00-sobol-divl

## Resumen

`sim-square-broad-r00-sobol-divl` es un agente de control robotico basado en estado (state-based) publicado por el proyecto Mulligan en la organizacion `mulligan` de Hugging Face. No es un modelo de lenguaje: es un checkpoint de politica para la tarea de simulacion `sim-square-broad`, formado por un actor de difusion congelado heredado del modelo `sim-square-broad-r00-sobol-idql` y un critico distribuido DIVL. Se distribuye como fichero `policy.pt` junto con `stats.json`, en cinco carpetas independientes (una por semilla: `seed-1` a `seed-5`).

El modelo pertenece a la campana `square_broad_r0_sobol` de la ronda R0 y se entreno hasta el paso 250001 sobre el dataset de teleoperacion `sim-square-broad-c00-teleop-sobol`. Su relevancia radica en que forma parte de una infraestructura reproducible de investigacion en aprendizaje por refuerzo robotico (Mulligan, arXiv:2610.05882) con evaluaciones publicadas y trazabilidad completa: configuraciones de ejecucion, hashes SHA-256 en `release.json` y resultados por rollout en el dataset de evaluacion `sim-square-broad-r00-r03-eval`.

El tamano del repositorio es de 1,4 GB, correspondiente a los cinco checkpoints y sus ficheros auxiliares. La licencia es MIT. No se dispone de datos sobre arquitectura de red, numero de parametros, contexto ni idiomas, porque la model card no los documenta y el modelo no procesa texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion congelado (heredado de `sim-square-broad-r00-sobol-idql`) mas critico distribuido DIVL; agente basado en estado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (agente basado en estado, no basado en texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`policy.pt`) y `stats.json`; sin safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card describe el sistema como un agente basado en estado con un actor de difusion congelado, tomado del modelo padre `sim-square-broad-r00-sobol-idql`, y un critico DIVL de tipo distribuido. El entrenamiento se realizo sobre el dataset `sim-square-broad-c00-teleop-sobol` y alcanzo el paso 250001. No se detalla el numero de tokens (no aplica), la composicion del dataset, el algoritmo de optimizacion ni si hubo fases de RLHF o DPO; en el contexto de aprendizaje por refuerzo robotico, la referencia a un critico DIVL sugiere un esquema actor-critico con estimacion distribuida, pero la ficha no aporta la formulacion concreta.

Cada checkpoint se asocia a una configuracion de ejecucion documentada en el repositorio de codigo de Mulligan (`release/run-configs/sim-square-broad-r00-sobol-divl__seed-N.json`), lo que permite reproducir el entrenamiento semilla a semilla. La provenance se registra con hashes SHA-256 de todos los ficheros en `release.json`. No se documentan innovaciones adicionales como decodificacion especulativa ni atencion lineal, que no aplican a este tipo de modelo.

## Capacidades

- Control de politica en simulacion para la tarea `sim-square-broad`, con observaciones basadas en estado.
- Generacion de acciones mediante un actor de difusion congelado, complementado por un critico DIVL para la estimacion de valor.
- Evaluacion reproducible en una rejilla de estados iniciales reservados (held-out), con resultados por rollout publicados.
- Cinco semillas independientes (`seed-1` a `seed-5`) que permiten estimar varianza entre ejecuciones.
- No soporta generacion de texto, razonamiento linguistico, codigo, matematicas, vision ni audio.
- No dispone de tool calling, function calling ni capacidades de agente multi-paso en el sentido de los modelos de lenguaje.
- No tiene capacidades multilingues.

## Casos de uso

- Evaluacion comparativa de algoritmos de RL: el checkpoint sirve como una celda concreta (`square_broad_r0_sobol`) dentro de la campana de Mulligan, permitiendo comparar el brazo `sobol` frente a otras configuraciones bajo el mismo protocolo de evaluacion.
- Investigacion en actores de difusion con criticos distribuidos: reproduce el paso 250001 con configuraciones de ejecucion publicadas para estudiar el efecto del critico DIVL sobre la política congelada.
- Analisis de variabilidad entre semillas: las cinco carpetas `seed-1` a `seed-5` permiten medir dispersion de rendimiento en la rejilla de evaluacion `sim-square-broad-r00-r03-eval`.
- Benchmarking de politicas en simulacion: las tasas de exito por semilla (entre 15284/30000 y 16635/30000) sirven como referencia para validar nuevas politicas en la misma tarea.
- Reproducibilidad de experimentos: los hashes SHA-256 en `release.json` y las configuraciones de ejecucion permiten verificar que un entrenamiento reproduce exactamente el checkpoint publicado.
- Estudio de transferencia y ajuste fino: al estar congelado el actor, el checkpoint puede emplearse como inicializacion o como referencia fija al entrenar nuevos criticos en tareas relacionadas.

## Benchmarks y rendimiento

Los unicos resultados publicados son las evaluaciones en la rejilla de estados iniciales reservados del dataset `sim-square-broad-r00-r03-eval`, con 30000 rollouts por semilla y un tamano de rejilla N igual a 32:

| Semilla | Dataset | N | Exitos |
|---|---|---|---|
| seed-1 | sim-square-broad-r00-r03-eval | 32 | 15620/30000 |
| seed-2 | sim-square-broad-r00-r03-eval | 32 | 15284/30000 |
| seed-3 | sim-square-broad-r00-r03-eval | 32 | 15744/30000 |
| seed-4 | sim-square-broad-r00-r03-eval | 32 | 15551/30000 |
| seed-5 | sim-square-broad-r00-r03-eval | 32 | 16635/30000 |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K, que no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio ocupa 1,4 GB para los cinco checkpoints, por lo que cada checkpoint individual es previsiblemente de un orden de cientos de MB.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no documentada; dado el tamano del repositorio, es probable que un checkpoint individual quepa en GPU de consumo, pero no hay dato confirmado.
- Opciones de despliegue: no se documentan; los pesos son PyTorch pickles (`policy.pt`) y requieren el entorno de ejecucion de Mulligan, con las recetas del repositorio de codigo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sim-square-broad-r00-sobol-divl | no disponible | no disponible | 15284-16635/30000 exitos en sim-square-broad-r00-r03-eval | MIT | Hugging Face |
| sim-square-broad-r00-sobol-idql (modelo padre del actor) | no disponible | no disponible | no disponible en esta informacion | no disponible | Hugging Face |
| Otras celdas de la campana Mulligan (rondas R0-R3) | no disponible | no disponible | no disponible en esta informacion | MIT (presumible) | Hugging Face |

No se dispone de datos suficientes para comparar con modelos de otra familia; las unicas alternativas identificables pertenecen al propio proyecto Mulligan.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo esta restringido a una tarea de simulacion concreta (`sim-square-broad`) y no se documentan sesgos.
- Riesgo de alucinacion: no aplica en el sentido linguistico, aunque si existe riesgo de politicas que generalicen mal fuera de la distribucion de entrenamiento.
- Limitaciones de contexto o idioma: sin aplicacion directa; el modelo opera sobre estados, no sobre texto.
- Restricciones de licencia: MIT, permite uso comercial con atribucion; sin embargo, los `.pt` son pickles de PyTorch y la propia model card advierte de que deben cargarse solo en entornos de confianza.
- Los checkpoints se entrenaron sobre datos de teleoperacion en simulacion y no se documenta transferencia a entornos reales.
- La varianza entre semillas es apreciable (de 15284/30000 a 16635/30000, aproximadamente 5,1% a 5,5% de exito), lo que debe tenerse en cuenta en comparaciones de una sola semilla.
- No hay informacion sobre cuantizacion, requisitos de hardware ni latencia, lo que dificulta la planificacion en produccion.

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/mulligan/sim-square-broad-r00-sobol-divl)
- [Modelo padre sim-square-broad-r00-sobol-idql](https://huggingface.co/mulligan/sim-square-broad-r00-sobol-idql)
- [Dataset de entrenamiento sim-square-broad-c00-teleop-sobol](https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol)
- [Dataset de evaluacion sim-square-broad-r00-r03-eval](https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval)
- [Organizacion mulligan en Hugging Face](https://huggingface.co/mulligan)
- [Paper arXiv:2610.05882](https://arxiv.org/abs/2610.05882)
- [Repositorio de codigo Mulligan](https://github.com/ankile/mulligan)
- [Policy Arena](https://arena.mulligan.page)
- [Pagina del proyecto Mulligan](https://mulligan.page)
