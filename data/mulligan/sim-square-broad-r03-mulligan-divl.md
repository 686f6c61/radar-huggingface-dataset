# mulligan/sim-square-broad-r03-mulligan-divl

## Resumen

`sim-square-broad-r03-mulligan-divl` es un checkpoint de política para robótica del proyecto Mulligan (arXiv:2610.05882), no un modelo de lenguaje. Se trata de un agente basado en estado (state-based agent) que combina un actor de difusión congelado, heredado del modelo `sim-square-broad-r03-mulligan-idql`, con un crítico distribucional DIVL (Distributional Implicit Value Learning). El modelo resuelve la tarea de control robótico `sim-square-broad` en simulación, y se publica como parte de la ronda R3 de la campaña `square_broad_r3_mulligan_with_cf_human_only`.

El repositorio incluye cinco checkpoints (uno por semilla: 1 a 5), todos en el paso de entrenamiento 250001, con ficheros `policy.pt` y `stats.json`. El interés actual del modelo radica en que documenta un resultado reproductible de aprendizaje por refuerzo offline/iterativo con DAgger y rollouts de política, evaluado sobre una rejilla de estados iniciales reservada con 30 000 episodios por semilla y tasas de éxito entre el 85,26 % y el 89,42 %.

Al ser un agente de política para robótica y no un modelo generativo de texto, muchas de las especificaciones habituales (parámetros, contexto, cuantización, idiomas) no aplican o no están disponibles en la información publicada. El tamaño del repositorio es de 1,4 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente basado en estado con actor de difusión congelado y crítico distribucional DIVL |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control; no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`policy.pt`) y `stats.json`; metadatos y SHA-256 en `release.json` |

## Arquitectura y entrenamiento

El modelo es un agente de control para la tarea simulada `sim-square-broad`. La política combina un actor de difusión congelado (procedente del checkpoint `sim-square-broad-r03-mulligan-idql`) con un crítico distribucional DIVL, que estima la distribución del retorno en lugar de un valor escalar. El entrenamiento se realizó hasta el paso 250001 en la celda de campaña `square_broad_r3_mulligan_with_cf_human_only`, con cinco semillas independientes (1 a 5), cada una en su propia carpeta con su configuración de ejecución (`release/run-configs/sim-square-broad-r03-mulligan-divl__seed-N.json`).

Los datos de entrenamiento provienen de siete conjuntos del proyecto Mulligan: teleoperación inicial (`sim-square-broad-c00-teleop-sobol`), datos DAgger en las rondas c01, c02 y c03 (`sim-square-broad-c0N-dagger-mulligan`) y rollouts de política en las rondas c01, c02 y c03 (`sim-square-broad-c0N-sobol-policy-rollouts` y `sim-square-broad-c0N-mulligan-policy-rollouts`). No se especifica en la información disponible el número de transiciones, la composición exacta del dataset ni si hubo fases de RLHF o DPO (no aplicables a un agente de control).

## Capacidades

- Control robótico en simulación para la tarea `sim-square-broad` a partir del estado del entorno.
- Política estocástica basada en actor de difusión, con crítico distribucional DIVL para estimación de valor.
- Entrenamiento iterativo con DAgger y rollouts de política (rondas c01 a c03).
- Evaluación reproducible sobre rejilla de estados iniciales reservada (30 000 episodios por semilla).
- No soporta generación de texto, tool calling, agentes conversacionales ni capacidades multilingües.
- No dispone de modo de razonamiento explícito ni capacidades de visión o audio.

## Casos de uso

- Evaluación comparativa de algoritmos de RL offline: el checkpoint sirve como referencia de la variante DIVL frente a IDQL y otras variantes de la misma campaña, con métricas de éxito documentadas por semilla.
- Reproducción de experimentos de investigación: los run configs del repositorio de código permiten reentrenar cada semilla y validar los resultados publicados en Policy Arena.
- Estudio de críticos distribucionales: el par actor de difusión congelado + crítico DIVL permite analizar cómo la estimación distribucional del retorno afecta a la política en tareas de manipulación simulada.
- Benchmarking de pipelines de DAgger: los datos de las rondas c01 a c03 y los rollouts asociados permiten medir el impacto de cada iteración de agregación de datos sobre la tasa de éxito.
- Integración en un banco de pruebas de políticas robóticas: el modelo puede cargarse en el entorno de simulación `sim-square-broad` para comparar políticas mediante la rejilla de evaluación reservada.
- Análisis de robustez entre semillas: al publicarse cinco semillas con evaluaciones independientes, el modelo permite estudiar la varianza del entrenamiento en un mismo ajuste de hiperparámetros.

## Benchmarks y rendimiento

Evaluación sobre la rejilla de estados iniciales reservada del conjunto `sim-square-broad-r00-r03-eval` (N = 32 por semilla, 30 000 episodios por semilla):

| Semilla | N | Éxitos | Tasa de éxito |
|---|---|---|---|
| seed-1 | 32 | 25578/30000 | 85,26 % |
| seed-2 | 32 | 25604/30000 | 85,35 % |
| seed-3 | 32 | 26827/30000 | 89,42 % |
| seed-4 | 32 | 25920/30000 | 86,40 % |
| seed-5 | 32 | 25599/30000 | 85,33 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un modelo de lenguaje. No se proporcionan comparaciones directas con IDQL u otras variantes en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 1,4 GB (cinco checkpoints), pero no se detalla el tamaño por checkpoint ni la memoria necesaria en ejecución.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante PyTorch (`policy.pt` es un pickle de PyTorch y debe cargarse solo en entornos de confianza); no se documentan servidores de inferencia como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sim-square-broad-r03-mulligan-divl | Agente de control (actor de difusión + crítico DIVL) | no disponible | no aplica | 85,26–89,42 % de éxito en `sim-square-broad-r00-r03-eval` | MIT | Hugging Face |
| sim-square-broad-r03-mulligan-idql | Agente de control (origen del actor congelado) | no disponible | no aplica | no disponible en la información proporcionada | MIT | Hugging Face |
| Otras variantes de la campaña `square_broad_r3` | Agentes de control | no disponible | no aplica | no disponible en la información proporcionada | no disponible | Policy Arena |

No se dispone de datos suficientes para comparar con alternativas externas al proyecto Mulligan.

## Limitaciones y advertencias

- El modelo es un agente de control específico para la tarea `sim-square-broad`; no es un modelo de lenguaje y no debe evaluarse con benchmarks de texto.
- Los ficheros `.pt` son pickles de PyTorch: deben cargarse únicamente en entornos de confianza, tal como advierte la model card.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma porque no aplican a este tipo de modelo.
- La generalización fuera de la distribución de estados iniciales evaluada no está documentada.
- La licencia MIT permite uso comercial, pero el modelo está entrenado en simulación y no se aportan evidencias de transferencia a un robot físico.
- Los datos de entrenamiento provienen de conjuntos del propio proyecto Mulligan; su disponibilidad y licencias deben verificarse antes de reutilizarlos.
- No se proporcionan métricas de latencia, throughput ni requisitos de hardware para producción.

## Enlaces

- Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r03-mulligan-divl
- Checkpoint del actor congelado (IDQL): https://huggingface.co/mulligan/sim-square-broad-r03-mulligan-idql
- Paper: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Proyecto: https://mulligan.page
- Evaluaciones: https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Conjunto de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Datos de entrenamiento:
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-mulligan
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c01-sobol-policy-rollouts
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c02-dagger-mulligan
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c02-mulligan-policy-rollouts
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c03-dagger-mulligan
  - https://huggingface.co/datasets/mulligan/sim-square-broad-c03-mulligan-policy-rollouts
