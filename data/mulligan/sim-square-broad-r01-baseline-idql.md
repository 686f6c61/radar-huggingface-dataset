# mulligan/sim-square-broad-r01-baseline-idql

## Resumen

`sim-square-broad-r01-baseline-idql` es un agente de control robótico basado en estado (no en píxeles) publicado por el proyecto Mulligan dentro de su campaña de evaluación `sim-square-broad`. No es un modelo de lenguaje: es una política entrenada mediante aprendizaje por imitación y refuerzo offline para resolver una tarea de manipulación de tipo *square* en un entorno simulado, con una variante "broad" de inicializaciones y condiciones. El repositorio contiene cinco checkpoints, uno por semilla (1 a 5), entrenados hasta el paso 250001.

La arquitectura combina un actor de difusión con un crítico escalar IQL (Implicit Q-Learning), lo que corresponde al algoritmo IDQL (Implicit Q-Learning with Diffusion Actor). El artefacto principal es `policy.pt`, un checkpoint de PyTorch, acompañado de `stats.json` con los normalizadores de observaciones y acciones. El tamaño del repositorio es de 1,4 GB, coherente con cinco copias de un actor de difusión de tamaño moderado.

Su relevancia es metodológica: forma parte de una campaña reproducible con semillas múltiples, configuraciones de ejecución versionadas y evaluación sobre una rejilla de estados iniciales retenidos. Sirve como línea base (*baseline*) frente a la que comparar otras variantes de la misma campaña (por ejemplo, con *dagger* o con distintos regímenes de datos), y su licencia MIT facilita la reutilización en investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusión (política) + crítico escalar IQL; agente IDQL sobre observaciones de estado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control; sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en precisión nativa) |
| Idiomas soportados | no aplica (modelo de robótica; sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`) + `stats.json` con normalizadores |

## Arquitectura y entrenamiento

El agente sigue el esquema IDQL: un actor parametrizado como modelo de difusión que genera acciones por denoising iterativo, y un crítico Q escalar entrenado con IQL para estimar el valor de las acciones sin requerir consultas al entorno. La política opera sobre observaciones de estado del simulador (no sobre imágenes), lo que reduce el coste computacional y elimina la necesidad de un codificador visual. Los normalizadores de observaciones y acciones se guardan en `stats.json` y deben aplicarse de forma consistente en inferencia.

El entrenamiento combina tres fuentes de datos: teleoperación base (`sim-square-broad-c00-teleop-baseline`), rollouts de la política base (`sim-square-broad-c01-baseline-policy-rollouts`) y datos de DAgger sobre la línea base (`sim-square-broad-c01-dagger-baseline`). La celda de campaña es `square_broad_r1_baseline_uniform_no_cf_human_only`, lo que sugiere muestreo uniforme, ausencia de *counterfactual* y datos exclusivamente humanos más rollouts. Se publican cinco semillas con configuraciones de ejecución versionadas en el repositorio de código de Mulligan, lo que permite reproducir cada checkpoint.

## Capacidades

- Control robótico de manipulación en simulación para la tarea `sim-square-broad`, a partir de observaciones de estado.
- Generación de acciones multimodales mediante el actor de difusión, útil cuando la distribución de acciones es multimodal.
- Aprendizaje offline puro: no requiere interacción con el entorno durante el entrenamiento del crítico (IQL evita consultas *out-of-distribution*).
- Evaluación reproducible con cinco semillas independientes y rejilla de estados iniciales retenidos.
- Integración con el ecosistema de evaluación de Mulligan (Policy Arena) y con los datasets asociados.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni capacidades multilingües.

## Casos de uso

- Línea base para investigación en aprendizaje por imitación: usar los cinco checkpoints como referencia contra la que medir variantes con DAgger, *counterfactual* o distintos regímenes de datos dentro de la misma campaña.
- Estudio de estabilidad entre semillas: comparar los resultados de las semillas 1 a 5 (éxitos entre 19076 y 19414 sobre 30000) para cuantificar la varianza del algoritmo IDQL en esta tarea.
- Reproducción de experimentos: las configuraciones de ejecución versionadas permiten reentrenar cada checkpoint y verificar los resultados publicados.
- Desarrollo de políticas offline para manipulación: servir como punto de partida para *fine-tuning* con datos propios de teleoperación en entornos simulados similares.
- Evaluación comparativa de algoritmos offline: contrastar IDQL frente a otros métodos (CQL, TD3+BC, diffusion policy puro) sobre la misma rejilla de estados iniciales.
- Docencia y divulgación: ejemplo completo y autocontenido de un pipeline de entrenamiento offline con actor de difusión, crítico IQL, normalizadores y evaluación por semillas.

## Benchmarks y rendimiento

Evaluación sobre rejilla de estados iniciales retenidos (30 000 rollouts por semilla, según la model card):

| Semilla | Éxitos / total | Tasa de éxito |
|---|---|---|
| seed-1 | 19369 / 30000 | 64,56 % |
| seed-2 | 19414 / 30000 | 64,71 % |
| seed-3 | 19385 / 30000 | 64,62 % |
| seed-4 | 19076 / 30000 | 63,59 % |
| seed-5 | 19337 / 30000 | 64,46 % |

La dispersión entre semillas es reducida (aproximadamente 1,1 puntos porcentuales entre el máximo y el mínimo), lo que indica un entrenamiento estable para esta configuración. No se han publicado resultados de benchmarks estándar de robótica (por ejemplo, suites tipo RLBench o Meta-World) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio completo ocupa 1,4 GB para cinco checkpoints, por lo que un único checkpoint es del orden de cientos de MB y cabe holgadamente en GPU de consumo.
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos 4-8 GB de VRAM debería bastar para una política de estado de este tamaño; para barridos de evaluación a gran escala (30 000 rollouts por semilla) se recomienda A100 o H100 por throughput.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` sobre `policy.pt`), aplicando los normalizadores de `stats.json`; no se documentan exportaciones a ONNX, TensorRT ni integraciones con vLLM, llama.cpp u Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El coste dominante es el número de pasos de denoising del actor de difusión, que no se especifica en la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Datos de entrada | Semillas publicadas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sim-square-broad-r01-baseline-idql | IDQL (actor de difusión + crítico IQL) | Estado | 5 | MIT | Hugging Face |
| Otras variantes de la campaña `sim-square-broad` (p. ej. `c01-dagger-baseline`) | Políticas de la misma campaña | Estado | no disponible | MIT (presumible) | Hugging Face, org. mulligan |
| Diffusion Policy (referencia metodológica) | Actor de difusión para imitación | Estado o imagen | no disponible | MIT (referencia original) | Repositorio público |

No se dispone de datos de rendimiento de las alternativas en la información proporcionada, por lo que la comparación cuantitativa queda limitada a la línea base de esta misma campaña.

## Limitaciones y advertencias

- Modelo específico de una única tarea (`sim-square-broad`) y un único simulador; no generaliza a otras tareas sin reentrenamiento.
- Opera sobre observaciones de estado, no sobre imágenes; no es aplicable directamente a entornos donde solo hay percepción visual.
- Los archivos `.pt` son *pickles* de PyTorch: deben cargarse únicamente en entornos de confianza, ya que la deserialización puede ejecutar código arbitrario.
- La evaluación se realiza en simulación; el rendimiento en un robot físico no está caracterizado y puede degradarse por el *sim-to-real gap*.
- Tasa de éxito en torno al 64 %, insuficiente para despliegues autónomos sin supervisión o mecanismos de recuperación.
- No hay información publicada sobre sesgos, robustez ante perturbaciones ni comportamiento fuera de la distribución de estados de entrenamiento.
- La licencia MIT permite uso comercial, pero la model card no ofrece garantías ni soporte; el autor no documenta limitaciones adicionales.
- El repositorio no incluye el código de entrenamiento ni de evaluación; las recetas residen en el repositorio de Mulligan, lo que condiciona la reproducibilidad completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r01-baseline-idql
- Organización Mulligan en Hugging Face: https://huggingface.co/mulligan
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Dataset de teleoperación base: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline
- Dataset de rollouts de la política base: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-baseline-policy-rollouts
- Dataset de DAgger sobre la línea base: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-baseline
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
