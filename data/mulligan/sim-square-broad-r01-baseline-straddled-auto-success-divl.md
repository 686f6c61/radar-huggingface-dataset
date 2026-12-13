# mulligan/sim-square-broad-r01-baseline-straddled-auto-success-divl

## Resumen

`sim-square-broad-r01-baseline-straddled-auto-success-divl` es un agente de control para robótica basado en estado (no en visión), publicado por el autor `mulligan` dentro del proyecto Mulligan, una infraestructura de evaluación y entrenamiento de políticas para tareas de manipulación simulada. El modelo resuelve la tarea `sim-square-broad` y se distribuye como un conjunto de cinco checkpoints (uno por semilla), cada uno compuesto por un actor de difusión congelado y un crítico DIVL de tipo distribucional, almacenados en `policy.pt` y `stats.json`.

La relevancia de esta ficha es acotada: no se trata de un modelo de lenguaje ni de un modelo fundacional multimodal, sino de un artefacto de investigación en aprendizaje por refuerzo para robótica, con 0 descargas y 0 likes en el momento de la consulta. Su interés es principalmente metodológico, ya que documenta una receta concreta (DAgger más crítico distribucional) y publica resultados de evaluación por semilla sobre una rejilla de estados iniciales retenidos.

El repositorio ocupa 1,4 GB e incluye cinco carpetas de semilla con sus configuraciones de ejecución referenciadas. La licencia es MIT, lo que permite reutilización comercial, aunque la naturaleza del artefacto (pesos PyTorch serializados con pickle) exige precauciones de seguridad al cargarlos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente actor-crítico; actor de difusión congelado y crítico DIVL distribucional (política de control robótico basada en estado) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; el agente consume observaciones de estado, no secuencias de texto) |
| Tipos de cuantizacion | no disponible (pesos PyTorch en precisión original; no se documentan variantes GGUF, AWQ ni similares) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`policy.pt`) más `stats.json` por semilla; metadatos de integridad en `release.json` (SHA-256 por fichero) |

## Arquitectura y entrenamiento

El agente combina dos componentes. Por un lado, un actor de difusión congelado heredado del checkpoint `sim-square-broad-r01-baseline-straddled-auto-success-idql`, que genera las acciones a partir del estado observado. Por otro, un crítico DIVL (aprendizaje de valores implícitos de tipo distribucional) que se entrena sobre ese actor fijo. La configuración de la campaña es `square_broad_r1_baseline_uniform_no_cf_straddled_auto_success`, correspondiente a la ronda R1 del proyecto.

El entrenamiento parte de tres conjuntos de datos: teleoperación base (`sim-square-broad-c00-teleop-baseline`), rollouts de la política base (`sim-square-broad-c01-baseline-policy-rollouts`) y datos de DAgger sobre la política base (`sim-square-broad-c01-dagger-baseline`). Se publican cinco semillas independientes (1 a 5), cada una entrenada hasta el paso 250001, lo que permite estimar la varianza entre ejecuciones. No se especifica en la información disponible el número total de transiciones, la composición exacta del dataset ni detalles del bucle de optimización del crítico.

## Capacidades

- Control de política para la tarea simulada `sim-square-broad`, con observaciones basadas en estado (no en píxeles).
- Generación de acciones mediante un actor de difusión, adecuado para distribuciones de acción multimodales.
- Estimación de valor mediante un crítico DIVL distribucional, que modela la distribución del retorno en lugar de solo su media.
- Evaluación reproducible por semilla: cinco checkpoints independientes con resultados separados.
- Integración con el ecosistema Mulligan (Policy Arena y datasets de evaluación en la organización `mulligan`).
- No soporta tool calling, function calling, razonamiento multi-paso en lenguaje natural, visión ni audio.

## Casos de uso

- Reproducción de experimentos de RL en robótica: cargar cada carpeta de semilla y ejecutar la política sobre la rejilla de estados iniciales retenidos para replicar las tasas de éxito publicadas (entre 18212/30000 y 18857/30000 según semilla).
- Línea base para comparación de críticos: al mantener el actor congelado y variar solo el crítico (frente al checkpoint IDQL del que hereda), sirve para aislar el efecto del componente DIVL en estudios ablativos.
- Estudio de varianza entre semillas: los cinco checkpoints permiten cuantificar la dispersión de resultados (unas 645 victorias de diferencia entre el mejor y el peor caso sobre 30000 rollouts) antes de fijar una política para producción.
- Generación de datos de DAgger: la política puede desplegarse en el simulador para producir nuevos rollouts etiquetados que alimenten iteraciones posteriores del pipeline.
- Investigación sobre aprendizaje por imitación más refuerzo: útil para quienes estudian la combinación de teleoperación, rollouts de política y DAgger en tareas de manipulación cuadrada.
- Docencia y formación en RL aplicado: el tamaño manejable del repositorio (1,4 GB) y la licencia MIT facilitan su uso en cursos y talleres de políticas robóticas.
- Evaluación comparativa en Policy Arena: publicar o contrastar resultados frente a otros brazos de la misma campaña usando el dataset de evaluación enlazado.

## Benchmarks y rendimiento

Los únicos datos publicados son las evaluaciones sobre la rejilla de estados iniciales retenidos del dataset `sim-square-broad-r00-r03-eval`, con N=32 por semilla y 30000 rollouts por semilla.

| Semilla | Rollouts | Éxitos | Tasa de éxito |
|---|---|---|---|
| seed-1 | 30000 | 18667 | 62,22 % |
| seed-2 | 30000 | 18358 | 61,19 % |
| seed-3 | 30000 | 18607 | 62,02 % |
| seed-4 | 30000 | 18212 | 60,71 % |
| seed-5 | 30000 | 18857 | 62,86 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de lenguaje, ya que no es un modelo de lenguaje. Tampoco se ofrecen comparaciones numéricas con el checkpoint IDQL del que hereda el actor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio completo pesa 1,4 GB para cinco semillas, por lo que cada checkpoint individual es sustancialmente menor y cabe con holgura en GPUs de consumo.
- GPU recomendadas: no se especifican; por el tamaño del artefacto, cualquier GPU con suficiente memoria para cargar un `policy.pt` individual debería bastar, incluidas RTX 3060/4060 en adelante.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del repositorio, aunque no se documenta el tamaño exacto por checkpoint.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` sobre `policy.pt`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto. El despliegue real requiere el simulador de la tarea `sim-square-broad` y el código de Mulligan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Semillas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sim-square-broad-r01-baseline-straddled-auto-success-divl (este) | Actor de difusión congelado + crítico DIVL | sim-square-broad | 5 | MIT | Hugging Face, 0 descargas |
| sim-square-broad-r01-baseline-straddled-auto-success-idql | Actor de difusión (origen del actor congelado) | sim-square-broad | no disponible | MIT (según repositorio del autor) | Hugging Face |
| Otros brazos de la campaña `square_broad_r1_baseline_uniform_no_cf_straddled_auto_success` | Variantes de crítico o configuración | sim-square-broad | no disponible | MIT (según repositorio del autor) | Hugging Face, organización `mulligan` |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparación numérica queda como no disponible.

## Limitaciones y advertencias

- Ámbito muy restringido: solo resuelve la tarea simulada `sim-square-broad`; no es un modelo general ni transferible sin reentrenamiento.
- Tasa de éxito moderada: en torno al 61-63 % sobre la rejilla de evaluación, con aproximadamente un 37-39 % de fallos, insuficiente para despliegues reales sin supervisión.
- Dependencia de un actor congelado: el rendimiento está acotado por el actor IDQL heredado; el crítico DIVL no mejora la política por sí mismo.
- Entrada basada en estado: no procesa imágenes ni texto, lo que limita su aplicación a entornos donde el estado completo esté disponible.
- Riesgo de seguridad al cargar pesos: los ficheros `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza, tal como advierte el autor.
- Sin datos de sesgo, alucinación o multilingüismo aplicables, al no ser un modelo de lenguaje.
- Licencia MIT: permite uso comercial, pero no se documentan garantías, soporte ni mantenimiento del artefacto.
- Repositorio con 0 descargas y 0 likes: sin validación externa de la comunidad en el momento de la consulta.
- No se documentan requisitos de versión de PyTorch ni dependencias exactas del simulador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r01-baseline-straddled-auto-success-divl
- Checkpoint IDQL del que procede el actor: https://huggingface.co/mulligan/sim-square-broad-r01-baseline-straddled-auto-success-idql
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Dataset de teleoperación base: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline
- Dataset de rollouts de la política base: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-baseline-policy-rollouts
- Dataset de DAgger: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-baseline
- Organización en Hugging Face: https://huggingface.co/mulligan
- Proyecto Mulligan: https://mulligan.page
- Policy Arena: https://arena.mulligan.page
