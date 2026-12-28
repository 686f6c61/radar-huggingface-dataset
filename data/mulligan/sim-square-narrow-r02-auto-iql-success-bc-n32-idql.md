# mulligan/sim-square-narrow-r02-auto-iql-success-bc-n32-idql

## Resumen

`sim-square-narrow-r02-auto-iql-success-bc-n32-idql` es un agente de aprendizaje por refuerzo offline para robótica, publicado por el usuario `mulligan` como parte del proyecto Mulligan (arXiv:2610.05882). Implementa IDQL (Implicit Diffusion Q-Learning): un actor de difusión acompañado de un crítico escalar IQL, orientado a la tarea de manipulación simulada `sim-square-narrow`. El checkpoint distribuido corresponde a la ronda R2 del brazo experimental `auto-iql-success-bc-n32`, entrenado hasta el paso 150001 y liberado con cinco semillas independientes (`seed-1` a `seed-5`).

No es un modelo de lenguaje: es una política de control basada en estado (no en píxeles ni texto) que produce acciones a partir de observaciones del entorno. Su relevancia radica en que forma parte de una campaña reproducible de RL offline con configuraciones de ejecución, conjuntos de datos de rollouts y evaluaciones públicas en el Policy Arena, pensada para comparar recetas de entrenamiento sobre una misma tarea. El repositorio ocupa 1,4 GB e incluye checkpoints `policy.pt` de PyTorch junto con ficheros `stats.json` de normalización.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusión (diffusion actor) con crítico escalar IQL; aprendizaje por refuerzo offline |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica; política basada en estado por paso de entorno |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Checkpoint PyTorch (`policy.pt`, pickle de PyTorch) y normalizadores `stats.json` |

## Arquitectura y entrenamiento

El modelo sigue el esquema IDQL: una política generativa de difusión que modela la distribución de acciones condicionada al estado, reordenada y filtrada mediante un crítico Q escalar aprendido con Implicit Q-Learning (IQL). En inferencia, el actor genera acciones a partir de la observación del entorno, sin necesidad de interacción online durante el entrenamiento. Las políticas se entrenan por semilla de forma independiente, con cinco ejecuciones (semillas 1 a 5) y 150001 pasos de entrenamiento en cada una.

Datos de entrenamiento: tres conjuntos de datos publicados en la organización `mulligan` de Hugging Face: `sim-square-narrow-c00-teleop-baseline` (demostraciones de teleoperación base), `sim-square-narrow-c01-auto-iql-n32-policy-rollouts` y `sim-square-narrow-c02-auto-iql-success-bc-n32-policy-rollouts` (rollouts de políticas IQL automáticas, con filtrado por éxito en el tercero). El brazo `auto-iql-success-bc-n32` combina esos datos con un componente de comportamiento clonado filtrado por éxito. El número total de transiciones, la composición exacta del dataset y si hubo ajuste adicional (RLHF/DPO no aplica en este dominio) no están disponibles en la información proporcionada. La provenance de cada fichero está registrada mediante SHA-256 en `release.json`, y las configuraciones de entrenamiento se referencian en el repositorio de código del proyecto.

## Capacidades

- Control robótico en simulación para la tarea `sim-square-narrow` (manipulación con tolerancia estrecha en el ajuste de una pieza cuadrada).
- Política basada en estado: consume observaciones del entorno (no texto ni imágenes, según la model card) y emite acciones de control.
- Aprendizaje por refuerzo offline: no requiere exploración online ni recompensas durante el despliegue.
- Evaluación reproducible: cada semilla tiene un checkpoint y una carpeta de evaluación con rejilla de estados iniciales reservados.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión directa, tool calling ni capacidades multilingües.

## Casos de uso

- Investigación en RL offline: punto de partida reproducible para comparar IDQL frente a IQL o BC convencionales sobre la misma tarea y mismo conjunto de datos. Adecuado por el número de semillas y la evaluación pública en Policy Arena.
- Entrenamiento de políticas candidatas: usar los checkpoints como generadores de rollouts etiquetados por éxito para alimentar iteraciones posteriores de la campaña (`c03` referencia a este modelo).
- Validación de infraestructura de simulación: sirve para verificar la tubería de entrenamiento y evaluación de un entorno de manipulación antes de escalar a tareas más complejas.
- Estudio de estabilidad entre semillas: con cinco semillas evaluadas sobre 8000 episodios cada una, permite medir varianza de la receta y detectar hiperparámetros sensibles.
- Benchmark interno de agentes: referencia de rendimiento para comparar nuevas arquitecturas (por ejemplo, actores basados en flujo frente a difusión) sin reentrenar la línea base.
- Análisis de datos de política: combinar los rollouts de los datasets `c01` y `c02` con los checkpoints para estudiar cobertura de estados y fracasos por estado inicial.

## Benchmarks y rendimiento

Evaluaciones sobre la rejilla de estados iniciales reservados del dataset `sim-square-narrow-r00-r03-eval`, con N = 32 y 8000 episodios por semilla:

| Semilla | N | Éxitos | Tasa de éxito |
|---|---|---|---|
| seed-1 | 32 | 5846/8000 | 73,1 % |
| seed-2 | 32 | 6097/8000 | 76,2 % |
| seed-3 | 32 | 5976/8000 | 74,7 % |
| seed-4 | 32 | 5911/8000 | 73,9 % |
| seed-5 | 32 | 5817/8000 | 72,7 % |

Tasa de éxito agregada: 29647/40000 = 74,1 %. No se han publicado resultados de benchmarks estándar de LLM (MMLU, HumanEval, GSM8K) porque no aplican a este dominio; no hay comparativas con otras políticas en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el repositorio pesa 1,4 GB, lo que incluye los cinco checkpoints de PyTorch y los ficheros de configuración.
- GPU recomendadas: no disponibles; al ser una política basada en estado para simulación, la inferencia es de bajo coste comparada con modelos de lenguaje, pero no se especifican requisitos.
- GPU de consumo: no disponible; no hay datos sobre encaje en tarjetas como RTX 4090 o similares.
- Despliegue: los checkpoints son ficheros PyTorch (`policy.pt`) y se cargan desde el código del proyecto Mulligan (https://github.com/ankile/mulligan); no se mencionan exportaciones a GGUF, ONNX ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Arquitectura | Semillas | Tasa de éxito | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sim-square-narrow-r02-auto-iql-success-bc-n32-idql | sim-square-narrow | IDQL (actor de difusión + crítico IQL) | 5 | 72,7 %–76,2 % (media 74,1 %) | MIT | Hugging Face (mulligan) |
| Otras recetas Mulligan de la misma campaña | sim-square-narrow | IQL/BC con otras configuraciones | no disponible | no disponible en esta ficha | MIT | organización `mulligan` en Hugging Face |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparativas con políticas externas al proyecto en la información proporcionada.

## Limitaciones y advertencias

- Dominio estrecho: la política está entrenada específicamente para `sim-square-narrow`; no se espera transferencia directa a otras tareas sin reentrenamiento.
- Basada en estado: no procesa imágenes, texto ni otros datos no estructurados; requiere observaciones del entorno coherentes con las usadas en entrenamiento.
- Riesgo de sobreajuste a la distribución de estados iniciales: la evaluación reservada es una rejilla finita (N = 32), por lo que la tasa de éxito puede no reflejar robustez frente a perturbaciones fuera de esa rejilla.
- Checkpoints en pickle de PyTorch: la model card advierte explícitamente que los ficheros `.pt` deben cargarse solo en entornos de confianza.
- Licencia MIT: permite uso comercial y redistribución con atribución y sin garantía; no hay cláusulas de uso restringido más allá de las obligaciones estándar de MIT.
- Idiomas y benchmarks de lenguaje: no aplican; cualquier comparación con modelos de lenguaje sería inapropiada porque no son de la misma categoría.
- Ausencia de métricas de latencia, VRAM y tamaño de parámetros: dificulta planificar despliegues en entornos con restricciones.
- Las tasas de éxito proceden de una evaluación propia del proyecto; no hay un benchmark público externo que las valide.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r02-auto-iql-success-bc-n32-idql
- Paper: https://arxiv.org/abs/2610.05882
- Repositorio de código: https://github.com/ankile/mulligan
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset c00: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Dataset c01: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-auto-iql-n32-policy-rollouts
- Dataset c02: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-auto-iql-success-bc-n32-policy-rollouts
- Dataset c03: https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-auto-iql-success-bc-n32-policy-rollouts
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
