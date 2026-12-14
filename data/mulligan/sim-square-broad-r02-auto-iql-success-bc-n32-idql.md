# mulligan/sim-square-broad-r02-auto-iql-success-bc-n32-idql

## Resumen

`mulligan/sim-square-broad-r02-auto-iql-success-bc-n32-idql` es un agente de aprendizaje por refuerzo offline (offline RL) para control robótico en simulación, publicado por el usuario `mulligan` dentro del proyecto Mulligan. No es un modelo de lenguaje: es una política de control basada en estado ("state-based") que resuelve la tarea `sim-square-broad`, un entorno de manipulación tipo "square" (encajar una pieza cuadrada en su hueco) con variabilidad amplia de condiciones iniciales.

Técnicamente se trata de un agente IDQL (Implicit Q-Learning con actor de difusión): un actor generativo de difusión condicionado por un crítico escalar IQL. El repositorio contiene cinco checkpoints (uno por semilla, seeds 1 a 5) en formato PyTorch (`policy.pt`) junto con ficheros `stats.json` de normalización, con un tamaño total de 1,4 GB. El paso de entrenamiento registrado es 250001 y la ronda de modelo es R2, dentro del brazo `auto-iql-success-bc-n32`.

Su relevancia es metodológica: forma parte de una campaña sistemática de evaluación de recetas de offline RL (teleoperación base, rollouts de políticas automáticas, filtrado por éxito y behavior cloning) con evaluación sobre una rejilla de estados iniciales held-out y 30000 rollouts por semilla, lo que permite comparar recetas con rigor estadístico. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusión (diffusion policy) con crítico escalar IQL; agente IDQL state-based |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica: política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch `policy.pt`; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`policy.pt`) + `stats.json` (normalizadores) |
| Tarea | `sim-square-broad` |
| Ronda de modelo | R2 |
| Brazo / celda de campaña | `auto-iql-success-bc-n32` / `square_broad_r2_auto_iql_success_bc_n32` |
| Semillas | 1, 2, 3, 4, 5 (una carpeta por semilla) |
| Paso de entrenamiento | 250001 |
| Tamano del repositorio | 1,4 GB |
| Pipeline | robotics |

## Arquitectura y entrenamiento

El agente es un IDQL: un actor de difusión que modela la distribución de acciones condicionada al estado, entrenado con un crítico escalar de Implicit Q-Learning (IQL). En IDQL el crítico estima valores Q y el actor de difusión se reweightea implícitamente por esos valores, lo que permite aprender de datos offline sin exploración online. La política opera sobre observaciones de estado (no sobre píxeles), de ahí la denominación "state-based".

El entrenamiento se realizó sobre tres conjuntos de datos de la campaña `sim-square-broad`: `c00-teleop-baseline` (demostraciones de teleoperación), `c01-auto-iql-n32-policy-rollouts` (rollouts de una política IQL automática) y `c02-auto-iql-success-bc-n32-policy-rollouts` (rollouts filtrados por éxito y usados para behavior cloning). El brazo `auto-iql-success-bc-n32` indica que la receta combina datos automáticos filtrados por éxito con BC sobre ellos, con n=32. Se publican cinco semillas independientes entrenadas hasta el paso 250001, lo que permite medir varianza entre ejecuciones. Los ficheros `stats.json` contienen los normalizadores de observaciones y acciones necesarios para la inferencia. No se documentan en la información disponible el número de tokens, la composición exacta del dataset ni detalles de hiperparámetros más allá de lo indicado.

## Capacidades

- Control robótico continuo en simulación para la tarea `sim-square-broad` (manipulación de una pieza cuadrada con variabilidad amplia de condiciones iniciales).
- Política state-based: consume observaciones de estado del entorno y produce acciones; no procesa imágenes ni texto.
- Aprendizaje offline: no requiere interacción online con el entorno durante el entrenamiento.
- Evaluación reproducible: cinco semillas con checkpoints separados y resultados por rollout en el dataset de evaluación.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingües ni modos de razonamiento; no dispone de visión, audio ni generación de texto.

## Casos de uso

- Investigación en offline RL: usar los cinco checkpoints como línea base reproducible para comparar recetas (teleop, rollouts automáticos, filtrado por éxito, BC) en la tarea `sim-square-broad`, aprovechando la evaluación sobre rejilla held-out de estados iniciales.
- Benchmarking de algoritmos de imitación y RL offline: servir como referencia IDQL frente a métodos como BC puro, TD3+BC o IQL sin actor de difusión en el mismo entorno y con los mismos datos.
- Estudio de varianza entre semillas: los cinco seeds permiten cuantificar la estabilidad del entrenamiento (éxitos entre 15096 y 16059 sobre 30000 rollouts) antes de fijar una receta en producción.
- Generación de datos sintéticos de política: desplegar la política en el simulador para generar rollouts etiquetados por éxito que alimenten la siguiente ronda de entrenamiento (como en `c03-auto-iql-success-bc-n32-policy-rollouts`).
- Análisis de sensibilidad a condiciones iniciales: la evaluación sobre una rejilla amplia de estados iniciales permite estudiar en qué regiones del espacio de estados falla la política.
- Prototipado de pipelines de evaluación robótica: integrar el checkpoint y los normalizadores `stats.json` en un bucle de simulación para medir tasas de éxito por episodio antes de transferir la receta a otros entornos.
- Referencia para transferencia sim-to-real (exploratoria): la política state-based puede servir como punto de partida para estudiar la brecha simulación-realidad, aunque no se documenta validación en hardware real.

## Benchmarks y rendimiento

Evaluación sobre rejilla de estados iniciales held-out (`sim-square-broad-r00-r03-eval`), 30000 rollouts por semilla:

| Semilla | N (estados iniciales) | Éxitos / rollouts | Tasa de éxito |
|---|---|---|---|
| seed-1 | 32 | 15771 / 30000 | 52,57 % |
| seed-2 | 32 | 15896 / 30000 | 52,99 % |
| seed-3 | 32 | 15446 / 30000 | 51,49 % |
| seed-4 | 32 | 16059 / 30000 | 53,53 % |
| seed-5 | 32 | 15096 / 30000 | 50,32 % |

La tasa de éxito media ronda el 52 %, con una dispersión entre semillas de aproximadamente 3,2 puntos porcentuales (mínimo 50,32 %, máximo 53,53 %). No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio completo ocupa 1,4 GB (cinco checkpoints más normalizadores), por lo que un único checkpoint es previsiblemente de unos cientos de MB, pero no se detalla.
- GPU recomendadas: no disponible. Al ser una política state-based de pequeño tamaño, es razonable esperar que quepa en GPU consumer (RTX 3090/4090) e incluso en CPU para inferencia, pero no hay datos confirmados.
- Cabe en GPU consumer: no confirmado; no se especifican requisitos.
- Opciones de despliegue: carga directa del checkpoint PyTorch (`policy.pt`) junto con `stats.json` en un entorno de simulación; no se documentan servidores de inferencia (vLLM, TGI, Ollama, llama.cpp no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencias conceptuales de la misma categoría (agentes offline RL state-based para manipulación), cabría comparar con políticas BC puras, IQL sin actor de difusión o TD3+BC, pero no hay resultados publicados en esta ficha para establecer una comparación numérica. No disponible.

## Limitaciones y advertencias

- Ámbito muy restringido: la política está entrenada exclusivamente para la tarea `sim-square-broad` en simulación; no es transferible sin reentrenamiento a otras tareas ni a entornos reales.
- Tasa de éxito moderada: alrededor del 52 % de los rollouts tienen éxito, lo que implica que casi la mitad de los episodios fallan; no es adecuada para despliegue sin supervisión en producción.
- Sesgos de los datos: el rendimiento depende de la composición de los datasets de la campaña (teleoperación base y rollouts automáticos filtrados por éxito); sesgos en la distribución de estados iniciales o en las demostraciones se trasladan a la política.
- Riesgo de sobreajuste a la rejilla de evaluación: los resultados provienen de una rejilla concreta de estados iniciales held-out (32 estados, 30000 rollouts); el rendimiento fuera de esa distribución no está caracterizado.
- Seguridad de carga: los ficheros `.pt` son pickles de PyTorch; la propia model card advierte de cargarlos solo en entornos de confianza.
- Licencia MIT: permite uso comercial y modificación, pero no se ofrece garantía alguna; el autor no documenta soporte ni mantenimiento.
- Ausencia de documentación de hiperparámetros y arquitectura detallada en la model card: los run configs están en el repositorio de código de Mulligan, no en el repo de Hugging Face.
- No aplica a tareas de lenguaje, visión, audio ni agentes conversacionales; no debe evaluarse con benchmarks de LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r02-auto-iql-success-bc-n32-idql
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset de entrenamiento (teleop baseline): https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline
- Dataset de entrenamiento (rollouts IQL): https://huggingface.co/datasets/mulligan/sim-square-broad-c01-auto-iql-n32-policy-rollouts
- Dataset de entrenamiento (rollouts con éxito + BC): https://huggingface.co/datasets/mulligan/sim-square-broad-c02-auto-iql-success-bc-n32-policy-rollouts
- Dataset referenciado (rollouts ronda siguiente): https://huggingface.co/datasets/mulligan/sim-square-broad-c03-auto-iql-success-bc-n32-policy-rollouts
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
