# mulligan/sim-square-broad-r01-mulligan-idql

## Resumen

`sim-square-broad-r01-mulligan-idql` es un agente de control robótico basado en IDQL (Implicit Q-Learning con actor de difusión) desarrollado por el proyecto Mulligan, una iniciativa de investigación en aprendizaje por refuerzo offline para robótica. El modelo resuelve la tarea `sim-square-broad`, un entorno de simulación de manipulación, y se distribuye como una colección de cinco checkpoints de PyTorch (uno por semilla) junto con ficheros de normalización `stats.json`.

Técnicamente, se trata de un agente *state-based*: consume el estado del entorno, no observaciones visuales ni de lenguaje, y produce acciones de control. El actor es una política de difusión y el crítico es un IQL escalar, una combinación habitual en RL offline porque permite entrenar con datos heterogéneos (teleoperación, DAgger y rollouts de políticas) sin necesidad de interacción online.

Su relevancia es metodológica más que de producto: forma parte de una campaña reproducible con semillas fijas, configuraciones de ejecución versionadas y evaluaciones sobre una rejilla de estados iniciales *held-out* de 30.000 episodios por semilla, lo que facilita comparar variantes de algoritmos y recetas de datos dentro del mismo banco de pruebas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusión (diffusion policy) con crítico IQL escalar, agente de RL offline basado en estado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre observaciones de estado del entorno) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`) más `stats.json` con normalizadores; tamaño del repo 1,4 GB |

## Arquitectura y entrenamiento

El agente combina un actor de difusión, que modela la distribución de acciones mediante un proceso generativo de difusión, con un crítico IQL escalar que estima el valor de las acciones sin requerir consultas al entorno. Esta formulación (IDQL) está pensada para RL offline: el crítico se entrena con expectativas de Q-learning implícitas y el actor se ajusta por *weighted regression* hacia acciones de alto valor. El checkpoint se acompaña de normalizadores de estado y acción en `stats.json`.

El entrenamiento se realizó hasta el paso 250.001 y utilizó tres conjuntos de datos: `sim-square-broad-c00-teleop-sobol` (teleoperación), `sim-square-broad-c01-dagger-mulligan` (datos DAgger) y `sim-square-broad-c01-sobol-policy-rollouts` (rollouts de políticas). La celda de campaña es `square_broad_r1_mulligan_with_cf_human_only`, y cada semilla (1 a 5) tiene su propia configuración de ejecución versionada en el repositorio de código de Mulligan. No se detalla el número total de transiciones, la composición exacta del dataset ni si hubo etapas de ajuste adicionales.

## Capacidades

- Control robótico basado en estado para la tarea `sim-square-broad` en simulación.
- Política de difusión capaz de representar distribuciones multimodales de acciones, útil en datos de teleoperación con múltiples estrategias válidas.
- Aprendizaje por refuerzo offline: no requiere interacción con el entorno durante el entrenamiento.
- Evaluación reproducible mediante cinco semillas y una rejilla fija de estados iniciales.
- No dispone de capacidades de lenguaje, visión, tool calling, agentes conversacionales ni razonamiento multi-paso.

## Casos de uso

- **Investigación en RL offline**: el modelo sirve como referencia reproducible para comparar algoritmos (IDQL frente a IQL, TD3+BC, etc.) sobre la misma tarea y los mismos datos, gracias a las cinco semillas y a las configuraciones versionadas.
- **Punto de partida para *fine-tuning* en simulación**: los checkpoints `seed-1` a `seed-5` permiten continuar el entrenamiento con nuevos datos DAgger o teleoperación y medir la mejora sobre la rejilla de evaluación de 30.000 episodios.
- **Generación de datos sintéticos**: al ser una política entrenada, puede desplegarse en el simulador para producir rollouts etiquetados que alimenten iteraciones posteriores de DAgger o de RL offline.
- **Estudio de sensibilidad a la semilla**: con cinco semillas y resultados por semilla, es adecuado para analizar la varianza entre inicializaciones y estimar intervalos de confianza en el rendimiento.
- **Validación de pipelines de entrenamiento**: el par `policy.pt` + `stats.json` y las configuraciones de ejecución permiten reproducir el entrenamiento completo en el repositorio de Mulligan, útil para auditar recetas de RL offline.
- **Benchmark interno de infraestructura de simulación**: la evaluación sobre 30.000 estados iniciales por semilla es una carga de trabajo realista para medir rendimiento de simuladores y de servicios de inferencia de políticas.

## Benchmarks y rendimiento

Resultados de evaluación sobre la rejilla de estados iniciales *held-out* del conjunto `sim-square-broad-r00-r03-eval` (30.000 episodios por semilla):

| Semilla | Episodios | Éxitos | Tasa de éxito |
|---|---|---|---|
| seed-1 | 30.000 | 21.595 | 71,98 % |
| seed-2 | 30.000 | 22.732 | 75,77 % |
| seed-3 | 30.000 | 21.570 | 71,90 % |
| seed-4 | 30.000 | 21.580 | 71,93 % |
| seed-5 | 30.000 | 21.785 | 72,62 % |

La media aproximada es del 72,8 %, con una dispersión de unos cuatro puntos porcentuales entre semillas. No se han publicado resultados de benchmarks adicionales ni comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible. El repositorio completo ocupa 1,4 GB e incluye cinco checkpoints más normalizadores; cada `policy.pt` individual es presumiblemente de menor tamaño, pero no se especifica.
- **GPU recomendadas**: no disponible. Al ser un agente de RL con actor de difusión, la inferencia es ligera en comparación con modelos de lenguaje; una GPU consumer moderna debería ser suficiente, aunque no hay datos publicados.
- **GPU consumer**: probablemente viable, sin datos confirmados.
- **Opciones de despliegue**: carga directa como checkpoint de PyTorch (`policy.pt`) en un entorno de confianza; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia conceptual, IDQL se sitúa en la familia de métodos de RL offline basados en estado (IQL, TD3+BC, CQL), pero no se ofrecen datos de rendimiento de esos métodos sobre esta misma tarea.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sim-square-broad-r01-mulligan-idql | no disponible | no aplica | ~72,8 % de éxito medio en 5 semillas | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo específico de una única tarea (`sim-square-broad`) y de un único entorno simulado; no es transferible sin reentrenamiento.
- Agente *state-based*: no procesa imágenes, lenguaje ni observaciones parciales; requiere acceso al vector de estado del simulador.
- Los ficheros `.pt` son *pickles* de PyTorch y deben cargarse únicamente en entornos de confianza, tal como advierte la propia model card.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma porque el modelo no tiene capacidades de lenguaje.
- La licencia MIT permite uso comercial, pero el modelo no está pensado para producción fuera del dominio de simulación descrito.
- No se especifican los hiperparámetros de entrenamiento ni el volumen de datos en la model card; para reproducir el entrenamiento hay que consultar el repositorio de código de Mulligan.
- La varianza entre semillas (aproximadamente 4 puntos porcentuales) debe tenerse en cuenta al comparar resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r01-mulligan-idql
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol
- Dataset DAgger: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-mulligan
- Dataset de rollouts: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-sobol-policy-rollouts
