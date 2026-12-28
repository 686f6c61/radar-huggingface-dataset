# mulligan/sim-square-narrow-r03-baseline-repair-r3roll-divl

## Resumen

`sim-square-narrow-r03-baseline-repair-r3roll-divl` es un agente de política para robótica basado en estado (state-based) publicado por el usuario `mulligan` dentro del proyecto Mulligan (arXiv:2610.05882). Resuelve la tarea de manipulación simulada `sim-square-narrow`, que consiste en insertar o encajar una pieza cuadrada en un receptáculo estrecho. No es un modelo de lenguaje: es un checkpoint de una política de control entrenada con aprendizaje por refuerzo y datos de teleoperación y rollouts.

Técnicamente combina un actor difusor congelado heredado de la variante `idql` del mismo proyecto con un crítico distribucional DIVL (Distributional Implicit Q-Learning / DIVL agent). El repositorio incluye cinco semillas (seed-1 a seed-5), todos los checkpoints en el paso de entrenamiento 150001, y un `stats.json` asociado a cada política. El checkpoint ocupa 1,4 GB en el Hub y se distribuye en formato PyTorch (`policy.pt`, pickle de PyTorch).

Es relevante ahora porque forma parte de una campaña reproducible de ablaciones (baseline con rollouts DAgger de la ronda c03) con evaluaciones abiertas en el grid de estados iniciales retenidos, lo que permite comparar variantes de política bajo el mismo protocolo de evaluación (Policy Arena).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Actor difusor congelado (heredado de `idql`) + crítico distribucional DIVL; agente state-based |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política basada en observaciones de estado, no de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`, pickles de PyTorch) y `stats.json` |

Metadatos adicionales: tarea `sim-square-narrow`, ronda de modelo R3, brazo `baseline-with-c03-rollouts`, celda de campaña `square_narrow_r3_baseline_uniform_no_cf_human_only_with_c03_rollouts`, semillas 1 a 5, paso de entrenamiento 150001.

## Arquitectura y entrenamiento

El modelo es un agente de control basado en estado: no procesa texto ni imágenes, sino el estado del entorno simulado. El actor es una política de difusión congelada que proviene del modelo `sim-square-narrow-r03-baseline-with-c03-rollouts-idql` y no se actualiza en esta variante. Sobre esa política congelada se entrena un crítico distribucional DIVL, que modela la distribución de retornos para guiar o evaluar las acciones. Cada semilla cuenta con su propia carpeta (`seed-1` a `seed-5`) y su configuración de entrenamiento publicada en `release/run-configs/` del repositorio de código.

Los datos de entrenamiento combinan teleoperación y rollouts de política con DAgger: `sim-square-narrow-c00-teleop-baseline`, más las rondas c01, c02 y c03 de rollouts de la política base y de DAgger. Este checkpoint concreto añade los rollouts de la ronda c03 (`baseline-with-c03-rollouts`) sobre el baseline unificado sin coeficiente constante (`uniform_no_cf_human_only`). El protocolo de evaluación es un grid de estados iniciales retenidos (`sim-square-narrow-r00-r03-eval`) con 8000 rollouts por semilla y N=32 estados iniciales.

## Capacidades

- Control de política en simulación para la tarea de encaje/inserción de pieza cuadrada en un receptáculo estrecho (`sim-square-narrow`).
- Política basada en estado: produce acciones a partir de la observación del entorno, no genera texto ni razona en lenguaje natural.
- Rollouts reproducibles por semilla (5 checkpoints independientes) para análisis de varianza entre semillas.
- Métricas de éxito por rollout publicadas en el dataset de evaluación vinculado.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, multilingüismo, visión ni audio.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Evaluación comparativa de políticas en simulación: usar los cinco checkpoints para medir variabilidad entre semillas sobre el grid `sim-square-narrow-r00-r03-eval` y comprobar la reproducibilidad de la campaña.
- Baselines de ablación en investigación en RL: el checkpoint sirve como referencia `baseline-with-c03-rollouts` frente a la variante `idql` y otros brazos de la misma ronda R3.
- Generación de trayectorias para DAgger: desplegar la política en el simulador para recoger rollouts etiquetados y alimentar rondas posteriores de entrenamiento.
- Análisis del efecto de datos de rollouts: comparar este modelo con su variante sin los rollouts c03 para aislar la contribución de esa ronda de datos.
- Depuración de críticos distribucionales: inspeccionar `stats.json` y las salidas del crítico DIVL sobre estados del simulador para estudiar el aprendizaje de valores.
- Reproducción de experimentos de laboratorio: retrenar cada checkpoint con los run-configs publicados en el repositorio de código para validar los resultados publicados.
- Integración en pipelines de evaluación tipo Policy Arena: registrar los checkpoints y consultar las evaluaciones públicas del proyecto.

## Benchmarks y rendimiento

Evaluación publicada sobre el grid de estados iniciales retenidos `sim-square-narrow-r00-r03-eval` (N=32, 8000 rollouts por semilla):

| Semilla | N | Éxitos | Tasa de éxito |
|---|---|---|---|
| seed-1 | 32 | 7566/8000 | 94,58 % |
| seed-2 | 32 | 7655/8000 | 95,69 % |
| seed-3 | 32 | 7526/8000 | 94,08 % |
| seed-4 | 32 | 7579/8000 | 94,74 % |
| seed-5 | 32 | 7632/8000 | 95,40 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, por tratarse de un modelo de robótica y no de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio completo ocupa 1,4 GB e incluye los cinco checkpoints; el tamaño por checkpoint no se detalla.
- GPU recomendadas: no disponibles. Al ser inferencia en simulación, la carga computacional depende del simulador y del tamaño del actor difusor, cuyo número de parámetros no se publica.
- Compatibilidad con GPU de consumo: no disponible. No se especifican requisitos mínimos ni modelos de GPU soportados.
- Opciones de despliegue: carga directa de los ficheros `.pt` en PyTorch (pickles, cargar solo en entorno de confianza), con `stats.json` como fichero auxiliar. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. No se publican tiempos de inferencia por paso ni frecuencia de control.

## Comparativa con modelos similares

| Modelo | Tarea | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sim-square-narrow-r03-baseline-repair-r3roll-divl` (este) | sim-square-narrow | no disponible | no aplica | MIT | Hugging Face |
| `sim-square-narrow-r03-baseline-with-c03-rollouts-idql` | sim-square-narrow | no disponible | no aplica | MIT | Hugging Face (actor congelado origen) |
| Otras variantes de la campaña Mulligan R3 | sim-square-narrow | no disponible | no aplica | MIT | Hugging Face / Policy Arena |

No se dispone en la información proporcionada de resultados numéricos de las variantes comparables para establecer una comparación cuantitativa; la comparación se limita a la existencia de los checkpoints y a su pertenencia a la misma campaña.

## Limitaciones y advertencias

- Es un modelo de control específico para la tarea `sim-square-narrow` en simulación; no es un modelo de lenguaje ni un asistente general.
- No se publican parámetros del actor ni del crítico, por lo que no se puede estimar el coste computacional de inferencia.
- El tamaño del repositorio (1,4 GB) corresponde a cinco checkpoints y ficheros auxiliares; el tamaño por checkpoint no está detallado.
- Los `.pt` son pickles de PyTorch: deben cargarse solo en entornos de confianza, tal y como advierte la propia model card.
- El actor está congelado en esta variante: las mejoras atribuibles al crítico DIVL no implican cambios en la política base.
- Las tasas de éxito son sobre un grid de evaluación retenido concreto (`sim-square-narrow-r00-r03-eval`); no hay garantía de generalización a otras distribuciones de estados iniciales ni al robot físico.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma aplicables, al no ser un modelo generativo de texto.
- La licencia MIT permite uso comercial, pero el uso en robótica real requiere una validación adicional no cubierta por los resultados en simulación.
- Los datos de rollouts y teleoperación provienen de humanos y de políticas base; la distribución de las demostraciones condiciona el comportamiento y puede introducir sesgos de cobertura de estados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r03-baseline-repair-r3roll-divl
- Actor congelado origen (idql): https://huggingface.co/mulligan/sim-square-narrow-r03-baseline-with-c03-rollouts-idql
- Campaña Mulligan: https://mulligan.page
- Paper (arXiv:2610.05882): https://arxiv.org/abs/2610.05882
- Repositorio de código: https://github.com/ankile/mulligan
- Evaluaciones (Policy Arena): https://arena.mulligan.page
- Organización de datasets: https://huggingface.co/mulligan
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Rollouts baseline c01: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-baseline-policy-rollouts
- DAgger baseline c01: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-baseline
- Rollouts baseline c02: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-baseline-policy-rollouts
- DAgger baseline c02: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-dagger-baseline
- Rollouts baseline c03: https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-baseline-policy-rollouts
- DAgger baseline c03: https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-dagger-baseline
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
