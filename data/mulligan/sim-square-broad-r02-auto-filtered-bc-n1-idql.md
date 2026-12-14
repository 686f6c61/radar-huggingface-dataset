# mulligan/sim-square-broad-r02-auto-filtered-bc-n1-idql

## Resumen

`sim-square-broad-r02-auto-filtered-bc-n1-idql` es un agente de control robótico basado en estado (no en imagen) publicado por el proyecto Mulligan, un banco de evaluaciones de políticas de aprendizaje por imitación y refuerzo para robótica simulada. El modelo resuelve una tarea concreta de manipulación, `sim-square-broad`, mediante un algoritmo IDQL (Implicit Q-Learning con actor de difusión): un crítico escalar IQL que estima valores Q fuera de distribución y un actor generativo de tipo difusión que modela la distribución de acciones. El resultado es una política que puede seleccionar acciones de alta calidad sin requerir consultas al entorno durante el entrenamiento.

La relevancia de esta ficha no está en el tamaño del modelo, sino en su función como comparador reproducible dentro de la campaña `iterative-IL comparator` de Mulligan: se publican cinco semillas independientes entrenadas hasta el paso 250001, con evaluaciones sobre una rejilla de estados iniciales reservada y 30 000 rollouts por semilla. El repositorio ocupa 1,4 GB e incluye los pesos en formato PyTorch (`policy.pt`) y los normalizadores de observación y acción (`stats.json`).

No es un modelo de lenguaje ni un modelo multimodal: es un artefacto de investigación en aprendizaje por refuerzo offline para robótica, con licencia MIT y sin datos de idioma, contexto o cuantización aplicables.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | IDQL: actor de difusión (diffusion policy) con crítico escalar IQL |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de control por estado) |
| Tipos de cuantización | no disponible (checkpoint PyTorch de precisión nativa) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`, pickle) y `stats.json` |
| Tarea | `sim-square-broad` |
| Ronda de modelo | R2 |
| Brazo experimental | `auto-filtered-bc-n1` |
| Celda de campaña | `iterative-IL comparator` |
| Semillas | 1, 2, 3, 4, 5 (una carpeta por semilla) |
| Paso de entrenamiento | 250001 |
| Tamaño del repositorio | 1,4 GB |
| Entrada | estado (state-based), no visión |
| Pipeline declarado | robotics |

## Arquitectura y entrenamiento

El agente sigue el esquema IDQL: un crítico Q escalar entrenado con IQL, que evita consultar acciones fuera del dataset mediante expectile regression y aprende una función de valor conservadora, y un actor de difusión que genera acciones muestreando un proceso de denoising condicionado al estado. En inferencia, el actor propone un conjunto de candidatos y el crítico selecciona el de mayor valor estimado, lo que combina la expresividad de los modelos generativos con el sesgo de seguridad del crítico. Los normalizadores de observación y acción se publican por separado en `stats.json`, lo que permite reconstruir el preprocesado exacto.

El entrenamiento se realizó sobre tres conjuntos de datos del ecosistema Mulligan: `sim-square-broad-c00-teleop-baseline` (demostraciones de teleoperación), `sim-square-broad-c01-auto-bc-n1-shared-policy-rollouts` (rollouts de una política BC compartida) y `sim-square-broad-c02-auto-filtered-bc-n1-policy-rollouts` (rollouts filtrados automáticamente). El brazo `auto-filtered-bc-n1` indica que el entrenamiento combina datos humanos con datos generados por la propia política y filtrados por criterio de éxito, un patrón de imitación iterativa. Se publican cinco semillas con configuraciones de ejecución independientes en `release/run-configs/`. No se especifican en la información disponible el número de tokens, la composición exacta del dataset ni si hubo etapas de RLHF o DPO, que en cualquier caso no aplicarían a este dominio.

## Capacidades

- Control robótico de manipulación en el entorno simulado `sim-square-broad` a partir de observaciones de estado.
- Generación de acciones multimodales mediante el actor de difusión, lo que permite representar distribuciones de acción no unimodales.
- Selección de acciones guiada por crítico (action selection con Q), que filtra candidatos de baja calidad en inferencia.
- Aprendizaje por imitación iterativa: la política se beneficia de rollouts autogenerados y filtrados.
- Reproducibilidad por semilla: cinco checkpoints independientes con configuraciones de ejecución publicadas.
- No soporta tool calling, function calling, razonamiento multi-paso simbólico, capacidades multilingües ni modos de pensamiento: no es un modelo de lenguaje.
- No dispone de visión: la política es estrictamente basada en estado.

## Casos de uso

- Comparación de algoritmos de imitación iterativa: el checkpoint sirve como referencia del brazo `auto-filtered-bc-n1` frente a otros brazos de la campaña, usando la misma rejilla de estados iniciales y el mismo protocolo de evaluación de 30 000 rollouts por semilla.
- Reproducción de experimentos: cargando `policy.pt` y `stats.json` junto con los run-configs del repositorio de código de Mulligan, un investigador puede retrenar o verificar el checkpoint en el paso 250001.
- Estudio de robustez entre semillas: las cinco semillas permiten analizar la varianza de éxito (de 14 389 a 16 084 éxitos sobre 30 000) y estimar intervalos de confianza realistas del algoritmo.
- Generación de datos sintéticos para entrenamiento posterior: los rollouts de esta política pueden alimentar la siguiente ronda de filtrado, tal como el dataset `c03-auto-filtered-bc-n1-policy-rollouts` referencia a este modelo en sus metadatos.
- Investigación en aprendizaje por refuerzo offline: el par actor de difusión más crítico IQL es un caso de estudio útil para analizar el efecto del filtrado de datos y de la selección por crítico.
- Docencia y divulgación: al ser un artefacto pequeño (1,4 GB) con licencia MIT, es adecuado para prácticas de RL offline en robótica sin necesidad de infraestructura de GPU de gran escala.

## Benchmarks y rendimiento

Evaluación sobre rejilla de estados iniciales reservada (`sim-square-broad-r00-r03-eval`), 30 000 rollouts por semilla:

| Semilla | Rollouts (N) | Éxitos | Tasa de éxito |
|---|---|---|---|
| seed-1 | 30 000 | 14 389 | 47,96 % |
| seed-2 | 30 000 | 15 515 | 51,72 % |
| seed-3 | 30 000 | 15 705 | 52,35 % |
| seed-4 | 30 000 | 15 687 | 52,29 % |
| seed-5 | 30 000 | 16 084 | 53,61 % |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K, no aplicables) en la información disponible. No se proporcionan métricas de retorno medio, longitud de episodio ni comparaciones numéricas con otros brazos de la campaña.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del checkpoint (1,4 GB para el repositorio completo, con cinco semillas) sugiere un modelo pequeño que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte CUDA y suficiente memoria para cargar un checkpoint de menos de 1,4 GB; una RTX 3060 o superior es más que suficiente. No se requieren A100 ni H100.
- Cabe en GPU consumer: sí, con alta probabilidad, dado el tamaño del artefacto.
- Opciones de despliegue: carga directa en PyTorch (`torch.load` sobre `policy.pt`); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. El coste dominante en inferencia es el muestreo del actor de difusión (varios pasos de denoising) más la evaluación del crítico sobre los candidatos.
- Advertencia de seguridad: los archivos `.pt` son pickles de PyTorch; deben cargarse solo en entornos de confianza, tal como indica el autor.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Semillas | Licencia | Evaluación publicada |
|---|---|---|---|---|---|
| `sim-square-broad-r02-auto-filtered-bc-n1-idql` (este) | IDQL (actor de difusión + crítico IQL) | `sim-square-broad` | 5 | MIT | 30 000 rollouts/semilla |
| Otros brazos de la campaña Mulligan R2 | no disponible en la información | `sim-square-broad` | no disponible | MIT (presumible) | no disponible |
| Políticas BC baseline (`c01-auto-bc-n1`) | Behaviour cloning | `sim-square-broad` | no disponible | no disponible | no disponible |
| Diffusion Policy estándar | Actor de difusión sin crítico | manipulación robótica | variable | variable | no comparable directamente |

No se dispone de datos numéricos de los modelos alternativos en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa fiable. La comparación natural es contra los demás brazos de la celda `iterative-IL comparator` del proyecto Mulligan, cuyas evaluaciones se publican en el mismo formato de rejilla y pueden consultarse en Policy Arena.

## Limitaciones y advertencias

- Dominio muy restringido: la política está entrenada exclusivamente para `sim-square-broad`; no generaliza a otras tareas, morfologías ni entornos reales sin reentrenamiento.
- Entrada basada en estado: no procesa imágenes ni datos sensoriales de alta dimensión, lo que limita su transferencia a robots reales con percepción visual.
- Varianza entre semillas apreciable: la tasa de éxito oscila entre el 47,96 % y el 53,61 %, de modo que un único checkpoint no es representativo del algoritmo.
- Tasa de éxito moderada: alrededor de la mitad de los rollouts fallan, incluso en la mejor semilla.
- Riesgo de sobreajuste al simulador: los resultados no garantizan comportamiento seguro en hardware físico.
- Sin datos de sesgo, alucinación o idioma aplicables, pero tampoco se documentan análisis de fallos, modos de error ni distribución de estados de fallo.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías; los checkpoints se distribuyen como pickles de PyTorch y deben cargarse solo desde fuentes de confianza.
- No se documentan requisitos de versión de PyTorch ni dependencias exactas para cargar el checkpoint; deben inferirse de los run-configs del repositorio de código.
- Ausencia de métricas de benchmarks estándar y de comparaciones publicadas en la model card, lo que dificulta situar el modelo frente a alternativas sin ejecutar la evaluación uno mismo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r02-auto-filtered-bc-n1-idql
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización Mulligan en Hugging Face: https://huggingface.co/mulligan
- Dataset de teleoperación baseline: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline
- Dataset de rollouts BC compartidos: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-auto-bc-n1-shared-policy-rollouts
- Dataset de rollouts BC filtrados: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-auto-filtered-bc-n1-policy-rollouts
- Dataset de rollouts filtrados (ronda siguiente): https://huggingface.co/datasets/mulligan/sim-square-broad-c03-auto-filtered-bc-n1-policy-rollouts
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
