# mulligan/sim-square-broad-r01-auto-plain-il-n1-idql

## Resumen

`mulligan/sim-square-broad-r01-auto-plain-il-n1-idql` es un agente de control robótico basado en estado (state-based) publicado por el autor `mulligan` dentro del proyecto Mulligan (arXiv:2610.05882). No es un modelo de lenguaje: es una política de aprendizaje por refuerzo/imitation learning para la tarea de simulación `sim-square-broad`, implementada como un actor de difusión con un crítico IQL escalar. El repositorio contiene cinco checkpoints de PyTorch (`policy.pt`) correspondientes a cinco semillas de entrenamiento, junto con ficheros `stats.json` de normalización.

El modelo pertenece al brazo experimental `auto-plain-il-n1` de la campaña `iterative-IL comparator`, en la ronda R1, con el paso de entrenamiento 250001. Se entrenó sobre dos datasets teleoperados y de rollouts de política compartida del propio proyecto. Su relevancia es acotada: es un artefacto de investigación reproducible para comparar métodos de imitation learning iterativo en robótica simulada, no un modelo de propósito general.

El tamaño del repositorio es de 1,4 GB y la licencia es MIT. No se dispone de información sobre idiomas, arquitectura de red concreta ni hiperparámetros más allá de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion con critico IQL escalar (IDQL, state-based) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (politica de control por paso, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch checkpoint (`policy.pt`) y normalizadores `stats.json` |

## Arquitectura y entrenamiento

El modelo sigue el esquema IDQL (Implicit Diffusion Q-Learning): un actor de difusión que genera acciones y un crítico escalar entrenado con IQL (Implicit Q-Learning) para evaluar dichas acciones. La entrada es el estado del entorno de simulación (`sim-square-broad`), no texto ni imágenes, y la salida es una acción de control. El checkpoint se acompaña de ficheros `stats.json` que contienen los normalizadores de observaciones y acciones.

El entrenamiento se realizó durante 250001 pasos sobre los datasets `mulligan/sim-square-broad-c00-teleop-baseline` (teleoperación base) y `mulligan/sim-square-broad-c01-auto-bc-n1-shared-policy-rollouts` (rollouts de una política BC compartida). Se publican cinco semillas (seed-1 a seed-5), cada una con su configuración de ejecución en el repositorio de código de Mulligan. No se detalla en la información disponible el número de tokens, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables a este dominio).

## Capacidades

- Generación de acciones de control robótico a partir de observaciones de estado en el entorno simulado `sim-square-broad`.
- Aprendizaje por imitación iterativo (iterative IL) con evaluación mediante crítico IQL.
- Reproducibilidad multi-semilla: cinco checkpoints independientes para estimar varianza de entrenamiento.
- Evaluación sobre una rejilla de estados iniciales held-out con resultados por rollout publicados en el dataset `sim-square-broad-r00-r03-eval`.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingües, visión, audio ni modo de razonamiento textual.

## Casos de uso

- Comparación de métodos de imitation learning: el checkpoint sirve como referencia del brazo `auto-plain-il-n1` frente a otras variantes de la campaña `iterative-IL comparator` en la misma tarea, permitiendo medir el efecto de cada receta de entrenamiento.
- Reproducción de experimentos de investigación: el repositorio de código de Mulligan incluye recetas que reentrenan cada checkpoint, útil para validar resultados de arXiv:2610.05882.
- Evaluación en simulación robótica: se puede cargar `policy.pt` en un entorno simulado para medir tasas de éxito sobre la rejilla de estados iniciales held-out.
- Análisis de varianza entre semillas: los cinco checkpoints permiten estudiar la estabilidad del entrenamiento IDQL en la tarea `sim-square-broad`.
- Punto de partida para fine-tuning: al ser un checkpoint intermedio (paso 250001) con licencia MIT, puede servir como inicialización para experimentos posteriores en tareas relacionadas.
- Integración en pipelines de evaluación automatizada: los resultados por rollout en `sim-square-broad-r00-r03-eval` permiten construir comparativas reproducibles frente a otros agentes del proyecto.

## Benchmarks y rendimiento

Resultados de evaluación sobre la rejilla de estados iniciales held-out del dataset `sim-square-broad-r00-r03-eval` (N = 1 por semilla, 30000 rollouts por semilla):

| Semilla | Exitos / Total | Tasa de exito |
|---|---|---|
| seed-1 | 14623 / 30000 | 48,74 % |
| seed-2 | 14245 / 30000 | 47,48 % |
| seed-3 | 14604 / 30000 | 48,68 % |
| seed-4 | 15109 / 30000 | 50,36 % |
| seed-5 | 15392 / 30000 | 51,31 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio (1,4 GB) incluye cinco checkpoints y normalizadores, por lo que cada checkpoint individual es sustancialmente menor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; al ser un checkpoint de PyTorch de una política de control, es probable que quepa en GPU de consumo, pero no se confirma en la información.
- Opciones de despliegue: carga directa como checkpoint de PyTorch (`policy.pt`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye resultados de otros brazos de la campaña ni de modelos comparables en la misma tarea, más allá de la referencia genérica al comparador `iterative-IL comparator` del proyecto Mulligan.

## Limitaciones y advertencias

- Es un modelo específico de una única tarea simulada (`sim-square-broad`); no generaliza a otras tareas ni a entornos reales sin reentrenamiento.
- Los `.pt` son pickles de PyTorch: deben cargarse solo en entornos de confianza, según advierte la propia model card.
- El rendimiento varía entre semillas (47,48 % a 51,31 % de éxito), lo que indica una dispersión no despreciable.
- No se dispone de información sobre sesgos, alucinación o limitaciones de idioma porque no es un modelo de lenguaje.
- La licencia MIT permite uso comercial, pero el modelo está pensado para investigación en robótica simulada.
- No se detallan hiperparámetros, arquitectura exacta de la red ni composición del dataset en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r01-auto-plain-il-n1-idql
- Proyecto Mulligan: https://mulligan.page
- Paper: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Policy Arena: https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset de entrenamiento (teleop baseline): https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline
- Dataset de entrenamiento (rollouts BC): https://huggingface.co/datasets/mulligan/sim-square-broad-c01-auto-bc-n1-shared-policy-rollouts
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Dataset referenciado: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-auto-plain-il-n1-policy-rollouts
