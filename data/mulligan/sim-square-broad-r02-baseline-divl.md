# mulligan/sim-square-broad-r02-baseline-divl

## Resumen

`mulligan/sim-square-broad-r02-baseline-divl` es un agente de control robótico basado en estado (state-based), no un modelo de lenguaje. Lo publica el proyecto Mulligan, una plataforma de evaluación de políticas de robótica que organiza sus experimentos en rondas (R2 en este caso) y brazos o *arms* (aquí `baseline`). El modelo resuelve una tarea concreta de manipulación en simulación denominada `sim-square-broad`, y se distribuye como un conjunto de cinco checkpoints, uno por semilla (1 a 5), entrenados hasta el paso 250001.

Técnicamente, el agente combina un actor de difusión congelado, heredado del modelo `sim-square-broad-r02-baseline-idql`, con un crítico distribucional DIVL (Distributional Implicit Value Learning, por sus siglas en inglés). Los artefactos publicados son `policy.pt` y `stats.json` por semilla, lo que lo aleja de los formatos habituales de pesos de modelos generativos (safetensors, GGUF) y lo sitúa en el ecosistema PyTorch puro para políticas de refuerzo.

Su relevancia es acotada pero clara para quien trabaja en imitation learning y offline RL aplicado a robótica: ofrece checkpoints reproducibles con configuraciones de entrenamiento publicadas, evaluación sobre una rejilla de estados iniciales retenidos y datasets de teleoperación, rollouts de política y DAgger asociados. No es un modelo para generación de texto ni para uso conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente actor-crítico; actor de difusión congelado y crítico distribucional DIVL |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (agente state-based, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`), más `stats.json` y `release.json` con SHA-256 |

## Arquitectura y entrenamiento

El modelo es un agente de control que opera sobre observaciones de estado del entorno simulado, no sobre texto ni imágenes. La arquitectura separa dos componentes: un actor de difusión que permanece congelado durante esta ronda y proviene del checkpoint `sim-square-broad-r02-baseline-idql`, y un crítico DIVL de naturaleza distribucional que se entrena sobre las transiciones disponibles. El resultado se serializa por semilla en `policy.pt`, acompañado de estadísticas de normalización en `stats.json`.

El entrenamiento se realizó durante 250001 pasos y se apoya en cinco datasets: teleoperación base (`c00-teleop-baseline`), rollouts de política base (`c01-baseline-policy-rollouts` y `c02-baseline-policy-rollouts`) y datos DAgger (`c01-dagger-baseline` y `c02-dagger-baseline`). La celda de campaña se identifica como `square_broad_r2_baseline_uniform_no_cf_human_only`, lo que sugiere una configuración uniforme sin *counterfactuals* y con datos exclusivamente humanos en la fase de teleoperación. Las configuraciones de ejecución de cada semilla están referenciadas en el repositorio de código de Mulligan, que permite reproducir el entrenamiento. No se detalla en la información disponible el número de tokens ni la composición cuantitativa de los episodios, ni si hubo etapas de RLHF o DPO, que en este dominio no aplicarían.

## Capacidades

- Control robótico en simulación para la tarea `sim-square-broad`, con observaciones basadas en estado.
- Política de acción estocástica derivada de un actor de difusión, adecuada para tareas de manipulación con multimodalidad en la distribución de acciones.
- Estimación de valor mediante un crítico distribucional DIVL, útil para evaluar incertidumbre en el retorno.
- Entrenamiento con datos de teleoperación, rollouts de política y DAgger, lo que permite iterar con correcciones humanas.
- Reproducibilidad por semilla: cinco checkpoints independientes con configuración de ejecución publicada.
- Evaluación estandarizada sobre una rejilla de estados iniciales retenidos.
- No soporta tool calling, function calling, razonamiento multi-paso simbólico, capacidades multilingües, visión ni audio.

## Casos de uso

- Investigación en imitation learning: usar los checkpoints como línea base reproducible frente a nuevas variantes de crítico o de actor, aprovechando que el actor está congelado y las configuraciones de ejecución están publicadas.
- Comparación de algoritmos de RL offline: el crítico DIVL permite contrastar estimaciones de valor distribucional con alternativas como IDQL, partiendo del mismo actor.
- Generación de datos sintéticos de política: ejecutar el agente en el simulador para producir rollouts que alimenten etapas posteriores de DAgger o de entrenamiento mixto.
- Evaluación de robustez ante estados iniciales: la rejilla retenida de la evaluación permite medir la varianza de éxito entre semillas y detectar políticas frágiles.
- Estudio de varianza entre semillas: al publicarse cinco semillas con el mismo protocolo, es posible analizar la dispersión de resultados y su impacto en decisiones de despliegue.
- Docencia y formación en robótica: servir como ejemplo completo de pipeline que va de teleoperación a DAgger y a evaluación con métricas de éxito por episodio.
- Integración en pipelines de simulación a gran escala: el formato PyTorch ligero (repo de 1,4 GB para cinco semillas) facilita su carga en entornos de evaluación automatizada.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados son los de la evaluación sobre la rejilla de estados iniciales retenidos en el dataset `sim-square-broad-r00-r03-eval`.

| Semilla | Episodios (N) | Éxitos | Tasa de éxito |
|---|---|---|---|
| seed-1 | 32 | 21180/30000 | 70,60 % |
| seed-2 | 32 | 21879/30000 | 72,93 % |
| seed-3 | 32 | 21320/30000 | 71,07 % |
| seed-4 | 32 | 20067/30000 | 66,89 % |
| seed-5 | 32 | 21417/30000 | 71,39 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repositorio (1,4 GB para cinco semillas) sugiere checkpoints del orden de cientos de MB, compatibles con GPUs de gama media.
- GPU recomendadas: no se especifican; por el tamaño, cualquier GPU con suficiente memoria para cargar un `policy.pt` y ejecutar el simulador asociado debería bastar.
- Cabe en GPU de consumo: probablemente sí, aunque no se documenta la VRAM exacta ni la GPU mínima.
- Opciones de despliegue: carga directa con PyTorch (`torch.load`), dado que los pesos son pickles de PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Semillas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sim-square-broad-r02-baseline-divl | Actor de difusión + crítico DIVL | sim-square-broad | 5 | MIT | Hugging Face |
| sim-square-broad-r02-baseline-idql | Actor de difusión + crítico IDQL | sim-square-broad | no disponible | MIT (según repo) | Hugging Face |
| Otros brazos de la campaña Mulligan R2 | Variantes de crítico/actor | sim-square-broad | no disponible | MIT (según repo) | Hugging Face |

La comparación cuantitativa con IDQL u otras variantes requeriría los resultados de evaluación de esos modelos, que no se incluyen en la información proporcionada. No se dispone de comparativas con políticas de robótica externas al proyecto Mulligan.

## Limitaciones y advertencias

- El modelo está especializado en una única tarea (`sim-square-broad`) y no generaliza a otras tareas sin reentrenamiento.
- No procesa lenguaje, imágenes ni audio; no es adecuado para aplicaciones de NLP, visión o asistentes conversacionales.
- Los `.pt` son pickles de PyTorch: deben cargarse solo en entornos de confianza, tal como advierte la propia model card.
- No se documentan sesgos, pero al entrenarse con teleoperación humana y datos DAgger, puede heredar sesgos de las demostraciones y de las políticas que generaron los rollouts.
- Riesgo de sobreajuste a la distribución de estados iniciales de entrenamiento; la evaluación se limita a una rejilla retenida concreta.
- No se especifican limitaciones de contexto ni de idioma porque no aplican, pero tampoco se detallan restricciones de uso comercial más allá de la licencia MIT.
- La ausencia de benchmarks estándar y de métricas de latencia impide estimar su rendimiento en producción real.
- El proyecto parece en fase de investigación (ronda R2, cero descargas y cero likes en el momento de la consulta), sin garantías de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r02-baseline-divl
- Modelo del que proviene el actor congelado: https://huggingface.co/mulligan/sim-square-broad-r02-baseline-idql
- Organización Mulligan en Hugging Face: https://huggingface.co/mulligan
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Dataset de teleoperación base: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline
- Dataset de rollouts de política base (c01): https://huggingface.co/datasets/mulligan/sim-square-broad-c01-baseline-policy-rollouts
- Dataset DAgger base (c01): https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-baseline
- Dataset de rollouts de política base (c02): https://huggingface.co/datasets/mulligan/sim-square-broad-c02-baseline-policy-rollouts
- Dataset DAgger base (c02): https://huggingface.co/datasets/mulligan/sim-square-broad-c02-dagger-baseline
- Página del proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
