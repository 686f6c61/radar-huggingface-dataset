# mulligan/sim-square-narrow-r01-auto-iql-success-bc-n32-divl

## Resumen

`mulligan/sim-square-narrow-r01-auto-iql-success-bc-n32-divl` es un agente basado en estado para la tarea robótica simulada `sim-square-narrow`, publicado como parte del proyecto Mulligan (arXiv:2610.05882). El modelo combina un actor de difusión congelado, heredado del checkpoint `sim-square-narrow-r01-auto-iql-success-bc-n32-idql`, con un crítico distribuicional DIVL (Distributional Implicit Value Learning) entrenado sobre datos de éxito de la política base. Se publica como parte de una campaña experimental con cinco semillas independientes (seed-1 a seed-5), cada una en su propia carpeta dentro del repositorio.

El interés de esta ficha es acotado: no es un modelo de lenguaje, sino un agente de control para robótica de manipulación en simulación, orientado a la investigación en aprendizaje por refuerzo offline y métodos de imitación. Su relevancia radica en la reproducibilidad de la campaña (configuraciones de entrenamiento, datasets y evaluaciones enlazados) y en el enfoque DIVL, que sustituye un crítico escalar por una representación distribuicional del retorno para mejorar la estimación de valor en tareas con recompensas dispersas.

El repositorio ocupa 1,4 GB e incluye los pesos en formato PyTorch (`policy.pt`) junto con ficheros de estadísticas de normalización (`stats.json`) y un manifiesto `release.json` con los hashes SHA-256 de todos los ficheros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Agente actor-crítico: actor de difusión congelado (heredado del checkpoint `idql`) más crítico distribuicional DIVL; entrada basada en estado, no en imagen |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (no aplica; agente de control con observaciones de estado) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`policy.pt`), más `stats.json` y `release.json` |

## Arquitectura y entrenamiento

El agente sigue un esquema actor-crítico para aprendizaje por refuerzo offline. El actor es un modelo de difusión congelado procedente del checkpoint `sim-square-narrow-r01-auto-iql-success-bc-n32-idql`; sobre él se entrena un crítico DIVL que modela la distribución del retorno en lugar de un valor escalar. La política resultante se evalúa en una rejilla de estados iniciales reservados (held-out) y se publican los resultados por rollout en el dataset `sim-square-narrow-r00-r03-eval`.

El entrenamiento se realizó durante 150.001 pasos con cinco semillas (1 a 5), cada una con su configuración de ejecución en `release/run-configs/`. Los datos de entrenamiento provienen de dos datasets: `sim-square-narrow-c00-teleop-baseline` (demostraciones de teleoperación) y `sim-square-narrow-c01-auto-iql-n32-policy-rollouts` (rollouts de la política auto-IQL). No se detalla en la información disponible el número de transiciones ni la composición exacta del dataset, ni si hubo fases de RLHF o DPO (no aplicables en este dominio).

## Capacidades

- Control robótico de manipulación en simulación para la tarea `sim-square-narrow` (encajar un cuadrado en un espacio estrecho).
- Política basada en estado: consume observaciones de estado del entorno, no imágenes.
- Evaluación reproducible con múltiples semillas y rejilla de estados iniciales reservados.
- Integración con el ecosistema Mulligan: configuraciones de ejecución, datasets de evaluación y arena de políticas.
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas, visión, tool calling ni capacidades multilingües.

## Casos de uso

- Investigación en aprendizaje por refuerzo offline: el modelo sirve como referencia reproducible para comparar críticos distribuicionales (DIVL) frente a críticos escalares en tareas de manipulación con recompensa dispersa.
- Reproducción de experimentos: las cinco semillas y las configuraciones de ejecución permiten replicar la campaña y medir varianza entre semillas (éxitos entre 5644/8000 y 5999/8000).
- Línea base para nuevas políticas: el actor congelado y el crítico DIVL pueden usarse como punto de partida para entrenar variantes sobre los mismos datasets.
- Evaluación comparativa en Policy Arena: los checkpoints pueden someterse a la arena del proyecto para comparar con otras políticas de la misma tarea.
- Estudio de métodos de imitación y refuerzo: útil para analizar cómo el filtrado por éxito (success-bc) y los rollouts automáticos afectan al rendimiento final.
- Validación de pipelines de simulación robótica: el agente puede integrarse en entornos simulados para probar infraestructura de evaluación antes de desplegar políticas en hardware.

## Benchmarks y rendimiento

Evaluación sobre rejilla de estados iniciales reservados (`sim-square-narrow-r00-r03-eval`), 8000 rollouts por semilla:

| Semilla | N | Éxitos | Tasa de éxito |
|---|---|---|---|
| seed-1 | 32 | 5999/8000 | 74,99 % |
| seed-2 | 32 | 5779/8000 | 72,24 % |
| seed-3 | 32 | 5644/8000 | 70,55 % |
| seed-4 | 32 | 5946/8000 | 74,33 % |
| seed-5 | 32 | 5792/8000 | 72,40 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 1,4 GB e incluye cinco checkpoints, por lo que cada semilla individual es sustancialmente menor.
- GPU recomendadas: no disponible en la información proporcionada; al ser un agente de control basado en estado con actor de difusión, es probable que quepa en GPU de consumo, pero no se confirma.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: carga directa con PyTorch (`policy.pt`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| `sim-square-narrow-r01-auto-iql-success-bc-n32-divl` (este) | Actor de difusión congelado + crítico DIVL | `sim-square-narrow` | MIT | Hugging Face (mulligan) |
| `sim-square-narrow-r01-auto-iql-success-bc-n32-idql` | Actor de difusión + crítico IDQL | `sim-square-narrow` | MIT (según proyecto) | Hugging Face (mulligan) |
| Otras políticas de la campaña Mulligan | Variantes de actor/crítico | `sim-square-narrow` | MIT (según proyecto) | Policy Arena / Hugging Face |

No se dispone de datos comparativos de rendimiento entre estas variantes en la información proporcionada; la única diferencia documentada es el tipo de crítico (DIVL frente a IDQL) y el hecho de que el actor de este checkpoint está congelado y heredado del checkpoint `idql`.

## Limitaciones y advertencias

- Dominio muy restringido: solo resuelve la tarea `sim-square-narrow` en simulación; no es un modelo generalista.
- No es un modelo de lenguaje: no soporta texto, código, visión ni tool calling.
- Los ficheros `.pt` son pickles de PyTorch; deben cargarse únicamente en entornos de confianza, según advierte el propio autor.
- La varianza entre semillas es apreciable (70,55 % a 74,99 % de éxito), lo que debe tenerse en cuenta al comparar resultados.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma porque no aplican a este tipo de agente.
- Licencia MIT: permite uso comercial, pero el proyecto no ofrece garantías ni soporte.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r01-auto-iql-success-bc-n32-divl
- Checkpoint del actor congelado: https://huggingface.co/mulligan/sim-square-narrow-r01-auto-iql-success-bc-n32-idql
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Dataset de rollouts auto-IQL: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-auto-iql-n32-policy-rollouts
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Organización Mulligan en Hugging Face: https://huggingface.co/mulligan
- Paper: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Sitio del proyecto: https://mulligan.page
- Policy Arena: https://arena.mulligan.page
