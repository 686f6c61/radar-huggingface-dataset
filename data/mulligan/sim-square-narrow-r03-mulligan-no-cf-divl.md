# mulligan/sim-square-narrow-r03-mulligan-no-cf-divl

## Resumen

`sim-square-narrow-r03-mulligan-no-cf-divl` es un agente basado en estado (state-based) para la tarea robótica `sim-square-narrow`, publicado por el proyecto Mulligan como parte de su tercera ronda de experimentos (R3) en el brazo `mulligan-no-cf`. El agente reutiliza el actor de difusión congelado de su modelo padre (`sim-square-narrow-r03-mulligan-no-cf-idql`) y añade un crítico DIVL de tipo distributional, entrenado sobre datos de teleoperación y de DAgger con rollouts de política recogidos en simulación.

El modelo se distribuye como cinco checkpoints independientes (uno por semilla, seeds 1 a 5), todos en el paso de entrenamiento 150001, con un total de 1.4 GB en el repositorio. Está pensado como referencia reproducible para investigación en aprendizaje por refuerzo offline y DAgger dentro de la suite de simulación de manipulación «square narrow» del proyecto Mulligan, asociado al artículo arXiv:2610.05882.

Su relevancia es fundamentalmente metodológica: permite comparar la variante DIVL frente a la IDQL del actor congelado dentro de la misma celda de campaña (`square_narrow_r3_mulligan_no_cf_human_only`) y auditar los resultados con los datasets de evaluación publicados en el Policy Arena del proyecto.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente basado en estado; actor de difusión congelado (procedente de `sim-square-narrow-r03-mulligan-no-cf-idql`) y crítico DIVL distributional |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (agente de control robótico basado en observaciones de estado, no en texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`), acompañado de `stats.json` |
| Tarea | sim-square-narrow |
| Ronda | R3 |
| Brazo | mulligan-no-cf |
| Celda de campaña | `square_narrow_r3_mulligan_no_cf_human_only` |
| Semillas | 1, 2, 3, 4, 5 (una carpeta por semilla) |
| Paso de entrenamiento | 150001 |
| Tamaño del repositorio | 1.4 GB |
| Pipeline de Hugging Face | robotics |

## Arquitectura y entrenamiento

Se trata de un agente de decisión para control robótico en simulación, no de un modelo de lenguaje. La arquitectura combina dos componentes: un actor de difusión congelado, heredado del modelo `sim-square-narrow-r03-mulligan-no-cf-idql`, y un crítico DIVL de naturaleza distributional que se entrena sobre las transiciones recogidas. El artículo arXiv:2610.05882 y el repositorio de código del proyecto Mulligan describen las recetas de entrenamiento que permiten reproducir cada checkpoint.

El entrenamiento emplea siete conjuntos de datos de la organización `mulligan`: teleoperación SoBol (`sim-square-narrow-c00-teleop-sobol`), datos DAgger `mulligan-no-cf` en los ciclos c01, c02 y c03, y rollouts de política SoBol o Mulligan en los mismos ciclos. Se entrenan cinco semillas con configuraciones de ejecución específicas (`release/run-configs/sim-square-narrow-r03-mulligan-no-cf-divl__seed-{1..5}.json`), todas detenidas en el paso 150001. No se documentan en la información disponible innovaciones como decodificación especulativa o atención lineal, ni detalles sobre el número total de tokens o transiciones procesadas.

## Capacidades

- Control robótico en simulación para la tarea `sim-square-narrow`, tomando observaciones de estado como entrada.
- Ejecución de políticas entrenadas como actor de difusión con crítico DIVL distributional.
- Evaluación reproducible en cuadrícula de estados iniciales retenidos (held-out initial-state grid) mediante rollouts.
- Generación de cinco checkpoints por semilla para estimar varianza entre ejecuciones.
- Inferencia sobre entornos de simulación compatibles con las recetas de Mulligan.
- Integración con los pipelines de entrenamiento y evaluación del proyecto (`ankile/mulligan`).
- No se documentan capacidades de lenguaje, visión, tool calling, agentes multi-paso ni multilingües, ya que el modelo no es un LLM.

## Casos de uso

- Investigación en RL offline y DAgger: `sim-square-narrow-r03-mulligan-no-cf-divl` sirve como línea base frente a la variante IDQL del mismo actor congelado, permitiendo medir el efecto del crítico DIVL dentro de la misma celda de campaña.
- Reproducción de experimentos: con los run-configs del repositorio de Mulligan se puede retrenar cada checkpoint y verificar resultados frente a los publicados en Policy Arena.
- Exploración de control basado en estado en manipulación simulada, con evaluación en el entorno `square narrow` y trazabilidad completa de datos de entrenamiento.
- Auditoría de sesgo de método: al disponer de cinco semillas y 8000 rollouts por semilla en la evaluación, se pueden analizar diferencias estadísticas entre entrenamientos.
- Comparación de estrategias de recogida de datos: los siete datasets etiquetados (teleop, DAgger, rollouts SoBol y Mulligan) permiten estudiar el impacto de la fuente de datos en el éxito de la tarea.
- Integración en pipelines de CI de robótica simulada para validar regresiones de política frente a métricas de éxito en la cuadrícula held-out.

## Benchmarks y rendimiento

Evaluación sobre la cuadrícula held-out de estados iniciales (dataset `sim-square-narrow-r00-r03-eval`):

| Semilla | N | Éxitos |
|---|---|---|
| seed-1 | 32 | 7466/8000 |
| seed-2 | 32 | 7560/8000 |
| seed-3 | 32 | 7569/8000 |
| seed-4 | 32 | 7620/8000 |
| seed-5 | 32 | 7684/8000 |

Las cinco semillas muestran tasas de éxito cercanas entre sí (en torno al 93 % a 96 % de los 8000 rollouts evaluados por semilla). No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible a partir de la información proporcionada; el tamaño del repositorio (1.4 GB) refleja cinco checkpoints en PyTorch más sus metadatos.
- GPU recomendadas: no especificado por el autor; se trata de un agente de control basado en estado con actor de difusión, apto previsiblemente para GPUs de consumo, aunque no se confirma.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante PyTorch en un entorno confiable (los `.pt` son pickles); existe código en el repositorio `ankile/mulligan` para entrenar y evaluar. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de agente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Ronda | Actor | Crítico | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `sim-square-narrow-r03-mulligan-no-cf-divl` (este) | sim-square-narrow | R3 | difusión congelado | DIVL distributional | MIT | HF |
| `sim-square-narrow-r03-mulligan-no-cf-idql` | sim-square-narrow | R3 | difusión congelado | IDQL | no disponible en la información | HF (referencia del actor congelado) |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han encontrado en la información proporcionada modelos comparables de otros proyectos en la misma categoría.

## Limitaciones y advertencias

- Modelo especializado en una única tarea de simulación: no generaliza fuera de `sim-square-narrow` sin reentrenamiento.
- Depende de observaciones de estado: no procesa imagen, texto ni lenguaje natural.
- Los checkpoints se distribuyen como PyTorch pickle (`.pt`); el propio autor advierte de cargarlos únicamente en un entorno confiable.
- Los datos de entrenamiento mezclan teleoperación humana, DAgger y rollouts, lo que puede introducir sesgos propios de la política inicial y de la distribución de estados de la simulación.
- No hay resultados de benchmarks fuera de la suite de evaluación del proyecto, lo que limita la comparación con terceros.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta: alcance comunitario muy reducido y poca validación externa.
- Licencia MIT, sin restricciones conocidas para uso comercial; no obstante, no se documentan requisitos de atribución específicos más allá de los del propio proyecto.
- La información sobre idiomas y cuantización no está disponible porque no aplica al tipo de modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r03-mulligan-no-cf-divl
- Modelo padre (IDQL, actor congelado): https://huggingface.co/mulligan/sim-square-narrow-r03-mulligan-no-cf-idql
- Artículo arXiv: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Página del proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-sobol
- Datasets DAgger: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-mulligan-no-cf, https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-dagger-mulligan-no-cf, https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-dagger-mulligan-no-cf
- Datasets de rollouts de política: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-sobol-policy-rollouts, https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-mulligan-policy-rollouts, https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-mulligan-policy-rollouts
