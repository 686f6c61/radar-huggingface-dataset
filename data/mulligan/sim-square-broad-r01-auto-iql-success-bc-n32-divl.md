# mulligan/sim-square-broad-r01-auto-iql-success-bc-n32-divl

## Resumen

`mulligan/sim-square-broad-r01-auto-iql-success-bc-n32-divl` es un agente de robótica basado en estado (state-based) desarrollado por el equipo de Mulligan, publicado como parte de su campaña de experimentos `sim-square-broad` (ronda R1). El modelo combina un actor de difusión congelado, heredado del modelo padre `sim-square-broad-r01-auto-iql-success-bc-n32-idql`, con un crítico distribucional DIVL (Distributional IQL). Se distribuye como cinco checkpoints independientes, uno por semilla (seeds 1 a 5), todos ellos en el paso de entrenamiento 250001.

El modelo resuelve una tarea de manipulación robótica simulada denominada `sim-square-broad`, y su relevancia radica en que forma parte de un marco reproducible de investigación en RL offline y aprendizaje por imitación (ver arXiv:2610.05882 y el repositorio `ankile/mulligan`), con evaluaciones abiertas en el Policy Arena y datasets de entrenamiento y evaluación publicados en la organización `mulligan` de Hugging Face. El repositorio ocupa 1,4 GB e incluye los pesos (`policy.pt`), estadísticas (`stats.json`) y metadatos de procedencia (`release.json`).

No se trata de un modelo de lenguaje: no hay datos de arquitectura de transformer, parámetros, contexto ni idiomas. Es un agente de política para control robótico, por lo que varias filas de la tabla de especificaciones quedan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente de política con actor de difusión congelado y crítico distribucional DIVL (no disponible el detalle de capas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (agente basado en estado, no en texto) |
| Tipos de cuantizacion | no disponible (pesos PyTorch `.pt`) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`, pickle de PyTorch) y `stats.json` |

## Arquitectura y entrenamiento

El modelo es un agente de robótica basado en estado que mantiene congelado el actor de difusión del modelo padre `sim-square-broad-r01-auto-iql-success-bc-n32-idql` y le añade un crítico distribucional DIVL. La nomenclatura del brazo (`auto-iql-success-bc-n32`) indica un entrenamiento de tipo IQL automático con filtrado por éxito y comportamiento de imitación (BC) sobre 32 trayectorias o réplicas, aunque el detalle exacto de hiperparámetros no está disponible en la información proporcionada.

Los datos de entrenamiento son dos datasets públicos de la organización `mulligan`: `sim-square-broad-c00-teleop-baseline` (teleoperación base) y `sim-square-broad-c01-auto-iql-n32-policy-rollouts` (rollouts de política generados automáticamente). El entrenamiento se ejecuta en cinco semillas (1 a 5), cada una con su carpeta y su configuración de ejecución (`release/run-configs/...__seed-N.json`) en el repositorio de código. El paso de entrenamiento registrado es 250001. No consta información sobre número de tokens (no aplica), composición detallada del dataset ni uso de RLHF/DPO.

## Capacidades

- Control robótico simulado en la tarea `sim-square-broad` mediante política basada en estado (no en imagen ni texto).
- Aprendizaje por imitación y RL offline con crítico distribucional DIVL.
- Evaluación reproducible sobre una rejilla de estados iniciales retenidos (held-out initial-state grid).
- Cinco checkpoints independientes por semilla para medir varianza entre semillas.
- Integración en el ecosistema Mulligan (Policy Arena, datasets y configuraciones de ejecución versionadas).
- No dispone de generación de texto, razonamiento lingüístico, visión, tool calling ni capacidades multilingües.

## Casos de uso

- Evaluación comparativa de algoritmos de RL offline: usar los cinco checkpoints para medir la variabilidad entre semillas en la tarea `sim-square-broad` y comparar el crítico DIVL frente a otras variantes del mismo brazo.
- Reproducción de experimentos: cargar las configuraciones `release/run-configs/...__seed-N.json` del repositorio `ankile/mulligan` para reentrenar cada checkpoint y verificar los resultados publicados.
- Investigación en manipulación robótica simulada: emplear el agente como política base en el entorno `sim-square-broad` para estudiar el efecto del crítico distribucional sobre el éxito de la tarea.
- Punto de partida para fine-tuning: al mantener el actor congelado del modelo padre, el checkpoint sirve como referencia para entrenar nuevos críticos o cabezas sobre la misma política.
- Análisis de datos de rollouts: combinarlo con el dataset `sim-square-broad-c01-auto-iql-n32-policy-rollouts` para estudiar la relación entre estados visitados, recompensas y éxito.
- Benchmarking en el Policy Arena: registrar los checkpoints en la arena pública de Mulligan para comparar su tasa de éxito frente a otros brazos de la campaña.
- Auditoría de procedencia: verificar la integridad de los pesos mediante los SHA-256 registrados en `release.json` antes de desplegarlos en un entorno de investigación.

## Benchmarks y rendimiento

Evaluación sobre la rejilla de estados iniciales retenidos del dataset `sim-square-broad-r00-r03-eval` (N = 32 por semilla, 30000 rollouts por semilla):

| Semilla | Dataset | N | Exitos |
|---|---|---|---|
| seed-1 | sim-square-broad-r00-r03-eval | 32 | 15339/30000 |
| seed-2 | sim-square-broad-r00-r03-eval | 32 | 15514/30000 |
| seed-3 | sim-square-broad-r00-r03-eval | 32 | 16255/30000 |
| seed-4 | sim-square-broad-r00-r03-eval | 32 | 15491/30000 |
| seed-5 | sim-square-broad-r00-r03-eval | 32 | 15886/30000 |

La tasa de éxito por semilla se sitúa aproximadamente entre el 51,1 % y el 54,2 %, con una media cercana al 52,3 %. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio completo ocupa 1,4 GB, pero incluye cinco checkpoints y metadatos, por lo que el peso de un único checkpoint es menor.
- GPU recomendadas: no disponibles; al ser un agente de política simulado de pequeño tamaño, es probable que quepa en GPU de consumo, pero no hay datos confirmados.
- Cabe en consumer GPU: no disponible (sin datos de VRAM por checkpoint).
- Opciones de despliegue: carga directa de los archivos `.pt` con PyTorch en un entorno de confianza; no consta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un agente de robótica).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Semillas | Exitos (media aprox.) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sim-square-broad-r01-auto-iql-success-bc-n32-divl | Agente con crítico DIVL | 5 | ~52,3 % | MIT | Hugging Face |
| sim-square-broad-r01-auto-iql-success-bc-n32-idql | Agente padre (actor congelado) | no disponible | no disponible | MIT | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma campaña en la información proporcionada.

## Limitaciones y advertencias

- Los archivos `.pt` son pickles de PyTorch: deben cargarse únicamente en entornos de confianza, tal como advierte la model card.
- El modelo está especializado en una única tarea simulada (`sim-square-broad`); no generaliza a otras tareas ni a robótica real sin validación adicional.
- La tasa de éxito ronda el 52 %, por lo que falla en aproximadamente la mitad de los rollouts; no es adecuado para despliegue en producción sin un mecanismo de recuperación.
- No hay datos sobre sesgos, alucinación ni comportamiento fuera de distribución; al ser un agente de control, el riesgo principal es la ejecución de acciones no seguras en el entorno simulado.
- La licencia MIT permite uso comercial, pero el modelo procede de un entorno de investigación y no incluye garantías.
- No dispone de capacidades de lenguaje, visión ni multilingüismo; no debe evaluarse con benchmarks de LLM.
- La información sobre arquitectura interna, número de parámetros y requisitos de hardware no está disponible en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r01-auto-iql-success-bc-n32-divl
- Modelo padre (idql): https://huggingface.co/mulligan/sim-square-broad-r01-auto-iql-success-bc-n32-idql
- Paper: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Proyecto Mulligan: https://mulligan.page
- Policy Arena: https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset de entrenamiento (teleop baseline): https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline
- Dataset de entrenamiento (rollouts): https://huggingface.co/datasets/mulligan/sim-square-broad-c01-auto-iql-n32-policy-rollouts
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
