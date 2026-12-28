# mulligan/sim-square-narrow-r01-auto-iql-n32-idql

## Resumen

`mulligan/sim-square-narrow-r01-auto-iql-n32-idql` es un agente de aprendizaje por refuerzo offline basado en estado (no en imagen) para la tarea robótica simulada `sim-square-narrow`, perteneciente al proyecto Mulligan (arXiv:2610.05882). Lo publica el usuario `mulligan` en Hugging Face como parte de una campaña de experimentos donde se comparan distintas recetas de entrenamiento para una misma tarea de manipulación simulada.

El modelo implementa una política IDQL (Implicit Q-Learning con actor de difusión): un actor de difusión entrenado junto a un crítico escalar IQL. Los artefactos del repositorio (1,4 GB) son checkpoints de PyTorch (`policy.pt`) acompañados de normalizadores (`stats.json`), distribuidos en cinco carpetas, una por semilla (seeds 1 a 5), todos en el paso de entrenamiento 150001.

Su interés ahora es metodológico: forma parte de una cuadrícula de evaluaciones ("Policy Arena") pensada para estudiar la reproducibilidad y la varianza entre semillas de algoritmos de RL offline aplicados a robótica simulada. No es un modelo de lenguaje: no genera texto ni código y no tiene ventana de contexto conversacional; es un controlador de política para una tarea específica de un entorno simulado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion con critico escalar IQL (agente IDQL, politica basada en estado) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; politica de horizonte de episodio de la tarea) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de control robótico, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | Checkpoint de PyTorch (`policy.pt`, pickle de PyTorch) y normalizadores (`stats.json`); metadatos SHA-256 en `release.json` |

## Arquitectura y entrenamiento

Según la model card, se trata de un agente IDQL en un entorno de estados: un actor de difusión que modela la distribución de acciones y un crítico escalar entrenado con IQL (Implicit Q-Learning). No se detalla el número de capas, la dimensión de las embedding o el tamaño de la red del actor ni del crítico.

El entrenamiento se realizó durante 150001 pasos y emplea dos datasets: `sim-square-narrow-c00-teleop-baseline` (teleoperación de referencia) y `sim-square-narrow-c01-auto-iql-n32-policy-rollouts` (rollouts de políticas). El brazo experimental se denomina `auto-iql-n32` y la celda de campaña `square_narrow_r1_auto_iql_n32`. Se liberan cinco semillas independientes. La model card indica que las recetas para reproducir cada checkpoint están en el repositorio de código Mulligan y que los ficheros `.pt` son pickles de PyTorch, por lo que deben cargarse solo en entornos de confianza.

## Capacidades

- Control robótico de política en el entorno simulado `sim-square-narrow` (tarea de manipulación de tipo "square" en ranura estrecha, según la nomenclatura del proyecto).
- Toma de decisiones basada en observaciones de estado (no en imagen), con generación de acciones mediante muestreo del actor de difusión.
- Evaluación reproducible en una cuadrícula de estados iniciales reservada (held-out initial-state grid).
- Publicación de cinco semillas para medir varianza y robustez del entrenamiento.
- No dispone de herramientas de tool calling, agentes de texto, capacidades multilingües, visión, audio ni modo de razonamiento.

## Casos de uso

- Investigación en RL offline: comparar la receta IDQL con variantes alternativas dentro de la campaña Mulligan usando los cinco checkpoints liberados y sus recetas de entrenamiento para medir sensibilidad a la semilla.
- Reproducción de resultados: entrenar de nuevo cada semilla a partir de los run configs del repositorio de código y contrastar contra los resultados de evaluación publicados.
- Estudio de varianza entre semillas: analizar el rango de tasas de éxito (de 5501/8000 a 6135/8000 en el grupo de evaluación) para caracterizar la estabilidad del algoritmo.
- Benchmarking de algoritmos de RL offline: usar la tarea `sim-square-narrow` como banco de pruebas controlado para comparar IDQL, IQL y otros métodos bajo una misma cuadrícula de estados iniciales.
- Evaluación en simulador de manipulación: integrar la política en un bucle de simulación con observaciones de estado para medir tasas de éxito en episodios nuevos.
- Análisis de políticas de datos: relacionar los datasets de teleoperación y de rollouts de política (`c01`, `c02`) con el rendimiento final del agente.
- Reproducción de infraestructura: verificar la integridad de los artefactos mediante los hashes SHA-256 de `release.json` en despliegues internos.

## Benchmarks y rendimiento

Los resultados de evaluación publicados en la model card consisten en conteos de éxito sobre una cuadrícula reservada de estados iniciales (N = 32) del dataset `sim-square-narrow-r00-r03-eval`:

| Carpeta | N | Éxitos |
|---|---|---|
| `seed-1` | 32 | 6086/8000 |
| `seed-2` | 32 | 5794/8000 |
| `seed-3` | 32 | 5501/8000 |
| `seed-4` | 32 | 6097/8000 |
| `seed-5` | 32 | 6135/8000 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) porque el modelo no es de lenguaje. Tampoco se ofrece comparativa numérica frente a otros algoritmos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 1,4 GB y contiene cinco checkpoints de PyTorch (uno por semilla), lo que sugiere un tamaño por checkpoint del orden de cientos de MB, pero no se especifica la arquitectura exacta.
- GPU recomendadas: no disponible. Al ser una política de estado sin procesamiento de imagen ni de lenguaje, la inferencia puede ejecutarse previsiblemente en GPU de consumo (por ejemplo, RTX 4090) o incluso en CPU, aunque no hay datos confirmados en la información disponible.
- Opciones de despliegue: carga directa de `policy.pt` en PyTorch junto con `stats.json` para los normalizadores; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables).
- Latencia y throughput estimados: no disponible. La inferencia del actor de difusión implica varios pasos de muestreo, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Categoría | Parámetros | Contexto / Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sim-square-narrow-r01-auto-iql-n32-idql` | RL offline, IDQL, estado | no disponible | `sim-square-narrow` | MIT | Hugging Face |
| Otras celdas de la campaña Mulligan (por ejemplo `c01`, `c02`) | RL offline, estado | no disponible | `sim-square-narrow` | MIT | Hugging Face (org `mulligan`) |
| Algoritmos de referencia IQL / IDQL | RL offline, estado | no disponible | Distintas tareas simuladas | varía | Repositorios de código |

La información disponible no incluye tablas comparativas con métodos alternativos; las únicas referencias son las otras celdas de la misma campaña Mulligan, cuyos datos no se detallan aquí.

## Limitaciones y advertencias

- Política especializada: está entrenada únicamente para la tarea `sim-square-narrow` en simulación; no es transferible sin reentrenamiento a otros entornos ni a robots reales.
- Dependencia del estado: requiere observaciones de estado del simulador; no procesa imágenes ni texto.
- Varianza entre semillas: la tasa de éxito varía entre 5501/8000 y 6135/8000 según la semilla, lo que indica una dispersión no trivial en el resultado.
- Riesgo de seguridad al cargar pesos: los ficheros `.pt` son pickles de PyTorch; la model card advierte explícitamente de cargarlos solo en entornos de confianza.
- Reproducibilidad condicionada: las recetas de entrenamiento viven en el repositorio de código Mulligan; sin ellos no se pueden replicar los checkpoints exactamente.
- Ausencia de datos completos: no se detallan arquitectura de red, parámetros, datos de entrenamiento en número de pasos por muestra ni métricas detalladas por episodio.
- Restricciones de licencia: MIT permite uso comercial siempre que se conserve el aviso de copyright; no se indican restricciones adicionales en la información disponible.
- Sesgos conocidos: no se han documentado sesgos en la información disponible; al ser un modelo de control, sus sesgos provienen de la distribución de los datos de teleoperación y rollouts empleados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r01-auto-iql-n32-idql
- Organización Mulligan en Hugging Face: https://huggingface.co/mulligan
- Paper: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Dataset `sim-square-narrow-c00-teleop-baseline`: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Dataset `sim-square-narrow-c01-auto-iql-n32-policy-rollouts`: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-auto-iql-n32-policy-rollouts
- Dataset `sim-square-narrow-c02-auto-iql-n32-policy-rollouts`: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-auto-iql-n32-policy-rollouts
- Dataset `sim-square-narrow-r00-r03-eval`: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
