# mulligan/sim-square-broad-r03-auto-iql-success-bc-n32-divl

## Resumen

`sim-square-broad-r03-auto-iql-success-bc-n32-divl` es un agente de control robótico basado en estado (no visual) publicado por el autor `mulligan` dentro de la campaña de experimentos Mulligan sobre la tarea simulada `sim-square-broad`. No es un modelo de lenguaje: es una política de aprendizaje por refuerzo que combina un actor de difusión congelado, heredado del checkpoint `...-idql`, con un crítico distribucional DIVL entrenado específicamente en esta ronda (R3). El repositorio contiene cinco checkpoints independientes, uno por semilla, en formato PyTorch.

La relevancia del modelo es metodológica: forma parte de una matriz de ablaciones (`auto-iql-success-bc-n32`) que compara variantes de crítico (IDQL frente a DIVL) sobre una misma política base, con evaluaciones sobre una rejilla de estados iniciales reservada. Los resultados publicados en la model card muestran tasas de éxito en torno al 52-55 % sobre 30 000 rollouts por semilla, lo que permite medir la varianza entre semillas de forma directa.

El tamaño del repositorio es de 1,4 GB, coherente con cinco copias de pesos de un actor de difusión pequeño más metadatos (`stats.json`, `release.json`). La licencia es MIT y el pipeline declarado en Hugging Face es `robotics`. No se dispone de información sobre arquitectura de red concreta, dimensión de observación o acción, ni hiperparámetros de entrenamiento más allá de la ronda y el paso de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Actor de difusión (congelado) + crítico distribucional DIVL; agente de RL offline/off-policy para robótica |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; observaciones de estado por paso) |
| Tipos de cuantización | no disponible (pesos en PyTorch `.pt`; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no aplica (agente de control robótico, sin entrada/salida de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`) para `policy.pt`; metadatos en `stats.json` y `release.json` |

## Arquitectura y entrenamiento

El agente sigue el esquema de un actor de difusión que genera acciones y un crítico que evalúa acciones candidatas (familia IQL/IDQL con extensión distribucional DIVL). El actor está congelado y proviene del checkpoint `sim-square-broad-r03-auto-iql-success-bc-n32-idql`; esta ronda solo entrena el crítico DIVL, lo que aísla el efecto del cambio de crítico respecto a la variante IDQL. El entrenamiento se detiene en el paso 250001 y se replica con cinco semillas (1 a 5), cada una en su propia carpeta con su configuración de ejecución asociada en el repositorio de código de Mulligan.

Los datos de entrenamiento son cuatro datasets de la organización `mulligan`: una base de teleoperación (`c00-teleop-baseline`) y tres conjuntos de rollouts de políticas automáticas (`c01-auto-iql-n32`, `c02-auto-iql-success-bc-n32`, `c03-auto-iql-success-bc-n32`). No se documentan en la información disponible el número total de transiciones, la composición exacta del dataset ni si hubo filtrado por éxito más allá de lo que sugiere el nombre de las variantes `success-bc`. Tampoco se detalla si el crítico se entrena con pérdida de distribución completa (p. ej. quantile o categorical) o con expectiles; DIVL se presenta únicamente como "distributional critic".

## Capacidades

- Control robótico de una tarea de manipulación simulada (`sim-square-broad`), a partir de observaciones de estado.
- Generación de acciones mediante muestreo de un actor de difusión, con selección de acción guiada por el crítico.
- Evaluación de acciones candidatas mediante un crítico distribucional (modela la distribución del retorno, no solo la media).
- Reproducibilidad multi-semilla: cinco checkpoints independientes para estimar varianza de rendimiento.
- Integración con el ecosistema de evaluación de Mulligan (Policy Arena) y con los datasets de rollouts publicados.
- No soporta tool calling, function calling, agentes multi-paso lingüísticos, ni capacidades multilingües: no es un modelo de lenguaje.
- No se documentan capacidades de visión ni de audio; el agente es explícitamente "state-based".

## Casos de uso

- Investigación en RL offline: comparar el efecto de sustituir un crítico IDQL por un crítico DIVL manteniendo el actor congelado, usando los cinco seeds para estimar significación estadística del cambio.
- Reproducción de experimentos: los run configs del repositorio de Mulligan permiten reentrenar cada checkpoint y verificar los resultados publicados en la rejilla de evaluación reservada.
- Línea base para nuevas variantes de crítico: al estar el actor fijo, cualquier mejora medida en éxito es atribuible al crítico, lo que simplifica el diseño de ablaciones.
- Estudio de varianza entre semillas: con 30 000 rollouts por semilla y éxitos entre 15 665 y 16 582, el modelo sirve para calibrar cuánta diferencia en tasa de éxito es ruido frente a señal.
- Generación de datos sintéticos de política: los rollouts de esta política pueden alimentar datasets posteriores de entrenamiento por imitación (el propio ecosistema Mulligan ya encadena rondas de este modo).
- Evaluación comparativa en Policy Arena: sirve como entrada en la arena de políticas para comparar frente a otras variantes de la misma campaña (`square_broad_r3_*`).
- Despliegue en simulación para pruebas de robustez: al ser un agente de estado, se puede ejecutar en el simulador con rejillas de estados iniciales controladas sin coste de percepción visual.

## Benchmarks y rendimiento

Resultados de la rejilla de estados iniciales reservada (`sim-square-broad-r00-r03-eval`), 30 000 rollouts por semilla:

| Semilla | Rollouts (N) | Éxitos | Tasa de éxito |
|---|---|---|---|
| seed-1 | 32 × 30 000 | 16 129 | 53,76 % |
| seed-2 | 32 × 30 000 | 16 582 | 55,27 % |
| seed-3 | 32 × 30 000 | 16 498 | 54,99 % |
| seed-4 | 32 × 30 000 | 15 665 | 52,22 % |
| seed-5 | 32 × 30 000 | 16 139 | 53,80 % |

La media aproximada es del 54,0 % con un rango de 52,2 % a 55,3 %. No se han publicado en la información disponible resultados comparativos frente a la variante IDQL ni frente a otras celdas de la campaña, por lo que no es posible cuantificar la mejora atribuible al crítico DIVL.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio completo ocupa 1,4 GB para cinco checkpoints, lo que sugiere un modelo de decenas de MB por seed y permite inferencia en GPU de gama baja o incluso en CPU.
- GPU recomendadas: cualquier GPU con soporte CUDA y suficiente memoria para el simulador; una RTX 3060 o superior es más que suficiente para el agente, y el cuello de botella será el entorno de simulación.
- Cabe en GPU de consumo: sí, con alta probabilidad, dado el tamaño del repositorio; no se documenta el consumo exacto.
- Opciones de despliegue: carga directa de `policy.pt` con PyTorch en un entorno de confianza; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un agente de RL).
- Latencia y throughput: no disponibles. El actor de difusión implica varios pasos de denoising por acción, lo que añade latencia frente a políticas deterministas de una sola pasada.

## Comparativa con modelos similares

| Modelo | Tipo | Crítico | Semillas | Tasa de éxito | Licencia |
|---|---|---|---|---|---|
| `...-n32-divl` (este) | Actor difusión + crítico DIVL | Distribucional | 5 | ~52-55 % | MIT |
| `...-n32-idql` | Actor difusión + crítico IDQL | IQL (expectile) | no disponible | no disponible en esta ficha | MIT |
| Otras celdas `square_broad_r3_*` | Variantes de la campaña | Variable | Variable | no disponible | MIT |

No se dispone de datos publicados en la información proporcionada para comparar con políticas externas a Mulligan (p. ej. Diffusion Policy, IQL estándar) sobre esta misma tarea.

## Limitaciones y advertencias

- Específico de una única tarea simulada (`sim-square-broad`); no es transferible sin reentrenamiento.
- Agente basado en estado: no procesa imágenes ni texto; no sirve para tareas de percepción.
- Tasa de éxito de aproximadamente el 54 %: casi la mitad de los rollouts fallan, por lo que no es apto para despliegue real sin supervisión o sin un mecanismo de recuperación.
- Los `.pt` son pickles de PyTorch: solo deben cargarse en entornos de confianza, tal como advierte el autor.
- No se documentan sesgos, pero al entrenarse con teleoperación y rollouts de políticas previas puede heredar los sesgos de distribución de esas políticas (cobertura limitada de estados).
- No se documenta el número de transiciones ni la composición del dataset, lo que dificulta auditar la calidad de los datos.
- La licencia MIT permite uso comercial, pero el modelo depende de un actor congelado de otro checkpoint con su propia licencia (MIT según la información disponible).
- No hay garantías de rendimiento fuera de la rejilla de estados iniciales evaluada.
- Sin datos de latencia ni de coste computacional de inferencia publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r03-auto-iql-success-bc-n32-divl
- Checkpoint del actor congelado (IDQL): https://huggingface.co/mulligan/sim-square-broad-r03-auto-iql-success-bc-n32-idql
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Dataset de teleoperación base: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline
- Dataset de rollouts IQL: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-auto-iql-n32-policy-rollouts
- Dataset de rollouts success-BC (c02): https://huggingface.co/datasets/mulligan/sim-square-broad-c02-auto-iql-success-bc-n32-policy-rollouts
- Dataset de rollouts success-BC (c03): https://huggingface.co/datasets/mulligan/sim-square-broad-c03-auto-iql-success-bc-n32-policy-rollouts
- Organización Mulligan en Hugging Face: https://huggingface.co/mulligan
- Página del proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
