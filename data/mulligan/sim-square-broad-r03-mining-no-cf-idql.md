# mulligan/sim-square-broad-r03-mining-no-cf-idql

## Resumen

`sim-square-broad-r03-mining-no-cf-idql` es un agente de control para robótica basado en IDQL (Implicit Diffusion Q-Learning), publicado por el usuario mulligan como parte del proyecto de investigación Mulligan (arXiv:2610.05882). No es un modelo de lenguaje: es un checkpoint de políticas para la tarea de simulación `sim-square-broad`, con un actor de difusión y un crítico IQL escalar, entrenado sobre datos de teleoperación y rollouts de políticas.

El repositorio contiene cinco checkpoints, uno por semilla (seed-1 a seed-5), en el paso de entrenamiento 250001, junto con ficheros `policy.pt` (PyTorch) y `stats.json` con los normalizadores de observaciones y acciones. Cada carpeta de semilla corresponde a una configuración de ejecución distinta del brazo experimental `mulligan-no-cf`.

Su relevancia es metodológica: forma parte de una campaña de evaluación reproducible (Policy Arena) que compara variantes de aprendizaje por imitación y refuerzo offline en entornos robóticos simulados, con datos y configuraciones publicados de forma abierta. El tamaño del repositorio es de 1,4 GB y la licencia es MIT.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusión con crítico IQL escalar (IDQL, aprendizaje por refuerzo offline) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política estado-acción, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en coma flotante, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | mit |
| Formato de pesos | `policy.pt` (pickle de PyTorch) y `stats.json` (normalizadores) |

## Arquitectura y entrenamiento

El modelo implementa un agente IDQL en modalidad basada en estado (*state-based*): un actor de difusión que genera acciones y un crítico IQL escalar que las evalúa, combinados según el esquema IDQL de aprendizaje por refuerzo offline. El entrenamiento se realizó durante 250001 pasos y se publican cinco semillas independientes (1 a 5), cada una con su carpeta y su fichero de configuración de ejecución en el repositorio de código de Mulligan.

Los datos de entrenamiento provienen de siete conjuntos publicados en la organización `mulligan` de Hugging Face: teleoperación inicial en `c00-teleop-sobol`, tres rondas de agregación DAgger sin *counterfactuals* (`c01`, `c02` y `c03` con sufijo `dagger-mulligan-no-cf`) y rollouts de política (`c01-sobol-policy-rollouts`, `c02-mulligan-policy-rollouts` y `c03-mulligan-policy-rollouts`). La celda de campaña es `square_broad_r3_mulligan_no_cf_human_only`, lo que indica que la ronda R3 se entrenó con datos generados por humanos y sin mecanismo de *counterfactuals*. No se detalla en la información disponible el número total de transiciones, la composición exacta del dataset ni si se aplicó RLHF o DPO (no procede en este dominio).

## Capacidades

- Generación de acciones de control continuo para la tarea robótica simulada `sim-square-broad`.
- Política estado-acción: recibe observaciones del entorno y produce acciones, no texto.
- Aprendizaje por refuerzo offline con actor de difusión y crítico IQL para seleccionar acciones de alta calidad dentro de la distribución de datos.
- Evaluación reproducible por semilla: cinco checkpoints para medir varianza entre ejecuciones.
- Integración con el ecosistema Mulligan (configuraciones de ejecución, registro de hashes SHA-256 en `release.json` y evaluación en Policy Arena).
- No soporta tool calling, agentes conversacionales, razonamiento multi-paso textual, visión, audio ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Evaluación comparativa de algoritmos de RL offline: usar los cinco checkpoints como línea base IDQL en la tarea `sim-square-broad` y compararlos con los brazos con *counterfactuals* de la misma ronda R3 mediante Policy Arena.
- Reproducción de experimentos: las configuraciones de ejecución y los datasets referenciados permiten reentrenar cada semilla desde cero y verificar los resultados publicados.
- Investigación en aprendizaje por imitación iterativo: analizar el efecto de las rondas DAgger (`c01` a `c03`) sobre el rendimiento de la política final.
- Control robótico simulado en bucle cerrado: desplegar el checkpoint seleccionado por semilla en el simulador correspondiente para tareas de manipulación dentro del entorno `sim-square-broad`.
- Análisis de varianza entre semillas: comparar el comportamiento de los cinco checkpoints para estimar la sensibilidad del método IDQL a la inicialización.
- Estudio de modelos de difusión para acciones: inspeccionar el actor de difusión y el crítico IQL como referencia arquitectónica para nuevos diseños de políticas.
- Validación de reproducibilidad y trazabilidad: usar los SHA-256 de `release.json` para auditar la procedencia de cada checkpoint en un pipeline de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio referencia el conjunto de evaluación `sim-square-broad-r00-r03-eval` y la plataforma Policy Arena, pero los valores numéricos de rendimiento no aparecen en la model card proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio completo ocupa 1,4 GB en disco, lo que sugiere que cada checkpoint individual (actor de difusión y crítico IQL) es sustancialmente menor y cabe con holgura en GPU de consumo.
- GPU recomendadas: no disponible en la información proporcionada. Para entrenamiento a 250001 pasos con actor de difusión se requiere GPU con soporte CUDA; para inferencia, cualquier GPU moderna con PyTorch debería ser suficiente.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del repositorio, aunque no se especifica el consumo exacto de VRAM.
- Opciones de despliegue: carga directa de `policy.pt` con PyTorch en un entorno de confianza (el fichero es un pickle) y aplicación de los normalizadores de `stats.json`. No se documentan exportaciones a ONNX, GGUF ni integraciones con vLLM, Ollama o TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sim-square-broad-r03-mining-no-cf-idql` | IDQL (actor de difusión + crítico IQL) | no disponible | no disponible | MIT | Hugging Face (mulligan) |
| Resto de brazos de la campaña `sim-square-broad` ronda R3 (por ejemplo, variantes con *counterfactuals*) | Políticas de RL offline / imitación | no disponible | no disponible | MIT (según la organización) | Hugging Face (mulligan) |
| Políticas base de rondas anteriores (R0 a R2) del mismo proyecto | Políticas de RL offline / imitación | no disponible | no disponible | MIT (según la organización) | Hugging Face (mulligan) |

No se dispone de datos numéricos de rendimiento ni de especificaciones de parámetros para establecer una comparación cuantitativa con alternativas externas al proyecto Mulligan.

## Limitaciones y advertencias

- Dominio muy restringido: el checkpoint está entrenado exclusivamente para la tarea simulada `sim-square-broad` y no debe esperarse generalización a otros entornos o robots sin reentrenamiento.
- No es un modelo de lenguaje: no procesa ni genera texto, no tiene capacidades multilingües ni de razonamiento simbólico.
- Riesgo de alucinación en el sentido de acciones fuera de distribución: como toda política offline, puede producir acciones poco fiables fuera de la distribución de los datos de entrenamiento.
- Los ficheros `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza; se recomienda verificar los SHA-256 de `release.json` antes de usarlos.
- La licencia MIT permite uso comercial, pero no se documentan garantías de seguridad para despliegue en robots físicos.
- No se publican métricas de rendimiento en la model card, por lo que la idoneidad del checkpoint debe validarse con el conjunto de evaluación `sim-square-broad-r00-r03-eval` o en Policy Arena.
- El modelo corresponde al brazo `mulligan-no-cf` (sin *counterfactuals*); los resultados no son extrapolables a las variantes con *counterfactuals* de la misma campaña.

## Enlaces

- Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r03-mining-no-cf-idql
- Paper: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Proyecto: https://mulligan.page
- Policy Arena: https://arena.mulligan.page
- Organización de datasets: https://huggingface.co/mulligan
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Dataset `sim-square-broad-c00-teleop-sobol`: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol
- Dataset `sim-square-broad-c01-dagger-mulligan-no-cf`: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-mulligan-no-cf
- Dataset `sim-square-broad-c01-sobol-policy-rollouts`: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-sobol-policy-rollouts
- Dataset `sim-square-broad-c02-dagger-mulligan-no-cf`: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-dagger-mulligan-no-cf
- Dataset `sim-square-broad-c02-mulligan-policy-rollouts`: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-mulligan-policy-rollouts
- Dataset `sim-square-broad-c03-dagger-mulligan-no-cf`: https://huggingface.co/datasets/mulligan/sim-square-broad-c03-dagger-mulligan-no-cf
- Dataset `sim-square-broad-c03-mulligan-policy-rollouts`: https://huggingface.co/datasets/mulligan/sim-square-broad-c03-mulligan-policy-rollouts
