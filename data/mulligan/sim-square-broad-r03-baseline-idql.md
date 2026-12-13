# mulligan/sim-square-broad-r03-baseline-idql

## Resumen

`sim-square-broad-r03-baseline-idql` es un agente de control robótico basado en estado, entrenado con el algoritmo IDQL (Implicit Q-Learning con actor de difusión) por el autor `mulligan` dentro del proyecto Mulligan. No es un modelo de lenguaje: es una política de aprendizaje por refuerzo offline que resuelve la tarea de manipulación simulada `sim-square-broad`, presumiblemente una variante de la tarea de inserción de un cuadrado (square) con un brazo robótico en un entorno de simulación. El repositorio contiene cinco checkpoints, uno por semilla (1 a 5), más los ficheros de normalización `stats.json`.

La relevancia del modelo es metodológica: forma parte de una campaña de ablación (el "arm" es `baseline`, con celda `square_broad_r3_baseline_uniform_no_cf_human_only`) que compara variantes de entrenamiento bajo un protocolo uniforme, sin *counterfactuals* y con datos exclusivamente humanos. Cada checkpoint se entrenó hasta el paso 250001 y se evaluó sobre una rejilla de estados iniciales no vista, con 30000 rollouts por semilla.

El tamaño del repositorio (1,4 GB) corresponde a los cinco checkpoints PyTorch más los normalizadores. La licencia es MIT y los datos de entrenamiento están publicados como datasets independientes en la organización `mulligan` de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Actor de difusión con crítico IQL escalar (IDQL, *Implicit Q-Learning*) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control por estado, sin ventana de contexto textual) |
| Tipos de cuantización | no disponible (checkpoints PyTorch `policy.pt` en coma flotante; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`) más normalizadores `stats.json`; un directorio por semilla |

## Arquitectura y entrenamiento

IDQL combina dos componentes: un crítico Q entrenado con IQL, que aprende una función de valor sin consultar acciones fuera del dataset mediante *expectile regression*, y un actor de difusión que modela la distribución de acciones condicionada al estado. En inferencia, el actor genera un conjunto de candidatos por difusión y el crítico selecciona el de mayor valor esperado. El modelo es *state-based*: consume observaciones del estado del simulador, no imágenes, por lo que no incorpora un codificador visual.

El entrenamiento usa siete datasets de la campaña: una base de teleoperación (`c00-teleop-baseline`) y, para las rondas c01, c02 y c03, pares de rollouts de la política base y datos DAgger. La celda de campaña indica muestreo uniforme, sin *counterfactuals* y con datos solo humanos. Se entrenaron cinco semillas hasta el paso 250001. Los ficheros de configuración de cada ejecución están en el repositorio de código de Mulligan, que permite reproducir cada checkpoint. No se documentan en la información disponible el número de transiciones, la composición exacta del dataset ni detalles del proceso de difusión (número de pasos, arquitectura de la red).

## Capacidades

- Control robótico por estado para la tarea `sim-square-broad` en simulación.
- Generación de acciones multimodales mediante el actor de difusión, lo que permite representar distribuciones de comportamiento heterogéneas.
- Selección de acciones guiada por valor: el crítico IQL filtra los candidatos del actor.
- Entrenamiento offline puro: no requiere interacción con el entorno durante el aprendizaje.
- Aprendizaje a partir de datos mixtos de teleoperación, rollouts de política y DAgger.
- Cinco semillas independientes para estimar varianza de rendimiento.
- No soporta *tool calling*, agentes multi-paso, visión, audio ni capacidades multilingües.

## Casos de uso

- Evaluación comparativa de algoritmos offline: el checkpoint sirve como referencia *baseline* frente a otras variantes de la misma campaña (por ejemplo, con *counterfactuals* o con datos sintéticos), manteniendo constantes tarea, presupuesto de entrenamiento y protocolo de evaluación.
- Investigación en aprendizaje por imitación con DAgger: el modelo permite estudiar cómo los datos de corrección humana de las rondas c01-c03 afectan a la política final, comparando las cinco semillas.
- Prototipado de políticas de manipulación en simulación: útil para probar pipelines de evaluación sobre una rejilla de estados iniciales antes de trasladar el enfoque a un entorno real.
- Reproducción de experimentos: los run-configs publicados permiten reentrenar cada semilla y verificar los resultados de éxito reportados.
- Estudio de la varianza entre semillas: con 30000 rollouts por semilla, el conjunto permite analizar la estabilidad del entrenamiento IDQL en una tarea de contacto.
- Docencia y formación: ejemplo completo de un agente IDQL con datos, configuraciones y métricas de evaluación publicados bajo licencia permisiva.
- Línea base para *fine-tuning* o *offline-to-online*: el checkpoint puede inicializar experimentos posteriores de ajuste con datos adicionales.

## Benchmarks y rendimiento

Evaluación sobre rejilla de estados iniciales no vista, 30000 rollouts por semilla:

| Semilla | Éxitos / rollouts | Tasa de éxito |
|---|---|---|
| seed-1 | 24887/30000 | 82,96 % |
| seed-2 | 24082/30000 | 80,27 % |
| seed-3 | 23481/30000 | 78,27 % |
| seed-4 | 21658/30000 | 72,19 % |
| seed-5 | 23580/30000 | 78,60 % |

La media aritmética de las cinco semillas es del 78,46 %, con un rango de 72,19 % a 82,96 % (desviación aproximada de 4 puntos porcentuales). No se han publicado resultados de benchmarks comparativos con otros algoritmos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el tamaño del repositorio (1,4 GB para cinco checkpoints) sugiere que cada checkpoint ocupa unos cientos de MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con 8 GB o más.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; para entrenamiento reentrenar cinco semillas conviene una GPU de gama media-alta (RTX 3090/4090, A100) por el coste de los 250001 pasos.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060 12 GB o superiores.
- Opciones de despliegue: carga directa con PyTorch (`policy.pt` más `stats.json`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de robótica.
- Latencia y throughput: no disponibles. La inferencia con actor de difusión implica varios pasos de denoising por acción, lo que añade coste frente a políticas deterministas, pero no se reportan cifras.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye resultados de otros algoritmos (por ejemplo, BC, CQL o IQL puro) sobre la misma tarea, ni modelos de otras campañas de Mulligan con métricas directamente comparables. La comparación válida sería contra las demás variantes de la campaña R3, cuyas evaluaciones se publican en el mismo dataset `sim-square-broad-r00-r03-eval`.

## Limitaciones y advertencias

- Modelo específico de una única tarea (`sim-square-broad`) y de un único entorno simulado; no es generalizable a otras tareas sin reentrenamiento.
- Requiere observaciones de estado del simulador; no procesa imágenes ni texto.
- Varianza notable entre semillas (72-83 % de éxito), lo que desaconseja usar una sola semilla como referencia.
- Los `.pt` son pickles de PyTorch: deben cargarse solo en entornos de confianza, como advierte la propia model card.
- No se documentan sesgos de datos, composición del dataset ni número de transiciones, lo que limita el análisis de riesgos.
- Licencia MIT: permite uso comercial, pero el modelo se distribuye sin garantías y no se ha validado en hardware real.
- Sin datos de benchmarks frente a alternativas, no es posible afirmar superioridad frente a otros algoritmos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r03-baseline-idql
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización de datasets: https://huggingface.co/mulligan
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Dataset de teleoperación base: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline
- Rollouts de política base c01: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-baseline-policy-rollouts
- DAgger c01: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-baseline
- Rollouts de política base c02: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-baseline-policy-rollouts
- DAgger c02: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-dagger-baseline
- Rollouts de política base c03: https://huggingface.co/datasets/mulligan/sim-square-broad-c03-baseline-policy-rollouts
- DAgger c03: https://huggingface.co/datasets/mulligan/sim-square-broad-c03-dagger-baseline
