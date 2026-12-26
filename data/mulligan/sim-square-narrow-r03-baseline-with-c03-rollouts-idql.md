# mulligan/sim-square-narrow-r03-baseline-with-c03-rollouts-idql

## Resumen

`sim-square-narrow-r03-baseline-with-c03-rollouts-idql` es un agente de aprendizaje por refuerzo offline para robótica, publicado por el usuario mulligan dentro del proyecto Mulligan (arXiv:2610.05882). No es un modelo de lenguaje: es una política de control entrenada con el algoritmo IDQL (Implicit Diffusion Q-Learning), que combina un actor de difusión con un crítico escalar IQL. La tarea objetivo es `sim-square-narrow`, un entorno de simulación de manipulación, y el artefacto corresponde a la ronda de modelos R3, brazo `baseline-with-c03-rollouts`.

El repositorio contiene cinco checkpoints (semillas 1 a 5), cada uno con `policy.pt` (checkpoint de PyTorch) y `stats.json` (normalizadores), entrenados hasta el paso 150001. El tamaño total del repo es de 1,4 GB. La política opera sobre estados (state-based), no sobre imágenes, por lo que no incorpora un componente de visión.

Su relevancia es metodológica: sirve como línea base reproducible para evaluar recetas de entrenamiento con rollouts de política y datos DAgger acumulados por campaña, y permite comparar el rendimiento de IDQL frente a otras variantes en el banco de evaluación Policy Arena. El modelo declara resultados de éxito en una rejilla de estados iniciales reservada, con tasas entre el 92,2 % y el 95,1 % según la semilla.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Actor de difusión con crítico escalar IQL (IDQL); política basada en estado |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (no aplica: política de control, no modelo de lenguaje) |
| Tipos de cuantización | no disponible (checkpoints PyTorch en precisión de entrenamiento, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`) y normalizadores en `stats.json`; metadatos de integridad en `release.json` (SHA-256) |

## Arquitectura y entrenamiento

La política es un agente IDQL: un actor generativo de difusión que modela la distribución de acciones condicionada al estado, acoplado a un crítico Q escalar entrenado con IQL (Implicit Q-Learning). El crítico puntúa las acciones muestreadas por el actor para seleccionar la de mayor valor, lo que permite aprender de datos offline sin necesidad de interacción online durante el entrenamiento.

El entrenamiento se realizó hasta el paso 150001 con cinco semillas independientes (1 a 5). Los datos proceden de siete conjuntos de la organización mulligan: teleoperación base (`c00-teleop-baseline`) y, para las campañas c01, c02 y c03, rollouts de la política base y datos DAgger de la línea base. La celda de campaña es `square_narrow_r3_baseline_uniform_no_cf_human_only_with_c03_rollouts`, lo que indica muestreo uniforme, ausencia de filtrado de counterfactuals y datos únicamente humanos más rollouts de la campaña c03. Las configuraciones de cada semilla están en `release/run-configs/` del repositorio de código de Mulligan, cuyas recetas permiten reentrenar cada checkpoint.

## Capacidades

- Control robótico en simulación para la tarea `sim-square-narrow`, a partir de observaciones de estado (no de píxeles).
- Generación de acciones mediante muestreo de difusión, con selección de acción guiada por el crítico IQL.
- Aprendizaje offline a partir de datos de teleoperación, rollouts de política y DAgger.
- Reproducibilidad multi-semilla: cinco políticas entrenadas de forma independiente con la misma receta.
- Evaluación estandarizada en una rejilla de estados iniciales reservada, con resultados por rollout publicados en un dataset aparte.
- No dispone de capacidades de generación de texto, visión, tool calling, agentes conversacionales ni multilingüismo.

## Casos de uso

- Línea base reproducible para investigación en RL offline: el checkpoint permite replicar la receta IDQL con datos de campaña y comparar variantes (por ejemplo, con o sin rollouts de c03) bajo la misma evaluación.
- Evaluación comparativa en Policy Arena: los cinco seeds y las métricas por rollout permiten medir varianza entre semillas y contrastar el brazo `baseline-with-c03-rollouts` frente a otros brazos de la ronda R3.
- Estudio del efecto de añadir datos DAgger y rollouts de política: al estarlo el modelo entrenado sobre c00 más c01–c03, sirve para analizar cómo escala la tasa de éxito con datos agregados por campaña.
- Inicialización o destilación para políticas de manipulación en simulación: la política puede actuar como profesor o punto de partida en pipelines de entrenamiento posterior en el mismo entorno.
- Validación de infraestructura de evaluación: los checkpoints y los normalizadores `stats.json` permiten verificar el pipeline de inferencia y normalización de estados antes de lanzar experimentos más costosos.
- Referencia metodológica para RL offline en robótica: el repositorio documenta configuraciones por semilla y recetas de reentrenamiento, útil para docencia o para auditar reproducibilidad de resultados publicados.

## Benchmarks y rendimiento

Evaluación en la rejilla de estados iniciales reservada (`sim-square-narrow-r00-r03-eval`), con 8000 rollouts por semilla:

| Semilla | Rollouts | Éxitos | Tasa de éxito |
|---|---|---|---|
| seed-1 | 8000 | 7448 | 93,10 % |
| seed-2 | 8000 | 7606 | 95,08 % |
| seed-3 | 8000 | 7373 | 92,16 % |
| seed-4 | 8000 | 7558 | 94,48 % |
| seed-5 | 8000 | 7575 | 94,69 % |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K) en la información disponible; no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repo completo ocupa 1,4 GB (cinco checkpoints más normalizadores), por lo que cada checkpoint individual es sustancialmente menor.
- GPU recomendadas: no disponible. Al ser una política basada en estado con actor de difusión, es previsible que quepa en GPU de consumo, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: carga directa como checkpoint PyTorch (`policy.pt`) junto con `stats.json`; el ecosistema de entrenamiento y evaluación es el repositorio de código de Mulligan. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sim-square-narrow-r03-baseline-with-c03-rollouts-idql (este) | IDQL, actor de difusión + crítico IQL | no aplica | 92,16 %–95,08 % de éxito (8000 rollouts por semilla) | MIT | Hugging Face, 5 seeds |
| Otros brazos de la ronda R3 del proyecto Mulligan | variantes de receta sobre la misma tarea | no aplica | no disponible en la información proporcionada | MIT (según el proyecto) | organización mulligan en Hugging Face |
| Políticas base de campañas c01–c03 | líneas base usadas para generar rollouts y DAgger | no aplica | no disponible | no disponible | datasets de mulligan en Hugging Face |

No se dispone de datos comparativos de modelos externos al proyecto en la información proporcionada.

## Limitaciones y advertencias

- Es una política específica de una única tarea (`sim-square-narrow`) y de un único entorno de simulación; no generaliza a otras tareas ni a robótica real sin reentrenamiento.
- Política basada en estado: no procesa imágenes ni entradas sensoriales de alta dimensión; requiere observaciones de estado compatibles con las usadas en entrenamiento.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de acciones fuera de distribución ante estados no vistos.
- La varianza entre semillas es apreciable (92,16 %–95,08 %): conviene evaluar varios seeds antes de extraer conclusiones.
- Los archivos `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza; se recomienda verificar los SHA-256 de `release.json`.
- La licencia MIT permite uso comercial, pero no se documentan garantías de seguridad para despliegue físico; el modelo está pensado para simulación e investigación.
- No hay información sobre sesgos, idiomas ni restricciones adicionales; no aplican al tratarse de un agente de control.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r03-baseline-with-c03-rollouts-idql
- Paper: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Sitio del proyecto: https://mulligan.page
- Evaluaciones (Policy Arena): https://arena.mulligan.page
- Organización de datasets: https://huggingface.co/mulligan
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Rollouts c01: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-baseline-policy-rollouts
- DAgger c01: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-baseline
- Rollouts c02: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-baseline-policy-rollouts
- DAgger c02: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-dagger-baseline
- Rollouts c03: https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-baseline-policy-rollouts
- DAgger c03: https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-dagger-baseline
