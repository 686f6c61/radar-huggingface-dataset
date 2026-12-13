# mulligan/sim-square-broad-r03-auto-iql-success-bc-n32-idql

## Resumen

El modelo `mulligan/sim-square-broad-r03-auto-iql-success-bc-n32-idql` es un agente de aprendizaje por refuerzo offline para control robótico, publicado por el proyecto Mulligan dentro de su campaña de evaluación `sim-square-broad`. No es un modelo de lenguaje: es una política de control basada en estados (state-based) que combina un actor de difusión con un crítico escalar IQL (Implicit Q-Learning), siguiendo el esquema IDQL (Implicit Diffusion Q-Learning). El repositorio contiene cinco checkpoints, uno por semilla (1 a 5), entrenados hasta el paso 250001.

La tarea objetivo es `sim-square-broad`, una variante de manipulación en simulación (aparentemente un entorno tipo inserción de pieza cuadrada con distribución amplia de estados iniciales). El modelo resuelve el problema de aprender políticas robustas a partir de datos heterogéneos: teleoperación base más rollouts generados por políticas automáticas, incluyendo tandas filtradas por éxito (success-bc). Es relevante ahora porque forma parte de un esfuerzo sistemático de reproducibilidad y comparación de agentes offline en robótica, con evaluaciones abiertas en Policy Arena y datasets públicos.

El tamaño del repositorio es de 1,4 GB, coherente con cinco checkpoints de red neuronal pequeños más metadatos y normalizadores. No se dispone de información sobre el número de parámetros, la longitud de contexto (concepto no aplicable a una política de control) ni los idiomas soportados, que no aplican a este tipo de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IDQL: actor de difusión (diffusion policy) con crítico escalar IQL |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control state-based) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch `.pt` en precisión nativa) |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch checkpoint (`policy.pt`) más `stats.json` con normalizadores |

Otros datos relevantes: tarea `sim-square-broad`, ronda R3, brazo `auto-iql-success-bc-n32`, celda de campaña `square_broad_r3_auto_iql_success_bc_n32`, paso de entrenamiento 250001, cinco semillas (1, 2, 3, 4, 5) con una carpeta por semilla.

## Arquitectura y entrenamiento

La arquitectura es IDQL (Implicit Diffusion Q-Learning): un actor generativo de difusión que modela la distribución de acciones condicionada al estado, y un crítico Q escalar entrenado con IQL. IQL evita consultar acciones fuera de la distribución del dataset mediante expectile regression sobre el valor, lo que permite aprender de datos offline sin exploración en línea. El actor de difusión, por su parte, captura distribuciones multimodales de acciones, algo relevante en tareas de manipulación donde varias trayectorias pueden ser válidas. Los pesos se distribuyen como `policy.pt` acompañado de `stats.json` con los normalizadores de observaciones y acciones.

El entrenamiento combina cuatro fuentes de datos: una base de teleoperación (`sim-square-broad-c00-teleop-baseline`) y tres conjuntos de rollouts generados automáticamente (`c01-auto-iql-n32-policy-rollouts`, `c02-auto-iql-success-bc-n32-policy-rollouts` y `c03-auto-iql-success-bc-n32-policy-rollouts`). El sufijo `success-bc` sugiere filtrado o ponderación por éxito en las tandas de imitación conductual. No se especifica en la información disponible el número total de transiciones, la composición exacta del dataset ni si hubo fases de ajuste adicionales. La reproducibilidad está cubierta mediante configuraciones de ejecución por semilla en el repositorio de código de Mulligan y un `release.json` con hashes SHA-256 de cada fichero.

## Capacidades

- Control robótico state-based: genera acciones a partir de observaciones del estado para la tarea `sim-square-broad`.
- Política multimodal: el actor de difusión permite representar múltiples modos de acción válidos para un mismo estado.
- Aprendizaje offline puro: no requiere interacción en línea durante el entrenamiento.
- Robustez a distribución amplia de estados iniciales: la evaluación se realiza sobre una rejilla de estados iniciales held-out.
- Reproducibilidad multi-semilla: cinco checkpoints independientes permiten estimar varianza del rendimiento.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Investigación en RL offline: servir como referencia IDQL reproducible para comparar algoritmos de imitación y Q-learning implícito en una tarea de manipulación concreta, usando las cinco semillas para medir varianza.
- Inicialización de políticas para fine-tuning: los checkpoints pueden actuar como punto de partida para ajuste con datos adicionales o con RL en línea en el mismo entorno simulado.
- Generación de datos sintéticos: desplegar la política en el simulador para producir rollouts etiquetados por éxito, que alimenten posteriores rondas de entrenamiento (como ya ocurre con las tandas `c01`–`c03`).
- Evaluación comparativa en Policy Arena: subir los checkpoints a la plataforma de evaluación de Mulligan para contrastar el brazo `auto-iql-success-bc-n32` con otras variantes de la campaña.
- Estudio de robustez ante condiciones iniciales: la rejilla de evaluación held-out permite analizar en qué regiones del espacio de estados la política falla, útil para diseñar currículos o aumentar datos en zonas débiles.
- Docencia y divulgación: ejemplo compacto (1,4 GB en total para cinco checkpoints) de un pipeline completo de RL offline con actor de difusión y crítico IQL, adecuado para prácticas en cursos de aprendizaje por refuerzo.
- Baseline en competiciones internas de robótica simulada: al tener licencia MIT y pesos abiertos, puede usarse como línea base frente a políticas nuevas sin restricciones de uso comercial.

## Benchmarks y rendimiento

La model card reporta evaluaciones sobre una rejilla de estados iniciales held-out, con 32 episodios por semilla y 30000 intentos por semilla en el dataset de evaluación:

| Semilla | N | Éxitos | Tasa de éxito |
|---|---|---|---|
| seed-1 | 32 | 16075/30000 | 53,58 % |
| seed-2 | 32 | 16300/30000 | 54,33 % |
| seed-3 | 32 | 16467/30000 | 54,89 % |
| seed-4 | 32 | 15595/30000 | 51,98 % |
| seed-5 | 32 | 16038/30000 | 53,46 % |

La tasa de éxito media ronda el 53,6 %, con una dispersión aproximada de ±1,2 puntos porcentuales entre semillas. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; por el tamaño del repositorio (1,4 GB para cinco checkpoints), cada checkpoint individual es del orden de decenas o pocos cientos de megabytes, por lo que la inferencia cabe holgadamente en cualquier GPU con 4–8 GB de VRAM.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA (RTX 3060 en adelante); para entrenamiento o evaluación masiva en paralelo, A100 o H100 permiten lanzar muchos entornos simultáneos.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna; el cuello de botella será el simulador, no la red.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` sobre `policy.pt`, aplicando los normalizadores de `stats.json`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas de control.
- Latencia y throughput: no disponibles; dependen del simulador y del tamaño de la red, no documentados en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la información proporcionada. Como referencia cualitativa, dentro de la propia campaña Mulligan existen otros brazos y rondas (por ejemplo, variantes `auto-iql-n32` sin filtrado por éxito), pero no se han facilitado sus métricas. Tampoco se aportan comparaciones con otros algoritmos de RL offline (CQL, TD3+BC, Diffusion-QL) en esta ficha.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (IDQL, R3, success-bc-n32) | no disponible | no aplica | ~53,6 % éxito medio | MIT | Hugging Face |
| Otras variantes de la campaña Mulligan | no disponible | no aplica | no disponible | MIT (presumible) | Hugging Face |
| Algoritmos RL offline alternativos | no disponible | no aplica | no disponible | variable | variable |

## Limitaciones y advertencias

- Específico de una única tarea (`sim-square-broad`) y de un único simulador; no generaliza a otros entornos sin reentrenamiento.
- Tasa de éxito moderada (~53,6 %): aproximadamente la mitad de los episodios fallan, lo que limita su uso directo en producción sin supervisión.
- Dependencia de la distribución de estados iniciales: el rendimiento fuera de la rejilla de evaluación puede degradarse de forma no caracterizada.
- Sesgos potenciales heredados de los datos de teleoperación y de los rollouts automáticos; no se documenta ningún análisis de sesgo.
- Riesgo de sobreajuste a las condiciones del simulador; la transferencia a un robot real no está evaluada ni documentada.
- Los ficheros `.pt` son pickles de PyTorch: deben cargarse solo en entornos de confianza, tal como advierte el autor.
- Licencia MIT: permite uso comercial y modificación, pero sin garantías; conviene revisar el `release.json` y las configuraciones de ejecución para reproducir resultados.
- No aplica a tareas de lenguaje, visión general, audio ni agentes conversacionales; cualquier uso fuera de control robótico carece de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r03-auto-iql-success-bc-n32-idql
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización Mulligan en Hugging Face: https://huggingface.co/mulligan
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Dataset teleoperación base: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline
- Dataset rollouts IQL: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-auto-iql-n32-policy-rollouts
- Dataset rollouts success-bc (c02): https://huggingface.co/datasets/mulligan/sim-square-broad-c02-auto-iql-success-bc-n32-policy-rollouts
- Dataset rollouts success-bc (c03): https://huggingface.co/datasets/mulligan/sim-square-broad-c03-auto-iql-success-bc-n32-policy-rollouts
