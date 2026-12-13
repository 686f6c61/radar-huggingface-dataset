# mulligan/sim-square-broad-r02-mulligan-idql

## Resumen

`sim-square-broad-r02-mulligan-idql` es un agente de control robótico basado en estado (state-based) entrenado con el algoritmo IDQL (Implicit Q-Learning con actor de difusión). Lo desarrolla el proyecto Mulligan, una iniciativa de investigación que publica campañas de entrenamiento y evaluación de políticas robóticas en simulación, con resultados auditables por semilla. El modelo resuelve una tarea concreta de manipulación llamada `sim-square-broad`: colocar un objeto cuadrado en una posición amplia dentro de un entorno simulado, a partir de observaciones de estado (no de imagen).

Técnicamente no es un modelo de lenguaje: es un checkpoint de política (policy) compuesto por un actor de difusión y un crítico escalar IQL, empaquetado en `policy.pt` junto con normalizadores en `stats.json`. El repositorio incluye cinco semillas independientes (seed-1 a seed-5) entrenadas hasta el paso 250001, lo que permite medir la varianza entre ejecuciones y evaluar la robustez del método.

Su relevancia es metodológica: forma parte de una campaña comparativa (R2, brazo "mulligan") con datasets de teleoperación, DAgger y rollouts de política, y con evaluaciones sobre una rejilla de estados iniciales held-out de 30.000 episodios por semilla. Es útil para investigadores que quieran reproducir o comparar algoritmos offline-to-online en robótica simulada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | IDQL: actor de difusión (diffusion policy) con crítico escalar IQL |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de control, sin ventana de contexto textual) |
| Tipos de cuantización | no disponible (checkpoint PyTorch en `policy.pt`) |
| Idiomas soportados | no disponible (modelo de control robótico, sin entrada/salida de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`) más `stats.json` con normalizadores |

## Arquitectura y entrenamiento

El agente sigue el esquema IDQL: un actor generativo de difusión que modela la distribución de acciones condicionada al estado, y un crítico escalar entrenado con Implicit Q-Learning (IQL) que evita consultar acciones fuera del dataset. La política opera sobre observaciones de estado del simulador, no sobre píxeles. El checkpoint se acompaña de `stats.json`, que contiene los normalizadores de observaciones y acciones necesarios para la inferencia.

El entrenamiento se realizó hasta el paso 250001 en cinco semillas independientes, cada una con su propio fichero de configuración (`release/run-configs/sim-square-broad-r02-mulligan-idql__seed-N.json`) en el repositorio de código de Mulligan. Los datos combinan teleoperación con SOBOL, dos rondas de DAgger con el agente Mulligan y rollouts de política de las campañas c01 y c02. La celda de campaña es `square_broad_r2_mulligan_with_cf_human_only`, lo que sugiere una mezcla de datos humanos y de política con correcciones. No se detalla el número de transiciones ni la composición exacta del dataset en la información disponible.

## Capacidades

- Control robótico de manipulación en simulación para la tarea `sim-square-broad`, a partir de observaciones de estado.
- Generación de acciones mediante muestreo de difusión, lo que permite representar distribuciones multimodales de comportamiento.
- Evaluación del valor de estado/acción mediante el crítico IQL (no expuesto como API de inferencia en la model card).
- Entrenamiento offline-to-online: los datasets incluyen rollouts de política y DAgger, lo que indica capacidad de mejora iterativa con datos agregados.
- Reproducibilidad por semilla: cinco checkpoints independientes para análisis de varianza.
- No soporta tool calling, function calling, agentes multi-paso textuales, visión, audio ni capacidades multilingües.

## Casos de uso

- Reproducción de experimentos en robótica offline-to-online: cargar cada `seed-N/policy.pt` con sus normalizadores y replicar la evaluación sobre la rejilla held-out de 30.000 estados iniciales, comparando la tasa de éxito entre semillas.
- Comparación de algoritmos de imitation/RL offline: usar este agente como brazo "mulligan" frente a otros métodos en la misma tarea `sim-square-broad` dentro de Policy Arena.
- Estudio de estabilidad entre semillas: los resultados (24.547 a 24.829 éxitos sobre 30.000) permiten cuantificar la dispersión del método con cinco repeticiones.
- Generación de datos sintéticos de política: los rollouts del agente pueden alimentar nuevas rondas de DAgger o de entrenamiento por refuerzo offline.
- Línea base para DAgger: al existir datasets `c01-dagger-mulligan` y `c02-dagger-mulligan`, el checkpoint sirve para medir cuánto aporta la agregación de correcciones humanas.
- Investigación en modelos generativos de acción: el actor de difusión es un caso práctico para estudiar el coste de muestreo y la calidad de la política en tareas de manipulación simulada.
- Validación de infraestructura de simulación: integrar el agente en un bucle de evaluación automatizado para comprobar el correcto funcionamiento de un entorno `sim-square-broad` antes de lanzar campañas más costosas.

## Benchmarks y rendimiento

Evaluación sobre rejilla de estados iniciales held-out (30.000 episodios por semilla):

| Semilla | Éxitos | Total | Tasa de éxito |
|---|---|---|---|
| seed-1 | 24.664 | 30.000 | 82,21 % |
| seed-2 | 24.829 | 30.000 | 82,76 % |
| seed-3 | 24.547 | 30.000 | 81,82 % |
| seed-4 | 24.601 | 30.000 | 82,00 % |
| seed-5 | 24.587 | 30.000 | 81,96 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no es un modelo de lenguaje. No se proporcionan comparaciones numéricas con otros brazos de la campaña.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio completo ocupa 1,4 GB, por lo que un checkpoint individual es sustancialmente menor y probablemente quepa en GPU de consumo, aunque no se confirma el tamaño exacto.
- GPU recomendadas: no especificadas. Para entrenamiento de políticas de difusión en simulación se suelen emplear GPU de gama media-alta; para inferencia, una GPU consumer moderna es suficiente en la mayoría de casos.
- Cabe en GPU de consumo: muy probablemente sí, dado el tamaño del repositorio, pero no hay confirmación explícita en la información disponible.
- Opciones de despliegue: carga directa en PyTorch (`.pt`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El muestreo de difusión introduce un coste por paso de acción que no se cuantifica en la model card.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tarea | Semillas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sim-square-broad-r02-mulligan-idql | IDQL (actor de difusión + crítico IQL) | sim-square-broad | 5 | MIT | Hugging Face |
| Otros brazos de la campaña R2 (p. ej. SOBOL) | no disponible | sim-square-broad | no disponible | no disponible | referenciados en los datasets de Mulligan |
| Políticas de difusión genéricas (p. ej. Diffusion Policy) | actor de difusión | manipulación simulada | variable | variable | repositorios públicos |

No se dispone de datos numéricos comparativos con alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico de una única tarea (`sim-square-broad`) y de un simulador concreto: no es generalizable a otros entornos sin reentrenamiento.
- Entrada basada en estado, no en imagen: no puede usarse directamente con cámaras reales sin un pipeline de estimación de estado.
- Sesgos: al entrenarse con teleoperación humana y rollouts de política, puede heredar sesgos de las demostraciones y del comportamiento del agente que generó los datos.
- Riesgo de sobreajuste a la distribución de estados iniciales del simulador; el rendimiento en estados fuera de distribución no está cuantificado.
- Los ficheros `.pt` son pickles de PyTorch: deben cargarse solo en entornos de confianza, tal como advierte el autor.
- Licencia MIT: permite uso comercial, pero la utilidad práctica fuera de investigación en simulación es limitada.
- No hay información sobre latencia, requisitos de hardware ni estabilidad en despliegue real.
- Las tasas de éxito rondan el 82 %, lo que implica aproximadamente un 18 % de fallos en la rejilla evaluada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r02-mulligan-idql
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Dataset teleoperación SOBOL: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol
- Dataset DAgger c01: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-mulligan
- Dataset rollouts de política c01: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-sobol-policy-rollouts
- Dataset DAgger c02: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-dagger-mulligan
- Dataset rollouts de política c02: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-mulligan-policy-rollouts
