# mulligan/sim-square-narrow-r02-auto-plain-il-n1-idql

## Resumen

`mulligan/sim-square-narrow-r02-auto-plain-il-n1-idql` es un agente de control robótico basado en estado (state-based) entrenado con el algoritmo IDQL (Implicit Diffusion Q-Learning) dentro del proyecto Mulligan. Lo publica el usuario `mulligan` en Hugging Face como parte de una campaña reproducible de experimentos sobre la tarea simulada `sim-square-narrow`, en la que un manipulador debe resolver una tarea de encaje tipo "square peg in a round hole" en un entorno estrecho. No es un modelo de lenguaje: es una política (policy) que mapea observaciones del estado del robot a acciones continuas.

El modelo corresponde a la ronda R2 y al brazo experimental `auto-plain-il-n1`, dentro de la celda de campaña `iterative-IL comparator`. Se distribuye como cinco checkpoints independientes (uno por semilla, `seed-1` a `seed-5`), cada uno con un checkpoint PyTorch (`policy.pt`) y ficheros `stats.json` con los normalizadores de observaciones y acciones. El repositorio ocupa 1,4 GB y está bajo licencia MIT.

Su relevancia radica en que forma parte de un conjunto de experimentos abiertos y reproducibles (con código, configuraciones de ejecución, datasets de rollouts y evaluaciones públicas en el Policy Arena) que permiten comparar métodos de imitación iterativa frente a alternativas de aprendizaje por refuerzo offline en tareas de manipulación simulada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusión (diffusion policy) con crítico escalar IQL (IDQL, Implicit Diffusion Q-Learning) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política basada en estado, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch `policy.pt`; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (modelo de robótica, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`, pickle de PyTorch) + `stats.json` (normalizadores) |

## Arquitectura y entrenamiento

El agente implementa IDQL: un actor de difusión que genera acciones continuas mediante un proceso de denoising y un crítico escalar entrenado con IQL (Implicit Q-Learning) que permite filtrar o ponderar las acciones de la política durante el entrenamiento y la inferencia. La política opera sobre observaciones de estado del entorno simulado `sim-square-narrow`, no sobre píxeles ni texto.

El entrenamiento se realizó hasta el paso 150001 sobre tres datasets concatenados: `sim-square-narrow-c00-teleop-baseline` (demostraciones de teleoperación), `sim-square-narrow-c01-auto-bc-n1-shared-policy-rollouts` (rollouts de una política BC compartida) y `sim-square-narrow-c02-auto-plain-il-n1-policy-rollouts` (rollouts de la política de imitación iterativa). El brazo `auto-plain-il-n1` corresponde a un comparador de imitación iterativa sin mecanismos adicionales. Se entrenaron cinco semillas independientes (1 a 5), cada una con su propia configuración de ejecución referenciada en el repositorio de código (`release/run-configs/`). No se dispone de información sobre el número exacto de tokens, episodios o transiciones utilizadas, ni sobre el uso de RLHF/DPO (no aplica).

## Capacidades

- Generación de acciones continuas para control robótico en el entorno simulado `sim-square-narrow` a partir del estado de la observación.
- Política de difusión con muestreo por denoising condicionado al estado.
- Filtrado de acciones mediante crítico escalar IQL (selección de acciones de mayor valor implícito).
- Evaluación reproducible en rejilla de estados iniciales held-out (8000 episodios por semilla en el dataset de evaluación `sim-square-narrow-r00-r03-eval`).
- No soporta tool calling, function calling, agentes multi-paso, razonamiento textual ni capacidades multilingües: es un modelo puramente de control.
- No dispone de modo "thinking", visión ni audio.

## Casos de uso

- Evaluación comparativa de métodos de imitación iterativa: el modelo sirve como brazo comparador (`iterative-IL comparator`) frente a otros métodos de la campaña Mulligan, permitiendo medir tasas de éxito en la tarea `sim-square-narrow` con cinco semillas y 8000 episodios por semilla.
- Investigación en aprendizaje por refuerzo offline: el crítico IQL y el actor de difusión permiten estudiar el efecto del filtrado de acciones en políticas entrenadas con datos mixtos (teleoperación + rollouts automáticos).
- Reproducción de experimentos: con `release.json` (hashes SHA-256), los ficheros `stats.json` y las configuraciones del repositorio, se puede retrainar cada checkpoint y verificar la reproducibilidad de los resultados.
- Desarrollo de políticas de manipulación en simulación: el agente puede integrarse en pipelines de simulación tipo MuJoCo/Robosuite para la tarea de encaje en espacio estrecho, como punto de partida para fine-tuning en tareas relacionadas.
- Benchmarking de algoritmos de imitación: al publicar resultados por semilla y por episodio en el dataset de evaluación, permite calcular intervalos de confianza y comparar varianza entre semillas.
- Análisis de robustez entre semillas: los cinco checkpoints permiten estudiar la sensibilidad del entrenamiento a la inicialización y la estabilidad del algoritmo IDQL en tareas con espacio de acción continuo.

## Benchmarks y rendimiento

Resultados de evaluación publicados en la model card (rejilla de estados iniciales held-out, 8000 episodios por semilla):

| Semilla | Dataset de evaluación | Episodios | Éxitos | Tasa de éxito |
|---|---|---|---|---|
| seed-1 | sim-square-narrow-r00-r03-eval | 8000 | 5224 | 65,30 % |
| seed-2 | sim-square-narrow-r00-r03-eval | 8000 | 5193 | 64,91 % |
| seed-3 | sim-square-narrow-r00-r03-eval | 8000 | 5014 | 62,68 % |
| seed-4 | sim-square-narrow-r00-r03-eval | 8000 | 5195 | 64,94 % |
| seed-5 | sim-square-narrow-r00-r03-eval | 8000 | 5222 | 65,28 % |

La tasa media aproximada es del 64,6 % con una dispersión entre semillas de unos 2,6 puntos porcentuales. No se han publicado en la información disponible resultados de benchmarks frente a otros métodos de la campaña (por ejemplo, otros brazos o algoritmos de RL offline).

## Requisitos de hardware

- Al tratarse de una política de difusión basada en estado (no un LLM), el tamaño del modelo es pequeño en comparación con modelos de lenguaje; el repositorio completo ocupa 1,4 GB, pero cada checkpoint `policy.pt` individual es sustancialmente menor.
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repositorio y la naturaleza de la política (actor de difusión + crítico escalar), es esperable que quepa en cualquier GPU consumer, aunque no se publican cifras exactas.
- GPU recomendadas: no disponible; cualquier GPU con soporte PyTorch (incluidas RTX 3060/4090) debería ser suficiente para inferencia, y probablemente también para entrenamiento dado el tamaño del modelo.
- Opciones de despliegue: carga directa con PyTorch (`torch.load` de `policy.pt`, teniendo en cuenta que son pickles y deben cargarse solo en entornos de confianza). No se publican integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo pertenece a una campaña interna del proyecto Mulligan y no se han incluido en la información resultados de otros brazos o algoritmos de la misma tarea (`sim-square-narrow`) para establecer una comparativa cuantitativa.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sim-square-narrow-r02-auto-plain-il-n1-idql | no disponible | no aplica | 64,6 % éxito medio (5 semillas, 8000 episodios/semilla) | MIT | Hugging Face |
| Otros brazos de la campaña Mulligan | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo específico para una única tarea simulada (`sim-square-narrow`) y un único entorno; no generaliza a otras tareas sin reentrenamiento o fine-tuning.
- No es un modelo de lenguaje: no procesa texto, no tiene capacidades multilingües ni de razonamiento simbólico.
- Los checkpoints son pickles de PyTorch (`policy.pt`); la propia model card advierte de cargarlos solo en entornos de confianza por riesgo de ejecución de código arbitrario.
- El rendimiento depende de los normalizadores `stats.json`; usar el checkpoint sin los normalizadores correspondientes produciría acciones incorrectas.
- La tasa de éxito media (~64,6 %) implica que aproximadamente un tercio de los episodios falla; no es adecuado para despliegue en producción física sin validación adicional.
- La varianza entre semillas (62,68 %–65,30 %) indica cierta sensibilidad a la inicialización.
- No se publican datos sobre sesgos, alucinaciones (no aplica en el sentido lingüístico) ni restricciones de uso comercial más allá de la licencia MIT, que permite uso comercial con atribución.
- No se dispone de información sobre el número de parámetros, la arquitectura exacta de la red de difusión ni los hiperparámetros de entrenamiento en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r02-auto-plain-il-n1-idql
- Proyecto Mulligan: https://mulligan.page
- Paper (arXiv:2610.05882): https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset de entrenamiento (teleoperación): https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Dataset de entrenamiento (rollouts BC): https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-auto-bc-n1-shared-policy-rollouts
- Dataset de entrenamiento (rollouts IL): https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-auto-plain-il-n1-policy-rollouts
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Dataset referenciado (rollouts c03): https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-auto-plain-il-n1-policy-rollouts
