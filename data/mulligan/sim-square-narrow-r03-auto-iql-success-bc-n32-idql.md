# mulligan/sim-square-narrow-r03-auto-iql-success-bc-n32-idql

## Resumen

`mulligan/sim-square-narrow-r03-auto-iql-success-bc-n32-idql` es un agente de control robótico basado en estados (no en imágenes) para la tarea de simulación `sim-square-narrow`, publicada dentro del proyecto Mulligan. No es un modelo de lenguaje: es un checkpoint de política entrenado con aprendizaje por refuerzo offline mediante el algoritmo IDQL (Implicit Q-Learning con actor de difusión). Lo desarrolla el autor `mulligan` y se distribuye con licencia MIT.

El modelo resuelve una tarea concreta de manipulación simulada: insertar o encajar una pieza cuadrada en un hueco estrecho. El repositorio contiene cinco checkpoints independientes, uno por semilla (seed-1 a seed-5), todos entrenados hasta el paso 150001. Cada checkpoint incluye un actor de difusión y un crítico escalar IQL, junto con ficheros `stats.json` de normalización.

Su relevancia es acotada pero clara para la comunidad de RL offline y robótica: ofrece una referencia reproducible de un agente IDQL con datos mixtos de teleoperación y rollouts automáticos, con evaluaciones publicadas sobre una rejilla de estados iniciales retenidos (entre 6164 y 6324 éxitos sobre 8000 por semilla). Es un artefacto de investigación, no un modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | IDQL: actor de difusión con crítico escalar IQL (política estado-acción) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (agente de control, sin ventana de contexto textual) |
| Tipos de cuantización | no disponible (checkpoints PyTorch `policy.pt` en coma flotante) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), más `stats.json` de normalizadores |
| Tarea | `sim-square-narrow` |
| Ronda del modelo | R3 |
| Brazo experimental | `auto-iql-success-bc-n32` |
| Semillas incluidas | 1, 2, 3, 4, 5 |
| Paso de entrenamiento | 150001 |
| Tamaño del repositorio | 1,4 GB |

## Arquitectura y entrenamiento

El agente sigue el esquema IDQL: un actor generativo de difusión que modela la distribución de acciones condicionada al estado, y un crítico Q escalar entrenado con Implicit Q-Learning para evitar consultar acciones fuera del dataset. La selección de acción se hace muestreando candidatas del actor de difusión y eligiendo la de mayor valor según el crítico. El modelo es puramente basado en estados: no consume observaciones visuales ni texto.

El entrenamiento combina cuatro conjuntos de datos: una base de teleoperación (`sim-square-narrow-c00-teleop-baseline`) y tres rondas de rollouts generados automáticamente por políticas IQL previas, dos de ellas filtradas por éxito (`c01-auto-iql-n32-policy-rollouts`, `c02-auto-iql-success-bc-n32-policy-rollouts` y `c03-auto-iql-success-bc-n32-policy-rollouts`). El nombre del brazo (`success-bc-n32`) sugiere filtrado por éxito y un tamaño de lote o de muestras de 32, aunque la model card no detalla hiperparámetros. No se documentan número total de transiciones, composición exacta del dataset ni uso de RLHF/DPO (no aplicable en este dominio).

## Capacidades

- Control robótico continuo en simulación para la tarea `sim-square-narrow` (inserción en hueco estrecho).
- Política estado-acción: recibe el estado del entorno y emite acciones; no procesa imágenes ni lenguaje.
- Muestreo por difusión con selección de acción guiada por crítico Q (IDQL).
- Cinco políticas independientes por semilla, útiles para estudiar varianza entre entrenamientos.
- Evaluación sobre rejilla de estados iniciales retenidos, con resultados por rollout publicados en el dataset de evaluación.
- No soporta tool calling, function calling, agentes multi-paso basados en lenguaje, visión, audio ni capacidades multilingües.

## Casos de uso

- Reproducción de experimentos de RL offline: cargar `policy.pt` con los `stats.json` correspondientes y ejecutar la política en el simulador para replicar los resultados de la model card.
- Estudio de estabilidad entre semillas: comparar los cinco checkpoints sobre la misma rejilla de estados iniciales para medir varianza y robustez.
- Línea base para comparación de algoritmos: usar el agente IDQL como referencia frente a otras políticas (por ejemplo, IQL puro o BC) en la misma tarea.
- Generación de datos sintéticos de éxito: desplegar la política para producir nuevos rollouts filtrados por éxito y ampliar datasets de entrenamiento.
- Investigación en selección de acciones con actor de difusión: analizar el efecto del número de muestras del actor y del crítico en la tasa de éxito.
- Docencia y divulgación de RL offline: ejemplo completo y pequeño (1,4 GB) para ilustrar el flujo datos, entrenamiento, evaluación y checkpoints.
- Integración en pipelines de evaluación automatizada tipo Policy Arena, ejecutando los checkpoints sobre rejillas de estados y agregando métricas de éxito.

## Benchmarks y rendimiento

Evaluación sobre rejilla de estados iniciales retenidos, N = 32 por semilla, 8000 rollouts por semilla:

| Semilla | N | Éxitos | Tasa de éxito |
|---|---|---|---|
| seed-1 | 32 | 6175/8000 | 77,19 % |
| seed-2 | 32 | 6164/8000 | 77,05 % |
| seed-3 | 32 | 6197/8000 | 77,46 % |
| seed-4 | 32 | 6324/8000 | 79,05 % |
| seed-5 | 32 | 6218/8000 | 77,73 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no son aplicables a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio completo ocupa 1,4 GB e incluye cinco checkpoints, por lo que un único checkpoint es considerablemente menor y cabe en cualquier GPU consumer moderna.
- GPU recomendadas: cualquiera con soporte CUDA y suficiente memoria para el simulador; una RTX 4090 o superior acelera el muestreo por difusión, pero no se documentan requisitos mínimos.
- Cabe en GPU consumer: sí, con alta probabilidad, dado el tamaño reducido de los pesos; el cuello de botella real será el simulador de la tarea, no la política.
- Opciones de despliegue: carga directa en PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput: no disponibles. El coste por paso depende del número de muestras del actor de difusión y de los pasos de denoising, no especificados en la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| `mulligan/sim-square-narrow-r03-auto-iql-success-bc-n32-idql` | IDQL (actor de difusión + crítico IQL) | `sim-square-narrow` | MIT | Hugging Face |
| Otros brazos de la campaña Mulligan R3 (por ejemplo, `auto-iql-n32` sin filtrado por éxito) | IQL / variantes | `sim-square-narrow` | MIT (según organización) | Hugging Face, organización `mulligan` |
| Políticas de referencia de robosuite / robomimic para tareas de inserción cuadrada | BC, IQL, difusión | Manipulación simulada | MIT / BSD según proyecto | Repositorios públicos |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada; la comparación se limita a tipo de algoritmo, tarea y licencia.

## Limitaciones y advertencias

- Específico de una única tarea (`sim-square-narrow`) y de un simulador concreto; no generaliza a otros entornos sin reentrenamiento.
- Basado en estados: no acepta observaciones visuales ni entradas de lenguaje.
- Tasa de éxito del orden del 77-79 %: aproximadamente uno de cada cinco rollouts falla, lo que exige mecanismos de recuperación en cualquier uso realista.
- No se documentan sesgos, pero al entrenarse con datos de teleoperación y rollouts automáticos puede heredar sesgos de la política que generó los datos.
- Riesgo de alucinación no aplicable en el sentido de lenguaje; sí existe riesgo de acciones fuera de distribución ante estados no vistos.
- Los ficheros `.pt` son pickles de PyTorch: deben cargarse solo en entornos de confianza, tal como advierte la model card.
- Licencia MIT: permite uso comercial, pero no se ofrece garantía ni soporte; verificar la procedencia y los SHA-256 en `release.json`.
- No hay métricas de latencia ni requisitos de hardware documentados; el despliegue en producción requeriría validación propia.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación externa muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r03-auto-iql-success-bc-n32-idql
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset de teleoperación base: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Dataset de rollouts IQL: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-auto-iql-n32-policy-rollouts
- Dataset de rollouts IQL filtrados por éxito (ronda 2): https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-auto-iql-success-bc-n32-policy-rollouts
- Dataset de rollouts IQL filtrados por éxito (ronda 3): https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-auto-iql-success-bc-n32-policy-rollouts
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
