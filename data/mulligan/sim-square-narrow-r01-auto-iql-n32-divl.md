# mulligan/sim-square-narrow-r01-auto-iql-n32-divl

## Resumen
`sim-square-narrow-r01-auto-iql-n32-divl` es un agente basado en estado para la tarea robótica de simulación `sim-square-narrow`, publicado por el usuario mulligan dentro del proyecto Mulligan (arXiv:2610.05882). El modelo combina un actor de difusión congelado, heredado del checkpoint `sim-square-narrow-r01-auto-iql-n32-idql`, con un crítico DIVL (Distributional Implicit Value Learning) que aprende una distribución del retorno en lugar de un valor escalar. Se publica en cinco semillas independientes (seed-1 a seed-5), todas entrenadas hasta el paso 150001.

La relevancia del modelo es metodológica: forma parte de una campaña de ablaciones que compara variantes de agente (IQL automático con n=32 y crítico distribucional DIVL) sobre un mismo banco de tareas y semillas, con evaluaciones exhaustivas sobre una rejilla de estados iniciales held-out. El repositorio ocupa 1,4 GB e incluye pesos `policy.pt` y metadatos `stats.json` por semilla.

No se trata de un modelo de lenguaje: no genera texto ni soporta instrucciones en lenguaje natural. Es un artefacto de política para control robótico que se carga en el entorno de entrenamiento del proyecto Mulligan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusión congelado (herencia de idql) mas crítico DIVL distribucional |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (agente basado en estado, no en secuencias de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`policy.pt`) y `stats.json`; metadatos en `release.json` |

## Arquitectura y entrenamiento
El agente emplea un actor de difusión congelado procedente del modelo `sim-square-narrow-r01-auto-iql-n32-idql` y añade un crítico DIVL de tipo distribucional. Este crítico modela la distribución del retorno en lugar de un valor puntual, lo que permite capturar incertidumbre y multimodalidad en el valor de las acciones; se usa como función de valor para guiar la política sobre el actor congelado. La configuración del brazo es `auto-iql-n32` (IQL automático con n=32), dentro de la celda de campaña `square_narrow_r1_auto_iql_n32`, correspondiente a la ronda R1 de la tarea `sim-square-narrow`.

El entrenamiento se realizó hasta el paso 150001 y se replicó en cinco semillas (seed-1 a seed-5), con una carpeta por semilla. Los datos de entrenamiento provienen de dos conjuntos de Hugging Face: `sim-square-narrow-c00-teleop-baseline` y `sim-square-narrow-c01-auto-iql-n32-policy-rollouts`. Las configuraciones de ejecución se encuentran en el repositorio de código de Mulligan (`release/run-configs/sim-square-narrow-r01-auto-iql-n32-divl__seed-N.json`), desde donde las recetas permiten reentrenar cada checkpoint.

## Capacidades
- Control robótico basado en estado en la tarea de simulación `sim-square-narrow`.
- Toma de decisiones con un crítico distribucional DIVL que estima la distribución del retorno.
- Inferencia por semilla: se dispone de cinco políticas independientes (seed-1 a seed-5) para estudiar variabilidad entre semillas.
- Integración con el entorno de evaluación del proyecto Mulligan mediante el dataset `sim-square-narrow-r00-r03-eval`.
- No soporta procesamiento de lenguaje natural, visión, audio, tool calling ni razonamiento multi-paso en texto.

## Casos de uso
- Investigación en aprender por imitación y refuerzo offline: sirve como brazo de ablación para estudiar el efecto de sustituir el crítico escalar por un crítico distribucional DIVL, manteniendo el actor congelado y las mismas semillas.
- Análisis de variabilidad entre semillas en políticas robóticas: las cinco semillas permiten estimar la dispersión del éxito entre inicializaciones y construir intervalos de confianza en la comparación de métodos.
- Evaluación reproducible sobre rejilla de estados iniciales: el modelo está preparado para ejecutarse contra el dataset `sim-square-narrow-r00-r03-eval`, que registra resultados por rollout.
- Reentrenamiento controlado de checkpoints: el repositorio incluye configuraciones de ejecución (`release/run-configs/...json`) que permiten reproducir exactamente el entrenamiento de cada semilla.
- Trazabilidad y auditoría de artefactos: `release.json` contiene el SHA-256 de cada archivo, lo que facilita la verificación de integridad en pipelines de reproducibilidad científica.
- Estudio de robustez en entornos con geometría estrecha: la tarea `sim-square-narrow` está diseñada para evaluar políticas en configuraciones físicas restringidas, un escenario relevante para manipulación en espacio acotado en simulación.

## Benchmarks y rendimiento
Los resultados disponibles corresponden a evaluaciones de éxito sobre el conjunto `sim-square-narrow-r00-r03-eval` (rejilla held-out de estados iniciales, N=32 por carpeta). Son tasas de éxito brutas por semilla:

| Semilla | Exitos / total |
|---|---|
| seed-1 | 5940 / 8000 |
| seed-2 | 5821 / 8000 |
| seed-3 | 5591 / 8000 |
| seed-4 | 6138 / 8000 |
| seed-5 | 6162 / 8000 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un LLM.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El repositorio pesa 1,4 GB en total, pero el desglose por archivo y por semilla no se detalla.
- GPU recomendadas: no disponible. Al tratarse de un agente de control robótico en simulación, no se especifican GPUs objetivo.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible en la model card. Los pesos son pickles de PyTorch (`policy.pt`) que requieren el entorno del proyecto Mulligan, cuyo código está en `github.com/ankile/mulligan`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|
| `sim-square-narrow-r01-auto-iql-n32-divl` (este) | sim-square-narrow | Actor de difusión congelado + crítico DIVL | MIT | Hugging Face, repositorio Mulligan |
| `sim-square-narrow-r01-auto-iql-n32-idql` | sim-square-narrow | Actor de difusión con crítico escalar IDQL (referencia del actor congelado) | no disponible en la información proporcionada | Hugging Face (`mulligan`) |
| Otras variantes de la campaña Mulligan (`sim-square-narrow-*`) | sim-square-narrow | Variantes de agente de la campaña | no disponible en la información proporcionada | Organización `mulligan` en Hugging Face |

No se dispone de una comparativa numérica con alternativas externas al proyecto Mulligan en la información proporcionada.

## Limitaciones y advertencias
- Dominio restringido: el modelo está entrenado específicamente para la tarea `sim-square-narrow` en simulación; no es un agente general ni un LLM.
- Sin datos de contexto, idioma ni cuantización publicados; no aplica la comparación habitual de LLMs.
- Riesgo de sobreajuste a la tarea: el rendimiento mostrado corresponde a una única rejilla de evaluación (`sim-square-narrow-r00-r03-eval`), por lo que la generalización a otras condiciones no está documentada.
- Seguridad de carga: los archivos `.pt` son pickles de PyTorch; la propia model card advierte de cargarlos solo en un entorno de confianza.
- Licencia MIT: permite uso comercial, pero el autor remite al repositorio de código para las recetas de reentrenamiento y las configuraciones de ejecución.
- Variabilidad entre semillas: el rango de éxito va de 5591/8000 a 6162/8000, lo que debe tenerse en cuenta al comparar resultados puntuales.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/mulligan/sim-square-narrow-r01-auto-iql-n32-divl
- Modelo base del actor: https://huggingface.co/mulligan/sim-square-narrow-r01-auto-iql-n32-idql
- Dataset de entrenamiento (teleop baseline): https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Dataset de entrenamiento (rollouts): https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-auto-iql-n32-policy-rollouts
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Artículo: https://arxiv.org/abs/2610.05882
- Repositorio de código: https://github.com/ankile/mulligan
- Página del proyecto: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
