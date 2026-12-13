# mulligan/sim-square-broad-r01-auto-iql-success-bc-n32-divl

## Resumen

`sim-square-broad-r01-auto-iql-success-bc-n32-divl` es un agente de control robotico basado en estado (state-based) desarrollado por el autor `mulligan` dentro del proyecto Mulligan, una infraestructura de evaluacion de politicas de robotica. El modelo resuelve la tarea de simulacion `sim-square-broad`, un entorno de manipulacion en el que el agente debe ejecutar una politica de control a partir de observaciones del estado del simulador. No es un modelo de lenguaje: es un checkpoint de politica (policy) para aprendizaje por refuerzo e imitacion.

Tecnicamente, el artefacto combina dos componentes: un actor de difusion congelado (frozen diffusion actor) heredado del checkpoint padre `sim-square-broad-r01-auto-iql-success-bc-n32-idql`, y un critico distribucional DIVL (Distributional Implicit Value Learning) entrenado especificamente para esta release. El repositorio contiene cinco carpetas (`seed-1` a `seed-5`), una por semilla de entrenamiento, con los ficheros `policy.pt` y `stats.json`, y ocupa 1,4 GB.

Su relevancia es acotada pero concreta: forma parte de una campana de ablacion (el "arm" `auto-iql-success-bc-n32`) que compara variantes de critico sobre una misma politica base, con evaluaciones publicadas sobre una rejilla de estados iniciales retenidos. Los resultados de exito por semilla oscilan entre el 51,1 % y el 54,2 %, lo que lo convierte en un punto de referencia reproducible para investigacion en RL offline y aprendizaje por imitacion en robotica simulada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion congelado (heredado del checkpoint padre) + critico distribucional DIVL; agente state-based para robotica |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre observaciones de estado del simulador) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; agente de control robotico) |
| Licencia | MIT |
| Formato de pesos | `policy.pt` (pickle de PyTorch) y `stats.json`; SHA-256 registrado en `release.json` |

## Arquitectura y entrenamiento

El modelo sigue un esquema actor-critico para control continuo en simulacion. El actor es una politica de difusion congelada procedente del checkpoint `sim-square-broad-r01-auto-iql-success-bc-n32-idql`, es decir, no se reentrena en esta release. Sobre esa politica fija se entrena un critico distribucional DIVL, que modela la distribucion del retorno en lugar de un valor escalar esperado y se emplea para guiar o filtrar el comportamiento. El nombre del "arm" (`auto-iql-success-bc-n32`) sugiere una receta que combina Implicit Q-Learning (IQL) con filtrado por exito y behavior cloning sobre un conjunto de `n32` rollouts, aunque la model card no detalla la receta exacta.

El entrenamiento se realizo hasta el paso 250001 y se replico con cinco semillas independientes (1 a 5). Los datos proceden de dos conjuntos del proyecto: `sim-square-broad-c00-teleop-baseline` (demostraciones de teleoperacion) y `sim-square-broad-c01-auto-iql-n32-policy-rollouts` (rollouts generados por una politica IQL automatica). Las configuraciones de ejecucion de cada semilla estan referenciadas en `release/run-configs/` dentro del repositorio de codigo de Mulligan, donde las recetas permiten reentrenar cada checkpoint. No se documentan en la model card innovaciones como decodificacion especulativa ni atencion lineal, por no tratarse de un modelo generativo de texto.

## Capacidades

- Control robotico en simulacion: ejecuta una politica de accion continua sobre observaciones de estado en el entorno `sim-square-broad`.
- Aprendizaje por imitacion y refuerzo offline: integra demostraciones de teleoperacion y rollouts de politica en el entrenamiento del critico.
- Critico distribucional: modela la distribucion del retorno (DIVL), util para estimaciones de valor mas robustas que un critico escalar.
- Reproducibilidad multi-semilla: cinco checkpoints independientes con configuraciones de ejecucion publicadas.
- Evaluacion estandarizada: resultados de exito por semilla sobre una rejilla de estados iniciales retenidos, con resultados por rollout en un dataset publico.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingues, vision ni audio.

## Casos de uso

- Investigacion en RL offline: usar el checkpoint como referencia reproducible para comparar criticos distribucionales frente a variantes escalares sobre una misma politica congelada, aprovechando las cinco semillas y la rejilla de evaluacion comun.
- Ablacion de recetas de entrenamiento: el "arm" `auto-iql-success-bc-n32` permite aislar el efecto de la receta (IQL + filtrado por exito + BC con 32 rollouts) manteniendo el actor fijo, lo que simplifica el analisis causal.
- Reproduccion de experimentos: las configuraciones en `release/run-configs/` y los SHA-256 en `release.json` permiten reentrenar y verificar cada checkpoint en un entorno controlado.
- Punto de partida para fine-tuning de politicas: al estar bajo licencia MIT, el actor congelado y el critico pueden reutilizarse como inicializacion en entornos de manipulacion similares.
- Docencia y formacion en robotica simulada: sirve como ejemplo completo de pipeline actor-critico con datos de teleoperacion y rollouts, evaluacion por semillas y publicacion de resultados por rollout.
- Benchmarking interno de infraestructura: util para validar pipelines de entrenamiento y evaluacion (paso 250001, cinco semillas, 30000 rollouts por semilla) antes de escalar a tareas mas costosas.
- Analisis de varianza entre semillas: los resultados (15339 a 16255 exitos sobre 30000) permiten estudiar la dispersion del rendimiento y su relacion con la inicializacion.

## Benchmarks y rendimiento

Evaluacion sobre la rejilla de estados iniciales retenidos del dataset `sim-square-broad-r00-r03-eval` (N = 32 estados iniciales, 30000 rollouts por semilla):

| Semilla | Rollouts | Exitos | Tasa de exito |
|---|---|---|---|
| seed-1 | 30000 | 15339 | 51,1 % |
| seed-2 | 30000 | 15514 | 51,7 % |
| seed-3 | 30000 | 16255 | 54,2 % |
| seed-4 | 30000 | 15491 | 51,6 % |
| seed-5 | 30000 | 15886 | 52,9 % |

No se han publicado en la informacion disponible resultados de benchmarks estandar de robotica (por ejemplo, success rate agregado frente a otros metodos) ni comparaciones numericas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,4 GB e incluye cinco checkpoints; el tamano de un unico `policy.pt` no se detalla, por lo que la VRAM depende del actor de difusion y del critico.
- GPU recomendadas: no disponible. Al ser un agente state-based de simulacion, es probable que quepa en GPU de consumo, pero no se confirma en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: carga directa con PyTorch (`policy.pt` es un pickle de PyTorch); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Tasa de exito (evaluacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `sim-square-broad-r01-auto-iql-success-bc-n32-divl` (este) | Actor de difusion congelado + critico DIVL | no disponible | no aplica | 51,1-54,2 % (5 semillas) | MIT | Hugging Face |
| `sim-square-broad-r01-auto-iql-success-bc-n32-idql` (padre) | Actor de difusion + critico IDQL | no disponible | no aplica | no disponible en esta ficha | MIT (segun repo del proyecto) | Hugging Face |
| Otras variantes del arm `sim-square-broad-r01` | Actor de difusion + distintos criticos | no disponible | no aplica | no disponible | MIT | Hugging Face |

La comparacion cuantitativa con el checkpoint padre y con otras variantes del mismo proyecto no puede completarse porque la informacion proporcionada no incluye sus tasas de exito. No se identifican modelos comparables fuera del ecosistema Mulligan.

## Limitaciones y advertencias

- Dominio muy restringido: solo opera en la tarea `sim-square-broad`; no es un modelo general y no debe presentarse como tal.
- Sin datos de sesgo: no se documentan sesgos conocidos, pero al entrenarse con teleoperacion humana y rollouts de politica, puede heredar sesgos de la distribucion de demostraciones.
- Riesgo de sobreajuste a la rejilla de evaluacion: los resultados se miden sobre estados iniciales retenidos, pero la rejilla es finita (N = 32) y la generalizacion fuera de ella no esta cuantificada.
- Licencia MIT: permite uso comercial, pero el autor advierte de que los ficheros `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza.
- Sin garantias de rendimiento en produccion: la tasa de exito ronda el 52 %, insuficiente para despliegues reales sin supervision o mecanismos de recuperacion.
- Reproducibilidad dependiente del codigo externo: las configuraciones de ejecucion viven en el repositorio de Mulligan, no en el propio repositorio del modelo.
- Sin soporte linguistico, de vision ni de tool calling: cualquier caso de uso conversacional o multimodal queda fuera de su alcance.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r01-auto-iql-success-bc-n32-divl
- Checkpoint padre (IDQL): https://huggingface.co/mulligan/sim-square-broad-r01-auto-iql-success-bc-n32-idql
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Dataset de teleoperacion: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline
- Dataset de rollouts de politica: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-auto-iql-n32-policy-rollouts
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organizacion en Hugging Face: https://huggingface.co/mulligan
