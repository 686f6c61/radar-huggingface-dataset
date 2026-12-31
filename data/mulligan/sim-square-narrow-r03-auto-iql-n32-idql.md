# mulligan/sim-square-narrow-r03-auto-iql-n32-idql

## Resumen

`sim-square-narrow-r03-auto-iql-n32-idql` es un agente de aprendizaje por refuerzo offline para robótica, publicado por el proyecto Mulligan (arXiv:2610.05882). Implementa IDQL (Implicit Diffusion Q-Learning): un actor de difusión combinado con un crítico escalar IQL, entrenado sobre datos de demostración por teleoperación y rollouts de políticas previas para la tarea de manipulación simulada `sim-square-narrow`.

No es un modelo de lenguaje: es un checkpoint de política (`policy.pt`, PyTorch) acompañado de normalizadores (`stats.json`), orientado a control robótico basado en estado (no en imagen). Se publica con cinco semillas independientes (seed-1 a seed-5) entrenadas hasta el paso 150001, dentro de la campaña `square_narrow_r3_auto_iql_n32` (ronda R3, brazo `auto-iql-n32`).

Su relevancia es metodológica: forma parte de un esfuerzo reproducible de RL offline con evaluaciones estandarizadas en una rejilla de estados iniciales held-out y resultados publicados por rollout, lo que permite comparar variantes de algoritmo y rondas de datos dentro del mismo entorno simulado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusión (diffusion policy) con crítico escalar IQL; agente IDQL basado en estado |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de secuencia) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en coma flotante) |
| Idiomas soportados | no disponible (no aplica; modelo de robótica) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`, pickle de PyTorch) + `stats.json` con normalizadores |

## Arquitectura y entrenamiento

El agente sigue el esquema IDQL: un actor parametrizado como modelo de difusión que genera acciones a partir del estado observado, y un crítico escalar entrenado con IQL (Implicit Q-Learning) que permite evaluar acciones sin consultar acciones fuera de la distribución del dataset. La política resultante se extrae seleccionando acciones de la distribución generada por el actor según el valor estimado por el crítico.

El entrenamiento es offline y se apoya en cuatro datasets: una línea base de teleoperación (`sim-square-narrow-c00-teleop-baseline`) y tres conjuntos de rollouts de políticas automáticas (`c01`, `c02`, `c03`, todos con prefijo `auto-iql-n32-policy-rollouts`). Se entrenaron cinco semillas hasta el paso 150001. No se dispone de información sobre número de tokens, composición exacta del dataset, hiperparámetros de difusión ni detalles del crítico más allá de lo indicado en la model card.

## Capacidades

- Control robótico basado en estado para la tarea simulada `sim-square-narrow` (manipulación de precisión en un entorno estrecho).
- Generación de acciones mediante política de difusión condicionada al estado.
- Evaluación de calidad de acción mediante crítico escalar IQL (útil para selección de acciones y filtrado).
- Entrenamiento offline a partir de datos mixtos (teleoperación + rollouts de políticas).
- Reproducibilidad por semilla: cinco checkpoints independientes con configuraciones de ejecución publicadas.
- No soporta tool calling, agentes multi-paso, visión, audio ni capacidades multilingües.

## Casos de uso

- Investigación en RL offline: usar el checkpoint como línea base reproducible para comparar algoritmos (IQL, IDQL, variantes de difusión) en la tarea `sim-square-narrow` con la misma rejilla de evaluación held-out.
- Evaluación comparativa en Policy Arena: someter las cinco semillas a la rejilla de estados iniciales y contrastar tasas de éxito con otras rondas (R0-R3) y brazos de la campaña.
- Estudio de estabilidad entre semillas: las cinco semillas permiten medir varianza de rendimiento (éxitos entre 6235/8000 y 6563/8000) y detectar sensibilidad a la inicialización.
- Generación de datos sintéticos: ejecutar la política en simulación para producir rollouts etiquetados que alimenten rondas posteriores de entrenamiento (como los datasets `c01`-`c03`).
- Análisis de selección de acciones con crítico: inspeccionar cómo el crítico IQL filtra muestras del actor de difusión y su impacto en la tasa de éxito.
- Integración en pipelines de simulación: cargar `policy.pt` y `stats.json` en un bucle de control en PyTorch para experimentos de manipulación en entornos estrechos.
- Docencia y reproducción: usar las configuraciones de ejecución del repositorio Mulligan para reentrenar cada checkpoint y verificar resultados.

## Benchmarks y rendimiento

Evaluación en rejilla de estados iniciales held-out (`sim-square-narrow-r00-r03-eval`), N=32 por semilla, 8000 rollouts por semilla:

| Semilla | N | Éxitos | Tasa de éxito |
|---|---|---|---|
| seed-1 | 32 | 6272/8000 | 78,4 % |
| seed-2 | 32 | 6350/8000 | 79,4 % |
| seed-3 | 32 | 6563/8000 | 82,0 % |
| seed-4 | 32 | 6425/8000 | 80,3 % |
| seed-5 | 32 | 6235/8000 | 77,9 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; no aplican a un modelo de robótica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 1,4 GB e incluye cinco checkpoints y normalizadores, pero no se detalla el tamaño por checkpoint.
- GPU recomendadas: no disponible; al ser una política de difusión basada en estado, es previsible que funcione en GPU consumer, aunque no hay datos publicados que lo confirmen.
- Cabe en GPU consumer: no confirmado en la información disponible.
- Opciones de despliegue: carga directa en PyTorch (`policy.pt` + `stats.json`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sim-square-narrow-r03-auto-iql-n32-idql | IDQL (difusión + crítico IQL) | no disponible | no aplica | 77,9-82,0 % éxito (5 semillas) | MIT | Hugging Face |
| Otras rondas/brazos de Mulligan (p. ej. R0-R2, otros brazos `auto-iql-*`) | Agentes RL offline en la misma campaña | no disponible | no aplica | no disponible en esta ficha | MIT (según proyecto) | Hugging Face (organización `mulligan`) |
| Algoritmos RL offline clásicos (IQL, CQL, TD3+BC) | Políticas RL offline | no disponible | no aplica | no disponible | variable | repositorios académicos |

No se dispone de comparativas numéricas con alternativas externas en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico de una única tarea (`sim-square-narrow`) y de un único entorno simulado; no generaliza a otras tareas sin reentrenamiento.
- Política basada en estado: no procesa imágenes ni texto; no es un modelo de lenguaje ni multimodal.
- Los checkpoints `.pt` son pickles de PyTorch: deben cargarse solo en entornos de confianza (advertencia explícita de la model card).
- Variabilidad entre semillas de aproximadamente 4 puntos porcentuales en tasa de éxito; conviene reportar media y dispersión, no una sola semilla.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma porque no aplican a un agente de control.
- Licencia MIT: permite uso comercial, pero el proyecto no ofrece garantías sobre robustez en entornos reales; los resultados son en simulación.
- No se dispone de información sobre latencia, requisitos de hardware ni detalles de hiperparámetros en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r03-auto-iql-n32-idql
- Paper: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización de datasets: https://huggingface.co/mulligan
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Dataset teleoperación: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Dataset rollouts c01: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-auto-iql-n32-policy-rollouts
- Dataset rollouts c02: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-auto-iql-n32-policy-rollouts
- Dataset rollouts c03: https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-auto-iql-n32-policy-rollouts
