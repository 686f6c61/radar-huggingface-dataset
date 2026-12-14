# mulligan/sim-square-broad-r01-baseline-divl

## Resumen

`sim-square-broad-r01-baseline-divl` es un agente de control robótico basado en estado (state-based), no un modelo de lenguaje. Lo publica el usuario `mulligan` dentro del ecosistema Mulligan, un entorno de experimentación que compara variantes de algoritmos de aprendizaje por refuerzo sobre tareas de manipulación simuladas. Este checkpoint concreto corresponde a la ronda R1, brazo `baseline`, de la tarea `sim-square-broad`, y combina un actor de difusión congelado con un crítico DIVL (Distributional Implicit Value Learning) de tipo distributional.

El modelo resuelve el problema de aprender una política de control que complete la tarea `sim-square-broad` en simulación, partiendo de datos de teleoperación humana y de rollouts de políticas previas, con un paso adicional de DAgger. La relevancia es metodológica: el repo contiene cinco semillas independientes (1 a 5) entrenadas hasta el paso 250001, lo que permite estudiar varianza entre semillas y reproducibilidad de un mismo algoritmo bajo condiciones controladas.

El artefacto distribuido es un fichero `policy.pt` (pickle de PyTorch) junto con `stats.json` de normalización, con un tamaño de repo de 1,4 GB. No hay información sobre arquitectura de red, número de parámetros, ventana de contexto ni idiomas, porque el modelo no opera sobre texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente state-based con actor de difusión congelado (heredado del padre) y crítico DIVL distributional |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | `policy.pt` (pickle de PyTorch) y `stats.json` |
| Tarea | `sim-square-broad` |
| Ronda / brazo | R1 / baseline |
| Celda de campaña | `square_broad_r1_baseline_uniform_no_cf_human_only` |
| Semillas | 1, 2, 3, 4, 5 (una carpeta por semilla) |
| Paso de entrenamiento | 250001 |
| Tamano del repo | 1,4 GB |
| Pipeline declarado | robotics |

## Arquitectura y entrenamiento

El agente mantiene el actor de difusión del modelo padre `sim-square-broad-r01-baseline-idql` congelado y entrena únicamente un crítico DIVL de naturaleza distributional. La modelización distributional del valor (en lugar de una estimación puntual) es la innovación central de esta variante: el crítico aprende una distribución sobre retornos, lo que en principio mejora la estabilidad del aprendizaje y la calibración de la incertidumbre en entornos con recompensa ruidosa. El entrenamiento se detiene en el paso 250001 y se replica con cinco semillas, cada una con su propio fichero de configuración (`release/run-configs/sim-square-broad-r01-baseline-divl__seed-N.json`), lo que permite separar el efecto del algoritmo del de la inicialización.

Los datos de entrenamiento son tres conjuntos del ecosistema Mulligan: `sim-square-broad-c00-teleop-baseline` (teleoperación humana), `sim-square-broad-c01-baseline-policy-rollouts` (rollouts de la política baseline) y `sim-square-broad-c01-dagger-baseline` (agregación de datos con DAgger). La celda de campaña indica `human_only` y `no_cf`, es decir, sin datos de contrafactuales y con supervisión exclusivamente humana en la fase de recogida inicial. No se especifican en la model card el número de transiciones, la composición exacta del dataset ni detalles de la red del crítico.

## Capacidades

- Control robótico en simulación para la tarea `sim-square-broad`, a partir de observaciones de estado (no de píxeles ni de texto).
- Política estocástica derivada de un actor de difusión, apta para muestrear acciones multimodales.
- Estimación distributional del valor mediante el crítico DIVL, útil para detectar estados de alta incertidumbre.
- Evaluación reproducible: cinco semillas con configuración idéntica y resultados por rollout registrados en el dataset de evaluación.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingües, de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Reproducción de experimentos de RL: las cinco semillas y sus configuraciones permiten replicar exactamente el entrenamiento y medir la varianza entre inicializaciones en la tarea `sim-square-broad`.
- Línea base para comparar variantes de crítico: al mantener el actor congelado, aísla el efecto del crítico DIVL frente a otros críticos (por ejemplo, IDQL) en la misma tarea.
- Estudio de DAgger en manipulación simulada: los datos de `c01-dagger-baseline` permiten analizar cómo la agregación de rollouts corrige la distribución de estados visitados.
- Evaluación comparativa en Policy Arena: el checkpoint se puede someter al grid de estados iniciales retenidos y contrastar su tasa de éxito con otras rondas y brazos.
- Docencia e investigación en RL offline: el tamaño manejable del repo (1,4 GB) y el formato `policy.pt` facilitan su uso en prácticas de laboratorio sobre aprendizaje por refuerzo con actores de difusión.
- Análisis de calibración de incertidumbre: al ser un crítico distributional, sirve para estudiar si la dispersión estimada correlaciona con fallos reales de la política en los rollouts de evaluación.

## Benchmarks y rendimiento

La model card reporta evaluaciones sobre un grid de estados iniciales retenidos, con 32 estados por semilla y 30000 rollouts agregados por semilla. Los resultados son los siguientes:

| Semilla | N (estados) | Éxitos / rollouts | Tasa de éxito aproximada |
|---|---|---|---|
| seed-1 | 32 | 19005 / 30000 | 63,35 % |
| seed-2 | 32 | 19144 / 30000 | 63,81 % |
| seed-3 | 32 | 19085 / 30000 | 63,62 % |
| seed-4 | 32 | 18687 / 30000 | 62,29 % |
| seed-5 | 32 | 18916 / 30000 | 63,05 % |

La dispersión entre semillas es estrecha (del 62,29 % al 63,81 %, un rango de 1,52 puntos porcentuales), lo que sugiere un entrenamiento estable. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de lenguaje, porque el modelo no es un LLM. Tampoco se ofrecen comparaciones numéricas con otras variantes en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del tamaño de la red del actor de difusión, que no se detalla. El repo completo ocupa 1,4 GB, pero incluye cinco semillas y artefactos auxiliares.
- GPU recomendadas: no disponibles. Para inferencia de un agente de control simulado de este tipo, una GPU consumer moderna (RTX 3060 o superior) suele ser suficiente, pero no hay confirmación del autor.
- Compatibilidad con GPU consumer: probable, no confirmada.
- Opciones de despliegue: carga directa del `policy.pt` con PyTorch en un entorno de confianza; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Semillas | Tasa de éxito | Licencia |
|---|---|---|---|---|---|
| `sim-square-broad-r01-baseline-divl` (este) | Actor de difusión congelado + crítico DIVL | sim-square-broad | 5 | 62,29–63,81 % | MIT |
| `sim-square-broad-r01-baseline-idql` | Actor de difusión + crítico IDQL (modelo padre) | sim-square-broad | no disponible | no disponible en esta ficha | MIT (presumible, no confirmado) |
| Otras variantes de la campaña Mulligan R1 | Distintos críticos sobre el mismo actor | sim-square-broad | no disponible | no disponible | MIT (presumible) |

La comparación cuantitativa con el padre IDQL y con otras variantes de la campaña no está disponible en la información proporcionada; para obtenerla habría que consultar Policy Arena o los datasets de evaluación enlazados.

## Limitaciones y advertencias

- Sesgos: al entrenarse con teleoperación humana (`human_only`), la política hereda los sesgos y la cobertura limitada de las demostraciones humanas; no se usaron contrafactuales (`no_cf`).
- Riesgo de alucinación: no aplica en el sentido de los LLM, pero sí existe riesgo de acciones fuera de distribución en estados no vistos durante el entrenamiento.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa lenguaje ni tiene ventana de contexto textual.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificación con atribución; conviene conservar el aviso de copyright.
- Seguridad de carga: los ficheros `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza, tal como advierte el autor.
- Generalización: los resultados corresponden a un grid de estados iniciales retenidos de la propia tarea; no hay evidencia de transferencia a otras tareas ni al mundo real.
- Reproducibilidad: las configuraciones de entrenamiento viven en el repositorio de código de Mulligan, no en el repo de Hugging Face; sin acceso a ese repositorio no se puede reconstruir el entrenamiento.
- Producción: no hay datos de latencia, robustez ante perturbaciones ni comportamiento fuera de simulación, por lo que no se recomienda su despliegue directo en un robot real sin validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r01-baseline-divl
- Modelo padre (IDQL): https://huggingface.co/mulligan/sim-square-broad-r01-baseline-idql
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline
- Dataset de rollouts de la política baseline: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-baseline-policy-rollouts
- Dataset de DAgger: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-baseline
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Organización Mulligan en Hugging Face: https://huggingface.co/mulligan
- Sitio de Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
