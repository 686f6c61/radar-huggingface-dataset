# mulligan/sim-square-narrow-r03-baseline-repair-r3roll-idql

## Resumen

`mulligan/sim-square-narrow-r03-baseline-repair-r3roll-idql` es un agente de control robótico basado en el algoritmo IDQL (Implicit Q-Learning con actor de difusión) publicado por el proyecto Mulligan (arXiv:2610.05882). No es un modelo de lenguaje: es una política neuronal que asigna acciones a estados observados para resolver la tarea simulada `sim-square-narrow`, probablemente una variante estrecha de una tarea de encaje de cuadrado en un entorno de simulación robótica.

El checkpoint forma parte de la ronda R3 ("baseline repair") de la campaña experimental Mulligan. La variante `baseline-with-c03-rollouts` combina datos de teleoperación con datos de rollouts y DAgger de las campañas c01, c02 y c03 para corregir la deriva de la política base. Se publican cinco semillas (seed-1 a seed-5) con un total de cinco checkpoints `policy.pt` acompañados de ficheros `stats.json` con normalizadores de entradas y salidas.

Su relevancia es metodológica: proporciona un punto de referencia reproducible y evaluado en un banco de pruebas de robótica con éxito muy alto (alrededor del 93-95 % en 8000 episodios por semilla). El repositorio ocupa 1,4 GB, coherente con cinco copias de un modelo pequeño de difusión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusión con crítico escalar IQL (IDQL, PyTorch) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de control estado-a-accion) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch `.pt` en precisión nativa) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`policy.pt`) + `stats.json` |

Metadatos adicionales: tarea `sim-square-narrow`; ronda R3; brazo `baseline-with-c03-rollouts`; celda de campaña `square_narrow_r3_baseline_uniform_no_cf_human_only_with_c03_rollouts`; semillas 1 a 5; paso de entrenamiento 150001.

## Arquitectura y entrenamiento

IDQL combina una red de actor que genera acciones mediante un proceso de difusión con un crítico escalar entrenado con Implicit Q-Learning (IQL, aprendizaje por refuerzo offline). El crítico actúa como filtro de calidad sobre las muestras difundidas: se generan varias candidatas y se selecciona la que maximiza el valor estimado. El modelo es "state-based", es decir, consume el vector de estado del simulador y produce una acción continua, sin percepción visual.

El entrenamiento emplea datos heterogéneos de siete conjuntos: teleoperación base (`c00-teleop-baseline`), rollouts de política base (`c01`, `c02`, `c03`) y datos de DAgger sobre la política base (`c01`, `c02`, `c03`). No se reporta el número total de transiciones ni la composición porcentual. La configuración recomendada por el autor es reentrenar cada checkpoint desde el repositorio de código de Mulligan con los ficheros `release/run-configs/...json`; los checkpoints publicados corresponden al paso 150001.

## Capacidades

- Control robótico estado-a-acción continuo en la tarea simulada `sim-square-narrow`.
- Política determinista o estocástica mediante muestreo por difusión, con reordenación por crítico IQL.
- Aprendizaje offline por refuerzo (no requiere interacción en línea en inferencia).
- Normalización de observaciones y acciones gracias a `stats.json`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No procesa texto, imagen ni audio: requiere el espacio de estados del simulador Mulligan.
- Se proporcionan cinco semillas independientes para analizar varianza de entrenamiento.

## Casos de uso

- **Evaluación comparativa de algoritmos offline RL**: el checkpoint sirve como referencia reproducible en un banco de pruebas de robótica; permite medir la mejora de nuevas variantes sobre el mismo entorno y las mismas semillas.
- **Control de precisión en simulación de inserción/encaje**: la tarea `sim-square-narrow` exige alinear un cuadrado en un hueco estrecho; la política demuestra la viabilidad de IDQL con datos DAgger en 150k pasos.
- **Investigación en aprendizaje por imitación offline**: útil para reproducir resultados de IDQL dentro del marco Mulligan con los conjuntos de teleoperación y DAgger públicos.
- **Destilación o generación de datasets sintéticos**: los 5 checkpoints pueden usarse para producir rollouts etiquetados por éxito, alimentando entrenamientos posteriores (como los `c03-baseline-policy-rollouts`).
- **Análisis de robustez por semilla**: comparando seeds 1 a 5 se mide varianza entre 7373 y 7606 éxitos sobre 8000 episodios, útil para decidir número de semillas en experimentos nuevos.
- **Base para transferencia sim-to-real**: siendo un modelo estrictamente basado en estado, su simplicidad (sin percepción visual) facilita portarlo a entornos con observaciones limpias y control de bajo nivel.
- **Reproducción en pipelines de CI de investigación**: el tamaño del repo (1,4 GB) y el formato estándar PyTorch permiten integrar la política en scripts de validación automatizada.

## Benchmarks y rendimiento

Evaluación en la rejilla de estados iniciales reservada (`sim-square-narrow-r00-r03-eval`), 8000 episodios por semilla:

| Seed | Éxitos | Tasa de éxito |
|---|---|---|
| seed-1 | 7448/8000 | 93,10 % |
| seed-2 | 7606/8000 | 95,08 % |
| seed-3 | 7373/8000 | 92,16 % |
| seed-4 | 7558/8000 | 94,48 % |
| seed-5 | 7575/8000 | 94,69 % |

Media aproximada: 94,90 %. No hay resultados de otros modelos publicados en la model card, por lo que no se pueden construir comparativas numéricas.

## Requisitos de hardware

- **VRAM**: no se reporta; al ser un actor de difusión de control (estado-a-acción), el tamaño se ha de inferir del repo de 1,4 GB (cinco checkpoints y normalizadores). Probablemente cabe en consumer GPU (RTX 3060 o superior) según el número de parámetros real, aunque no disponible.
- **GPU recomendadas**: no disponible. Por el tipo de modelo, cualquier GPU con soporte de PyTorch CUDA (RTX 4090, A100, H100) funciona; en CPU es viable para inferencia de baja frecuencia.
- **Opciones de despliegue**: PyTorch (`.pt` con pickle). No hay GGUF, ONNX, NI TensorRT publicados; se integra en el entorno de simulación Mulligan.
- **Latencia y throughput**: no disponibles. La decodificación por difusión requiere varios pasos de denoising por acción; el coste crece con el número de pasos y el número de candidatas evaluadas por el crítico.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Éxito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mulligan/...-idql (este) | IDQL (actor de difusión + IQL) | `sim-square-narrow` | ~94,9 % media (5 seeds) | MIT | HF |
| Otros agentes de la campaña Mulligan (variantes c00-c03) | Varias políticas offline | `sim-square-narrow` | no disponible en la info | MIT | HF (organización mulligan) |
| Otros IDs de Hugging Face de robótica (organización mulligan) | Políticas IDQL/IL | otras tareas Mulligan | no disponible | MIT | HF |

No se dispone de datos en la información proporcionada para comparar con alternativas de la literatura (por ejemplo, IQL, CQL o difusión puras) en la misma tarea.

## Limitaciones y advertencias

- **Modelo específico de tarea**: solo aplicable a `sim-square-narrow` en el entorno Mulligan; no generaliza sin reentrenamiento.
- **Sin percepción visual**: entradas estrictamente basadas en estado; no aplicable a entornos de cámara.
- **Riesgo de alucinación** no aplica en sentido lingüístico, pero sí existe deriva de política fuera de la distribución de estados de entrenamiento; los datos DAgger mitigan parcialmente este problema.
- **Estocasticidad por semilla**: la tasa de éxito varía entre el 92,16 % y el 95,08 % según la semilla; conviene reportar medias o intervalos de confianza.
- **Checkpoint PyTorch pickle**: la model card advierte explícitamente de cargar `.pt` solo en entornos de confianza por riesgo de ejecución de código al unpickle.
- **Licencia**: MIT, uso comercial permitido manteniendo del aviso de copyright y la licencia.
- **Contexto**: no aplica ninguna ventana de contexto; no se han probado secuencias ni tareas mixtas.
- **Sin cuantizaciones oficiales**: no hay versiones GGUF o ONNX; el despliegue en CPU puede requerir exportación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r03-baseline-repair-r3roll-idql
- Paper: https://arxiv.org/abs/2610.05882 (arXiv:2610.05882)
- Código: https://github.com/ankile/mulligan
- Web del proyecto: https://mulligan.page
- Evaluaciones: https://arena.mulligan.page
- Organización de datasets: https://huggingface.co/mulligan
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Datasets de entrenamiento:
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-baseline-policy-rollouts
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-baseline
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-baseline-policy-rollouts
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-dagger-baseline
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-baseline-policy-rollouts
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-dagger-baseline
