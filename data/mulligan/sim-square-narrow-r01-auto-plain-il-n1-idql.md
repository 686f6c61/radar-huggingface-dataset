# mulligan/sim-square-narrow-r01-auto-plain-il-n1-idql

## Resumen

`mulligan/sim-square-narrow-r01-auto-plain-il-n1-idql` es un agente de control para robótica entrenado con el algoritmo IDQL (Implicit Q-Learning con actor de difusión) sobre la tarea simulada `sim-square-narrow`, un entorno de manipulación tipo inserción de pieza cuadrada con tolerancia estrecha. Lo publica el proyecto Mulligan, una plataforma de evaluación comparativa de políticas robóticas que organiza sus artefactos como rondas de modelos con múltiples semillas. Este checkpoint corresponde a la ronda R1, brazo `auto-plain-il-n1`, dentro de la celda de campaña denominada comparador de aprendizaje por imitación iterativo.

El modelo no es un modelo de lenguaje: es una política de control que consume observaciones de estado (no imágenes) y produce acciones continuas. Internamente combina un actor generativo de difusión con un crítico escalar IQL, una combinación habitual en el aprendizaje por refuerzo offline para modelar distribuciones de acción multimodales sin sufrir el problema de promediar modos. Se distribuye como checkpoint PyTorch (`policy.pt`) acompañado de ficheros de normalización (`stats.json`) y cinco carpetas, una por semilla de entrenamiento.

Su relevancia es acotada pero concreta: sirve como referencia reproducible para comparar métodos de IL iterativa frente a alternativas en la misma tarea, con resultados de éxito medidos sobre una rejilla de estados iniciales reservada. El repositorio ocupa 1,4 GB y no registra descargas ni interacciones en el momento de la consulta, lo que lo sitúa como artefacto de investigación más que como componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IDQL: actor de difusión (políticas generativas de acción) con crítico escalar IQL |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de control sobre observaciones de estado; sin ventana de contexto declarada) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en coma flotante; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de robótica, sin entrada o salida de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`policy.pt`) más normalizadores `stats.json`; un directorio por semilla |

## Arquitectura y entrenamiento

La política sigue el esquema IDQL: un actor de difusión que modela la distribución de acciones condicionada al estado y un crítico escalar entrenado con IQL para estimar valores de acción sin consultar acciones fuera del dataset. El actor genera acciones mediante un proceso de difusión inversa, lo que permite representar distribuciones multimodales típicas en datos de teleoperación y rollouts. La entrada es el estado del entorno de la tarea `sim-square-narrow`; no se documenta el uso de observaciones visuales.

El entrenamiento parte de dos conjuntos de datos: `sim-square-narrow-c00-teleop-baseline` (demostraciones de teleoperación) y `sim-square-narrow-c01-auto-bc-n1-shared-policy-rollouts` (rollouts de una política compartida de comportamiento clonado). Se entrenaron cinco semillas independientes, cada una con su fichero de configuración en el repositorio de código de Mulligan, y todas alcanzan el paso de entrenamiento 150001. No se especifican en la información disponible el volumen de transiciones, la composición exacta de los datasets ni detalles del bucle de IL iterativa más allá de la nomenclatura del brazo.

## Capacidades

- Control robótico continuo en la tarea simulada `sim-square-narrow` a partir de observaciones de estado.
- Generación de acciones multimodales mediante actor de difusión, adecuada para datos con múltiples estrategias válidas.
- Estimación de valor con crítico IQL para filtrar o ponderar acciones durante el entrenamiento offline.
- Reproducibilidad por semilla: cinco checkpoints entrenados de forma independiente (semillas 1 a 5).
- Normalización de observaciones y acciones incluida en `stats.json`.
- No soporta tool calling, function calling, razonamiento multi-paso en lenguaje ni capacidades multilingües.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Comparación de métodos de IL iterativa: usar este checkpoint como referencia del brazo `auto-plain-il-n1` frente a otros brazos de la misma campaña, evaluando sobre la rejilla de estados iniciales reservada para obtener tasas de éxito comparables.
- Reproducción de experimentos: cargar cada carpeta `seed-N` junto con su configuración de ejecución del repositorio de Mulligan para regenerar exactamente el entrenamiento y verificar la varianza entre semillas.
- Línea base para ajuste fino: partir de la política preentrenada y continuar el entrenamiento con datos propios de la misma tarea para medir cuánto mejora la tasa de éxito sobre la rejilla de evaluación.
- Estudio de robustez ante estados iniciales: explotar las 8000 evaluaciones por semilla registradas en el dataset de evaluación para analizar la distribución de fallos y los estados donde la política es más frágil.
- Docencia e investigación en RL offline: emplear el par actor de difusión más crítico IQL como ejemplo didáctico de cómo se evita el promediado de modos en distribuciones de acción multimodales.
- Integración en pipelines de simulación: desplegar la política en el simulador de la tarea para generar rollouts sintéticos que alimenten posteriores rondas de entrenamiento por imitación.
- Análisis de sensibilidad a semilla: con cinco semillas y sus tasas de éxito (5322 a 5703 aciertos sobre 8000), estimar la variabilidad del método antes de comprometer recursos en una ronda mayor.

## Benchmarks y rendimiento

Resultados de la rejilla de estados iniciales reservada, según la model card (8000 rollouts por semilla):

| Semilla | Aciertos / total | Tasa de éxito |
|---|---|---|
| seed-1 | 5322 / 8000 | 66,53 % |
| seed-2 | 5403 / 8000 | 67,54 % |
| seed-3 | 5703 / 8000 | 71,29 % |
| seed-4 | 5397 / 8000 | 67,46 % |
| seed-5 | 5431 / 8000 | 67,89 % |

La media aritmética de las cinco semillas es de 5451,2 aciertos sobre 8000, es decir, un 68,14 % de éxito, con un rango de 5,76 puntos porcentuales entre la mejor y la peor semilla. No se han publicado resultados de otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio completo ocupa 1,4 GB e incluye cinco checkpoints, por lo que cada `policy.pt` individual es sustancialmente menor y cabe con holgura en GPUs de consumo.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA y al menos unos pocos GB de memoria; para barridos de evaluación en paralelo, A100 o H100 reducen el tiempo total.
- GPU de consumo: sí, cabe en RTX 3060, RTX 4060, RTX 4090 y similares; el cuello de botella será el simulador, no la política.
- Opciones de despliegue: carga directa con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles; dependen del coste del proceso de difusión inversa y del simulador empleado.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Semillas | Tasa de éxito media | Licencia |
|---|---|---|---|---|---|
| mulligan/sim-square-narrow-r01-auto-plain-il-n1-idql | IDQL (actor de difusión + crítico IQL) | sim-square-narrow | 5 | 68,14 % | MIT |
| mulligan/sim-square-narrow-r01-auto-plain-il-n1-bc | BC (clonado de comportamiento) | sim-square-narrow | no disponible | no disponible | MIT |
| mulligan/sim-square-narrow-r01-auto-plain-il-n1-iql | IQL (política determinista) | sim-square-narrow | no disponible | no disponible | MIT |

La comparativa con los otros brazos de la misma campaña no puede completarse con los datos proporcionados; las filas alternativas reflejan la nomenclatura esperada del proyecto, pero sus métricas no están disponibles en esta ficha. No se conocen modelos externos comparables publicados con resultados en la misma tarea.

## Limitaciones y advertencias

- Específico de una única tarea simulada (`sim-square-narrow`); no generaliza a otras tareas sin reentrenamiento.
- Entrada basada en estado, sin percepción visual; no es aplicable a entornos donde solo se dispone de imágenes.
- Varianza entre semillas de casi 6 puntos porcentuales en la tasa de éxito; conviene evaluar varias semillas antes de extraer conclusiones.
- Tasa de fallo de aproximadamente el 32 % en la mejor semilla, insuficiente para despliegues reales sin supervisión.
- Los ficheros `.pt` son pickles de PyTorch: deben cargarse solo en entornos de confianza, tal como advierte el autor.
- No se documentan sesgos, pero al entrenarse con teleoperación humana puede heredar sesgos de las demostraciones y de la política de comportamiento empleada para los rollouts.
- Licencia MIT: permite uso comercial, pero no se ofrece ninguna garantía ni soporte.
- Sin métricas de latencia, tamaño de parámetros ni consumo de memoria publicadas, lo que dificulta planificar despliegues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r01-auto-plain-il-n1-idql
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Dataset de rollouts de BC: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-auto-bc-n1-shared-policy-rollouts
- Dataset de rollouts de la política: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-auto-plain-il-n1-policy-rollouts
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
