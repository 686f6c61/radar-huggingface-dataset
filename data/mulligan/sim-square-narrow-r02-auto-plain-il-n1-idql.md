# mulligan/sim-square-narrow-r02-auto-plain-il-n1-idql

## Resumen

`sim-square-narrow-r02-auto-plain-il-n1-idql` es un agente de control para robótica basado en IDQL (Implicit Diffusion Q-Learning), publicado por el autor `mulligan` dentro del proyecto Mulligan. No es un modelo de lenguaje: es una política de aprendizaje por refuerzo offline que combina un actor de difusión con un crítico escalar IQL, y se distribuye como checkpoint de PyTorch (`policy.pt`) junto con ficheros de normalización (`stats.json`). El repositorio pesa 1,4 GB e incluye cinco semillas de entrenamiento (seed-1 a seed-5) en carpetas independientes.

El modelo resuelve la tarea `sim-square-narrow`, una tarea de manipulación simulada con observaciones de estado (no visión) y acciones continuas. Su relevancia es metodológica: forma parte de una campaña de evaluación comparativa ("iterative-IL comparator") que mide hasta qué punto el aprendizaje por imitación iterativo con datos generados automáticamente puede competir con otras variantes de entrenamiento. Los resultados publicados en la model card muestran tasas de éxito de entre el 62,7 % y el 65,3 % sobre una rejilla de 8000 rollouts por semilla.

La ficha se limita a lo documentado por el autor: no hay información sobre arquitectura interna del actor más allá de "difusión", ni sobre tamaño de red, ni sobre hiperparámetros de entrenamiento, que quedan referenciados a los ficheros de configuración del repositorio de código de Mulligan.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | IDQL: actor de difusión (diffusion policy) con crítico escalar IQL |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantización | no disponible (checkpoint PyTorch en precisión original) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`, pickle) + `stats.json` con normalizadores |
| Tarea | sim-square-narrow |
| Ronda de modelo | R2 |
| Brazo / variante | auto-plain-il-n1 |
| Celda de campaña | iterative-IL comparator |
| Semillas incluidas | 1, 2, 3, 4, 5 (una carpeta por semilla) |
| Paso de entrenamiento | 150001 |
| Tamaño del repositorio | 1,4 GB |
| Entrada | estado (state-based, sin visión) |
| Salida | acciones continuas |

## Arquitectura y entrenamiento

La política sigue el esquema IDQL: un actor generativo de difusión que modela la distribución de acciones y un crítico escalar entrenado con Implicit Q-Learning (IQL) que sirve para seleccionar entre las muestras del actor. El checkpoint incluye los normalizadores de observaciones y acciones en `stats.json`, necesarios para reproducir la inferencia. El autor no detalla en la model card el número de capas, dimensión de las representaciones ni número de pasos de difusión.

El entrenamiento se realizó hasta el paso 150001 sobre tres conjuntos de datos: `sim-square-narrow-c00-teleop-baseline` (demostraciones de teleoperación), `sim-square-narrow-c01-auto-bc-n1-shared-policy-rollouts` (rollouts de una política compartida entrenada por comportamiento clonado) y `sim-square-narrow-c02-auto-plain-il-n1-policy-rollouts` (rollouts de la propia política de IL). Este esquema de datos mixtos —teleoperación más rollouts automáticos— es la base del comparador de IL iterativo. No se documenta en la información disponible el uso de RLHF, DPO ni ninguna innovación de decodificación; los detalles finos de entrenamiento están en los ficheros `release/run-configs/...json` del repositorio de código de Mulligan, que permiten reentrenar cada checkpoint.

## Capacidades

- Control robótico de estado a acción en la tarea `sim-square-narrow`, con observaciones de estado y acciones continuas.
- Política determinista-muestral vía actor de difusión: genera acciones muestreando la distribución aprendida y seleccionando con el crítico IQL.
- Entrenamiento offline/por imitación iterativa: puede mejorarse con rollouts generados por políticas previas (esquema auto-plain-il).
- Cinco semillas independientes para evaluar varianza de entrenamiento y estabilidad.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento simbólico: es una política de control, no un modelo generativo de lenguaje.
- Sin capacidades multilingües, de visión, audio ni modo "thinking".
- Integrable en pipelines de evaluación mediante los datasets de rollouts enlazados (formato de datos de Mulligan).

## Casos de uso

- Benchmark de métodos de IL iterativo: usar las cinco semillas como línea base reproducible para comparar variantes de entrenamiento (por ejemplo, otras celdas de la campaña) bajo la misma rejilla de estados iniciales de 8000 rollouts.
- Control de manipulación en simulación: desplegar la política en el simulador `sim-square-narrow` para ejecutar la tarea de ensamblaje/colocación con observaciones de estado, sin necesidad de percepción visual.
- Generación de datos sintéticos: ejecutar la política para producir nuevos rollouts etiquetados que alimenten la siguiente ronda de entrenamiento (c03), tal como indica la model card al referenciar `sim-square-narrow-c03-auto-plain-il-n1-policy-rollouts`.
- Estudio de varianza entre semillas: comparar las tasas de éxito por semilla (5014–5224 sobre 8000) para analizar la sensibilidad del método a la inicialización y calibrar intervalos de confianza en publicaciones.
- Reproducción de experimentos: cargar `policy.pt` y `stats.json` con los run-configs del repositorio de Mulligan para replicar exactamente el paso 150001 y validar la infraestructura de entrenamiento.
- Transferencia a robot real como paso previo: usar la política como inicialización o como profesor en destilación hacia un controlador desplegable, dado que la tarea es de estado y no depende de renderizado visual.

## Benchmarks y rendimiento

Evaluación sobre rejilla de estados iniciales retenidos (`sim-square-narrow-r00-r03-eval`), 8000 rollouts por semilla:

| Semilla | Éxitos / rollouts | Tasa de éxito |
|---|---|---|
| seed-1 | 5224 / 8000 | 65,30 % |
| seed-2 | 5193 / 8000 | 64,91 % |
| seed-3 | 5014 / 8000 | 62,68 % |
| seed-4 | 5195 / 8000 | 64,94 % |
| seed-5 | 5222 / 8000 | 65,28 % |

No se han publicado en la información disponible resultados comparativos frente a otras celdas de la campaña ni frente a métodos externos.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del actor de difusión no se documenta. El repositorio completo ocupa 1,4 GB, lo que sugiere que la inferencia cabe holgadamente en GPUs de consumo, pero es una estimación indirecta.
- GPU recomendadas: no disponible. Por el tamaño del checkpoint, cualquier GPU con al menos unos pocos GB de memoria libre debería poder cargarlo; no se especifica CUDA mínima ni versión de PyTorch.
- GPU de consumo: probablemente sí (el checkpoint es de 1,4 GB en total para cinco semillas), pero el autor no lo confirma.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` sobre `policy.pt`, en entorno de confianza por ser pickle); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas de control.
- Latencia y throughput: no disponibles. Dependen del número de pasos de difusión y del hardware, datos no publicados.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Semillas | Tasa de éxito | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sim-square-narrow-r02-auto-plain-il-n1-idql (este) | IDQL (difusión + IQL) | sim-square-narrow | 5 | 62,7–65,3 % | MIT | Hugging Face |
| Otras celdas de la campaña Mulligan R2 | no disponible | sim-square-narrow | no disponible | no disponible | MIT (presumible) | Hugging Face (organización mulligan) |
| Políticas BC de referencia (`c01-auto-bc-n1-shared-policy`) | Behavior cloning | sim-square-narrow | no disponible | no disponible | no disponible | Hugging Face (datasets) |

No se dispone de datos publicados de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- Específico de una única tarea (`sim-square-narrow`) y de un único simulador; no generaliza a otras tareas sin reentrenamiento.
- Entrada basada en estado: no procesa imágenes, por lo que no sirve para configuraciones con percepción visual sin adaptación.
- Riesgo de sobreajuste a la distribución de estados iniciales de entrenamiento; la evaluación usa una rejilla retenida, pero no se documenta su cobertura.
- Varianza entre semillas de hasta 2,6 puntos porcentuales en tasa de éxito (62,68 % vs. 65,30 %), relevante para comparaciones finas.
- Los ficheros `.pt` son pickles de PyTorch: deben cargarse solo en entornos de confianza, como advierte el propio autor.
- Licencia MIT: permite uso comercial y modificación, pero no hay garantías ni soporte del autor.
- No hay información sobre sesgos, robustez ante perturbaciones ni comportamiento fuera de distribución.
- No es un modelo de lenguaje: no debe evaluarse con métricas tipo MMLU, HumanEval o GSM8K.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r02-auto-plain-il-n1-idql
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización de datasets: https://huggingface.co/mulligan
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Dataset de rollouts BC: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-auto-bc-n1-shared-policy-rollouts
- Dataset de rollouts IL: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-auto-plain-il-n1-policy-rollouts
- Dataset de rollouts de la ronda siguiente: https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-auto-plain-il-n1-policy-rollouts
