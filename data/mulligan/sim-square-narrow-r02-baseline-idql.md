# mulligan/sim-square-narrow-r02-baseline-idql

## Resumen

`sim-square-narrow-r02-baseline-idql` es un agente de control robótico basado en estados ("state-based") que resuelve la tarea de manipulación simulada `sim-square-narrow`. Lo publica el usuario `mulligan` como parte del proyecto Mulligan (arXiv:2610.05882), un marco de evaluación y entrenamiento de políticas de imitación y refuerzo offline con múltiples rondas de datos. El modelo no es un modelo de lenguaje: es un checkpoint de política (`policy.pt`) que combina un actor de difusión con un crítico escalar IQL (Implicit Q-Learning), acompañado de normalizadores en `stats.json`.

La relevancia del artefacto está en su reproducibilidad: incluye cinco semillas independientes (seed-1 a seed-5) entrenadas hasta el paso 150001, con configuraciones de ejecución enlazadas al repositorio de código y evaluaciones sobre una rejilla de estados iniciales retenidos. Cada semilla alcanza entre 7251 y 7397 éxitos sobre 8000 episodios de evaluación (aproximadamente 90,6–92,5 % de tasa de éxito), lo que lo convierte en una línea base sólida para comparar variantes posteriores del mismo banco de tareas.

El repositorio ocupa 1,4 GB y se distribuye bajo licencia MIT, con pesos en formato PyTorch pickle (`.pt`) y metadatos de integridad SHA-256 en `release.json`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion (diffusion policy) con critico escalar IQL; politica basada en estados (no en imagenes) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (politica de control por paso, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones; checkpoint PyTorch en precision nativa) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`), con normalizadores en `stats.json` y hashes en `release.json` |
| Tarea | sim-square-narrow |
| Ronda del modelo | R2 |
| Brazo | baseline |
| Celda de campana | `square_narrow_r2_baseline_uniform_no_cf_human_only` |
| Semillas | 1, 2, 3, 4, 5 (una carpeta por semilla) |
| Paso de entrenamiento | 150001 |
| Tamano del repositorio | 1,4 GB |
| Pipeline | robotics |

## Arquitectura y entrenamiento

El agente es un IDQL (Implicit Q-Learning con actor de difusión): un actor generativo basado en difusión que modela la distribución de acciones y un crítico escalar IQL que guía la selección de acciones sin necesidad de aprender explícitamente la política de comportamiento. La entrada es el estado del entorno (no hay componente visual documentado), y la salida es la acción de control para la tarea `sim-square-narrow`.

El entrenamiento combina cinco conjuntos de datos del mismo banco: teleoperación humana de referencia (`c00-teleop-baseline`), rollouts de política base en dos ciclos (`c01-baseline-policy-rollouts`, `c02-baseline-policy-rollouts`) y datos de intervención DAgger en esos mismos ciclos (`c01-dagger-baseline`, `c02-dagger-baseline`). La celda de campaña indica `uniform_no_cf_human_only`, es decir, muestreo uniforme sin filtrado por "cf" y con datos humanos únicamente como fuente de demostración inicial. No se documenta en la información disponible el número total de transiciones, la composición exacta del dataset ni si hubo fases de RL offline adicionales más allá del esquema IDQL.

## Capacidades

- Control robótico continuo en simulación para la tarea `sim-square-narrow` (manipulación de un cuadrado en un pasillo estrecho).
- Política basada en estados: consume observaciones del entorno y produce acciones; no procesa texto ni imágenes.
- Actor de difusión con crítico IQL para selección de acciones fuera de la distribución del dataset.
- Entrenamiento multi-semilla: cinco checkpoints independientes para estimar varianza de rendimiento.
- Evaluación reproducible sobre rejilla de estados iniciales retenidos (8000 episodios por semilla).
- No dispone de tool calling, function calling, capacidades de agente multi-paso, multilingüismo ni modos de razonamiento textual.

## Casos de uso

- Línea base para comparativas de algoritmos: sirve como referencia cuantitativa (90,6–92,5 % de éxito en 8000 episodios) frente a variantes de la misma tarea en rondas posteriores.
- Reproducción de experimentos: las configuraciones de ejecución (`release/run-configs/sim-square-narrow-r02-baseline-idql__seed-N.json`) permiten reentrenar cada checkpoint desde cero con las recetas del repositorio.
- Estudio de varianza entre semillas: los cinco checkpoints permiten analizar la dispersión de la tasa de éxito (7251 a 7397 éxitos sobre 8000) y calibrar intervalos de confianza en evaluaciones de política.
- Investigación en aprendizaje por imitación con datos DAgger: los datasets `c01-dagger-baseline` y `c02-dagger-baseline` permiten aislar el efecto de las intervenciones humanas sobre el rendimiento final.
- Análisis de robustez ante estados iniciales: la rejilla de evaluación retenida (`sim-square-narrow-r00-r03-eval`) posibilita estudiar en qué regiones del espacio de estados falla la política.
- Punto de partida para fine-tuning offline: al ser un checkpoint IDQL con crítico, puede reutilizarse como inicialización en experimentos de RL offline sobre la misma tarea.

## Benchmarks y rendimiento

Evaluación sobre la rejilla de estados iniciales retenidos `sim-square-narrow-r00-r03-eval` (8000 episodios por semilla):

| Semilla | Episodios | Exitos | Tasa de exito |
|---|---|---|---|
| seed-1 | 8000 | 7296 | 91,20 % |
| seed-2 | 8000 | 7375 | 92,19 % |
| seed-3 | 8000 | 7397 | 92,46 % |
| seed-4 | 8000 | 7395 | 92,44 % |
| seed-5 | 8000 | 7251 | 90,64 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el artefacto no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el repositorio pesa 1,4 GB e incluye cinco checkpoints, por lo que cada checkpoint individual es sustancialmente menor.
- GPU recomendadas: no disponible. Al ser una política de control en simulación de tamaño moderado, es previsible que quepa en GPU de consumo (RTX 3090/4090), pero no hay datos publicados que lo confirmen.
- Cabe en GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: carga mediante PyTorch (el checkpoint es un pickle `.pt`, debe cargarse solo en entornos de confianza). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada. El artefacto pertenece a un banco de tareas propio del proyecto Mulligan (`sim-square-narrow`) y no se listan políticas alternativas de la misma tarea en los datos disponibles.

## Limitaciones y advertencias

- El checkpoint es un pickle de PyTorch (`.pt`); cargarlo en un entorno no confiable supone riesgo de ejecución de código arbitrario. El autor lo advierte explícitamente.
- El modelo está especializado en una única tarea de simulación (`sim-square-narrow`) y no generaliza a otras tareas ni a entornos reales sin reentrenamiento.
- Política basada en estados: no procesa imágenes ni texto, por lo que no es aplicable a tareas con observaciones visuales o instrucciones en lenguaje natural.
- La tasa de éxito varía entre semillas (90,64 % en seed-5 frente a 92,46 % en seed-3), una dispersión de casi dos puntos porcentuales que debe tenerse en cuenta al comparar resultados.
- No hay información sobre sesgos, alucinación o comportamiento fuera de distribución más allá del rendimiento en la rejilla de evaluación retenida.
- La licencia MIT permite uso comercial y modificación, pero el proyecto no ofrece garantías ni soporte documentado en la información disponible.
- El tamaño del repositorio (1,4 GB) se debe a la inclusión de cinco semillas; descargar una sola semilla reduce el consumo de disco.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r02-baseline-idql
- Artículo: https://arxiv.org/abs/2610.05882 (arXiv:2610.05882)
- Código: https://github.com/ankile/mulligan
- Sitio del proyecto: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organización en Hugging Face: https://huggingface.co/mulligan
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Datasets de entrenamiento:
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-baseline-policy-rollouts
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-baseline
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-baseline-policy-rollouts
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-dagger-baseline
