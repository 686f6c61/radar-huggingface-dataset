# mulligan/sim-square-broad-r02-auto-iql-n32-divl

## Resumen

`mulligan/sim-square-broad-r02-auto-iql-n32-divl` es un agente de control basado en estado (state-based) para robótica simulada, publicado por el proyecto Mulligan dentro de la tarea `sim-square-broad`. No es un modelo de lenguaje: es una política de aprendizaje por refuerzo offline que combina un actor de difusión congelado (heredado del modelo `sim-square-broad-r02-auto-iql-n32-idql`) con un crítico distribuicional de tipo DIVL (distributional implicit Q-learning / value learning). El artefacto se distribuye como un conjunto de checkpoints por semilla (`policy.pt` y `stats.json`) para cinco semillas de entrenamiento (1 a 5), todos ellos en el paso de entrenamiento 250001.

Su relevancia es metodológica: forma parte de una campaña experimental reproducible (celda `square_broad_r2_auto_iql_n32`) que compara variantes de aprendizaje por refuerzo offline sobre los mismos datasets de teleoperación y rollouts de política. La evaluación se realiza sobre una rejilla de estados iniciales reservados (held-out), con 30 000 rollouts por semilla repartidos en 32 carpetas, lo que permite medir la varianza entre semillas de forma explícita. El repositorio ocupa 1,4 GB y se publica bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de difusión (actor congelado) con crítico distribuicional DIVL; agente state-based |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de estado, no secuencia de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickles (`.pt`) y `stats.json`; un directorio por semilla (`seed-1` a `seed-5`) |

Datos adicionales de la model card:

| Campo | Valor |
|---|---|
| Tarea | `sim-square-broad` |
| Ronda del modelo | R2 |
| Brazo experimental | `auto-iql-n32` |
| Celda de campaña | `square_broad_r2_auto_iql_n32` |
| Semillas | 1, 2, 3, 4, 5 |
| Paso de entrenamiento | 250001 |
| Tamaño del repositorio | 1,4 GB |
| Pipeline (HF) | robotics |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El agente utiliza una arquitectura de dos componentes: un actor de difusión congelado, tomado del modelo padre `sim-square-broad-r02-auto-iql-n32-idql`, y un crítico DIVL de naturaleza distribuicional. El actor no se actualiza en esta variante; el entrenamiento se concentra en el crítico, que modela la distribución del retorno en lugar de un valor escalar. El agente opera sobre observaciones de estado (state-based), no sobre píxeles ni texto.

El entrenamiento se realizó durante 250 001 pasos sobre tres datasets: `sim-square-broad-c00-teleop-baseline` (teleoperación base), `sim-square-broad-c01-auto-iql-n32-policy-rollouts` y `sim-square-broad-c02-auto-iql-n32-policy-rollouts` (rollouts de política generados automáticamente con IQL). Se ejecutaron cinco semillas independientes, cada una con su propio fichero de configuración en `release/run-configs/`. La model card indica que las recetas de entrenamiento están en el repositorio de código de Mulligan y que permiten reentrenar cada checkpoint. No se detallan el número de tokens (no aplica), la composición exacta de los datasets ni si hubo etapas de RLHF o DPO.

## Capacidades

- Control robótico en simulación para la tarea `sim-square-broad`, con política de difusión congelada y crítico DIVL.
- Aprendizaje por refuerzo offline a partir de datos de teleoperación y rollouts de política.
- Evaluación reproducible sobre rejilla de estados iniciales reservados, con resultados por rollout en el dataset `sim-square-broad-r00-r03-eval`.
- Multiplicidad de semillas (5 checkpoints) para estimar varianza entre ejecuciones.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible en el sentido de LLM; es un agente de control.
- Capacidades multilingües: no disponibles (no aplica).
- Capacidades especiales: crítico distribuicional DIVL; actor de difusión congelado heredado del modelo padre.

## Casos de uso

- Investigación en RL offline: comparar el efecto de un crítico DIVL frente a otras variantes (por ejemplo, IDQL del modelo padre) sobre la misma política de difusión congelada, usando las cinco semillas para medir varianza.
- Reproducción de experimentos: reentrenar cada checkpoint con las recetas del repositorio de Mulligan y verificar los resultados de la rejilla de evaluación reservada.
- Evaluación estandarizada en robótica simulada: usar el dataset `sim-square-broad-r00-r03-eval` (30 000 rollouts por semilla) para comparar políticas dentro de la campaña `square_broad`.
- Selección de checkpoint por semilla: elegir la semilla con mayor tasa de éxito (la semilla 4 alcanza 18 585/30 000, frente a 16 757/30 000 de la semilla 2) para despliegues en simulación.
- Línea base para nuevas variantes: servir como referencia congelada del actor para probar críticos alternativos sin reentrenar la política.
- Análisis de robustez entre semillas: cuantificar la dispersión de éxito (aproximadamente 55,9 % a 61,95 % según la semilla) para decidir cuántas semillas son necesarias en futuras rondas.
- Integración en pipelines de simulación: cargar `policy.pt` y `stats.json` en un entorno de simulación controlado para generar rollouts adicionales o datos de entrenamiento.

## Benchmarks y rendimiento

Resultados de evaluación sobre la rejilla de estados iniciales reservados (`sim-square-broad-r00-r03-eval`), con N = 32 por semilla y 30 000 rollouts por semilla:

| Semilla | N | Éxitos | Tasa de éxito |
|---|---|---|---|
| seed-1 | 32 | 16 964 / 30 000 | 56,55 % |
| seed-2 | 32 | 16 757 / 30 000 | 55,86 % |
| seed-3 | 32 | 17 025 / 30 000 | 56,75 % |
| seed-4 | 32 | 18 585 / 30 000 | 61,95 % |
| seed-5 | 32 | 17 551 / 30 000 | 58,50 % |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros): no aplican a este tipo de modelo. Tampoco se proporcionan métricas de comparación con el modelo padre ni con otras variantes de la campaña.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio ocupa 1,4 GB en disco, pero no se detalla el tamaño de cada checkpoint ni el consumo en memoria.
- GPU recomendadas: no disponible. Al ser un agente state-based con actor de difusión, es previsible que funcione en GPU de consumo, pero no hay datos publicados que lo confirmen.
- Cabe en consumer GPU: no disponible (sin datos de VRAM).
- Opciones de despliegue: carga de ficheros `.pt` (PyTorch pickles) y `stats.json` en un entorno de simulación; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `mulligan/sim-square-broad-r02-auto-iql-n32-divl` (este) | Agente RL offline, actor de difusión + crítico DIVL | no disponible | no aplica | 55,86 %–61,95 % de éxito según semilla | MIT | Hugging Face |
| `mulligan/sim-square-broad-r02-auto-iql-n32-idql` (modelo padre) | Agente RL offline, actor de difusión + crítico IDQL | no disponible | no aplica | no disponible en esta ficha | MIT (según la model card del padre, no confirmado aquí) | Hugging Face |
| Otras variantes de la campaña `square_broad_r2_auto_iql_n32` | Agentes RL offline | no disponible | no aplica | no disponible | MIT (no confirmado) | Hugging Face (organización mulligan) |

No se dispone de datos suficientes para comparar con alternativas externas al proyecto Mulligan.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un agente de control en simulación, los sesgos relevantes serían los de los datos de teleoperación y rollouts, no documentados.
- Riesgo de alucinación: no aplica en el sentido de LLM; el riesgo es de generalización pobre fuera de la distribución de estados iniciales de la tarea `sim-square-broad`.
- Limitaciones de contexto o idioma: no aplica; el agente es state-based y específico de una tarea simulada.
- Restricciones de licencia: MIT, permite uso comercial y modificación con atribución; no obstante, la model card no detalla condiciones adicionales sobre los datasets de entrenamiento.
- Los ficheros `.pt` son pickles de PyTorch: deben cargarse únicamente en entornos de confianza, tal como advierte la model card.
- El actor está congelado: el rendimiento depende del modelo padre `sim-square-broad-r02-auto-iql-n32-idql` y no mejora con el entrenamiento del crítico en esta variante.
- La varianza entre semillas es apreciable (de 55,86 % a 61,95 % de éxito), por lo que un único checkpoint no representa de forma fiable el rendimiento de la configuración.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia externa de uso en producción.
- No hay información sobre el número de parámetros, el consumo de VRAM ni el rendimiento fuera de la rejilla de evaluación reservada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r02-auto-iql-n32-divl
- Modelo padre (actor congelado): https://huggingface.co/mulligan/sim-square-broad-r02-auto-iql-n32-idql
- Organización Mulligan en Hugging Face: https://huggingface.co/mulligan
- Sitio del proyecto: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Dataset de teleoperación base: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline
- Dataset de rollouts c01: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-auto-iql-n32-policy-rollouts
- Dataset de rollouts c02: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-auto-iql-n32-policy-rollouts

Nota: los resultados de la búsqueda web sobre "Mulligan" (Wikipedia, golf, terapia manual, MulliganTV) no guardan relación con este modelo y se han descartado.
