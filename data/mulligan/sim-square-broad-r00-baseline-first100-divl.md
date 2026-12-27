# mulligan/sim-square-broad-r00-baseline-first100-divl

## Resumen

`sim-square-broad-r00-baseline-first100-divl` es un agente de control robótico basado en estado, publicado por el usuario `mulligan` dentro del proyecto Mulligan (arXiv:2610.05882, repositorio `ankile/mulligan`). Corresponde a la tarea de simulación `sim-square-broad` y a la ronda de modelos R0, en la celda de campaña `square_broad_r0_first100_baseline_uniform`. No es un modelo de lenguaje: el repositorio contiene pesos de una política de difusión congelada (`policy.pt`) y estadísticas normalizadas (`stats.json`), organizados en cinco carpetas, una por semilla (seeds 1 a 5), tras 250001 pasos de entrenamiento.

La contribución técnica es la sustitución del crítico de la política por un crítico distribucional DIVL, manteniendo congelado el actor de difusión heredado del modelo `sim-square-broad-r00-baseline-first100-idql`. El objetivo es servir de línea base reproducible (baseline) frente a la que comparar variantes de la campaña Mulligan, con evaluaciones liberadas por rollout en el conjunto `sim-square-broad-r00-r03-eval`.

Es relevante ahora porque permite reproducir y auditar resultados de aprendizaje por refuerzo robótico con trazabilidad completa: configuración de ejecución por semilla, hashes SHA-256 en `release.json`, datos de entrenamiento enlazados y evaluaciones abiertas en Policy Arena. El tamaño del repositorio es de 1,4 GB y la licencia es MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de difusión congelada (capa de actor) más crítico distribucional DIVL; agente basado en estado, no en lenguaje |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada basada en estado, sin ventana de contexto textual) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (modelo robótico sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`) y JSON (`stats.json`) |

## Arquitectura y entrenamiento

El modelo combina un actor de política de difusión congelado, heredado del checkpoint `sim-square-broad-r00-baseline-first100-idql`, con un crítico distribucional DIVL entrenado sobre la tarea `sim-square-broad`. El paquete incluye `policy.pt` y `stats.json` por semilla. Se entrenó a 250001 pasos en la celda de campaña `square_broad_r0_first100_baseline_uniform`, con cinco semillas independientes (1 a 5), cada una con su fichero de configuración de ejecución en `release/run-configs/`.

Los datos de entrenamiento proceden del conjunto `sim-square-broad-c00-teleop-baseline-first100`, compuesto por teleoperaciones base de los primeros 100 episodios. La evaluación se realizó sobre una rejilla de estados iniciales mantenidos fuera de muestra (`sim-square-broad-r00-r03-eval`), con 32 rollouts por semilla y 30000 episodios registrados por semilla. No se dispone de información sobre número total de tokens o pasos de entorno, composición detallada del dataset, o uso de RLHF/DPO (no aplicable a un agente robótico de control).

## Capacidades

- Control robótico basado en estado para la tarea de simulación `sim-square-broad`.
- Ejecución de una política de difusión congelada con crítico distribucional DIVL para estimación de valor.
- Soporte de múltiples semillas reproducibles (seed-1 a seed-5) con configuraciones de ejecución versionadas.
- Trazabilidad de pesos mediante hashes SHA-256 en `release.json`.
- Evaluación reproducible sobre rejilla de estados iniciales held-out con resultados por rollout publicados.
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas, visión, tool calling, agentes conversacionales ni capacidades multilingües.

## Casos de uso

- Línea base reproducible para experimentos RL: usar los cinco checkpoints como referencia fija al comparar nuevas variantes de crítico o actor en la tarea `sim-square-broad`, gracias a que cada semilla tiene su configuración de ejecución y evaluación publicada.
- Evaluación de críticos distribucionales: emplear `policy.pt` y `stats.json` para medir la calidad de estimaciones de valor DIVL frente a alternativas (por ejemplo, la variante `idql` del mismo actor) sobre la rejilla held-out.
- Auditoría de reproducibilidad: verificar la integridad de los pesos con los hashes SHA-256 de `release.json` antes de reentrenar con las recetas del repositorio `ankile/mulligan`.
- Estudio de sensibilidad a semilla: analizar la dispersión de éxito entre las cinco semillas (de 5506 a 6632 éxitos sobre 30000 episodios en la evaluación) para caracterizar la varianza del algoritmo.
- Benchmark interno de políticas robóticas: integrar el modelo en un pipeline de comparación automática contra otros checkpoints de la campaña Mulligan usando el conjunto `sim-square-broad-r00-r03-eval`.
- Investigación en simulación de manipulación: emplear el agente como componente de control en entornos simulados de la tarea `sim-square-broad` para estudiar generalización a estados iniciales no vistos.

## Benchmarks y rendimiento

Resultados de evaluación sobre la rejilla held-out `sim-square-broad-r00-r03-eval` (N=32 rollouts iniciales por semilla; éxitos sobre 30000 episodios registrados):

| Semilla | N | Éxitos / Total | Tasa de éxito |
|---|---|---|---|
| seed-1 | 32 | 5788/30000 | 19,29 % |
| seed-2 | 32 | 6214/30000 | 20,71 % |
| seed-3 | 32 | 5506/30000 | 18,35 % |
| seed-4 | 32 | 5849/30000 | 19,50 % |
| seed-5 | 32 | 6632/30000 | 22,11 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; estos no aplican a un agente robótico de control.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 1,4 GB en disco, pero no se detalla el desglose por checkpoint ni el consumo en ejecución.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga directa de los ficheros `.pt` con PyTorch en un entorno de confianza (el autor advierte que son pickles de PyTorch); no se documentan servidores de inferencia como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tarea | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sim-square-broad-r00-baseline-first100-divl` (este) | `sim-square-broad` | Actor de difusión congelado + crítico DIVL | No aplica | MIT | Hugging Face |
| `sim-square-broad-r00-baseline-first100-idql` | `sim-square-broad` | Actor de difusión congelado + crítico IDQL (origen del actor) | No aplica | No disponible en la información | Hugging Face |
| Otras variantes de la campaña Mulligan R0 | Tareas de simulación del proyecto | No disponible | No aplica | No disponible | Organización `mulligan` en Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que no se incluye comparación numérica.

## Limitaciones y advertencias

- Los ficheros `.pt` son pickles de PyTorch; deben cargarse únicamente en entornos de confianza por riesgo de ejecución de código arbitrario.
- El modelo está especializado en una única tarea de simulación (`sim-square-broad`) y no generaliza a otras tareas ni dominios sin reentrenamiento.
- La tasa de éxito en evaluación es moderada (entre el 18,35 % y el 22,11 % según semilla), con dispersión apreciable entre semillas.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma porque el modelo no procesa lenguaje natural.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en entornos reales fuera de simulación.
- No se dispone de información sobre el número de parámetros, requisitos de hardware ni latencia, lo que dificulta planificar despliegues en producción.
- La evaluación se limita a una rejilla de estados iniciales held-out con 32 rollouts por semilla; no se documentan pruebas en entornos físicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r00-baseline-first100-divl
- Actor de origen (IDQL): https://huggingface.co/mulligan/sim-square-broad-r00-baseline-first100-idql
- Dataset de entrenamiento: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline-first100
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Organización en Hugging Face: https://huggingface.co/mulligan
- Paper: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Sitio del proyecto: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
