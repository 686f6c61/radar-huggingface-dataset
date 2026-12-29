# mulligan/sim-square-narrow-r01-auto-filtered-bc-n1-idql

## Resumen

`sim-square-narrow-r01-auto-filtered-bc-n1-idql` es un agente de aprendizaje por refuerzo offline basado en estado publicado por el proyecto Mulligan, asociado al articulo arXiv:2610.05882. Implementa IDQL (Implicit Q-Learning con actor de difusion) sobre la tarea simulada `sim-square-narrow`, dentro de una campana de comparacion denominada `iterative-IL comparator` (comparador de imitacion iterativa). El agente combina un actor de difusion con un critico IQL escalar, y se distribuye como checkpoint de PyTorch (`policy.pt`) mas ficheros de normalizacion (`stats.json`).

El repositorio pesa 1,4 GB e incluye cinco carpetas (`seed-1` a `seed-5`), una por semilla de entrenamiento, todas con el paso de entrenamiento 150001. El modelo se ha entrenado sobre dos datasets: una linea base de teleoperacion (`sim-square-narrow-c00-teleop-baseline`) y rollouts de politica compartida generados automaticamente (`sim-square-narrow-c01-auto-bc-n1-shared-policy-rollouts`).

Es relevante ahora porque forma parte de una campana reproducible de comparacion dentro del proyecto Mulligan, con evaluaciones publicas en Policy Arena y configuraciones de ejecucion versionadas en el repositorio de codigo, lo que permite retrainar cada checkpoint. Sin embargo, la informacion disponible en la model card es escasa en cuanto a hiperparametros, arquitectura del actor de difusion y detalles del entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion con critico IQL escalar (IDQL, agente de RL offline basado en estado) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (agente de control continuo basado en observaciones de estado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, no linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`, pickle) y `stats.json` para normalizadores |

Datos adicionales del repositorio:

| Campo | Valor |
|---|---|
| Tarea | `sim-square-narrow` |
| Ronda del modelo | R1 |
| Brazo de la campana | `auto-filtered-bc-n1` |
| Celda de campana | `iterative-IL comparator` |
| Semillas | 1, 2, 3, 4, 5 |
| Paso de entrenamiento | 150001 |
| Tamano del repo | 1,4 GB |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-09-29 |
| Ultima actualizacion | 2026-12-25 |

## Arquitectura y entrenamiento

El modelo sigue el esquema IDQL: un actor generativo parametrizado como modelo de difusion que produce acciones condicionadas por el estado, y un critico Q estimado con Implicit Q-Learning (IQL) que actua como funcion de valor escalar. El agente opera sobre el espacio de estados del entorno simulado `sim-square-narrow` y se entrena con datos offline procedentes de dos fuentes: una linea base de teleoperacion (`sim-square-narrow-c00-teleop-baseline`) y rollouts generados por una politica compartida entrenada por imitacion automatica (`sim-square-narrow-c01-auto-bc-n1-shared-policy-rollouts`), un esquema de imitacion iterativa con filtrado automatico de datos.

La model card indica que 150001 pasos de entrenamiento corresponden a cada semilla y que las configuraciones de ejecucion estan versionadas en el repositorio de codigo (`release/run-configs/sim-square-narrow-r01-auto-filtered-bc-n1-idql__seed-{1..5}.json`), que incluye recetas para retrainar cada checkpoint. No se detallan en la informacion disponible el numero de tokens o transiciones, la composicion exacta de los datos, el proceso de etiquetado ni los hiperparametros del actor de difusion ni del critico. Tampoco consta el uso de RLHF o DPO, que no aplican a este dominio de control.

## Capacidades

- Control de política continua basado en estado para la tarea robótica simulada `sim-square-narrow`.
- Generación de acciones mediante un actor de difusión condicionado por estado.
- Estimación implícita de valor y filtrado de datos de imitación (IDQL + IQL).
- Entrenamiento offline a partir de teleoperación más rollouts de política (iterative IL).
- Evaluación reproducible mediante una rejilla de estados iniciales held-out y datos de resultados por rollout.
- Cinco checkpoints independientes por semilla para estimar la varianza entre ejecuciones.
- Soporte de tool calling / function calling: no disponible (no aplica).
- Capacidades multilingües: no disponible.
- Modo thinking o razonamiento explícito: no disponible (no aplica).

## Casos de uso

- Investigación en RL offline para manipulación robótica: el checkpoint sirve como referencia reproducible en la campana comparativa del proyecto Mulligan, permitiendo evaluar el efecto de filtrado automático de datos de imitación frente a otras celdas.
- Reproducción de experimentos: las configuraciones versionadas en el repositorio permiten retrainar cada semilla y comparar contra los resultados publicados en Policy Arena (5620 a 6037 éxitos sobre 8000 episodios según semilla).
- Benchmark de métodos de imitación iterativa: al estar etiquetado como `iterative-IL comparator`, se puede usar como línea base contra métodos de RL offline más recientes dentro de la misma tarea.
- Evaluación de robustez entre semillas: las cinco semillas permiten estudiar la variabilidad de la política entrenada (rango de éxito de 70,25 % a 75,46 % en la evaluación held-out).
- Punto de partida para adaptación a otras tareas: los datos de teleoperación y rollouts asociados sirven como plantilla para aplicar IDQL a tareas robóticas simuladas similares.
- Análisis de datasets de política: los datasets vinculados (teleoperación, rollouts de política filtrados y datos de evaluación) pueden reutilizarse para entrenar otros métodos o para estudios comparativos.

## Benchmarks y rendimiento

La model card proporciona resultados de evaluación en rejilla de estados iniciales held-out sobre el dataset `sim-square-narrow-r00-r03-eval`:

| Semilla | N | Éxitos | Tasa de éxito |
|---|---|---|---|
| seed-1 | 1 | 5620 / 8000 | 70,25 % |
| seed-2 | 1 | 5732 / 8000 | 71,65 % |
| seed-3 | 1 | 5843 / 8000 | 73,04 % |
| seed-4 | 1 | 5961 / 8000 | 74,51 % |
| seed-5 | 1 | 6037 / 8000 | 75,46 % |

Media aproximada entre semillas: 74,18 % de éxito (rango 70,25 %–75,46 %). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el repositorio completo pesa 1,4 GB, pero no se especifica el tamaño de cada checkpoint ni los requisitos de inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible (no confirmado en la model card).
- Opciones de despliegue: carga directa de `policy.pt` y `stats.json` con PyTorch en un entorno de confianza; no se mencionan frameworks de serving (vLLM, TGI, llama.cpp, Ollama) porque no aplican a este tipo de agente.
- Latencia y throughput: no disponibles.
- Requisito de seguridad: los ficheros `.pt` son pickles de PyTorch y la model card advierte de cargarlos solo en un entorno de confianza. Las huellas SHA-256 de cada fichero están registradas en `release.json`.

## Comparativa con modelos similares

En la información proporcionada no se incluyen modelos directamente comparables de la misma tarea con sus especificaciones. La única referencia comparativa es la estructura experimental del proyecto Mulligan (`iterative-IL comparator`), que incluye otras celdas y rondas no descritas aquí. Tabla orientativa:

| Modelo | Arquitectura | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `sim-square-narrow-r01-auto-filtered-bc-n1-idql` | IDQL (difusión + IQL) | no disponible | no aplica | 70,25 %–75,46 % éxito en `sim-square-narrow` (5 semillas) | MIT | Pública en Hugging Face (0 descargas) |
| Otras celdas de la campana Mulligan | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas IDQL o IQL públicas | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Específico de una única tarea simulada (`sim-square-narrow`): no hay evidencia de transferencia a entornos reales ni a otras tareas.
- Información incompleta: no constan hiperparámetros, arquitectura del actor de difusión, tamaño de los datos de entrenamiento ni requisitos de hardware.
- Variabilidad entre semillas: la tasa de éxito varía entre el 70,25 % y el 75,46 %, por lo que conviene reportar el rango y no solo la mejor semilla.
- Licencia MIT: permite uso comercial, pero debe incluirse el aviso de copyright correspondiente.
- Riesgo de carga insegura: los `.pt` son pickles de PyTorch y la model card recomienda cargarlos solo en un entorno de confianza.
- Riesgo de alucinación: no aplica como modelo lingüístico, pero sí existe el riesgo de que la política produzca acciones inválidas en estados fuera de la distribución de entrenamiento.
- Cero descargas y cero likes registrados: el ecosistema de uso verificado es mínimo.
- Entrenamiento offline: la calidad está acotada por la cobertura de los datasets de teleoperación y rollouts utilizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r01-auto-filtered-bc-n1-idql
- Articulo en arXiv: https://arxiv.org/abs/2610.05882
- Codigo del proyecto: https://github.com/ankile/mulligan
- Sitio del proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organizacion en Hugging Face: https://huggingface.co/mulligan
- Dataset `sim-square-narrow-c00-teleop-baseline`: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Dataset `sim-square-narrow-c01-auto-bc-n1-shared-policy-rollouts`: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-auto-bc-n1-shared-policy-rollouts
- Dataset `sim-square-narrow-c02-auto-filtered-bc-n1-policy-rollouts`: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-auto-filtered-bc-n1-policy-rollouts
- Dataset de evaluación `sim-square-narrow-r00-r03-eval`: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
