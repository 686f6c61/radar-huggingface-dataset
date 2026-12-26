# mulligan/sim-square-broad-r03-mulligan-no-cf-divl

## Resumen

`sim-square-broad-r03-mulligan-no-cf-divl` es un agente robótico basado en estado publicado por el proyecto Mulligan (organización `mulligan` en Hugging Face) dentro del benchmark de simulación `sim-square-broad`. Pertenece a la ronda R3 de campañas de entrenamiento del brazo `mulligan-no-cf` (celda `square_broad_r3_mulligan_no_cf_human_only`) y se distribuye con cinco checkpoints, uno por semilla (semillas 1 a 5), todos en el paso de entrenamiento 250001.

El modelo combina un actor de difusión congelado, heredado del modelo hermano `sim-square-broad-r03-mulligan-no-cf-idql`, con un crítico distribuido de tipo DIVL (distributional implicit value learning). Se trata de un agente de control robótico que recibe el estado del entorno y produce acciones, no de un modelo de lenguaje: su pipeline declarado es `robotics` y el repositorio ocupa 1,4 GB, con pesos en ficheros `policy.pt` y estadísticas en `stats.json`.

Su relevancia es de investigación: forma parte de una matriz de experimentos reproducible (con configuraciones de ejecución versionadas en el repositorio de código de Mulligan) que compara variantes de aprendizaje por refuerzo y por imitación sobre el mismo entorno, con evaluaciones exhaustivas registradas en el conjunto de datos `sim-square-broad-r00-r03-eval`.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusión congelado (heredado de `sim-square-broad-r03-mulligan-no-cf-idql`) más crítico distribuido DIVL; agente basado en estado |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica: agente robótico basado en estado, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickles (`policy.pt`) y `stats.json`; metadatos de integridad SHA-256 en `release.json` |

## Arquitectura y entrenamiento

El agente es un modelo basado en estado para la tarea `sim-square-broad`. La política utiliza un actor de difusión congelado procedente del checkpoint `sim-square-broad-r03-mulligan-no-cf-idql`, sobre el que se añade un crítico distribuido DIVL. El paquete incluye cinco carpetas (`seed-1` a `seed-5`), cada una con su checkpoint en el paso 250001 y su configuración de ejecución asociada (`release/run-configs/sim-square-broad-r03-mulligan-no-cf-divl__seed-N.json`).

El entrenamiento se realizó con los conjuntos de datos del proyecto: teleoperación (`sim-square-broad-c00-teleop-sobol`), iteraciones DAgger (`sim-square-broad-c01-dagger-mulligan-no-cf`, `c02` y `c03`) y rollouts de política (`sim-square-broad-c01-sobol-policy-rollouts`, `c02-mulligan-policy-rollouts`, `c03-mulligan-policy-rollouts`). No se detallan en la información disponible el número de tokens, la composición exacta del dataset ni si se emplearon técnicas de ajuste por preferencias; en un agente robótico de este tipo no aplican RLHF ni DPO en el sentido habitual de los modelos de lenguaje. Tampoco se especifican innovaciones de decodificación especulativa ni mecanismos de atención.

## Capacidades

- Control robótico en simulación para la tarea `sim-square-broad`, a partir de observaciones de estado del entorno.
- Ejecución de políticas entrenadas mediante una combinación de imitación (teleoperación y DAgger) y aprendizaje por refuerzo con crítico distribuido DIVL.
- Reproducibilidad por semilla: cinco checkpoints independientes que permiten medir varianza entre ejecuciones.
- Evaluación estandarizada sobre una rejilla de estados iniciales reservada (`sim-square-broad-r00-r03-eval`).
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas, visión, tool calling, capacidades de agente conversacional ni soporte multilingüe.

## Casos de uso

- Investigación en aprendizaje por refuerzo offline: el crítico DIVL puede emplearse para estudiar la estimación distribuida de valor sobre los mismos datasets de rollouts y DAgger, comparando su comportamiento frente a la variante IDQL del modelo hermano.
- Reproducción de experimentos: las cinco semillas permiten replicar la matriz de entrenamiento con las configuraciones de ejecución publicadas en el repositorio de código de Mulligan y verificar la variabilidad de resultados.
- Análisis de estabilidad de políticas: la horquilla de éxitos entre semillas (25392 a 26194 sobre 30000 rollouts por semilla y checkpoint) sirve para cuantificar la sensibilidad del entrenamiento a la inicialización.
- Evaluación comparativa en robótica simulada: integrar el agente en la rejilla de estados iniciales reservada para contrastarlo con otros brazos y rondas del proyecto.
- Generación de datos sintéticos de política: los rollouts producidos por la política pueden alimentar nuevas iteraciones de DAgger o conjuntos de entrenamiento posteriores, como ya ocurrió con los datasets `c01` a `c03`.
- Estudio de métodos de imitación con corrección de distribución (DAgger): dado que el modelo se entrenó con datasets DAgger etiquetados como `mulligan-no-cf`, es un punto de partida para analizar el efecto de distintas estrategias de recolección de datos.

## Benchmarks y rendimiento

La model card incluye una evaluación sobre la rejilla de estados iniciales reservada `sim-square-broad-r00-r03-eval` (N = 32 por semilla, 30000 rollouts por checkpoint):

| Checkpoint | Conjunto de evaluación | N | Éxitos |
|---|---|---|---|
| `seed-1` | sim-square-broad-r00-r03-eval | 32 | 26194/30000 |
| `seed-2` | sim-square-broad-r00-r03-eval | 32 | 26110/30000 |
| `seed-3` | sim-square-broad-r00-r03-eval | 32 | 25564/30000 |
| `seed-4` | sim-square-broad-r00-r03-eval | 32 | 25392/30000 |
| `seed-5` | sim-square-broad-r00-r03-eval | 32 | 25772/30000 |

Las tasas de éxito por semilla van del 84,64 % (`seed-4`) al 87,31 % (`seed-1`). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K y similares no aplican) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio completo ocupa 1,4 GB e incluye cinco checkpoints; el tamaño de un único checkpoint no se detalla.
- GPU recomendadas: no disponible. Al ser un agente de control con pesos pequeños, es previsible que no requiera GPUs de centro de datos, pero no se aporta dato confirmado.
- GPU de consumo: no disponible. No se especifica si cabe en GPU de consumo ni en cuáles.
- Opciones de despliegue: no disponible en la información proporcionada; los pesos son PyTorch pickles (`policy.pt`) y las recetas de entrenamiento están en el repositorio de código `github.com/ankile/mulligan`, pero no se documenta un servidor de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Relación | Licencia | Disponibilidad |
|---|---|---|---|
| `mulligan/sim-square-broad-r03-mulligan-no-cf-idql` | Modelo hermano del proyecto; proporciona el actor congelado con el que se entrenó este agente | MIT | Hugging Face (organización `mulligan`) |
| Otros brazos y rondas de `sim-square-broad` en el proyecto Mulligan | Misma tarea y campaña, distinto método de crítica o arm | MIT (según la ficha de este modelo; verificar en cada repositorio) | Hugging Face y Policy Arena |
| Modelos comparables de robótica simulada fuera de Mulligan | No disponible | no disponible | no disponible |

No se dispone de tablas comparativas de rendimiento frente a los modelos hermanos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. Al estar entrenado en un simulador concreto (`sim-square-broad`), el comportamiento está ligado a la dinámica y distribución de estados de ese entorno.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de generalización: los resultados provienen de una rejilla de estados iniciales reservada, no de un entorno real.
- Limitaciones de contexto e idioma: no disponible; el modelo no procesa texto ni lenguaje.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución y aviso de licencia; no obstante, el uso fuera del simulador no está validado.
- Los `.pt` son pickles de PyTorch: la propia model card advierte de cargarlos solo en un entorno de confianza, por el riesgo de ejecución de código arbitrario al deserializar.
- La evaluación se reporta agregada por semilla con N = 32 estados iniciales; la variación entre semillas (aproximadamente 2,7 puntos porcentuales entre el mínimo y el máximo) es relevante a la hora de interpretar las diferencias.
- No se documentan requisitos de hardware, latencias ni scripts de inferencia; integrar el modelo exige consultar el repositorio de código y las configuraciones de ejecución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r03-mulligan-no-cf-divl
- Paper: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Proyecto Mulligan: https://mulligan.page
- Evaluaciones (Policy Arena): https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Modelo hermano (actor congelado): https://huggingface.co/mulligan/sim-square-broad-r03-mulligan-no-cf-idql
- Conjunto de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Datasets de entrenamiento:
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-mulligan-no-cf
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c01-sobol-policy-rollouts
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c02-dagger-mulligan-no-cf
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c02-mulligan-policy-rollouts
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c03-dagger-mulligan-no-cf
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c03-mulligan-policy-rollouts
