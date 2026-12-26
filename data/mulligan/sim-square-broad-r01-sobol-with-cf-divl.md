# mulligan/sim-square-broad-r01-sobol-with-cf-divl

## Resumen

`sim-square-broad-r01-sobol-with-cf-divl` es un agente robótico basado en estado (state-based) publicado por el autor `mulligan` como parte del proyecto Mulligan (arXiv:2610.05882). El modelo resuelve la tarea de manipulación simulada `sim-square-broad` y pertenece a la ronda R1 de la campaña, en la variante `sobol-with-cf`.

Técnicamente, el agente reutiliza el actor de difusión congelado de su modelo padre (`sim-square-broad-r01-sobol-with-cf-idql`) y añade un crítico distribucional DIVL. Se liberan cinco checkpoints, uno por semilla (seed-1 a seed-5), todos en el paso de entrenamiento 250001, empaquetados como ficheros `policy.pt` y `stats.json` (repo de 1,4 GB, licencia MIT).

Su relevancia es la de un artefacto de investigación reproducible: los checkpoints, los datasets de entrenamiento y las evaluaciones sobre una rejilla de estados iniciales held-out están publicados, lo que permite auditar y reproducir los resultados del método DIVL frente a otras variantes de la campaña.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente state-based con actor de difusión congelado (heredado del modelo padre idql) y crítico distribucional DIVL |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (agente basado en estado, no en texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`), acompañado de `stats.json` y `release.json` con SHA-256 |

## Arquitectura y entrenamiento

El agente es un policy state-based: recibe el estado del entorno y produce acciones mediante un actor de difusión que permanece congelado respecto al modelo padre `sim-square-broad-r01-sobol-with-cf-idql`. Sobre esa base se entrena un crítico distribucional DIVL (distributional implicit value learning), que es la contribución principal de esta variante. No se dispone de detalles sobre el número de parámetros, la dimensión del estado ni la configuración de la red de difusión.

El entrenamiento se realizó sobre tres datasets de la organización `mulligan`: `sim-square-broad-c00-teleop-sobol` (teleoperación), `sim-square-broad-c01-dagger-sobol-with-cf` (DAgger con correcciones humanas) y `sim-square-broad-c01-sobol-policy-rollouts` (rollouts de política). El paso de entrenamiento reportado es 250001 y se liberan cinco semillas independientes. Las configuraciones exactas de cada ejecución están en `release/run-configs/` dentro del repositorio de código de Mulligan.

## Capacidades

- Control de política en simulación para la tarea de manipulación `sim-square-broad`.
- Política de difusión con actor congelado, orientada a exploración tipo SoBol con correcciones humanas.
- Estimación de valor distribucional mediante crítico DIVL.
- Reproducibilidad: cinco checkpoints por semilla con SHA-256 registrado en `release.json`.
- Evaluación sobre rejilla de estados iniciales held-out (32 por semilla, 30000 rollouts por semilla).
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes conversacionales ni capacidades multilingües.

## Casos de uso

- Investigación en aprendizaje por refuerzo offline: usar los cinco checkpoints para medir varianza entre semillas y validar la estabilidad del crítico DIVL frente a la variante idql del modelo padre.
- Reproducción de experimentos del paper arXiv:2610.05882: cargar `policy.pt` y `stats.json` con las run configs del repositorio para regenerar las curvas de entrenamiento.
- Benchmark de algoritmos RL en robótica simulada: comparar la tasa de éxito de esta variante (alrededor del 66-72 % por semilla sobre 30000 rollouts) con otras celdas de la campaña `sim-square-broad`.
- Análisis de degradación de política: inspeccionar los fallos por rollout del dataset de evaluación `sim-square-broad-r00-r03-eval` para identificar estados iniciales problemáticos.
- Evaluación en Policy Arena: publicar o consultar métricas del agente en la plataforma del proyecto para comparar con modelos de la misma tarea.
- Punto de partida para fine-tuning posterior: usar el actor congelado y el crítico DIVL como base en nuevas rondas de la campaña.
- Estudio de métodos con correcciones humanas (DAgger): analizar cómo afecta el dataset `c01-dagger-sobol-with-cf` al rendimiento final del agente.

## Benchmarks y rendimiento

Evaluación sobre rejilla de estados iniciales held-out (dataset `sim-square-broad-r00-r03-eval`, N=32 por semilla, 30000 rollouts por semilla):

| Seed | N | Éxitos / total | Tasa de éxito |
|---|---|---|---|
| seed-1 | 32 | 21115 / 30000 | 70,38 % |
| seed-2 | 32 | 19860 / 30000 | 66,20 % |
| seed-3 | 32 | 20998 / 30000 | 69,99 % |
| seed-4 | 32 | 21236 / 30000 | 70,79 % |
| seed-5 | 32 | 21629 / 30000 | 72,10 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no es un modelo de lenguaje. No se proporcionan comparativas directas con el modelo padre idql en esta model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo pesa 1,4 GB e incluye cinco checkpoints, por lo que cada checkpoint es del orden de cientos de MB.
- GPU recomendadas: no disponible; al ser un agente de política en simulación, la inferencia puede ejecutarse en CPU o GPU consumer, pero no se especifican requisitos.
- Cabe en GPU consumer: probablemente sí por tamaño de pesos, aunque no hay dato confirmado.
- Opciones de despliegue: carga directa con PyTorch (`policy.pt` es un pickle de PyTorch; cargar solo en entorno de confianza). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sim-square-broad-r01-sobol-with-cf-divl | Agente RL state-based (actor difusión + crítico DIVL) | no disponible | no disponible | 66,2-72,1 % éxito (5 semillas) | MIT | Hugging Face |
| sim-square-broad-r01-sobol-with-cf-idql | Agente RL state-based (padre, actor congelado) | no disponible | no disponible | no disponible | MIT (según enlace) | Hugging Face |
| Otras celdas de la campaña `sim-square-broad` | Agentes RL de la misma tarea | no disponible | no disponible | no disponible | MIT | Hugging Face (organización mulligan) |

## Limitaciones y advertencias

- Es un agente específico para la tarea `sim-square-broad` en simulación; no generaliza a otras tareas ni a entornos reales sin reentrenamiento.
- Los ficheros `.pt` son pickles de PyTorch: cargarlos únicamente en entornos de confianza, ya que la deserialización puede ejecutar código arbitrario.
- La varianza entre semillas es apreciable (66,2 % a 72,1 % de éxito), por lo que conviene evaluar con múltiples checkpoints y no con uno solo.
- No se dispone de información sobre sesgos, alucinación ni comportamiento fuera de la distribución de estados de entrenamiento.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- No se reportan requisitos de hardware ni latencias, lo que dificulta estimar costes de despliegue.
- Los enlaces a modelos y datasets de la organización `mulligan` pueden no estar disponibles si el proyecto se archiva o se reorganiza.

## Enlaces

- Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r01-sobol-with-cf-divl
- Modelo padre (idql): https://huggingface.co/mulligan/sim-square-broad-r01-sobol-with-cf-idql
- Paper: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Proyecto: https://mulligan.page
- Policy Arena: https://arena.mulligan.page
- Organización: https://huggingface.co/mulligan
- Dataset de entrenamiento (teleop): https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol
- Dataset de entrenamiento (dagger): https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-sobol-with-cf
- Dataset de entrenamiento (rollouts): https://huggingface.co/datasets/mulligan/sim-square-broad-c01-sobol-policy-rollouts
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
