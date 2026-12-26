# mulligan/sim-square-broad-r03-baseline-divl

## Resumen

`sim-square-broad-r03-baseline-divl` es un checkpoint de politica robótica basada en estado publicado por la organización Mulligan dentro del proyecto de investigación del mismo nombre (arXiv:2610.05882, código en github.com/ankile/mulligan). No es un modelo de lenguaje: es un agente para la tarea de simulación `sim-square-broad`, en su tercera ronda de entrenamiento (R3) y en el brazo `baseline` de la campaña `square_broad_r3_baseline_uniform_no_cf_human_only`.

El checkpoint combina un actor de difusión congelado (heredado de `sim-square-broad-r03-baseline-idql`) con un crítico distribucional DIVL, tal y como se describe en la model card («State-based agent with the parent's frozen diffusion actor and a distributional DIVL critic»). El repositorio pesa 1,4 GB e incluye cinco semillas independientes (seed-1 a seed-5), entrenadas hasta el paso 250001, con ficheros `policy.pt` y `stats.json`.

Su relevancia es metodológica: sirve como línea base reproducible de una campaña de aprendizaje por refuerzo offline/online con datos de teleoperación, rollouts de política y agregación DAgger, y viene acompañado de evaluaciones en rejilla de estados iniciales retenidos. Es un artefacto de investigación, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente basado en estado con actor de difusión congelado y crítico distribucional DIVL |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política de control, no modelo de secuencia) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo robótico, sin capacidades de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickles (`policy.pt`) y `stats.json`; metadatos en `release.json` |

Datos adicionales del repositorio: tarea `sim-square-broad`, ronda R3, brazo `baseline`, celda de campaña `square_broad_r3_baseline_uniform_no_cf_human_only`, semillas 1 a 5 (una carpeta por semilla), paso de entrenamiento 250001, tamaño del repo 1,4 GB, pipeline `robotics`.

## Arquitectura y entrenamiento

La model card describe el checkpoint como un agente basado en estado compuesto por dos piezas: un actor de difusión congelado procedente del modelo padre `sim-square-broad-r03-baseline-idql` y un crítico distribucional DIVL entrenado en esta ronda. No se detalla en la información disponible el número de capas, dimensión de las observaciones ni hiperparámetros del actor de difusión; tampoco se especifica si el crítico se usa en inferencia o solo durante el entrenamiento.

El entrenamiento se realizó sobre siete conjuntos de datos de la organización Mulligan: `sim-square-broad-c00-teleop-baseline` (teleoperación), `sim-square-broad-c01-baseline-policy-rollouts`, `sim-square-broad-c01-dagger-baseline`, `sim-square-broad-c02-baseline-policy-rollouts`, `sim-square-broad-c02-dagger-baseline`, `sim-square-broad-c03-baseline-policy-rollouts` y `sim-square-broad-c03-dagger-baseline`. Es decir, una mezcla de demostraciones humanas, rollouts de la política base y datos DAgger por ronda. No se indica el número de transiciones totales ni la composición porcentual, y no se menciona RLHF ni DPO (no aplican en este dominio). Las recetas de reentrenamiento y las configuraciones de ejecución (`release/run-configs/sim-square-broad-r03-baseline-divl__seed-N.json`) están en el repositorio de código de Mulligan, no en el repo de pesos.

## Capacidades

- Control robótico basado en estado en el entorno de simulación `sim-square-broad` (no hay indicio de entrada visual en la información disponible).
- Generación de acciones mediante un actor de difusión congelado, con pruebas sobre rejillas de estados iniciales retenidos.
- Integración con un crítico distribucional DIVL propio de la ronda R3 con brazo `baseline`.
- Reproducibilidad por semilla: cinco carpetas independientes (`seed-1` a `seed-5`), cada una con su configuración de ejecución asociada.
- Evaluación estandarizada contra el conjunto `sim-square-broad-r00-r03-eval` (32 tareas por semilla).
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes multi-paso ni capacidades multilingües: los tags de idioma figuran como no disponibles.

## Casos de uso

- Línea base de comparación en experimentos de RL offline: usar los cinco checkpoints para establecer el nivel de éxito de referencia antes de evaluar nuevas variantes de crítico, recompensa o mezcla de datos dentro de la campaña `sim-square-broad-r03`.
- Reproducción de resultados de la publicación arXiv:2610.05882: cada semilla y su configuración permiten recalcular las cifras publicadas sobre el conjunto `sim-square-broad-r00-r03-eval`.
- Estudio de varianza entre semillas: los cinco puntos de evaluación (entre 21.757 y 24.912 éxitos de 30.000) permiten caracterizar la dispersión del método sin cambiar de código.
- Investigación de critic-based policy improvement en robótica: el checkpoint permite congelar el actor y sustituir o analizar solo el crítico DIVL, aislando el efecto de esta componente.
- Generación de datos sintéticos de política para pipelines DAgger: la política base puede ejecutarse en simulación para producir los rollouts etiquetados que alimentan la siguiente ronda de entrenamiento.
- Validación de infraestructura de evaluación robótica: el conjunto de evaluación de 32 tareas y los ficheros de resultados por rollout sirven para verificar harness de simulación, reproducción de seed y agregación de métricas.
- Análisis de robustez ante estados iniciales retenidos: al estar evaluado sobre una rejilla de estados iniciales no vistos, es adecuado para estudiar generalización fuera de la distribución de las demostraciones de teleoperación.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a la rejilla de estados iniciales retenidos del conjunto `sim-square-broad-r00-r03-eval`, con N = 32 tareas por semilla. No hay benchmarks de lenguaje (MMLU, HumanEval, GSM8K) porque el modelo no es de texto.

| Dataset | Semilla | N | Exitos | Tasa de exito |
|---|---|---|---|---|
| sim-square-broad-r00-r03-eval | seed-1 | 32 | 24912/30000 | 83,04 % |
| sim-square-broad-r00-r03-eval | seed-2 | 32 | 23884/30000 | 79,61 % |
| sim-square-broad-r00-r03-eval | seed-3 | 32 | 23610/30000 | 78,70 % |
| sim-square-broad-r00-r03-eval | seed-4 | 32 | 21757/30000 | 72,52 % |
| sim-square-broad-r00-r03-eval | seed-5 | 32 | 23664/30000 | 78,88 % |

La media aritmética de las cinco semillas es de 23.565,4 éxitos sobre 30.000, es decir, un 78,55 % de tasa de éxito; la dispersión va de 72,52 % a 83,04 %. No se han publicado en la información disponible resultados de otros modelos comparables en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño de los ficheros (`policy.pt` por semilla) no se detalla, solo el total del repositorio (1,4 GB), del que hay que descontar cinco copias del actor congelado y metadatos.
- GPU recomendadas: no disponibles. No se especifica ni la arquitectura del entorno de simulación ni el soporte CUDA/ROCm.
- Ejecución en GPU de consumo: no confirmada; probablemente viable por el tamaño de los artefactos (agente basado en estado), pero la información no lo garantiza y depende del simulador, no solo del checkpoint.
- Opciones de despliegue: carga mediante PyTorch (los `.pt` son pickles de PyTorch y la model card recomienda cargarlos solo en un entorno de confianza). No hay formato GGUF, ONNX ni integración con vLLM, llama.cpp, Ollama o TGI: no aplican a este artefacto.
- Latencia y throughput: no disponibles. La evaluación reporta porcentajes de éxito, no tiempos por episodio.

## Comparativa con modelos similares

| Modelo | Tarea | Arquitectura | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| mulligan/sim-square-broad-r03-baseline-divl (este) | sim-square-broad | Actor de difusion congelado + critico DIVL | No disponible | No aplica | 78,55 % de media (5 semillas, 30.000 evaluaciones por semilla) | MIT | Repo 1,4 GB, 0 descargas, 0 likes |
| mulligan/sim-square-broad-r03-baseline-idql | sim-square-broad | Actor de difusion original (padre) | No disponible | No aplica | No disponible en la informacion proporcionada | MIT (organizacion Mulligan) | Repo citado como origen del actor |
| Otros brazos de la campana `square_broad_r3_*` | sim-square-broad | Variantes de critico o receta | No disponible | No aplica | No disponible en la informacion proporcionada | MIT (organizacion Mulligan) | Organizacion mulligan en Hugging Face |
| Alternativas de politica robotica generica | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

Solo se conocen comparables dentro del propio proyecto Mulligan; no se han encontrado en la información proporcionada referencias externas con datos de rendimiento equiparables.

## Limitaciones y advertencias

- Es un artefacto de investigación, no un modelo listo para producción: no hay garantía de robustez fuera del entorno `sim-square-broad` ni de transferencia al mundo real.
- Se desconoce el tamaño de parámetros y el coste de inferencia; planificar despliegue sin consultar el repositorio de código y las configuraciones de ejecución.
- Los `.pt` son pickles de PyTorch. Cargarlos ejecuta código arbitrario: usar solo en entornos confiables y, además, verificar las sumas SHA-256 registradas en `release.json`.
- Sin información sobre sesgos: no constan datos de composición demográfica ni de condiciones de simulación; el alcance de la evaluación se limita a una rejilla de estados iniciales retenidos de 32 tareas por semilla.
- Riesgo de sobreajuste a la distribución de demostraciones: los datos de entrenamiento son mayoritariamente teleoperación y rollouts de la propia política base (mezcla DAgger), lo que puede sesgar el comportamiento hacia las regiones visitadas por la política base.
- Varianza entre semillas apreciable: 10,5 puntos porcentuales de diferencia entre la mejor (seed-1) y la peor (seed-4). Informar de un solo seed puede sobreestimar el rendimiento.
- Populares y adopción nulos en el momento de la consulta (0 descargas, 0 likes): sin evidencia externa de uso comunitario ni de soporte.
- La licencia MIT permite uso comercial y modificación siempre que se conserve el aviso de copyright, pero no hay datos sobre patentes ni sobre condiciones de uso del simulador asociado, que es una dependencia separada.
- La model card está etiquetada como `robotics` y no declara idiomas: no esperar capacidades conversacionales.

## Enlaces

- Repositorio de pesos: https://huggingface.co/mulligan/sim-square-broad-r03-baseline-divl
- Organización de datasets: https://huggingface.co/mulligan
- Artículo: https://arxiv.org/abs/2610.05882
- Código: https://github.com/ankile/mulligan
- Sitio del proyecto: https://mulligan.page
- Arena de evaluaciones: https://arena.mulligan.page
- Modelo padre (actor congelado): https://huggingface.co/mulligan/sim-square-broad-r03-baseline-idql
- Dataset de evaluación: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Dataset de teleoperación: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline
- Rollouts de política (c01): https://huggingface.co/datasets/mulligan/sim-square-broad-c01-baseline-policy-rollouts
- DAgger (c01): https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-baseline
- Rollouts de política (c02): https://huggingface.co/datasets/mulligan/sim-square-broad-c02-baseline-policy-rollouts
- DAgger (c02): https://huggingface.co/datasets/mulligan/sim-square-broad-c02-dagger-baseline
- Rollouts de política (c03): https://huggingface.co/datasets/mulligan/sim-square-broad-c03-baseline-policy-rollouts
- DAgger (c03): https://huggingface.co/datasets/mulligan/sim-square-broad-c03-dagger-baseline
