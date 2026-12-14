# mulligan/sim-square-broad-r03-mining-no-cf-idql

## Resumen

`sim-square-broad-r03-mining-no-cf-idql` es un agente de control robótico basado en estado (state-based) entrenado con el algoritmo IDQL (Implicit Q-Learning con actor de difusión) para la tarea de simulación `sim-square-broad`. Lo publica la organización `mulligan` como parte del proyecto Mulligan, un marco de evaluación de políticas de robotica que organiza los experimentos en rondas, brazos y celdas de campaña. El modelo no procesa lenguaje ni imágenes: recibe observaciones del estado del entorno y emite acciones de control.

El artefacto es un checkpoint de PyTorch (`policy.pt`) acompañado de normalizadores (`stats.json`), distribuido con cinco semillas independientes (seed-1 a seed-5) correspondientes al paso de entrenamiento 250001. La celda de campaña es `square_broad_r3_mulligan_no_cf_human_only`, lo que indica entrenamiento con datos humanos y sin filtro de corrección (no-cf). Su relevancia es acotada: sirve como referencia reproducible dentro del ecosistema Mulligan y para comparar recetas de aprendizaje por imitación y offline RL en manipulación simulada.

El repositorio ocupa 1,4 GB y se distribuye bajo licencia MIT. No es un modelo de lenguaje: no tiene parámetros en el sentido habitual de un transformer generativo, ni ventana de contexto, ni soporte multilingüe. Cualquier uso fuera del entorno `sim-square-broad` requiere reentrenamiento o adaptación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IDQL: actor de difusión con crítico escalar IQL (offline RL) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política state-based, sin contexto textual) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en coma flotante) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`) y normalizadores JSON (`stats.json`) |
| Tarea | `sim-square-broad` (manipulación simulada) |
| Ronda / brazo | R3 / `mulligan-no-cf` |
| Semillas incluidas | 1, 2, 3, 4, 5 |
| Paso de entrenamiento | 250001 |
| Tamano del repositorio | 1,4 GB |

## Arquitectura y entrenamiento

IDQL combina un actor de difusión que modela la distribución de acciones con un crítico escalar entrenado mediante Implicit Q-Learning, un método de offline RL que evita consultar acciones fuera de la distribución del dataset. El actor genera acciones mediante un proceso de difusión inversa condicionado al estado; el crítico estima el valor esperado y guía la selección de muestras. Los normalizadores de `stats.json` estandarizan observaciones y acciones antes de la inferencia.

El entrenamiento se realizó sobre siete datasets del proyecto Mulligan que combinan teleoperación con SOBOL, rollouts de políticas previas y datos DAgger generados por el propio agente (`mulligan-no-cf`). La receta exacta está en los ficheros `release/run-configs/...__seed-N.json` del repositorio de código de Mulligan, que permiten reproducir cada checkpoint. No se documentan en la model card el número total de transiciones, la composición exacta del dataset ni detalles de hiperparámetros.

## Capacidades

- Control robótico de manipulación en el entorno simulado `sim-square-broad`.
- Política state-based: consume observaciones del estado y produce acciones continuas.
- Entrenamiento offline RL con actor de difusión y crítico IQL.
- Cinco semillas independientes para análisis de varianza entre ejecuciones.
- Reproducibilidad mediante configuraciones de ejecución publicadas en el repositorio de código.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni generación de texto.

## Casos de uso

- Evaluación de recetas de offline RL: comparar IDQL frente a otras variantes (por ejemplo, SOBOL) dentro de la misma celda de campaña de Mulligan, usando las cinco semillas para medir estabilidad.
- Reproducción de experimentos: cargar `policy.pt` con los normalizadores de `stats.json` y ejecutar el entorno `sim-square-broad` para verificar los resultados publicados en Policy Arena.
- Punto de partida para DAgger: los checkpoints pueden generar rollouts que alimenten nuevas rondas de agregación de datos, como ya ocurrió entre las rondas c01 y c03.
- Análisis de varianza entre semillas: con cinco ejecuciones al mismo paso de entrenamiento, es posible estimar la dispersión del rendimiento de la política antes de invertir en más cómputo.
- Estudio de métodos de filtrado de datos: la etiqueta `no-cf` permite contrastar esta receta con variantes que aplican filtros de corrección sobre los datos humanos.
- Docencia e investigación en offline RL: el tamaño moderado del repositorio (1,4 GB) y la licencia MIT facilitan su uso en cursos y laboratorios de aprendizaje por refuerzo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a Policy Arena para consultar las evaluaciones, pero no incluye cifras en el propio repositorio.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del actor de difusión no se documenta, aunque el repositorio completo (1,4 GB, cinco semillas) sugiere checkpoints individuales de pocos cientos de MB.
- GPU recomendadas: no disponible en la model card; por el tipo de política (red pequeña de difusión) cabe previsiblemente en cualquier GPU consumer reciente.
- GPU consumer: probablemente sí, aunque no hay confirmación oficial.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` sobre `policy.pt`); no se documenta integración con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tarea | Semillas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sim-square-broad-r03-mining-no-cf-idql` | IDQL (actor de difusión + crítico IQL) | `sim-square-broad` | 5 | MIT | Hugging Face |
| Variantes SOBOL de la misma campaña | Política SOBOL | `sim-square-broad` | no disponible | MIT (presumible) | Hugging Face (organización mulligan) |
| Variantes DAgger de la misma campaña | Depende de la receta | `sim-square-broad` | no disponible | MIT (presumible) | Hugging Face (organización mulligan) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo es específico del entorno `sim-square-broad`; no generaliza a otras tareas sin reentrenamiento.
- No es un modelo de lenguaje: no procesa texto, imágenes ni audio, y no admite instrucciones en lenguaje natural.
- Los ficheros `.pt` son pickles de PyTorch; deben cargarse solo en entornos de confianza, tal como advierte la model card.
- No se documentan sesgos, tasas de alucinación ni comportamiento fuera de distribución; en robótica, la política puede fallar silenciosamente ante estados no vistos.
- La licencia MIT permite uso comercial, pero no se ofrecen garantías de seguridad para despliegue en robots físicos.
- La información sobre hiperparámetros, tamaño de red y datos de entrenamiento es escasa; la reproducibilidad depende del repositorio de código de Mulligan, no del repositorio de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r03-mining-no-cf-idql
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol
- Dataset DAgger c01: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-mulligan-no-cf
- Dataset de rollouts c01: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-sobol-policy-rollouts
- Dataset DAgger c02: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-dagger-mulligan-no-cf
- Dataset de rollouts c02: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-mulligan-policy-rollouts
- Dataset DAgger c03: https://huggingface.co/datasets/mulligan/sim-square-broad-c03-dagger-mulligan-no-cf
- Dataset de rollouts c03: https://huggingface.co/datasets/mulligan/sim-square-broad-c03-mulligan-policy-rollouts
- Dataset de evaluación r00-r03: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
