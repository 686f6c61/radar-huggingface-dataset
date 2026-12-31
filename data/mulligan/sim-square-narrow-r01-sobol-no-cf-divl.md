# mulligan/sim-square-narrow-r01-sobol-no-cf-divl

## Resumen

`mulligan/sim-square-narrow-r01-sobol-no-cf-divl` es un agente basado en estado para la tarea robótica simulada `sim-square-narrow`, publicado por el autor `mulligan` como parte del proyecto Mulligan (arXiv:2610.05882). No es un modelo de lenguaje: es un checkpoint de política entrenada con aprendizaje por refuerzo, formado por un actor de difusión congelado heredado del modelo `sim-square-narrow-r01-sobol-no-cf-idql` y un crítico distribucional DIVL (`policy.pt`, `stats.json`).

El repositorio contiene cinco semillas (seed-1 a seed-5), cada una en su propia carpeta, entrenadas hasta el paso 150001 y evaluadas sobre una rejilla de estados iniciales reservada. Los resultados de evaluación son muy altos: entre 7072 y 7266 éxitos sobre 8000 episodios por semilla (aproximadamente 88,4 % a 90,8 % de tasa de éxito). Es relevante para investigadores en robótica y RL offline que quieran reproducir o comparar recetas de entrenamiento de políticas sobre el benchmark Mulligan.

El tamaño del repositorio es de 1,4 GB y la licencia es MIT. No se dispone de información sobre arquitectura de red, número de parámetros ni longitud de contexto, ya que la model card no la proporciona.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (actor de difusion congelado y critico distribucional DIVL; detalles de red no publicados) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (modelo basado en estado, no en texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`, `stats.json`); los `.pt` son pickles de PyTorch |

## Arquitectura y entrenamiento

El modelo sigue el esquema DIVL (distributional value learning) del proyecto Mulligan: mantiene un actor de difusión congelado, tomado del checkpoint `sim-square-narrow-r01-sobol-no-cf-idql`, y entrena únicamente un crítico distribucional sobre él. La tarea es `sim-square-narrow`, en la ronda R1, con el brazo experimental `sobol-no-cf` y la celda de campaña `square_narrow_r1_sobol_no_cf_human_only`. Se entrenaron cinco semillas independientes hasta el paso 150001.

Los datos de entrenamiento proceden de tres datasets del proyecto: `sim-square-narrow-c00-teleop-sobol`, `sim-square-narrow-c01-dagger-sobol-no-cf` y `sim-square-narrow-c01-sobol-policy-rollouts`. No se especifica en la información disponible el número de tokens ni la composición detallada de los datos, ni si se emplearon técnicas como RLHF o DPO (no aplicables a un modelo de robótica). Las configuraciones de ejecución por semilla están en el repositorio de código de Mulligan (`release/run-configs/`), y las recetas permiten reentrenar cada checkpoint.

## Capacidades

- Control de política en el entorno simulado `sim-square-narrow` a partir de observaciones de estado.
- Evaluación sobre rejillas de estados iniciales reservados con resultados por episodio registrados en el dataset `sim-square-narrow-r00-r03-eval`.
- Reproducibilidad mediante cinco semillas independientes con configuraciones de ejecución publicadas.
- Integración con el ecosistema Mulligan: datasets, configuraciones de ejecución y evaluaciones en Policy Arena.
- Capacidades de lenguaje, visión, audio, tool calling, agentes multi-paso y multilingüismo: no disponibles (no es un modelo de lenguaje).

## Casos de uso

- Investigación en aprendizaje por refuerzo offline: el checkpoint sirve como referencia para comparar recetas DIVL frente a otras variantes del proyecto Mulligan sobre la misma tarea `sim-square-narrow`.
- Reproducción de experimentos: las configuraciones de ejecución por semilla permiten reentrenar cada checkpoint y verificar los resultados publicados.
- Evaluación estandarizada en robótica simulada: los episodios de evaluación sobre la rejilla de estados iniciales reservados permiten medir tasas de éxito de forma comparable entre métodos.
- Análisis de robustez entre semillas: disponer de cinco semillas con tasas de éxito entre 7072/8000 y 7266/8000 permite estudiar la varianza del entrenamiento.
- Estudio de críticos distribucionales: el crítico DIVL puede analizarse por separado del actor congelado para investigar estimación de valor en RL.
- Punto de partida para ajuste fino: al estar bajo licencia MIT, el checkpoint puede reutilizarse como base para experimentos posteriores en tareas relacionadas del benchmark Mulligan.
- Docencia y formación en RL aplicado a robótica: el conjunto de checkpoints, datasets y configuraciones constituye un ejemplo completo y reproducible de un pipeline de entrenamiento.

## Benchmarks y rendimiento

Evaluación sobre la rejilla de estados iniciales reservados (`sim-square-narrow-r00-r03-eval`), con N = 32 por semilla:

| Semilla | N | Exitos | Tasa de exito |
|---|---|---|---|
| seed-1 | 32 | 7072/8000 | 88,4 % |
| seed-2 | 32 | 7183/8000 | 89,8 % |
| seed-3 | 32 | 7266/8000 | 90,8 % |
| seed-4 | 32 | 7100/8000 | 88,8 % |
| seed-5 | 32 | 7215/8000 | 90,2 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 1,4 GB en disco para los cinco checkpoints.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, llama.cpp, Ollama, TGI); los pesos son pickles de PyTorch (`policy.pt`) que deben cargarse en un entorno de confianza con PyTorch.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sim-square-narrow-r01-sobol-no-cf-divl | sim-square-narrow | No disponible | No disponible | 88,4-90,8 % de exito | MIT | Hugging Face |
| sim-square-narrow-r01-sobol-no-cf-idql | sim-square-narrow | No disponible | No disponible | No disponible en la informacion | No disponible | Hugging Face (actor base) |
| Otras variantes de Mulligan | Tareas del benchmark | No disponible | No disponible | No disponible | No disponible | Organizacion mulligan en Hugging Face |

No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento con alternativas externas al proyecto.

## Limitaciones y advertencias

- Los archivos `.pt` son pickles de PyTorch: deben cargarse únicamente en entornos de confianza, tal como advierte la model card.
- El modelo está especializado exclusivamente en la tarea simulada `sim-square-narrow`; no es transferible sin ajuste a otras tareas ni a entornos reales.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma porque no es un modelo de lenguaje; no disponibles.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- No se publican detalles de arquitectura, número de parámetros ni requisitos de hardware, lo que dificulta la planificación de despliegues.
- Los resultados de evaluación proceden de una rejilla de estados iniciales reservados con N = 32 por semilla; la generalización fuera de esa distribución no está documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r01-sobol-no-cf-divl
- Actor base (IDQL): https://huggingface.co/mulligan/sim-square-narrow-r01-sobol-no-cf-idql
- Paper: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-sobol
- Dataset DAgger: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-sobol-no-cf
- Dataset de rollouts: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-sobol-policy-rollouts
