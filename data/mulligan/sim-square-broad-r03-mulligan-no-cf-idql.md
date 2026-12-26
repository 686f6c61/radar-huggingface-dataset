# mulligan/sim-square-broad-r03-mulligan-no-cf-idql

## Resumen

`mulligan/sim-square-broad-r03-mulligan-no-cf-idql` es un agente de politica para robotica basado en estado, entrenado para la tarea de simulacion `sim-square-broad` dentro del proyecto Mulligan (arXiv:2610.05882). Lo desarrolla el autor `mulligan` y se publica en Hugging Face con licencia MIT. No es un modelo de lenguaje: es un checkpoint de aprendizaje por refuerzo offline que combina un actor de difusion con un critico IQL escalar, empaquetado como `policy.pt` junto con normalizadores `stats.json`.

El modelo resuelve la tarea concreta de control a partir de observaciones de estado, en la ronda R3 de la campana `square_broad_r3_mulligan_no_cf_human_only` y en el brazo `mulligan-no-cf`. Se distribuye con cinco semillas independientes (seed-1 a seed-5), lo que permite evaluar la varianza entre entrenamientos y reproducir resultados. El checkpoint corresponde al paso de entrenamiento 250001 y el repositorio ocupa 1,4 GB.

Su relevancia radica en que forma parte de un conjunto de checkpoints y datasets publicados de forma abierta para comparar metodos de imitation/offline RL en robotica (IDQL, DAgger, rollouts de politica), con evaluaciones disponibles en Policy Arena. Es util para investigadores que quieran reproducir o extender la campana, no como pieza de un producto de IA generativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion con critico IQL escalar (IDQL, agente basado en estado) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`) + normalizadores `stats.json`; SHA-256 por fichero en `release.json` |
| Tarea | `sim-square-broad` (robotica, pipeline `robotics`) |
| Ronda / brazo | R3 / `mulligan-no-cf` |
| Celda de campana | `square_broad_r3_mulligan_no_cf_human_only` |
| Semillas | 1, 2, 3, 4, 5 (una carpeta por semilla) |
| Paso de entrenamiento | 250001 |
| Tamano del repo | 1,4 GB |

## Arquitectura y entrenamiento

El agente es un IDQL (Implicit Q-Learning with Diffusion Policy): un actor de difusion que modela la distribucion de acciones y un critico escalar IQL para la estimacion de valor, operando sobre observaciones de estado (no se indica que use imagenes ni entrada visual). El checkpoint se guarda como `policy.pt` y se acompana de ficheros `stats.json` con los normalizadores de observaciones y acciones necesarios para la inferencia.

El entrenamiento se realizo en cinco ejecuciones independientes con semillas 1 a 5, cada una con su configuracion en el repositorio de codigo de Mulligan (`release/run-configs/...__seed-N.json`), hasta el paso 250001. Los datos proceden de siete datasets publicados en la organizacion `mulligan`: teleoperacion `sim-square-broad-c00-teleop-sobol`, episodios DAgger `sim-square-broad-c01/c02/c03-dagger-mulligan-no-cf` y rollouts de politica `sim-square-broad-c01-sobol-policy-rollouts`, `c02/c03-mulligan-policy-rollouts`. No se especifican el numero de transiciones, la composicion exacta del conjunto ni si hubo fases adicionales de RL; las recetas de reentrenamiento estan en el repositorio de codigo.

## Capacidades

- Generacion de acciones de control para la tarea robótica `sim-square-broad` a partir de observaciones de estado.
- Aprendizaje imitacion/offline RL combinando teleoperacion, datos DAgger y rollouts de politica.
- Politica estocastica representada mediante un actor de difusion, util para modelar multimodality en acciones.
- Estimacion de valor mediante critico IQL escalar.
- Evaluacion de varianza entre inicializaciones gracias a las cinco semillas publicadas.
- Integracion con el ecosistema de evaluacion Mulligan / Policy Arena.
- No dispone de capacidades de lenguaje natural, vision, tool calling, agentes conversacionales ni razonamiento multilingue.

## Casos de uso

- Reproduccion de resultados de la campana: cargando `policy.pt` y `stats.json` de cada semilla se puede replicar la evaluacion en el entorno de simulacion `sim-square-broad` y comprobar las cifras publicadas en Policy Arena.
- Referencia base para nuevos metodos: usar el brazo `mulligan-no-cf` R3 como linea base al probar variantes de imitacion, DAgger o IQL sobre la misma tarea.
- Estudio de estabilidad entre semillas: las cinco ejecuciones permiten medir dispersion de retorno y comparar politicas con distintas inicializaciones bajo las mismas condiciones.
- Reentrenamiento con recetas abiertas: las configuraciones `release/run-configs/*seed-N.json` y el codigo de Mulligan permiten regenerar el checkpoint desde los datasets publicados, util para auditorias de reproducibilidad.
- Analisis de datos DAgger y rollouts: el modelo se puede emparejar con los datasets `sim-square-broad-c0X-dagger-mulligan-no-cf` y `c0X-mulligan-policy-rollouts` para estudiar como afecta la mezcla de datos al rendimiento.
- Prototipado en simulacion antes de trasladar politicas a un robot fisico: `sim-square-broad` es un entorno simulado, por lo que se puede usar como filtro previo a experimentos de sim-a-real sin riesgo de hardware.
- Benchmark de sistemas de entrenamiento offline RL: el formato PyTorch y la documentacion de configuraciones facilitan pruebas de integracion en pipelines de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 1,4 GB e incluye cinco checkpoints (`policy.pt` y `stats.json` por semilla), por lo que el tamano de un checkpoint individual es inferior a ese total, pero no se detalla.
- GPU recomendadas: no disponible. El agente es un actor de difusion sobre estados; no se indica que requiera GPU de gran memoria, pero no hay datos concretos.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible en la informacion. El formato es PyTorch (`policy.pt`), cargable con el codigo de Mulligan; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Semillas | Licencia | Datos publicados |
|---|---|---|---|---|---|
| `mulligan/sim-square-broad-r03-mulligan-no-cf-idql` | IDQL (actor difusion + critico IQL) | `sim-square-broad` | 1-5 | MIT | Si (7 datasets) |
| Otros brazos de la campana Mulligan R3 (`mulligan-no-cf` y variantes) | Segun brazo, no detallado | `sim-square-broad` | no disponible | MIT (segun organizacion) | Si |
| Metodos clasicos de imitacion (p. ej. ACT, Diffusion Policy sin critico) | Imitacion supervisada | Robotica manipulacion | no disponible | Variable | no disponible |

La comparativa se limita a los artefactos de la propia campana Mulligan; no se han proporcionado resultados numericos de otros metodos que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Especializacion extrema: el agente solo resuelve la tarea `sim-square-broad` en simulacion; no generaliza a otras tareas ni a entradas de lenguaje.
- No es un modelo de lenguaje: no tiene contexto textual, idiomas, tool calling ni capacidades conversacionales.
- Riesgo de sobreajuste al entorno simulado: no hay evidencia en la informacion disponible de transferencia sim-a-real.
- Los ficheros `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza; el autor lo advierte explicitamente.
- Los pesos no incluyen configuracion de ejecucion: las configuraciones viven en el repositorio de codigo de Mulligan y son necesarias para reentrenar o interpretar el checkpoint.
- Licencia MIT: permite uso comercial, pero el uso responsable y la validez en entornos reales dependen del usuario; no hay garantias de seguridad para despliegues en robot fisico.
- No se dispone de informacion sobre sesgos, alucinacion ni limitaciones de idioma porque no aplican a este tipo de modelo.

## Enlaces

- Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r03-mulligan-no-cf-idql
- Paper: https://arxiv.org/abs/2610.05882
- Codigo: https://github.com/ankile/mulligan
- Proyecto: https://mulligan.page
- Policy Arena: https://arena.mulligan.page
- Organizacion de datasets: https://huggingface.co/mulligan
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Datasets de entrenamiento:
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-mulligan-no-cf
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c01-sobol-policy-rollouts
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c02-dagger-mulligan-no-cf
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c02-mulligan-policy-rollouts
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c03-dagger-mulligan-no-cf
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c03-mulligan-policy-rollouts
