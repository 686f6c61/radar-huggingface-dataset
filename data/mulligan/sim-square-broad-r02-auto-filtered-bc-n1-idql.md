# mulligan/sim-square-broad-r02-auto-filtered-bc-n1-idql

## Resumen

`mulligan/sim-square-broad-r02-auto-filtered-bc-n1-idql` es un agente de control robótico basado en estado (state-based) publicado por el autor `mulligan` dentro de la campaña experimental Mulligan. Implementa IDQL (Implicit Q-Learning con actor de difusión): un actor de difusión entrenado por imitación filtrada automáticamente, acompañado de un crítico escalar IQL que permite seleccionar entre las muestras del actor. El modelo resuelve la tarea de simulación `sim-square-broad`, un entorno de manipulación robótica (clasificado en el pipeline `robotics` de Hugging Face).

El repositorio contiene cinco checkpoints, uno por semilla (seed 1 a 5), entrenados hasta el paso 250001, junto con ficheros `stats.json` de normalización. Ocupa 1,4 GB en total. Su relevancia radica en que forma parte de un comparador de aprendizaje por imitación iterativo reproducible: los datos de entrenamiento provienen de una línea base de teleoperación y de rollouts generados y filtrados automáticamente, lo que permite estudiar la mejora iterativa de políticas sin anotación humana adicional.

No es un modelo de lenguaje: no procesa texto ni imágenes, sino observaciones de estado del simulador y produce acciones de control. Por tanto, las filas de la tabla de especificaciones relativas a parámetros, contexto o idiomas no aplican y se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Actor de difusión + crítico escalar IQL (IDQL), activo basado en estado |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control por paso, sin ventana de contexto) |
| Tipos de cuantización | no disponible (checkpoint PyTorch `policy.pt` en precisión de entrenamiento) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`, pickle) + `stats.json` |

## Arquitectura y entrenamiento

El agente sigue el esquema IDQL: un actor generativo de difusión que modela la distribución de acciones y un crítico escalar derivado de IQL (Implicit Q-Learning) que puntúa las muestras candidatas del actor para seleccionar la acción final. Al tratarse de un modelo state-based, la entrada es el vector de estado del entorno `sim-square-broad` (no observaciones visuales) y la salida es la acción de control. El checkpoint se serializa como `policy.pt` y requiere los normalizadores de `stats.json` para preprocesar entradas y desnormalizar salidas.

El brazo de entrenamiento es `auto-filtered-bc-n1`, dentro del comparador `iterative-IL comparator` de la campaña Mulligan. Los datos de entrenamiento combinan tres conjuntos: la línea base de teleoperación (`sim-square-broad-c00-teleop-baseline`), rollouts de una política compartida entrenada por BC (`sim-square-broad-c01-auto-bc-n1-shared-policy-rollouts`) y rollouts de política filtrados automáticamente (`sim-square-broad-c02-auto-filtered-bc-n1-policy-rollouts`). Se entrenó hasta el paso 250001 en cinco semillas independientes (1 a 5). Las recetas de reentrenamiento y las configuraciones de cada semilla están en el repositorio de código de Mulligan (`release/run-configs/...__seed-N.json`). No se informa del número de transiciones, la composición exacta del dataset ni de si hubo etapas de RL adicionales más allá del crítico IQL.

## Capacidades

- Generación de políticas de control robótico continuo a partir de observaciones de estado en el simulador `sim-square-broad`.
- Actor generativo por difusión: muestrea múltiples acciones candidatas y emplea el crítico IQL para seleccionarlas.
- Aprendizaje por imitación iterativo: la política puede generar nuevos rollouts que se filtran automáticamente para reentrenar (cadena c00 → c01 → c02 → c03).
- Evaluación reproducible: incluye cinco semillas con resultados por rollout en el dataset `sim-square-broad-r00-r03-eval`.
- No dispone de capacidades de texto, visión, audio, tool calling, agentes conversacionales ni multilingüismo.

## Casos de uso

- Investigación en aprendizaje por imitación iterativo: el checkpoint sirve como punto de comparación controlado (brazo `auto-filtered-bc-n1`) frente a otras variantes de la campaña Mulligan en la tarea `sim-square-broad`.
- Reentrenamiento reproducible de políticas: las configuraciones de las cinco semillas en `release/run-configs` permiten repetir exactamente cada experimento desde el repositorio de código.
- Generación de datos sintéticos de manipulación: la política puede ejecutarse en el simulador para producir rollouts que alimenten el siguiente ciclo de filtrado automático (c03).
- Estudio de varianza entre semillas: al disponer de cinco seeds con 30000 rollouts de evaluación cada una, es adecuado para analizar la estabilidad del algoritmo IDQL.
- Línea base de referencia para nuevas políticas: su tasa de éxito media en evaluación (aproximadamente 51,8 %, ver benchmarks) permite contextualizar mejoras de métodos posteriores en la misma tarea.
- Integración en pipelines de simulación masiva: al ser un checkpoint PyTorch ligero y sin dependencias de modelos lingüísticos, puede desplegarse en clústeres de evaluación paralela en CPU o GPU para barrer rejillas de estados iniciales.

## Benchmarks y rendimiento

Los únicos datos publicados son los resultados de evaluación sobre la rejilla de estados iniciales *held-out* del dataset `sim-square-broad-r00-r03-eval`:

| Semilla | Rollouts (N) | Éxitos | Tasa de éxito |
|---|---|---|---|
| seed-1 | 30000 | 14389 | 47,96 % |
| seed-2 | 30000 | 15515 | 51,72 % |
| seed-3 | 30000 | 15705 | 52,35 % |
| seed-4 | 30000 | 15687 | 52,29 % |
| seed-5 | 30000 | 16084 | 53,61 % |

La media de éxito entre semillas se sitúa en torno al 51,6 %, con un rango de 47,96 % a 53,61 %, lo que muestra una variabilidad moderada entre ejecuciones. No se han publicado resultados de benchmarks adicionales (ni comparativas numéricas con otras variantes) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 1,4 GB, es decir, aproximadamente 280 MB por checkpoint; el modelo cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090) e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; una RTX 4090 o A100 resulta útil únicamente si se ejecutan simulaciones en paralelo a gran escala. Para inferencia puntual, CPU es suficiente.
- Opciones de despliegue: el checkpoint es un `policy.pt` de PyTorch con un `stats.json` asociado; debe cargarse con las recetas del repositorio de código de Mulligan (`github.com/ankile/mulligan`). No hay integración publicada con vLLM, llama.cpp, Ollama o TGI, pues no es un modelo de lenguaje.
- Latencia y throughput: no disponibles. Al tratarse de un modelo de difusión por paso de control, la latencia depende del número de pasos de denoising y del hardware; no se aportan mediciones.

## Comparativa con modelos similares

No se han publicado comparativas numéricas con otros métodos en la información disponible. Las alternativas dentro de la propia campaña Mulligan (otros brazos y rondas del comparador de IL iterativo) no se detallan en el repositorio del modelo.

| Modelo | Tarea | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mulligan/sim-square-broad-r02-auto-filtered-bc-n1-idql | sim-square-broad | IDQL (difusión + IQL) | no aplica | MIT | abierto en Hugging Face |
| Otros brazos de la campaña Mulligan | sim-square-broad | no disponible | no aplica | MIT | datasets y evaluaciones en `huggingface.co/mulligan` |
| Alternativas externas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos: al ser un modelo de robótica entrenado en un simulador concreto (`sim-square-broad`), su comportamiento está condicionado a la distribución de datos de teleoperación y rollouts de esa tarea; puede presentar sesgo hacia las trayectorias de la línea base.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero el actor de difusión puede generar acciones fuera de rango; es imprescindible aplicar los normalizadores de `stats.json` y limitar las acciones al espacio válido del entorno.
- Limitaciones de contexto e idioma: no aplica; el modelo no procesa texto ni idiomas y carece de memoria de conversación.
- Licencia: MIT, permite uso comercial y modificaciones conservando el aviso de copyright. Los datasets asociados tienen sus propias condiciones, no indicadas en la información disponible.
- Seguridad: la model card advierte de que los ficheros `.pt` son pickle de PyTorch y deben cargarse únicamente en entornos confiables. Verifique los hashes SHA-256 registrados en `release.json` antes de cargarlos.
- Producción: es un checkpoint de investigación en simulación, no un controlador validado para entornos reales. La tasa de éxito media tras evaluación (~51,6 %) implica que aproximadamente un 48 % de los rollouts no alcanzan el objetivo, por lo que no es adecuado para aplicaciones críticas sin un supervisor o planificador de respaldo.
- Variabilidad entre semillas: el rango de éxito (47,96–53,61 %) indica que los resultados deben reportarse siempre con múltiples semillas; una única ejecución puede inducir a conclusiones erróneas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r02-auto-filtered-bc-n1-idql
- Paper Mulligan (arXiv:2610.05882): https://arxiv.org/abs/2610.05882
- Repositorio de código: https://github.com/ankile/mulligan
- Sitio del proyecto: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización de datasets: https://huggingface.co/mulligan
- Dataset de evaluación `sim-square-broad-r00-r03-eval`: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Dataset `sim-square-broad-c00-teleop-baseline`: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline
- Dataset `sim-square-broad-c01-auto-bc-n1-shared-policy-rollouts`: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-auto-bc-n1-shared-policy-rollouts
- Dataset `sim-square-broad-c02-auto-filtered-bc-n1-policy-rollouts`: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-auto-filtered-bc-n1-policy-rollouts
- Dataset `sim-square-broad-c03-auto-filtered-bc-n1-policy-rollouts`: https://huggingface.co/datasets/mulligan/sim-square-broad-c03-auto-filtered-bc-n1-policy-rollouts
