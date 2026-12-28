# mulligan/sim-square-broad-r00-sobol-first100-idql

## Resumen

`mulligan/sim-square-broad-r00-sobol-first100-idql` es un agente de control por aprendizaje por refuerzo offline para la tarea de robotica simulada `sim-square-broad`, publicado por el proyecto Mulligan (arXiv:2610.05882). El modelo combina un actor de difusion con un critico escalar IQL (Implicit Q-Learning), siguiendo el algoritmo IDQL (Implicit Diffusion Q-Learning), y se distribuye como checkpoint de PyTorch (`policy.pt`) junto con normalizadores en `stats.json`. El repositorio ocupa 1.4 GB e incluye cinco carpetas, una por semilla (seeds 1 a 5), todas entrenadas hasta el paso 250001.

No es un modelo de lenguaje ni un modelo multimodal generalista: es una politica de control continuo entrenada con datos de teleoperacion del dataset `mulligan/sim-square-broad-c00-teleop-sobol-first100`. Su relevancia reside en que forma parte de una campana comparativa reproducible (ronda R0, brazo `sobol-first100`, celula `square_broad_r0_first100_sobol`) publicada junto a configuraciones de entrenamiento y evaluaciones en Policy Arena, lo que permite reproducir experimentos sobre aprendizaje por refuerzo offline en robotica de manipulacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion (politica generativa) con critico escalar IQL; algoritmo IDQL, estado como entrada (state-based) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de politica por paso; sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch (`.pt`, pickle de PyTorch) mas `stats.json` con normalizadores; metadatos en `release.json` |

## Arquitectura y entrenamiento

La politica es un agente IDQL de estado: un actor de difusion que genera acciones mediante un proceso de denoising y un critico Q escalar entrenado con IQL. El actor se usa para muestrear multiples acciones candidatas y el critico IQL las reordena, lo que permite entrenar con datos fuera de politica sin necesidad de exploracion online. El checkpoint se guarda como `policy.pt` (pickle de PyTorch) acompañado de `stats.json` para la normalizacion de observaciones y acciones.

El entrenamiento se realizo sobre el dataset de teleoperacion `mulligan/sim-square-broad-c00-teleop-sobol-first100` hasta el paso 250001, en cinco ejecuciones independientes (seeds 1 a 5). Las configuraciones exactas de cada ejecucion estan en el repositorio de codigo del proyecto (`release/run-configs/...__seed-N.json`). Los metadatos de evaluacion estan referenciados por el dataset `sim-square-broad-r00-r03-eval`. No se dispone en la informacion proporcionada de numero de tokens, composicion detallada del dataset ni de si se aplicaron tecnicas adicionales como DPO o decodificacion especulativa.

## Capacidades

- Generacion de acciones de control continuo para la tarea de manipulacion simulada `sim-square-broad`.
- Aprendizaje por refuerzo offline con actor de difusion y critico IQL (IDQL), orientado a politicas a partir de datos de teleoperacion.
- Multiples acciones candidatas por paso con reordenacion mediante el critico escalar Q.
- Versionado reproducible: cinco checkpoints por semilla con configuraciones de ejecucion publicadas.
- No dispone de generacion de texto, vision, codigo ni razonamiento simbolico.
- No dispone de tool calling ni de capacidad de agentes conversacionales.
- No dispone de capacidades multilingues.

## Casos de uso

- Evaluacion de algoritmos de RL offline en robotica simulada: usar los cinco checkpoints por semilla para medir varianza y estabilidad de IDQL en `sim-square-broad` frente a otros brazos de la campana (por ejemplo, otras configuraciones de datos o algoritmos del proyecto Mulligan).
- Reproduccion de experimentos: las configuraciones en `release/run-configs` permiten reentrenar las politicas desde el dataset de teleoperacion y comparar resultados con los checkpoints publicados.
- Analisis de datasets de teleoperacion: al haberse entrenado con `sim-square-broad-c00-teleop-sobol-first100`, el agente sirve para estudiar como el diseno del muestreo de datos (sobol-first100) afecta al rendimiento de una politica de difusion.
- Benchmarking de politicas en entornos simulados: integrar `policy.pt` y `stats.json` en un runner de evaluacion para generar metricas de exito por tarea y agregarlas en Policy Arena.
- Investigacion sobre criticos IQL: la combinacion de actor de difusion y critico escalar IQL permite analizar la calidad de la reordenacion de acciones en un entorno controlado y repetible.
- Verificacion de reproducibilidad en publicaciones: usar los hashes SHA-256 registrados en `release.json` para auditar la integridad de los checkpoints antes de comparar resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio completo ocupa 1.4 GB, pero el tamano de cada `policy.pt` individual no se detalla.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: inferencia en PyTorch cargando `policy.pt` y `stats.json`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no aplicables a una politica de robotica).
- Latencia y throughput estimados: no disponible.
- Nota de seguridad: los `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `mulligan/sim-square-broad-r00-sobol-first100-idql` | Politica IDQL (actor de difusion + critico IQL) para `sim-square-broad` | no disponible | no disponible | no disponible | MIT | Hugging Face (0 descargas, 0 likes) |
| Otros brazos de la campana Mulligan (misma tarea) | Politicas de RL offline de la campana R0 | no disponible | no disponible | no disponible | no disponible | Organizacion `mulligan` en Hugging Face |
| Alternativas IDQL genericas | Actor de difusion + critico IQL | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de parametros, contexto ni rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especifico de una unica tarea (`sim-square-broad`) y de datos de teleoperacion simulada; no generaliza a tareas fuera de esa distribucion sin reentrenamiento.
- No soporta lenguaje, vision ni interaccion conversacional; no debe evaluarse con benchmarks de LLM.
- Riesgo de alucinacion en el sentido de acciones fuera de distribucion: el actor de difusion puede generar acciones plausibles pero no validas si se ejecuta fuera del entorno simulado para el que fue entrenado.
- Sesgos conocidos: no disponibles; dependen del dataset de teleoperacion y del muestreo sobol-first100.
- Restricciones de licencia: MIT, permite uso comercial y modificacion; se debe conservar el aviso de copyright.
- Caveat de produccion: los `.pt` son pickles de PyTorch, con riesgo de ejecucion de codigo arbitrario al cargarlos; usar solo en entornos de confianza.
- No hay resultados de benchmarks ni metricas de rendimiento publicadas en la informacion disponible, por lo que no se puede validar su rendimiento sin ejecutar evaluaciones propias.
- El numero de descargas y likes es cero en el momento de la consulta, lo que indica escasa adopcion o validacion externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r00-sobol-first100-idql
- Dataset de entrenamiento: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol-first100
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Organizacion en Hugging Face: https://huggingface.co/mulligan
- Paper (arXiv): https://arxiv.org/abs/2610.05882
- Codigo: https://github.com/ankile/mulligan
- Sitio del proyecto: https://mulligan.page
- Policy Arena: https://arena.mulligan.page
