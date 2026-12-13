# mulligan/sim-square-broad-r01-auto-iql-n32-idql

## Resumen

sim-square-broad-r01-auto-iql-n32-idql es un agente de control robótico basado en IDQL (Implicit Diffusion Q-Learning) desarrollado por mulligan, un proyecto de investigación en aprendizaje por refuerzo offline y evaluación de políticas. El modelo resuelve una tarea concreta de manipulación simulada, sim-square-broad, dentro de un marco de campañas experimentales que compara variantes de entrenamiento de forma sistemática. No es un modelo de lenguaje: es una política de control que mapea estados del entorno a acciones.

Técnicamente combina un actor de difusión (diffusion actor) que genera acciones mediante un proceso de denoising y un crítico escalar IQL (Implicit Q-Learning) que evalúa las acciones candidatas. Esta arquitectura híbrida es característica de IDQL, que aprovecha el modelado generativo de difusión para representar distribuciones de acción multimodales y el crítico para seleccionar las acciones más prometedoras sin necesidad de consultar el entorno durante el entrenamiento.

Su relevancia es metodológica: forma parte de una campaña de ablaciones (ronda R1, brazo auto-iql-n32) con cinco semillas independientes, lo que permite medir la estabilidad del entrenamiento y la varianza entre ejecuciones. El checkpoint publicado corresponde al paso de entrenamiento 250001 y se distribuye junto con los normalizadores de estado y acción en `stats.json`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IDQL: actor de difusión (diffusion policy) con crítico escalar IQL |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control estado-acción, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch de precisión completa) |
| Idiomas soportados | no aplica (no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), más `stats.json` con normalizadores |

## Arquitectura y entrenamiento

El agente es un IDQL de tipo state-based: recibe observaciones del estado del entorno (no imágenes) y produce acciones continuas. El actor es un modelo de difusión que genera muestras de acción a partir de ruido, y el crítico es un valor escalar entrenado con IQL, que evita consultar acciones fuera del dataset mediante expectile regression. En inferencia, se generan varias acciones candidatas con el actor y se selecciona la de mayor valor según el crítico.

El entrenamiento es offline y se apoya en dos datasets: una base de teleoperación (sim-square-broad-c00-teleop-baseline) y rollouts de política generados automáticamente (sim-square-broad-c01-auto-iql-n32-policy-rollouts). El checkpoint publicado corresponde al paso 250001, con cinco semillas (1 a 5), cada una en su propia carpeta y con su fichero de configuración de ejecución asociado en el repositorio de código de Mulligan. El brazo auto-iql-n32 indica generación automática de datos de rollout con 32 trayectorias por iteración.

## Capacidades

- Control robótico continuo en el entorno simulado sim-square-broad.
- Política state-based: consume vectores de estado, no imágenes ni texto.
- Generación de acciones multimodales mediante difusión, útil cuando la distribución de acciones es multimodal.
- Selección de acciones guiada por crítico IQL (evaluación de múltiples candidatas por paso).
- Entrenamiento offline: no requiere interacción con el entorno durante el aprendizaje.
- Reproducibilidad: cinco semillas independientes con configuraciones de ejecución publicadas.
- No soporta tool calling, agentes conversacionales, visión, audio ni capacidades multilingües.

## Casos de uso

- Investigación en aprendizaje por refuerzo offline: sirve como referencia reproducible para comparar IDQL frente a otros algoritmos (IQL puro, CQL, TD3+BC) en la misma tarea y con las mismas semillas.
- Ablaciones de generación de datos: el brazo auto-iql-n32 permite estudiar el efecto de añadir rollouts automáticos de política al dataset de teleoperación.
- Análisis de estabilidad entre semillas: con cinco ejecuciones y evaluaciones de 30000 rollouts por semilla, es adecuado para cuantificar la varianza del entrenamiento.
- Evaluación en Policy Arena: el modelo está pensado para ser puntuado en la plataforma de evaluación de Mulligan, lo que facilita la comparación estandarizada entre políticas.
- Baseline para tareas de manipulación tipo square: útil como punto de partida al trasladar el pipeline a variantes del entorno o a nuevos brazos experimentales.
- Estudio de selección de acciones con crítico: permite analizar empíricamente cuántas muestras de difusión conviene generar por paso y cómo afecta al éxito.
- Reproducción de experimentos: los ficheros `release.json` con SHA-256 y las configuraciones de ejecución permiten reconstruir exactamente cada checkpoint.

## Benchmarks y rendimiento

Evaluación sobre una rejilla de estados iniciales held-out, con 32 episodios por semilla y 30000 rollouts registrados por semilla:

| Semilla | Episodios (N) | Éxitos / total | Tasa de éxito aproximada |
|---|---|---|---|
| seed-1 | 32 | 15723/30000 | 52,4 % |
| seed-2 | 32 | 15863/30000 | 52,9 % |
| seed-3 | 32 | 17638/30000 | 58,8 % |
| seed-4 | 32 | 16705/30000 | 55,7 % |
| seed-5 | 32 | 16736/30000 | 55,8 % |

La tasa media ronda el 55 %, con una dispersión de aproximadamente 6 puntos porcentuales entre la mejor y la peor semilla. No se han publicado comparaciones directas con otros algoritmos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio completo ocupa 1,4 GB e incluye cinco checkpoints más normalizadores, por lo que cada checkpoint individual es de tamaño reducido y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; para evaluación a gran escala (30000 rollouts por semilla) conviene una RTX 4090, A100 o H100 para paralelizar la simulación.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con varios GB de VRAM; el cuello de botella será el simulador, no la red.
- Opciones de despliegue: carga directa con PyTorch (`.pt`); no se documentan exportaciones a ONNX, TensorRT ni integraciones con vLLM, llama.cpp u Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La inferencia por difusión implica varios pasos de denoising por acción, lo que añade coste frente a políticas deterministas de una sola pasada.

## Comparativa con modelos similares

| Modelo | Algoritmo | Tarea | Semillas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sim-square-broad-r01-auto-iql-n32-idql | IDQL (difusión + IQL) | sim-square-broad | 5 | MIT | Hugging Face |
| Políticas IQL de la misma campaña | IQL | sim-square-broad | no disponible | MIT (presumible) | organización mulligan |
| Políticas de teleoperación baseline | comportamiento clonado / teleop | sim-square-broad | no disponible | MIT (presumible) | organización mulligan |

No se dispone de datos de rendimiento de las alternativas en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Específico de una única tarea (sim-square-broad) y de un único tipo de observación (estado); no generaliza a otras tareas sin reentrenamiento.
- Tasa de éxito media en torno al 55 %, con variación notable entre semillas; no es adecuado para producción sin un análisis de robustez adicional.
- Entrenamiento puramente offline: puede heredar los sesgos y la cobertura limitada de los datasets de teleoperación y de rollouts automáticos.
- Riesgo de sobreajuste a la distribución de estados iniciales de la rejilla de evaluación.
- Los ficheros `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza, tal como advierte el autor.
- No procesa lenguaje, imágenes ni audio; no dispone de capacidades conversacionales ni de tool calling.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en entornos reales.
- La información sobre arquitectura interna (número de capas, dimensión de las redes, pasos de difusión) no está publicada en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r01-auto-iql-n32-idql
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline
- Dataset de rollouts de política: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-auto-iql-n32-policy-rollouts
- Dataset de rollouts referenciado: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-auto-iql-n32-policy-rollouts
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
