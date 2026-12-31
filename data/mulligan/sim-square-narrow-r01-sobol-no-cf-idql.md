# mulligan/sim-square-narrow-r01-sobol-no-cf-idql

## Resumen

`sim-square-narrow-r01-sobol-no-cf-idql` es un agente de aprendizaje por refuerzo offline para robótica, publicado por el usuario `mulligan` como parte del proyecto Mulligan (arXiv:2610.05882). No es un modelo de lenguaje: es un checkpoint de política (actor de difusión con crítico IQL escalar) entrenado para la tarea de manipulación simulada `sim-square-narrow`, en su ronda R1 y brazo experimental `sobol-no-cf`.

El repositorio contiene cinco checkpoints, uno por semilla (seed 1 a 5), todos en el paso de entrenamiento 150001, junto con ficheros `stats.json` de normalización. El pipeline declarado en Hugging Face es `robotics` y el tamaño total del repo es de 1,4 GB. Su interés radica en que documenta una configuración reproducible (IDQL sobre datos de teleoperación y DAgger con muestreo Sobol) dentro de una campaña comparativa más amplia evaluada en el Policy Arena del proyecto.

Al tratarse de un artefacto de investigación muy específico, con 0 descargas y 0 likes en el momento de la consulta, la información disponible se limita a la model card y a los metadatos del repositorio; no hay datos de benchmarks publicados en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusión con crítico IQL escalar (IDQL, Implicit Q-Learning con actor de difusión); política basada en estado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política estado-acción, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch `policy.pt`) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`, pickle de PyTorch) y `stats.json` (normalizadores) |

## Arquitectura y entrenamiento

El modelo implementa un agente IDQL (*Implicit Q-Learning with Diffusion Policy*): un actor de difusión que modela la distribución de acciones y un crítico Q escalar entrenado con IQL, lo que permite aprender políticas a partir de datos offline sin necesidad de interacción online explícita. La política es *state-based*, es decir, toma el estado del entorno como entrada en lugar de observaciones visuales o de lenguaje.

El entrenamiento se realizó sobre tres conjuntos de datos publicados en la organización `mulligan`: `sim-square-narrow-c00-teleop-sobol` (demostraciones de teleoperación), `sim-square-narrow-c01-dagger-sobol-no-cf` (datos de DAgger) y `sim-square-narrow-c01-sobol-policy-rollouts` (rollouts de política). El brazo experimental es `sobol-no-cf`, dentro de la celda de campaña `square_narrow_r1_sobol_no_cf_human_only`. Se entrenaron cinco semillas independientes hasta el paso 150001. No se dispone de información sobre el número de tokens, composición exacta del dataset ni detalles de hiperparámetros en la información proporcionada.

## Capacidades

- Control robótico de manipulación en simulación para la tarea `sim-square-narrow` (política estado-acción).
- Aprendizaje offline por refuerzo (IDQL): genera acciones a partir de estados sin necesidad de entorno interactivo durante el entrenamiento.
- Reproducibilidad: cinco semillas entrenadas con configuraciones de ejecución referenciadas en el repositorio de código.
- No soporta generación de texto, razonamiento, código, visión ni tool calling: no es un modelo de lenguaje.
- No dispone de capacidades multilingües ni de modo de razonamiento extendido.

## Casos de uso

- Investigación en RL offline: servir como línea base reproducible de IDQL sobre la tarea `sim-square-narrow` para comparar variantes de muestreo (Sobol frente a otras estrategias) y de recogida de datos (teleoperación frente a DAgger).
- Evaluación comparativa en el Policy Arena: los checkpoints están referenciados por el dataset `sim-square-narrow-r00-r03-eval`, lo que permite medir el rendimiento de las cinco semillas en un entorno estandarizado.
- Reproducción de experimentos: las configuraciones de ejecución (`release/run-configs/...`) permiten reentrenar cada checkpoint desde cero con las recetas del repositorio de código.
- Estudio de robustez entre semillas: al incluir cinco semillas con el mismo paso de entrenamiento, se puede analizar la varianza de la política en la tarea.
- Desarrollo de pipelines de robótica simulada: integrar la política como componente de control en un bucle de simulación para tareas de encaje o manipulación de precisión (`square-narrow`).
- Análisis de métodos de imitación y refuerzo: comparar IDQL con otras políticas (por ejemplo, BC o IQL puro) usando los mismos datos de teleoperación y DAgger.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repo es de 1,4 GB para cinco checkpoints más normalizadores, por lo que cada checkpoint individual es sustancialmente menor, pero no se especifica el número de parámetros.
- GPU recomendadas: no disponible; al ser una política estado-acción de pequeño tamaño relativo, es probable que quepa en GPU de consumo, pero no hay datos confirmados en la información proporcionada.
- Cabe en consumer GPU: no disponible (no confirmado).
- Opciones de despliegue: carga directa con PyTorch (`policy.pt` + `stats.json`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (agentes IDQL para la tarea `sim-square-narrow`).

## Limitaciones y advertencias

- Es un artefacto de investigación altamente específico: solo aplica a la tarea `sim-square-narrow` en simulación, no a robótica real ni a otras tareas sin reentrenamiento.
- Los ficheros `.pt` son pickles de PyTorch; deben cargarse únicamente en entornos de confianza, según advierte la propia model card.
- No es un modelo de lenguaje: no tiene capacidades de texto, visión, tool calling ni multilingüismo.
- Riesgo de alucinación: no aplica en el sentido habitual, pero la política puede producir acciones fuera de distribución si el estado de entrada se aleja de la distribución de entrenamiento.
- Sesgos conocidos: no disponible; no se documentan sesgos específicos en la información proporcionada.
- Restricciones de licencia: MIT, permite uso comercial y modificación con atribución; no obstante, el uso práctico está limitado por la naturaleza del artefacto.
- Caveat para producción: con 0 descargas y 0 likes, no hay evidencia de validación externa ni de uso en producción; el proyecto se encuentra en fase de campaña experimental (ronda R1).
- No se dispone de información sobre el rendimiento numérico de las cinco semillas en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r01-sobol-no-cf-idql
- Proyecto Mulligan: https://mulligan.page
- Paper: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-sobol
- Dataset de DAgger: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-sobol-no-cf
- Dataset de rollouts: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-sobol-policy-rollouts
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
