# mulligan/sim-square-narrow-r03-auto-iql-n32-divl

## Resumen

`mulligan/sim-square-narrow-r03-auto-iql-n32-divl` es un agente de robótica basado en estado (state-based), publicado por el usuario mulligan dentro del proyecto Mulligan (arXiv:2610.05882). No es un modelo de lenguaje: es una política de control entrenada para la tarea simulada `sim-square-narrow`, en la que un agente debe manipular un objeto cuadrado en un entorno estrecho. El repositorio contiene los pesos de cinco semillas de entrenamiento (`seed-1` a `seed-5`), con un total de 1,4 GB.

El modelo combina un actor de difusión congelado, heredado del checkpoint `sim-square-narrow-r03-auto-iql-n32-idql`, y un crítico distribuido DIVL propio. Se entrenó con datos de teleoperación y rollouts automáticos generados por políticas IQL, en un esquema de aprendizaje por refuerzo offline/iterativo. La relevancia práctica está en que ofrece una política lista para evaluar en el simulador, con resultados de éxito medidos sobre una rejilla de estados iniciales retenidos (entre 6171 y 6488 éxitos sobre 8000 rollouts por semilla).

La ficha cubre únicamente lo documentado en la model card y los metadatos de Hugging Face; no se dispone de información sobre arquitectura interna del actor, número de parámetros ni detalles de entrenamiento más allá de lo indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion congelado (heredado de `sim-square-narrow-r03-auto-iql-n32-idql`) mas critico distribuido DIVL; agente basado en estado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (agente de robótica basado en estado, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickles (`.pt`), acompanados de `stats.json` y `release.json` |

## Arquitectura y entrenamiento

El agente es una política de control para la tarea `sim-square-narrow`. Su componente de actuación es un actor de difusión congelado, tomado del checkpoint `sim-square-narrow-r03-auto-iql-n32-idql`, y su componente de evaluación es un crítico distribuido DIVL (Distributional IQL/VL). El checkpoint publicado corresponde al paso de entrenamiento 150001 y se replica para cinco semillas (1 a 5), cada una en su propia carpeta con su fichero de configuración de ejecución asociado en el repositorio de código.

El entrenamiento utiliza cuatro conjuntos de datos: `sim-square-narrow-c00-teleop-baseline` (teleoperación base) y tres conjuntos de rollouts automáticos de políticas IQL (`c01`, `c02`, `c03`, todos con sufijo `auto-iql-n32-policy-rollouts`). No se documenta el número de transiciones, la composición exacta del dataset ni el uso de técnicas como RLHF o DPO, que no aplican a este tipo de agente. Las configuraciones de ejecución y las recetas para reentrenar cada checkpoint están en el repositorio de código de Mulligan.

## Capacidades

- Control robótico en simulación para la tarea `sim-square-narrow` (manipulación en espacio estrecho).
- Política basada en estado: recibe observaciones del entorno y produce acciones; no procesa texto ni imágenes.
- Evaluación reproducible sobre una rejilla de estados iniciales retenidos, con resultados por rollout publicados en el dataset `sim-square-narrow-r00-r03-eval`.
- Cinco semillas independientes para medir varianza entre ejecuciones.
- Integración con el ecosistema Mulligan (Policy Arena, datasets de la organización `mulligan`).
- No dispone de tool calling, capacidades de agente conversacional, multilingüismo ni modos de razonamiento.

## Casos de uso

- Evaluación de políticas en el simulador: cargar cada semilla y ejecutar rollouts sobre la rejilla de estados iniciales para reproducir las tasas de éxito publicadas (entre el 77,1 % y el 81,1 % según la semilla).
- Comparación de algoritmos de RL offline: usar este agente DIVL como referencia frente a variantes IDQL o IQL dentro del mismo banco de pruebas.
- Estudio de varianza entre semillas: las cinco carpetas permiten analizar la dispersión de resultados (6171 a 6488 éxitos sobre 8000) y su estabilidad.
- Línea base para entrenamiento iterativo: servir como punto de partida para generar nuevos rollouts y ampliar los datasets `auto-iql-n32-policy-rollouts`.
- Validación de pipelines de simulación: comprobar que el entorno `sim-square-narrow` y las métricas de éxito del simulador funcionan correctamente antes de entrenar políticas nuevas.
- Investigación reproducible: el repositorio incluye `release.json` con hashes SHA-256 de todos los ficheros y configuraciones de ejecución públicas, lo que facilita replicar el entrenamiento en el repositorio de código.

## Benchmarks y rendimiento

Resultados de evaluación sobre la rejilla de estados iniciales retenidos (`sim-square-narrow-r00-r03-eval`), 8000 rollouts por semilla:

| Semilla | N (estados iniciales) | Exitos | Tasa de exito |
|---|---:|---:|---:|
| seed-1 | 32 | 6245/8000 | 78,06 % |
| seed-2 | 32 | 6358/8000 | 79,48 % |
| seed-3 | 32 | 6488/8000 | 81,10 % |
| seed-4 | 32 | 6412/8000 | 80,15 % |
| seed-5 | 32 | 6171/8000 | 77,14 % |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K), que no son aplicables a un agente robótico, en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; el repositorio completo ocupa 1,4 GB, por lo que los pesos de cada semilla son del orden de cientos de megabytes.
- GPU recomendadas: no disponibles.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño de los ficheros, aunque no está documentado.
- Opciones de despliegue: carga con PyTorch (`.pt` son pickles de PyTorch) dentro del código de Mulligan; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de agente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Actor | Critico | Licencia | Resultados |
|---|---|---|---|---|---|
| `sim-square-narrow-r03-auto-iql-n32-divl` (este) | sim-square-narrow | difusion congelado | DIVL distribuido | MIT | 6171-6488/8000 |
| `sim-square-narrow-r03-auto-iql-n32-idql` | sim-square-narrow | difusion | IQL | no disponible | no disponible |
| Otras variantes Mulligan de la campana `square_narrow_r3` | sim-square-narrow | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables fuera de la familia Mulligan.

## Limitaciones y advertencias

- Es un agente específico para la tarea `sim-square-narrow` en simulación; no generaliza a otras tareas ni a entornos reales sin reentrenamiento.
- No es un modelo de lenguaje: no procesa texto, no tiene capacidades conversacionales ni multilingües.
- Los `.pt` son pickles de PyTorch; deben cargarse solo en entornos de confianza, como advierte la propia model card.
- El rendimiento varía entre semillas (77,1 % a 81,1 %), lo que implica que la elección de semilla afecta al resultado.
- No se documentan sesgos, tasas de alucinación ni limitaciones de contexto, porque no aplican a este tipo de modelo.
- La licencia es MIT, sin restricciones conocidas para uso comercial, pero el agente está entrenado y evaluado únicamente en simulación.
- No se proporcionan datos sobre parámetros, arquitectura interna del actor, hardware recomendado ni métricas de latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r03-auto-iql-n32-divl
- Checkpoint del actor congelado: https://huggingface.co/mulligan/sim-square-narrow-r03-auto-iql-n32-idql
- Organización Mulligan: https://huggingface.co/mulligan
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Datasets de rollouts: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-auto-iql-n32-policy-rollouts , https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-auto-iql-n32-policy-rollouts , https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-auto-iql-n32-policy-rollouts
- Paper: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Sitio del proyecto: https://mulligan.page
- Policy Arena: https://arena.mulligan.page
