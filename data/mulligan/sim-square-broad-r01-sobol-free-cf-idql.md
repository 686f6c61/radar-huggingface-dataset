# mulligan/sim-square-broad-r01-sobol-free-cf-idql

## Resumen

`mulligan/sim-square-broad-r01-sobol-free-cf-idql` es un agente de aprendizaje por refuerzo offline basado en estados (state-based) para la tarea robótica simulada `sim-square-broad`, publicado por el autor `mulligan` dentro del proyecto Mulligan (arXiv:2610.05882). No es un modelo de lenguaje: es un checkpoint de política entrenado con IDQL, un algoritmo que combina un actor de difusión con un crítico escalar IQL.

El checkpoint corresponde a la ronda de modelo R1 y al brazo experimental `sobol-with-cf`, dentro de la celda de campaña `square_broad_r1_sobol_with_cf_human_only`. Se publican cinco semillas (1 a 5), una carpeta por semilla, todas en el paso de entrenamiento 250001. El objetivo de la tarea es controlar un robot simulado en un entorno tipo "square broad", y el modelo aprende a partir de datos de teleoperación, DAgger con intervención humana y rollouts de política.

Es relevante ahora porque forma parte de una campaña reproducible y transparente: incluye configuraciones de ejecución, normalizadores, hashes SHA-256 y evaluación en el Policy Arena, lo que permite comparar brazos y semillas de forma directa en investigación de robótica simulada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Actor de difusión con crítico escalar IQL (IDQL, agente basado en estados) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (agente de control robótico basado en estados) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica (modelo robótico, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`) + `stats.json` con normalizadores |
| Tarea | sim-square-broad |
| Ronda de modelo | R1 |
| Brazo experimental | sobol-with-cf |
| Celda de campaña | `square_broad_r1_sobol_with_cf_human_only` |
| Semillas | 1, 2, 3, 4, 5 (una carpeta por semilla) |
| Paso de entrenamiento | 250001 |
| Tamaño del repositorio | 1.4 GB |
| Pipeline | robotics |

## Arquitectura y entrenamiento

El modelo es un agente IDQL (Implicit Q-Learning con actor de difusión): un actor generativo de difusión que modela la distribución de acciones y un crítico escalar IQL para estimar valor fuera de la distribución sin necesidad de consultar la política durante el entrenamiento del crítico. El agente consume observaciones en forma de estado (no imágenes), coherente con la descripción "state-based IDQL agent" de la model card.

El entrenamiento se realizó sobre tres conjuntos de datos del proyecto: `sim-square-broad-c00-teleop-sobol` (teleoperación), `sim-square-broad-c01-dagger-sobol-with-cf` (DAgger con correcciones de intervención humana o "cf") y `sim-square-broad-c01-sobol-policy-rollouts` (rollouts de política). El brazo `sobol-with-cf` indica una variante de recogida de datos basada en secuencias Sobol con correcciones humanas. Se entrenaron cinco semillas hasta el paso 250001. Las configuraciones de cada ejecución están en el repositorio de código de Mulligan, que permite reproducir y reentrenar cada checkpoint. No se dispone de más detalles sobre la composición exacta del dataset, el número de transiciones ni la función de pérdida.

## Capacidades

- Control robótico continuo basado en estados en el entorno simulado `sim-square-broad`.
- Generación de acciones mediante muestreo de un actor de difusión.
- Estimación de valor mediante un crítico escalar IQL (útil para evaluación offline y selección de acciones).
- Reproducibilidad: cinco semillas independientes para estimar varianza entre ejecuciones.
- Integración con el ecosistema de evaluación del proyecto Mulligan (Policy Arena y `sim-square-broad-r00-r03-eval`).
- No dispone de capacidades de generación de texto, código, visión, tool calling ni razonamiento multi-paso.

## Casos de uso

- Investigación de aprendizaje por refuerzo offline en robótica: usar los cinco checkpoints para medir variabilidad entre semillas y comparar con otras rondas o brazos del proyecto.
- Aprendizaje por imitación con correcciones humanas (DAgger): reproducir el pipeline de `sobol-with-cf` para estudiar cómo las correcciones humanas influyen en el rendimiento final.
- Evaluación offline de políticas: emplear el crítico IQL para seleccionar entre checkpoints sin interacción en el entorno.
- Control de manipulación en simulación: desplegar el agente en `sim-square-broad` para tareas de posicionamiento en el entorno de simulación antes de transferir técnicas a otros entornos.
- Benchmarking reproducible en robótica simulada: comparar R1 frente a otras rondas (R00, R03) usando el dataset de evaluación `sim-square-broad-r00-r03-eval` y el Policy Arena.
- Experimentación en reproducibilidad: reentrenar desde las configuraciones del repositorio para validar resultados y analizar sensibilidad a semillas.
- Estudio de metodologías de adquisición de datos: comparar el brazo `sobol-with-cf` con otros brazos de la misma campaña para evaluar estrategias de recogida de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las evaluaciones se consultan en el Policy Arena (`arena.mulligan.page`) y que existe el dataset de evaluación `sim-square-broad-r00-r03-eval`, pero no se proporcionan cifras concretas de retorno, tasas de éxito ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El tamaño del repositorio es de 1.4 GB, pero incluye cinco checkpoints por semilla más normalizadores; el tamaño de un único checkpoint no se indica.
- GPU recomendadas: no disponible. Por el tipo de agente (basado en estados y de tamaño reducido para control robótico), es previsible que quepa en GPUs de consumo, pero no hay datos confirmados.
- Cabida en GPU de consumo: no disponible con datos proporcionados.
- Opciones de despliegue: carga directa con PyTorch (`policy.pt` y `stats.json`). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mulligan/sim-square-broad-r01-sobol-free-cf-idql` | IDQL state-based (Actor difusión + crítico IQL) | No disponible | No aplica | MIT | Hugging Face, 5 semillas, repo 1.4 GB |
| Otras rondas/brazos de Mulligan (p. ej. R00, R03, brazo `human-only`) | Mismo proyecto | No disponible | No aplica | MIT | Referenciados en Mulligan, sin datos numéricos en esta ficha |
| Alternativas de RL offline generalistas (p. ej. IQL puro, SAC offline) | Algoritmos RL offline | No disponible | No aplica | Variable | Depende de implementación; sin datos comparativos en la información disponible |

No hay datos comparativos de rendimiento ni de arquitecturas concretas de otros modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al ser una política entrenada con datos de teleoperación e intervención humana, puede heredar sesgos de las demostraciones humanas.
- Riesgo de generalización fuera de distribución: el agente está entrenado específicamente para `sim-square-broad` en simulación; no hay garantías de transferencia a otros entornos ni al mundo real.
- Limitaciones de idioma y contexto: no aplica (no es un modelo de lenguaje).
- Restricciones de licencia: licencia MIT, permite uso comercial y modificación con atribución; no obstante, conviene revisar la procedencia de los datasets asociados.
- Advertencia de seguridad: los archivos `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza. Los hashes SHA-256 de cada archivo están en `release.json`, que conviene verificar antes de usarlos.
- Datos incompletos: no se especifican detalles de arquitectura de la red, número de parámetros, proceso de entrenamiento ni métricas de evaluación.
- Reproducibilidad: las configuraciones de ejecución están en el repositorio de código de Mulligan, no en la model card; la reproducción depende de acceder a ese repositorio y a las versiones exactas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r01-sobol-free-cf-idql
- Artículo (arXiv:2610.05882): https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización de datasets en Hugging Face: https://huggingface.co/mulligan
- Dataset `sim-square-broad-c00-teleop-sobol`: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol
- Dataset `sim-square-broad-c01-dagger-sobol-with-cf`: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-sobol-with-cf
- Dataset `sim-square-broad-c01-sobol-policy-rollouts`: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-sobol-policy-rollouts
- Dataset de evaluación `sim-square-broad-r00-r03-eval`: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
