# mulligan/sim-square-broad-r02-auto-iql-success-bc-n32-idql

## Resumen

`sim-square-broad-r02-auto-iql-success-bc-n32-idql` es un agente de control para robótica basado en estado (*state-based*) entrenado con el algoritmo IDQL (Implicit Diffusion Q-Learning) dentro del proyecto Mulligan, un banco de experimentos de aprendizaje por refuerzo offline para manipulación robótica. Lo publica el usuario `mulligan` en Hugging Face como parte de la campaña `sim-square-broad` (tarea de manipulación en simulador con observaciones de estado, no visión) y corresponde a la ronda R2, brazo `auto-iql-success-bc-n32`.

El modelo resuelve el problema de obtener políticas robustas a partir de datos offline mixtos: teleoperación humana de referencia, rollouts de políticas IQL previas y rollouts filtrados por éxito. La arquitectura es un actor de difusión para generar acciones combinado con un crítico escalar IQL que guía la selección de acciones; no es un modelo de lenguaje, sino un checkpoint de PyTorch (`policy.pt`) acompañado de normalizadores (`stats.json`).

Es relevante porque forma parte de un estudio reproducible (arXiv:2610.05882) con cinco semillas, evaluación sobre una rejilla de estados iniciales held-out de 30 000 rollouts por semilla y datos de éxito publicados, lo que permite comparar recetas de entrenamiento (teleop, IQL, filtrado por éxito) de manera cuantitativa y auditable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion con critico escalar IQL (IDQL); politica state-based |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; observaciones de estado por paso) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en precision nativa) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`, pickle) y `stats.json`; metadatos SHA-256 en `release.json` |

Datos adicionales de la model card:

| Campo | Valor |
|---|---|
| Tarea | `sim-square-broad` |
| Ronda de modelo | R2 |
| Brazo | `auto-iql-success-bc-n32` |
| Celda de campana | `square_broad_r2_auto_iql_success_bc_n32` |
| Semillas | 1, 2, 3, 4, 5 (una carpeta por semilla) |
| Paso de entrenamiento | 250001 |
| Tamano del repo | 1.4 GB |
| Pipeline | robotics |
| Descargas / likes | 0 / 0 |
| Creado / actualizado | 2026-09-28 / 2026-12-25 |

## Arquitectura y entrenamiento

El agente sigue el esquema IDQL: un actor de difusion que modela la distribucion de acciones y un critico escalar Q (familia IQL) que puntua las acciones candidatas para seleccionar la mejor. La politica opera sobre observaciones de estado (no vision) en la tarea `sim-square-broad`, sin idioma ni texto. No se especifican en la informacion disponible el numero de parametros, la profundidad de las redes ni los hiperparametros de difusion.

El entrenamiento se apoya en tres conjuntos de datos: `sim-square-broad-c00-teleop-baseline` (demostraciones de teleoperacion), `sim-square-broad-c01-auto-iql-n32-policy-rollouts` (rollouts de una politica IQL previa) y `sim-square-broad-c02-auto-iql-success-bc-n32-policy-rollouts` (rollouts filtrados por exito). El brazo `auto-iql-success-bc-n32` sugiere una receta que combina datos automaticos de IQL con aprendizaje por imitacion sobre transiciones exitosas, aunque los detalles exactos de la receta estan en el repositorio de codigo y en los `run-configs`, no en la model card. Se han entrenado cinco semillas hasta el paso 250001 y cada una tiene su configuracion de ejecucion correspondiente en `release/run-configs/`.

## Capacidades

- Generacion de acciones motrices continuas para la tarea de manipulacion simulada `sim-square-broad` a partir de observaciones de estado.
- Control de politica offline: seleccion de acciones guiada por el critico IQL sobre el actor de difusion.
- Reproducibilidad multi-semilla: cinco checkpoints independientes (semillas 1 a 5).
- Normalizacion autocontenida mediante `stats.json`, necesario para la inferencia.
- Evaluacion integrada: resultados por rollout disponibles en el dataset `sim-square-broad-r00-r03-eval`.
- No dispone de generacion de texto, razonamiento linguistico, codigo, tool calling, capacidades multilingues, vision ni audio.

## Casos de uso

- Investigacion en RL offline: usar los cinco checkpoints como linea base reproducible de IDQL en la tarea `sim-square-broad` para comparar con otras recetas de la misma campana.
- Aprendizaje por imitacion filtrado por exito: aprovechar el brazo `success-bc` para estudiar el efecto de entrenar solo con rollouts exitosos frente a la teleoperacion de referencia.
- Evaluacion estandarizada en simulador: ejecutar la politica sobre la rejilla de estados iniciales held-out de 30 000 rollouts por semilla y contrastar las tasas de exito publicadas (15 096 a 16 059 aciertos sobre 30 000).
- Estudio de variabilidad entre semillas: analizar la dispersion de rendimiento entre las cinco semillas (rango de 15 096 a 16 059 exitos) para estimar la robustez de la receta.
- Reentrenamiento y ablaciones: utilizar las configuraciones de ejecucion (`release/run-configs`) y los datasets referenciados para reproducir y modificar la receta de entrenamiento.
- Integracion en pipelines de simulacion: cargar `policy.pt` y `stats.json` en un bucle de control del simulador para validar el despliegue antes de trasladar la politica a entornos reales.
- Verificacion de integridad: comprobar los SHA-256 de `release.json` antes de cargar los checkpoints en un entorno confiable.

## Benchmarks y rendimiento

Evaluacion sobre la rejilla de estados iniciales held-out del dataset `sim-square-broad-r00-r03-eval`, con N = 32 por semilla y 30 000 rollouts por semilla:

| Semilla | N | Exitos | Tasa de exito |
|---|---|---|---|
| seed-1 | 32 | 15771 / 30000 | 52,57 % |
| seed-2 | 32 | 15896 / 30000 | 52,99 % |
| seed-3 | 32 | 15446 / 30000 | 51,49 % |
| seed-4 | 32 | 16059 / 30000 | 53,53 % |
| seed-5 | 32 | 15096 / 30000 | 50,32 % |

Media aproximada entre semillas: 52,18 % (calculada a partir de los datos publicados; la model card no la incluye). No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 1,4 GB e incluye cinco checkpoints y normalizadores, pero no se indica el tamano de cada red ni la precision.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el modelo es un checkpoint de PyTorch, por lo que puede ejecutarse en CPU o GPU segun el entorno, pero no se especifica requisito minimo.
- Opciones de despliegue: carga directa en PyTorch (el `.pt` es un pickle, cargar solo en entorno confiable); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.
- Nota de seguridad: los archivos `.pt` son pickles de PyTorch; cargarlos unicamente en un entorno de confianza.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Los otros brazos de la campana (`auto-iql-n32`, `teleop-baseline`, entre otros) son puntos de comparacion naturales dentro del proyecto Mulligan, pero sus resultados no se detallan en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sim-square-broad-r02-auto-iql-success-bc-n32-idql` | no disponible | no aplica | ~52,2 % de exito medio (5 semillas) | MIT | Hugging Face |
| Otros brazos de la campana `sim-square-broad` | no disponible | no aplica | no disponible | MIT | Hugging Face (`mulligan`) |

## Limitaciones y advertencias

- El modelo es especifico de la tarea `sim-square-broad` en simulador y de observaciones de estado; no generaliza a otras tareas ni a vision sin reentrenamiento.
- La politica esta entrenada offline; el rendimiento fuera de la distribucion de datos puede degradarse notablemente.
- No hay datos publicados sobre sesgos ni sobre comportamiento en entornos reales.
- Licencia MIT: permite uso comercial con atribucion, pero el autor advierte de que los `.pt` son pickles y deben cargarse solo en entornos confiables.
- La tasa de exito media ronda el 52 %, por lo que la politica no es adecuada para aplicaciones que exijan alta fiabilidad sin un filtrado o un mecanismo de supervisión adicional.
- La informacion de parametros, arquitectura detallada y requisitos de hardware no esta disponible en la model card; cualquier despliegue requiere revisar los `run-configs` del repositorio de codigo.

## Enlaces

- Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r02-auto-iql-success-bc-n32-idql
- Paper: https://arxiv.org/abs/2610.05882
- Repositorio de codigo: https://github.com/ankile/mulligan
- Proyecto: https://mulligan.page
- Evaluaciones: https://arena.mulligan.page
- Organizacion en Hugging Face: https://huggingface.co/mulligan
- Dataset `sim-square-broad-c00-teleop-baseline`: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline
- Dataset `sim-square-broad-c01-auto-iql-n32-policy-rollouts`: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-auto-iql-n32-policy-rollouts
- Dataset `sim-square-broad-c02-auto-iql-success-bc-n32-policy-rollouts`: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-auto-iql-success-bc-n32-policy-rollouts
- Dataset `sim-square-broad-c03-auto-iql-success-bc-n32-policy-rollouts`: https://huggingface.co/datasets/mulligan/sim-square-broad-c03-auto-iql-success-bc-n32-policy-rollouts
- Dataset de evaluacion `sim-square-broad-r00-r03-eval`: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
