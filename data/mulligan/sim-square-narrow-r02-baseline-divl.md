# mulligan/sim-square-narrow-r02-baseline-divl

## Resumen

`sim-square-narrow-r02-baseline-divl` es un checkpoint de política para robótica basada en estado, publicado por el usuario `mulligan` como parte del proyecto Mulligan (arXiv:2610.05882). No es un modelo de lenguaje: es un agente de control para la tarea de simulación `sim-square-narrow`, que combina un actor de difusión congelado heredado del modelo `sim-square-narrow-r02-baseline-idql` con un crítico distribucional DIVL. El repositorio pesa 1,4 GB e incluye el archivo `policy.pt`, el archivo `stats.json` y cinco carpetas correspondientes a las semillas 1 a 5.

El modelo se enmarca en un campaña de entrenamiento por rondas (ronda R2, brazo `baseline`, celda `square_narrow_r2_baseline_uniform_no_cf_human_only`) con paso de entrenamiento 150001. Su relevancia es metodológica: sirve como línea base reproducible frente a la que comparar variantes de la misma campaña, con evaluaciones publicadas sobre una rejilla de estados iniciales reservada y un conjunto de configuraciones de ejecución que permiten volver a entrenar cada checkpoint.

Los resultados de evaluación publicados son consistentes entre semillas: entre 7330/8000 y 7462/8000 éxitos por semilla sobre la rejilla de evaluación `sim-square-narrow-r00-r03-eval` con N=32. La licencia es MIT, lo que facilita su reutilización en investigación y en pipelines internos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Agente de política basado en estado con actor de difusión congelado y crítico distribucional DIVL |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica |
| Longitud de contexto | no disponible (modelo de robótica, sin ventana de contexto de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`, pickle de PyTorch) más `stats.json` |
| Tarea | `sim-square-narrow` |
| Ronda de modelo | R2 |
| Brazo | baseline |
| Celda de campaña | `square_narrow_r2_baseline_uniform_no_cf_human_only` |
| Semillas | 1, 2, 3, 4, 5 (una carpeta por semilla) |
| Paso de entrenamiento | 150001 |
| Tamaño del repositorio | 1,4 GB |

## Arquitectura y entrenamiento

El modelo es un agente de política que opera sobre observaciones de estado (`state-based agent`). El componente de actuación es un actor de difusión congelado, tomado del checkpoint `sim-square-narrow-r02-baseline-idql`; sobre esa base se añade un crítico DIVL de naturaleza distribucional. El paquete distribuido contiene `policy.pt` y `stats.json`, que recogen los pesos de la política y las estadísticas de normalización asociadas.

Los datos de entrenamiento proceden de cinco conjuntos de datos del mismo espacio de tarea: `sim-square-narrow-c00-teleop-baseline` (teleoperación base), `sim-square-narrow-c01-baseline-policy-rollouts` y `sim-square-narrow-c01-dagger-baseline`, junto con `sim-square-narrow-c02-baseline-policy-rollouts` y `sim-square-narrow-c02-dagger-baseline`. La combinación de rollouts de política y conjuntos DAgger indica un esquema iterativo de recogida de datos con corrección de errores de la política. No se detalla en la información disponible el número de transiciones, la composición exacta del dataset ni el uso de RLHF o DPO, que no aplican a un agente robótico de control.

Cada semilla tiene su propia carpeta y su propia configuración de ejecución (`release/run-configs/sim-square-narrow-r02-baseline-divl__seed-1.json` a `seed-5.json`), de modo que las cinco variantes son reproducibles a partir de las recetas del repositorio de código de Mulligan. El SHA-256 de cada archivo queda registrado en `release.json`.

## Capacidades

- Control robótico por política en el entorno de simulación `sim-square-narrow` a partir de observaciones de estado.
- Generación de acciones mediante un actor de difusión congelado, con un crítico distribucional DIVL asociado.
- Entrenamiento incremental sobre rollouts de política y datos DAgger de la misma tarea.
- Evaluación reproducible sobre una rejilla de estados iniciales reservada (`sim-square-narrow-r00-r03-eval`).
- Reproducibilidad por semilla: cinco checkpoints independientes con configuraciones de ejecución publicadas.
- No dispone de generación de texto, razonamiento en lenguaje natural, código, matemáticas, visión, audio, tool calling, capacidades de agente conversacional ni soporte multilingüe: es un modelo de robótica, no un modelo de lenguaje.

## Casos de uso

- Línea base de comparación en experimentos de aprendizaje por refuerzo: el checkpoint fija el rendimiento del brazo `baseline` en la ronda R2, de forma que cualquier variante de la campaña se evalúa contra él sobre la misma rejilla de estados iniciales.
- Reproducción de resultados de investigación: las cinco semillas y sus configuraciones de ejecución permiten replicar la evaluación publicada y medir la varianza entre semillas (intervalo de 7330 a 7462 éxitos sobre 8000).
- Desarrollo de críticos y métodos de valor: al estar congelado el actor, el crítico DIVL puede sustituirse o modificarse sin reentrenar la política, lo que aísla el efecto de la función de valor.
- Generación de datos DAgger: la política entrenada puede desplegarse para producir nuevos rollouts que alimenten conjuntos DAgger posteriores en el mismo dominio.
- Validación de infraestructura de simulación: sirve para comprobar que el entorno `sim-square-narrow`, el pipeline de evaluación y las métricas de éxito están correctamente configurados antes de lanzar experimentos más costosos.
- Estudio de robustez entre semillas: al disponer de cinco semillas con el mismo paso de entrenamiento (150001), permite analizar la sensibilidad del algoritmo a la inicialización.

## Benchmarks y rendimiento

Evaluación sobre la rejilla de estados iniciales reservada `sim-square-narrow-r00-r03-eval`, con N=32 y 8000 rollouts por semilla:

| Semilla | N | Éxitos |
|---|---|---|
| seed-1 | 32 | 7330/8000 |
| seed-2 | 32 | 7367/8000 |
| seed-3 | 32 | 7364/8000 |
| seed-4 | 32 | 7462/8000 |
| seed-5 | 32 | 7370/8000 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, al tratarse de un modelo de robótica y no de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 1,4 GB e incluye cinco checkpoints más estadísticas, por lo que un solo checkpoint ocupa una fracción pequeña de ese total.
- GPU recomendadas: no se especifican en la información disponible; al ser un agente de política basado en estado con actor de difusión, es esperable que pueda ejecutarse en GPU de consumo, aunque no hay datos confirmados.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga en PyTorch de `policy.pt` (archivo pickle), integración en el código del proyecto Mulligan (https://github.com/ankile/mulligan) y uso de las recetas de ejecución publicadas. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| `sim-square-narrow-r02-baseline-divl` (este) | Política robótica basada en estado con crítico DIVL | no disponible | no aplica | 7330–7462/8000 éxitos por semilla | MIT |
| `sim-square-narrow-r02-baseline-idql` | Política robótica, actor de difusión congelado del que deriva este modelo | no disponible | no aplica | no disponible en la información proporcionada | MIT (mismo proyecto) |
| Otras variantes de la campaña Mulligan (brazos y celdas de la ronda R2) | Políticas robóticas del mismo proyecto | no disponible | no aplica | no disponible en la información proporcionada | MIT (mismo proyecto) |

No hay disponibles modelos comparables de terceros en la información proporcionada para esta tarea concreta (`sim-square-narrow`).

## Limitaciones y advertencias

- Es un agente específico de la tarea `sim-square-narrow`: no generaliza a otras tareas de manipulación ni a entornos reales sin reentrenamiento o adaptación.
- El actor está congelado y procede de otro checkpoint (`sim-square-narrow-r02-baseline-idql`); las mejoras del crítico DIVL no modifican por sí solas el comportamiento de la política.
- Los `.pt` son pickles de PyTorch: solo deben cargarse en un entorno de confianza, tal como advierte la propia model card.
- La evaluación se realiza en simulación y sobre una rejilla de estados iniciales concreta; el rendimiento en condiciones fuera de distribución o en hardware real no está caracterizado en la información disponible.
- No se han publicado datos de sesgo, tasas de alucinación ni comportamiento lingüístico, porque el modelo no procesa lenguaje natural.
- La licencia MIT permite uso comercial, modificación y redistribución, pero sin garantía alguna; conviene conservar la atribución y el aviso de licencia.
- No se publican hiperparámetros detallados, número de parámetros, ni tiempos de entrenamiento en la model card; para reproducir el entrenamiento hay que recurrir al repositorio de código.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación externa por parte de la comunidad es mínima.

## Enlaces

- Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r02-baseline-divl
- Paper: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Proyecto: https://mulligan.page
- Evaluaciones: https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Actor congelado de origen: https://huggingface.co/mulligan/sim-square-narrow-r02-baseline-idql
- Datasets de entrenamiento: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline, https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-baseline-policy-rollouts, https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-baseline, https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-baseline-policy-rollouts, https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-dagger-baseline
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
