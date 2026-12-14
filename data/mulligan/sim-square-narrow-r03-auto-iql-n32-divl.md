# mulligan/sim-square-narrow-r03-auto-iql-n32-divl

## Resumen

`sim-square-narrow-r03-auto-iql-n32-divl` es un agente de control robótico basado en estado (no en imagen) publicado por el usuario `mulligan` dentro de la campaña Mulligan, un marco de experimentación con evaluaciones abiertas en Policy Arena. El modelo resuelve la tarea `sim-square-narrow` de simulación robótica: un agente que recibe el estado del entorno y emite acciones de control. La ficha corresponde a la ronda R3, brazo `auto-iql-n32`, y combina el actor de difusión congelado de un modelo padre con un crítico distribuicional DIVL.

El artefacto se distribuye como cinco checkpoints independientes (uno por semilla, semillas 1 a 5), todos en el paso de entrenamiento 150001, con un tamaño de repositorio de 1,4 GB. Está entrenado sobre una mezcla de datos de teleoperación (`c00-teleop-baseline`) y rollouts generados por políticas IQL automáticas (`c01`, `c02`, `c03`), lo que lo sitúa en el ámbito del aprendizaje por refuerzo offline y la destilación de políticas.

Es relevante ahora porque forma parte de un ecosistema reproducible de evaluación de políticas robóticas: cada checkpoint tiene su configuración de ejecución publicada, los resultados de evaluación por rollout están en datasets enlazados y el código de reentrenamiento está disponible en el repositorio del proyecto. No es un modelo de lenguaje: no tiene parámetros de transformer, contexto textual ni capacidades de generación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusión congelado (procedente de `sim-square-narrow-r03-auto-iql-n32-idql`) más crítico distribuicional DIVL |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: agente basado en estado, sin ventana textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`), acompañado de `stats.json` y `release.json` con hashes SHA-256 |

## Arquitectura y entrenamiento

El modelo es un agente de control para robótica simulación que opera sobre observaciones de estado. La arquitectura combina dos componentes: un actor de difusión congelado heredado del checkpoint `sim-square-narrow-r03-auto-iql-n32-idql` y un crítico distribuicional DIVL (Distributional Implicit Value Learning). El actor genera las acciones y el crítico estima la distribución de retornos; el entrenamiento de esta ronda ajusta el crítico sobre el actor congelado, una configuración típica de destilación de políticas dentro de un esquema de RL offline.

El entrenamiento se realizó hasta el paso 150001 y se repitió con cinco semillas (1 a 5), generando cinco carpetas de checkpoint. Los datos de entrenamiento provienen de cuatro datasets: `sim-square-narrow-c00-teleop-baseline` (teleoperación base) y tres conjuntos de rollouts de políticas IQL automáticas (`c01`, `c02`, `c03`). El brazo experimental se denomina `auto-iql-n32` y la celda de campaña `square_narrow_r3_auto_iql_n32`. Las configuraciones de ejecución de cada semilla están publicadas en `release/run-configs/` y las recetas de reentrenamiento residen en el repositorio de código de Mulligan. No se dispone de información sobre el número de transiciones, la composición exacta del dataset ni si se aplicó RLHF o DPO (no aplica en este dominio).

## Capacidades

- Control robótico en simulación para la tarea `sim-square-narrow`, a partir de observaciones de estado del entorno.
- Generación de acciones mediante un actor de difusión congelado.
- Estimación de valores distribuicionales mediante el crítico DIVL.
- Ejecución reproducible con cinco semillas independientes del mismo paso de entrenamiento.
- Evaluación estandarizada sobre una rejilla de estados iniciales reservados (held-out), con resultados por rollout publicados en el dataset `sim-square-narrow-r00-r03-eval`.
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas, visión, audio, tool calling ni capacidades multilingües.

## Casos de uso

- Evaluación comparativa de políticas en simulación: usar los cinco checkpoints para medir la varianza entre semillas en la tarea `sim-square-narrow` y comparar el brazo `auto-iql-n32` frente a otras configuraciones de la campaña Mulligan.
- Reproducción de experimentos de RL offline: cargar los checkpoints con las configuraciones de `release/run-configs/` y reentrenar con las recetas del repositorio para verificar los resultados publicados.
- Destilación de políticas: emplear el actor congelado y el crítico DIVL como punto de partida para experimentos de destilación o ajuste de crítico sobre políticas ya entrenadas.
- Análisis de robustez por semilla: comparar los resultados de éxito de las semillas 1 a 5 (6245, 6358, 6488, 6412 y 6171 éxitos sobre 8000 rollouts) para estudiar la sensibilidad del entrenamiento a la inicialización.
- Investigación en aprendizaje por refuerzo con críticos distribuicionales: usar el par actor-crítico como referencia para estudiar el comportamiento de DIVL frente a críticos escalares en tareas de manipulación simulada.
- Generación de datos de rollouts: ejecutar las políticas para producir nuevos conjuntos de trayectorias que alimenten rondas posteriores de entrenamiento, como ya se hizo con los datasets `c01` a `c03`.
- Integración en pipelines de evaluación automatizada: incorporar los checkpoints a un banco de pruebas que ejecute la rejilla de estados iniciales y registre tasas de éxito por rollout.

## Benchmarks y rendimiento

Los resultados de evaluación publicados en la model card corresponden a la rejilla de estados iniciales reservados del dataset `sim-square-narrow-r00-r03-eval`, con N=32 por semilla y 8000 rollouts evaluados por semilla:

| Semilla | Dataset de evaluación | N | Éxitos |
|---|---|---|---|
| seed-1 | sim-square-narrow-r00-r03-eval | 32 | 6245/8000 |
| seed-2 | sim-square-narrow-r00-r03-eval | 32 | 6358/8000 |
| seed-3 | sim-square-narrow-r00-r03-eval | 32 | 6488/8000 |
| seed-4 | sim-square-narrow-r00-r03-eval | 32 | 6412/8000 |
| seed-5 | sim-square-narrow-r00-r03-eval | 32 | 6171/8000 |

La tasa de éxito por semilla se sitúa entre el 77,1 % (seed-5) y el 81,1 % (seed-3). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 1,4 GB e incluye cinco checkpoints más metadatos; el tamaño de un solo checkpoint no se detalla.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante PyTorch (los `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sim-square-narrow-r03-auto-iql-n32-divl | Agente de control (actor de difusión + crítico DIVL) | no disponible | no aplica | 6245–6488/8000 éxitos por semilla | MIT | Hugging Face |
| sim-square-narrow-r03-auto-iql-n32-idql | Agente de control (actor de difusión congelado padre) | no disponible | no aplica | no disponible en esta ficha | MIT (según el ecosistema Mulligan) | Hugging Face |
| Otras configuraciones de la campaña Mulligan (p. ej. brazos `auto-iql-n32` en otras rondas) | Agentes de control | no disponible | no aplica | no disponible | MIT | Hugging Face |

No se dispone de datos suficientes para comparar con alternativas externas al ecosistema Mulligan.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no aplica en el sentido lingüístico; el riesgo equivalente es la degradación del rendimiento fuera de la distribución de estados de entrenamiento, no cuantificada en la información disponible.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto ni tiene ventana de contexto.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificación con atribución; no se indican restricciones adicionales.
- Los archivos `.pt` son pickles de PyTorch y deben cargarse únicamente en entornos de confianza, según advierte la propia model card.
- El modelo está especializado en una única tarea (`sim-square-narrow`) y no se documenta su transferencia a otras tareas o entornos reales.
- La variabilidad entre semillas es apreciable (77,1 %–81,1 % de éxito), por lo que conviene evaluar con múltiples semillas antes de extraer conclusiones.
- No se especifican los parámetros del modelo, los datos exactos de entrenamiento ni los requisitos de hardware, lo que dificulta la reproducibilidad completa sin acceder al repositorio de código.

## Enlaces

- Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r03-auto-iql-n32-divl
- Modelo padre (actor congelado): https://huggingface.co/mulligan/sim-square-narrow-r03-auto-iql-n32-idql
- Organización Mulligan en Hugging Face: https://huggingface.co/mulligan
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Dataset de teleoperación base: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Dataset de rollouts c01: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-auto-iql-n32-policy-rollouts
- Dataset de rollouts c02: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-auto-iql-n32-policy-rollouts
- Dataset de rollouts c03: https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-auto-iql-n32-policy-rollouts
- Los resultados de búsqueda web sobre "Mulligan" (Wikipedia, golf, MulliganTV, Mulligan Concept) no están relacionados con este modelo y se descartan como fuentes.
