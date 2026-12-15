# mulligan/sim-square-narrow-r03-auto-plain-il-n1-idql

## Resumen

`mulligan/sim-square-narrow-r03-auto-plain-il-n1-idql` es un agente de control robótico basado en IDQL (Implicit Q-Learning con actor de difusión) desarrollado dentro del proyecto Mulligan, un banco de pruebas y comparativa de políticas para tareas de manipulación simulada. El modelo resuelve la tarea `sim-square-narrow` mediante una política state-based: recibe el estado del entorno y genera acciones, combinando un actor de difusión con un crítico IQL escalar. No es un modelo de lenguaje ni un modelo fundacional multimodal, sino un checkpoint de política entrenado específicamente para una tarea de robótica.

El repositorio contiene cinco checkpoints, uno por semilla (seeds 1 a 5), todos en el paso de entrenamiento 150001, junto con ficheros `stats.json` de normalización. El tamaño total del repo es de 1,4 GB. Su relevancia es metodológica: forma parte de la celda `iterative-IL comparator` de la campaña R3 de Mulligan, lo que permite comparar aprendizaje por imitación iterativo frente a otras alternativas bajo condiciones controladas y con evaluaciones en una rejilla de estados iniciales held-out de 8000 episodios por semilla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusión con crítico IQL escalar (IDQL, state-based) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch `policy.pt`; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch checkpoint (`policy.pt`) y normalizadores `stats.json` |

## Arquitectura y entrenamiento

El modelo implementa IDQL: un actor de difusión que modela la distribución de acciones y un crítico Q escalar entrenado con Implicit Q-Learning. La inferencia es state-based, es decir, opera sobre observaciones de estado del simulador en lugar de imágenes. Cada checkpoint se acompaña de `stats.json` con los normalizadores de observaciones y acciones. El entrenamiento se detiene en el paso 150001 y se replica para cinco semillas independientes (seed-1 a seed-5), lo que permite medir la varianza entre ejecuciones.

Los datos de entrenamiento provienen de cuatro datasets del proyecto Mulligan: `sim-square-narrow-c00-teleop-baseline` (teleoperación base), `sim-square-narrow-c01-auto-bc-n1-shared-policy-rollouts` (rollouts de una política BC compartida) y `sim-square-narrow-c02-auto-plain-il-n1-policy-rollouts` y `sim-square-narrow-c03-auto-plain-il-n1-policy-rollouts` (rollouts de políticas de imitación iterativa). El número exacto de transiciones, la composición porcentual del dataset y los detalles de optimización (learning rate, tamaño de batch, número de pasos de difusión) no están disponibles en la información proporcionada; las configuraciones de ejecución se referencian como `release/run-configs/...json` en el repositorio de código de Mulligan.

## Capacidades

- Control robótico state-based para la tarea `sim-square-narrow` en simulación.
- Generación de acciones mediante muestreo de un actor de difusión condicionado al estado.
- Evaluación de valor mediante crítico Q escalar (IQL), útil para selección de acciones o filtrado offline.
- Entrenamiento offline/iterativo a partir de datasets de rollouts y teleoperación.
- Reproducibilidad por semilla: cinco checkpoints independientes para análisis de varianza.
- No soporta tool calling, agentes de lenguaje, visión, audio ni capacidades multilingües.

## Casos de uso

- Benchmarking de aprendizaje por imitación iterativo: usar los cinco checkpoints como línea base de la celda `iterative-IL comparator` para comparar nuevas recetas de IL frente a IDQL en la misma tarea y rejilla de evaluación.
- Investigación en métodos offline RL: el par actor de difusión + crítico IQL permite estudiar el efecto del crítico en la selección de acciones y en la estabilidad del entrenamiento sin interacción online.
- Evaluación de robustez entre semillas: con cinco seeds y 8000 episodios por seed en la rejilla held-out, se puede cuantificar la varianza de éxito (5056 a 5261 éxitos, es decir, entre el 63,2 % y el 65,8 %) y detectar si una mejora propuesta supera esa dispersión.
- Reproducción de experimentos: los run-configs referenciados en el repo de Mulligan permiten reentrenar cada checkpoint y verificar resultados en un entorno controlado.
- Punto de partida para fine-tuning o destilación: el checkpoint puede servir como inicialización para políticas más ligeras o para entrenamiento con datos adicionales de la misma tarea.
- Análisis de fallos en manipulación simulada: los rollouts de evaluación en `sim-square-narrow-r00-r03-eval` permiten inspeccionar modos de fallo por estado inicial y guiar el diseño de datos correctivos.

## Benchmarks y rendimiento

Evaluación en rejilla held-out de estados iniciales, 8000 episodios por semilla:

| Semilla | Episodios | Éxitos | Tasa de éxito |
|---|---|---|---|
| seed-1 | 8000 | 5056 | 63,20 % |
| seed-2 | 8000 | 5089 | 63,61 % |
| seed-3 | 8000 | 5261 | 65,76 % |
| seed-4 | 8000 | 5196 | 64,95 % |
| seed-5 | 8000 | 5253 | 65,66 % |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparación con otras políticas de la campaña) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repo ocupa 1,4 GB e incluye cinco checkpoints; el tamaño por checkpoint no se detalla, pero una política state-based de este tipo suele caber en GPU de consumo.
- GPU recomendadas: no disponible en la documentación. Por el tipo de modelo (política de control en PyTorch, sin LLM), cualquier GPU NVIDIA con CUDA es suficiente en principio; no se especifican modelos concretos.
- Cabe en GPU de consumo: previsiblemente sí, aunque no se confirma en la información proporcionada.
- Opciones de despliegue: carga directa del checkpoint `policy.pt` en PyTorch; no se documentan servidores de inferencia (vLLM, TGI, Ollama, llama.cpp) porque no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mulligan/sim-square-narrow-r03-auto-plain-il-n1-idql | IDQL (difusión + IQL) | sim-square-narrow | no aplica | MIT | Hugging Face |
| mulligan/sim-square-narrow-c01-auto-bc-n1-shared-policy-rollouts | Política BC (referenciada como dataset) | sim-square-narrow | no aplica | no disponible | Hugging Face (dataset) |
| mulligan/sim-square-narrow-c02-auto-plain-il-n1-policy-rollouts | Política IL iterativa (referenciada como dataset) | sim-square-narrow | no aplica | no disponible | Hugging Face (dataset) |

No se dispone de comparativas numéricas publicadas frente a otras políticas de la campaña en la información proporcionada; la comparación directa debe hacerse consultando Policy Arena y los datasets de evaluación enlazados.

## Limitaciones y advertencias

- Modelo específico de una única tarea (`sim-square-narrow`); no generaliza a otras tareas sin reentrenamiento.
- Política state-based: no procesa imágenes ni texto; requiere acceso al estado del simulador.
- Los ficheros `.pt` son pickles de PyTorch; deben cargarse solo en entornos de confianza, según advierte la propia model card.
- La tasa de éxito ronda el 63-66 %, con una dispersión entre semillas de aproximadamente 2,6 puntos porcentuales; hay margen sustancial de mejora y riesgo de fallo en un tercio de los episodios.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma porque no es un modelo de lenguaje.
- Licencia MIT: permite uso comercial y modificación, pero sin garantías; verificar los términos de los datasets de entrenamiento asociados antes de redistribuir derivados.
- No se publican requisitos de hardware ni latencias; la integración en producción requiere medir el rendimiento en el entorno objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r03-auto-plain-il-n1-idql
- Proyecto Mulligan: https://mulligan.page
- Policy Arena: https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Dataset teleop baseline: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Dataset rollouts BC: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-auto-bc-n1-shared-policy-rollouts
- Dataset rollouts IL c02: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-auto-plain-il-n1-policy-rollouts
- Dataset rollouts IL c03: https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-auto-plain-il-n1-policy-rollouts
