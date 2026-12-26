# mulligan/sim-square-broad-r02-sobol-with-cf-idql

## Resumen
`mulligan/sim-square-broad-r02-sobol-with-cf-idql` es un agente de aprendizaje por refuerzo offline para robótica simulada, desarrollado por el proyecto Mulligan (arXiv:2610.05882). Se trata de un agente IDQL (Implicit Q-Learning con actor de difusión) basado en estado, entrenado para la tarea `sim-square-broad`, no un modelo de lenguaje.

El checkpoint contiene un actor de difusión y un crítico escalar IQL implementados en PyTorch (`policy.pt` junto con normalizadores `stats.json`). El repositorio ocupa 1,4 GB e incluye cinco semillas de entrenamiento (seed-1 a seed-5), evaluadas en el paso 250001, dentro de la ronda R2 y el brazo `sobol-with-cf` de la campaña `square_broad_r2_sobol_with_cf_human_only`.

Es relevante para investigadores en robótica y aprendizaje por refuerzo offline que quieran reproducir o comparar políticas IDQL entrenadas con datos de teleoperación, DAgger y rollouts de política; la licencia MIT facilita su reutilización en experimentos y evaluación en el Policy Arena del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion con critico escalar IQL (IDQL), basado en estado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (politica de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en `policy.pt`) |
| Idiomas soportados | no aplica (politica robotica) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`policy.pt`) + normalizadores `stats.json` |
| Tamano del repositorio | 1,4 GB |
| Tarea | sim-square-broad |
| Semillas incluidas | 1, 2, 3, 4, 5 |
| Paso de entrenamiento | 250001 |

## Arquitectura y entrenamiento
El agente sigue el esquema IDQL: un actor de difusión que modela la distribución de acciones y un crítico escalar IQL que permite extraer políticas de alta calidad a partir de datos offline sin requirir interacción online durante el entrenamiento. El agente opera sobre observaciones de estado (no vision), coherente con la etiqueta "State-based IDQL agent" de la model card.

Los datos de entrenamiento combinan cinco conjuntos del proyecto Mulligan: teleoperación (`sim-square-broad-c00-teleop-sobol`), recogida DAgger con correcciones humanas (`c01-dagger-sobol-with-cf` y `c02-dagger-sobol-with-cf`) y rollouts de política (`c01-sobol-policy-rollouts` y `c02-mulligan-policy-rollouts`). La model card no detalla el numero total de transiciones, la composicion exacta de las mezclas ni hiperparametros; los run configs que reproducen cada checkpoint estan en el repositorio de codigo de Mulligan. Se publican cinco semillas para medir varianza entre ejecuciones.

## Capacidades
- Control robótico continuo basado en estado para la tarea de simulación `sim-square-broad`.
- Generación de acciones mediante un actor de difusión condicionado a la observación.
- Extracción de política offline con crítico escalar IQL (sin entrenamiento online).
- Reproducibilidad por semilla: cinco checkpoints independientes.
- Integración con el flujo de evaluación del proyecto Mulligan (Policy Arena) y con los datasets asociados.
- No dispone de capacidades de lenguaje, visión, tool calling ni agentes conversacionales.

## Casos de uso
- Reproducción de resultados de investigación: cargar `seed-1` a `seed-5` y evaluar en `sim-square-broad` para reproducir las métricas de la ronda R2.
- Comparación de algoritmos offline: usar este agente IDQL como línea base frente a otros brazos de la campaña `square_broad_r2` para medir el efecto de la recogida DAgger con correcciones humanas.
- Evaluación en Policy Arena: registrar el checkpoint en la arena del proyecto para obtener evaluaciones estandarizadas frente a otras políticas.
- Estudio de varianza entre semillas: analizar la dispersión de rendimiento entre los cinco checkpoints con el mismo config de entrenamiento.
- Reentrenamiento con nuevos datos: partir de este config y de los datasets publicados para incorporar datos propios de teleoperación o DAgger.
- Investigación en robótica offline: usar el actor de difusión y el crítico IQL como referencia para experimentos de RL offline en entornos de manipulación simulados.
- Benchmarking de sistemas de control: servir como política de referencia en pruebas comparativas de sim-to-real o de transferencia entre entornos de simulación.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente remite a las evaluaciones del Policy Arena y al dataset `sim-square-broad-r00-r03-eval`, sin cifras concretas.

## Requisitos de hardware
- VRAM estimada: no disponible en la model card; el repositorio ocupa 1,4 GB, pero el tamaño de cada checkpoint `policy.pt` no se detalla.
- GPU recomendadas: no especificadas; con un actor de difusión de política de control, una GPU consumer (RTX 3060/4090) debería bastar según el tamaño real del checkpoint, aunque no hay dato confirmado.
- Cabe en GPU consumer: probablemente sí, pero no confirmado en la informacion disponible.
- Opciones de despliegue: inferencia directa con PyTorch (checkpoint pickle `policy.pt` y normalizadores `stats.json`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un agente de control).
- Latencia y throughput: no disponibles.
- Advertencia de seguridad: los `.pt` son pickles de PyTorch; cargarlos solo en entornos de confianza. Se incluye `release.json` con SHA-256 de cada archivo.

## Comparativa con modelos similares
No se dispone en la informacion de otros agentes publicados en la misma campaña ni de métricas comparativas. La comparación fiable queda pendiente de los resultados del Policy Arena.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sim-square-broad-r02-sobol-with-cf-idql | no disponible | no aplica | no disponible | MIT | Hugging Face |
| Otros brazos de la campaña square_broad_r2 | no disponible | no aplica | no disponible | MIT (presumible) | no disponible |
| Otras politicas IDQL de Mulligan | no disponible | no aplica | no disponible | MIT (presumible) | no disponible |

## Limitaciones y advertencias
- Solo funciona en la tarea simulada `sim-square-broad`; no es un modelo general.
- Política basada en estado: no procesa imágenes ni lenguaje.
- La model card no documenta sesgos, riesgo de alucinación ni limitaciones específicas de transferencia sim-to-real.
- No hay métricas de rendimiento publicadas en la información disponible; la calidad real del agente solo puede conocerse a través del Policy Arena.
- Los archivos `.pt` son pickles de PyTorch: riesgo de ejecución arbitraria si se cargan de fuentes no confiables.
- Licencia MIT: permite uso comercial, pero no se especifican garantías ni condiciones adicionales de atribución más allá de la propia licencia.
- Los configs de entrenamiento están en el repositorio de código, no en el repo de pesos; para reproducir hace falta clonar Mulligan.

## Enlaces
- Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r02-sobol-with-cf-idql
- Proyecto Mulligan: https://mulligan.page
- Paper: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Policy Arena: https://arena.mulligan.page
- Organización Mulligan en Hugging Face: https://huggingface.co/mulligan
- Datasets de entrenamiento:
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-sobol-with-cf
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c01-sobol-policy-rollouts
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c02-dagger-sobol-with-cf
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c02-mulligan-policy-rollouts
- Dataset de evaluación referenciado: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
