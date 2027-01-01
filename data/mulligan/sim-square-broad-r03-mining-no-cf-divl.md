# mulligan/sim-square-broad-r03-mining-no-cf-divl

## Resumen

`mulligan/sim-square-broad-r03-mining-no-cf-divl` es un agente de control robótico basado en estado (state-based) publicado por el autor `mulligan` como parte del proyecto Mulligan (arXiv:2610.05882). No es un modelo de lenguaje: es un checkpoint de política para la tarea de simulación `sim-square-broad`, en su ronda de entrenamiento R3 y brazo `mulligan-no-cf`. Combina el actor de difusión congelado del modelo padre con un crítico distribuido DIVL, y se distribuye con pesos en PyTorch (`policy.pt`) y estadísticas (`stats.json`).

El repositorio incluye cinco checkpoints independientes (uno por semilla, de `seed-1` a `seed-5`), todos en el paso de entrenamiento 250001. Cada checkpoint se entrenó con una configuración propia recogida en el repositorio de código de Mulligan, y se evaluó sobre una rejilla de estados iniciales held-out con 32 episodios por semilla.

Su relevancia es metodológica: forma parte de una campaña comparativa de agentes de imitación y refuerzo (teleoperación SoBol, DAgger, rollouts de política) para una misma tarea, lo que permite analizar la varianza entre semillas y la contribución del crítico DIVL frente a variantes como IDQL. El tamaño del repo es de 1,4 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusión congelado (heredado del modelo padre) más crítico DIVL distribuido; agente basado en estado |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: agente de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`policy.pt`) más `stats.json`; SHA-256 de cada fichero en `release.json` |

## Arquitectura y entrenamiento

El modelo es un agente de control basado en estado que mantiene congelado el actor de difusión del checkpoint padre `sim-square-broad-r03-mulligan-no-cf-idql` y añade un crítico DIVL de naturaleza distribuida. El nombre del brazo (`mulligan-no-cf`) indica que la variante no emplea una componente de contrafactual (CF) en el entrenamiento. El entrenamiento se realizó hasta el paso 250001 y se repitió con cinco semillas (1 a 5), generando cinco carpetas de checkpoint con configuraciones de ejecución propias (`release/run-configs/sim-square-broad-r03-mulligan-no-cf-divl__seed-N.json`).

Los datos de entrenamiento provienen de siete conjuntos de la organización `mulligan`: teleoperación SoBol (`sim-square-broad-c00-teleop-sobol`), agregación DAgger en tres iteraciones (`c01`, `c02`, `c03` con sufijo `dagger-mulligan-no-cf`) y rollouts de política en `c01`, `c02` y `c03`. No se han publicado en la información disponible el número de transiciones, la composición exacta del dataset ni si hubo fases de RLHF o DPO (no aplicables a un agente de control). La evaluación se realizó sobre la rejilla de estados iniciales held-out del dataset `sim-square-broad-r00-r03-eval`, con 32 episodios por semilla.

## Capacidades

- Control robótico basado en estado para la tarea de simulación `sim-square-broad`.
- Política de acción estocástica derivada de un actor de difusión congelado.
- Evaluación reproducible por semilla (cinco checkpoints independientes).
- Integración con el ecosistema Mulligan: configuraciones de ejecución, rejillas de evaluación y datasets de rollouts.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni capacidades multilingües: es un agente de control, no un modelo de lenguaje.

## Casos de uso

- Reproducción de experimentos de la campaña Mulligan: cargar `policy.pt` y `stats.json` de cada semilla para replicar los resultados del paso 250001 sobre `sim-square-broad-r00-r03-eval`.
- Análisis de varianza entre semillas: comparar los cinco checkpoints (por ejemplo, `seed-1` con 26194/30000 éxitos frente a `seed-4` con 25392/30000) para estimar la robustez del método.
- Comparación de métodos de aprendizaje por imitación y refuerzo: usar este brazo `divl` frente al padre `idql` y frente a las variantes DAgger/SoBol de la misma tarea.
- Generación de rollouts para aumentar datasets: ejecutar la política en el simulador para producir trayectorias que alimenten iteraciones posteriores de DAgger.
- Línea base en investigación de agentes robóticos: servir como referencia congelada al evaluar nuevas arquitecturas de crítico o de actor sobre la misma tarea.
- Auditoría de reproducibilidad: verificar los SHA-256 de `release.json` y las configuraciones de ejecución del repositorio de código antes de desplegar en un entorno de simulación.

## Benchmarks y rendimiento

Evaluación sobre la rejilla de estados iniciales held-out (`sim-square-broad-r00-r03-eval`), con N = 32 por semilla y 30.000 rollouts por semilla:

| Semilla | Dataset | N | Éxitos | Tasa de éxito |
|---|---|---|---|---|
| seed-1 | sim-square-broad-r00-r03-eval | 32 | 26194/30000 | 87,31 % |
| seed-2 | sim-square-broad-r00-r03-eval | 32 | 26110/30000 | 87,03 % |
| seed-3 | sim-square-broad-r00-r03-eval | 32 | 25564/30000 | 85,21 % |
| seed-4 | sim-square-broad-r00-r03-eval | 32 | 25392/30000 | 84,64 % |
| seed-5 | sim-square-broad-r00-r03-eval | 32 | 25772/30000 | 85,91 % |

No se han publicado en la información disponible resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) ni métricas frente a modelos externos a la campaña Mulligan.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño total del repositorio es de 1,4 GB para los cinco checkpoints, aunque no se detalla el tamaño individual de `policy.pt`.
- GPU recomendadas: no disponibles. Al ser un agente de control basado en estado para simulación, la carga depende del simulador de la tarea `sim-square-broad` y no se especifica hardware objetivo.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga de checkpoints PyTorch (`.pt`) en entorno de confianza; las recetas de reentrenamiento están en el repositorio de código de Mulligan (`github.com/ankile/mulligan`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sim-square-broad-r03-mining-no-cf-divl (este) | Agente state-based con actor de difusión y crítico DIVL | sim-square-broad | no disponible | no aplica | MIT | Hugging Face |
| sim-square-broad-r03-mulligan-no-cf-idql | Agente state-based con actor de difusión y crítico IDQL (padre) | sim-square-broad | no disponible | no aplica | MIT | Hugging Face |
| Variantes DAgger / SoBol de la campaña (`c01`–`c03`) | Políticas de imitación y refuerzo | sim-square-broad | no disponible | no aplica | MIT | Hugging Face (datasets) |

No se dispone de resultados comparativos publicados en la información proporcionada para establecer diferencias cuantitativas frente a estos modelos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica directamente, pero la política puede fallar en estados fuera de la distribución de entrenamiento; las tasas de éxito entre semillas varían entre el 84,64 % y el 87,31 %.
- Limitaciones de contexto o idioma: no aplica; el modelo es un agente de control para la tarea `sim-square-broad` y no procesa texto ni lenguaje natural.
- Restricciones de licencia: MIT permite uso comercial, pero el autor advierte que los ficheros `.pt` son pickles de PyTorch y deben cargarse únicamente en entornos de confianza.
- Caveats para producción: el modelo es un checkpoint de investigación de simulación; no se ha validado en entornos reales ni se proporcionan garantías de transferencia. La carga requiere confiar en el origen del pickle y verificar los SHA-256 de `release.json`.
- La información sobre parámetros, cuantización, hardware y rendimiento es limitada y no permite afirmar el coste real de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r03-mining-no-cf-divl
- Paper: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Demos y evaluaciones: https://arena.mulligan.page
- Proyecto: https://mulligan.page
- Padre (IDQL): https://huggingface.co/mulligan/sim-square-broad-r03-mulligan-no-cf-idql
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Datasets de entrenamiento (organización): https://huggingface.co/mulligan
