# At1uri/copula-tail-risk-engine

## Resumen

`At1uri/copula-tail-risk-engine` es una red neuronal de tipo MLP residual con compuertas (gated residual MLP) desarrollada por el usuario At1uri y publicada en Hugging Face bajo licencia MIT. No es un modelo de lenguaje: es un modelo de regresión tabular multi-salida orientado a gestión de riesgo cuantitativo, concretamente a predecir la dependencia de cola inferior (`tail_dep_lambda`) de una cópula Student-t y el multiplicador de cola del CVaR al 99 % de una cartera (`cvar_tail_mult`) a partir de seis entradas numéricas (correlación entre activos, grados de libertad y indicadores de estrés).

Su relevancia radica en que sustituye el cálculo numérico iterativo de la cópula por una inferencia directa en NumPy puro con pesos en `safetensors`, lo que permite integrarlo en pipelines de riesgo con latencia mínima y sin dependencias pesadas. El modelo es extremadamente pequeño (5 216 parámetros totales según los metadatos del Hub) y está pensado como componente de un sistema mayor de gestión de riesgo institucional, no como modelo generativo.

El repositorio incluye artefactos de código (`copula_risk_model.py`, `inference.py`), un dataset de benchmarks asociado y un Space interactivo complementario. La información pública disponible es escasa en cuanto a detalles de entrenamiento, y las métricas declaradas no están verificadas por terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gated residual MLP (`input_dim=6`, `hidden_dim=64`, `output_dim=2`, conexión residual lineal con compuerta sigmoide) |
| Parametros totales | 5 216 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo tabular, sin ventana de contexto) |
| Tipos de cuantizacion | No disponible (pesos en `safetensors`, sin cuantizaciones publicadas) |
| Idiomas soportados | No disponible (modelo numérico, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (inferencia en NumPy puro) |

## Arquitectura y entrenamiento

La arquitectura declarada es un `gated_residual_mlp` con 6 entradas, 64 unidades ocultas y 2 salidas. Combina una conexión residual lineal (skip connection) con una compuerta residual sigmoide, un patrón habitual para estabilizar el entrenamiento de redes pequeñas sobre datos tabulares y permitir que el modelo aprenda correcciones no lineales sobre una base lineal. El modelo impone restricciones de dominio explícitas en las salidas: `tail_dep_lambda ∈ [0.0, 1.0]` y `cvar_tail_mult >= 1.0`, lo que evita predicciones físicamente imposibles en el contexto de riesgo.

No se dispone de información pública sobre el número de tokens o muestras de entrenamiento, la composición del dataset, ni si se emplearon técnicas de ajuste como RLHF o DPO (poco habituales en este tipo de modelo). La model card menciona únicamente el dataset `At1uri/copula-tail-risk-benchmarks` como referencia de evaluación y un MSE de validación normalizado de 0,000565 en la época 220, lo que sugiere un entrenamiento relativamente corto y convergente. No se documentan innovaciones técnicas adicionales más allá del diseño residual con compuerta.

## Capacidades

- Regresión tabular multi-salida: predice simultáneamente `tail_dep_lambda` (dependencia de cola inferior de una cópula Student-t) y `cvar_tail_mult` (multiplicador de cola del CVaR al 99 %).
- Entrada numérica de 6 dimensiones: correlación entre activos, grados de libertad y indicadores de estrés (según la descripción de la model card).
- Detección de estrés de cola: la model card reporta una tasa de detección del 100 % para el umbral `λ_L > 0.25` en el conjunto de evaluación.
- Inferencia en NumPy puro: no requiere GPU ni frameworks de deep learning en producción.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente numérico y de propósito específico.
- No dispone de modo de razonamiento (thinking), visión ni audio.

## Casos de uso

- **Cálculo de CVaR de cartera en tiempo real**: el modelo predice el multiplicador de cola del CVaR al 99 % a partir de la correlación entre activos y los grados de libertad de la cópula, permitiendo estimar el riesgo de cola en microsegundos dentro de un motor de riesgo que de otro modo requeriría integración numérica iterativa.
- **Monitorización de riesgo sistémico entre activos**: usando la predicción de `tail_dep_lambda`, un sistema de alertas puede detectar cuándo la dependencia de cola entre dos o más activos supera el umbral crítico (por ejemplo, 0,25) y disparar avisos de contagio financiero.
- **Stress testing de carteras**: integrado en un pipeline de simulación, el modelo evalúa escenarios de estrés (variaciones en correlación y grados de libertad) y devuelve el impacto estimado en el CVaR sin necesidad de recalcular la cópula completa en cada escenario.
- **Motor de asignación de capital basado en riesgo**: los gestores pueden usar `cvar_tail_mult` como factor de ajuste en modelos de asignación de capital (risk budgeting) para penalizar posiciones con mayor riesgo de cola.
- **Validación cruzada de modelos de riesgo existentes**: al ser una aproximación rápida y determinista, sirve como referencia para contrastar los resultados de motores de cópula más costosos o de simulaciones Monte Carlo en producción.
- **Integración en sistemas de trading institucional**: el formato `safetensors` con inferencia en NumPy permite incrustar el modelo en servicios de bajo nivel (C++/Rust vía bindings, o Python sin GPU) dentro de infraestructura de trading donde no se admite un stack de deep learning completo.
- **Generación de features de riesgo para modelos aguas abajo**: las dos salidas pueden alimentar modelos de clasificación o scoring de riesgo crediticio o de mercado como variables derivadas.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados por terceros), sobre el dataset `At1uri/copula-tail-risk-benchmarks` con `n = 1 200` observaciones fuera de muestra:

| Objetivo / Metrica | OOS Pearson IC | OOS MAE |
|---|---:|---:|
| `tail_dep_lambda` | 1,0000 | 0,00103 |
| `cvar_tail_mult` | 0,9993 | 0,01152 |
| **Media OOS Pearson IC** | **0,9997** | — |
| **Deteccion de dependencia de cola en crisis (`λ_L > 0.25`)** | **100,00 %** | — |
| **Mejor MSE de validacion (normalizado, epoca 220)** | 0,000565 | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que el modelo no es de lenguaje ni de propósito general.

## Requisitos de hardware

- **VRAM estimada para inferencia**: despreciable. Con 5 216 parámetros en `safetensors` (float32), el modelo ocupa aproximadamente 20 KB en memoria; la inferencia se ejecuta en CPU en NumPy puro.
- **GPU recomendadas**: ninguna en particular. Cualquier CPU moderna es suficiente; no se requiere GPU.
- **¿Cabe en GPU de consumo?**: sí, con enorme margen, aunque no es necesario usar GPU.
- **Opciones de despliegue**: inferencia directa con NumPy usando `inference.py` y `copula_risk_model.py` del repositorio. No aplican vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- **Latencia y throughput estimados**: no disponibles en la información proporcionada, aunque por el tamaño (5 216 parámetros y 6 entradas) se espera latencia del orden de microsegundos por inferencia en CPU.

## Comparativa con modelos similares

No se dispone de modelos comparables publicados en el Hub con la misma tarea (predicción de dependencia de cola de cópula Student-t y multiplicador de CVaR mediante MLP tabular). Las alternativas habituales en la práctica son métodos numéricos (integración de la cópula, simulaciones Monte Carlo) o modelos econométricos clásicos (GARCH-cópula, DCC), no modelos neuronales publicados comparables.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `At1uri/copula-tail-risk-engine` | 5 216 | No aplica (tabular) | IC OOS 0,9997 (declarado) | MIT | Hugging Face |
| Alternativas neuronales comparables | No disponible | No disponible | No disponible | No disponible | No disponible |
| Métodos numéricos clásicos (cópula Student-t, Monte Carlo) | No aplica | No aplica | Depende de la implementación | Varía | Implementaciones abiertas en Python/R |

## Limitaciones y advertencias

- **Métricas no verificadas**: todos los resultados de benchmarks están declarados por el autor y marcados como `verified: false` en el model-index. Deben tratarse con cautela hasta que exista validación independiente.
- **Sobreajuste plausible**: un IC de 0,9997 y una tasa de detección del 100 % con solo 5 216 parámetros y un dataset de 1 200 observaciones fuera de muestra son valores muy altos que sugieren que los datos de evaluación podrían ser sintéticos o generados por la misma cópula que el modelo aproxima; en datos reales de mercado el rendimiento podría degradarse notablemente.
- **Dominio muy restringido**: el modelo solo es válido para las 6 entradas numéricas previstas (correlación, grados de libertad e indicadores de estrés). No debe usarse con entradas fuera de ese dominio ni como modelo de lenguaje.
- **Sin información sobre sesgos ni robustez**: no se documentan análisis de sesgo, sensibilidad a valores atípicos ni comportamiento fuera de la distribución de entrenamiento.
- **Licencia MIT**: permite uso comercial y modificación sin restricciones significativas, pero no incluye garantías ni cláusulas de responsabilidad específicas para uso financiero; el usuario asume el riesgo.
- **Fecha de creación futura**: el repositorio figura creado el 2026-12-31, lo que puede indicar una fecha de sistema errónea o un artefacto de publicación; conviene verificar la procedencia antes de usarlo en producción.
- **Cero tracción pública**: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni revisión por la comunidad.
- **Riesgo de alucinación**: no aplica en el sentido habitual, pero sí existe riesgo de extrapolación incorrecta si las entradas se salen del rango de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/At1uri/copula-tail-risk-engine
- Dataset de benchmarks: https://huggingface.co/datasets/At1uri/copula-tail-risk-benchmarks
- Space interactivo (Studio): https://huggingface.co/spaces/At1uri/copula-tail-dependence-studio
- Research Vault: https://huggingface.co/At1uri/quant-copula-tail-vault
