# mulligan/sim-square-narrow-r01-auto-iql-success-bc-n32-idql

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un agente de control robotico entrenado con aprendizaje por refuerzo offline. Se trata de un checkpoint IDQL (Implicit Diffusion Q-Learning) para la tarea de manipulacion `sim-square-narrow`, que consiste en insertar una pieza cuadrada en un orificio estrecho dentro de un entorno simulado. El modelo combina un actor de difusion con un critico escalar IQL (Implicit Q-Learning) y trabaja exclusivamente sobre observaciones de estado, sin vision ni texto.

Lo desarrolla el usuario `mulligan` en el marco del proyecto Mulligan, una infraestructura de evaluacion de politicas de robotica que publica checkpoints, datasets de rollouts y resultados en su Policy Arena. La ficha corresponde a la ronda R1 del brazo experimental `auto-iql-success-bc-n32`, con cinco semillas independientes entrenadas hasta el paso 150001 y evaluadas sobre una rejilla de estados iniciales retenidos.

Su relevancia es metodologica: permite reproducir y comparar recetas de RL offline sobre un mismo entorno, con datasets de teleoperacion y de rollouts de politica claramente identificados, y ofrece tasas de exito medidas sobre 8000 rollouts por semilla. El tamano del repositorio (1,4 GB) corresponde a los cinco checkpoints PyTorch mas los normalizadores, no a pesos de un transformer de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IDQL: actor de difusion con critico escalar IQL (aprendizaje por refuerzo offline) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre observaciones de estado) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en coma flotante, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no aplica (entrada de estado numerico, sin interfaz de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`, pickle) y `stats.json` con normalizadores |

## Arquitectura y entrenamiento

El agente sigue la formulacion IDQL: un actor generativo de difusion que modela la distribucion de acciones y un critico Q escalar entrenado con IQL, que evita consultar acciones fuera del dataset mediante expectile regression. La politica final selecciona acciones muestreadas por el actor y filtradas por el critico. El checkpoint incluye `policy.pt` y `stats.json`, con los normalizadores de observaciones y acciones necesarios para la inferencia.

El entrenamiento parte de dos datasets: `sim-square-narrow-c00-teleop-baseline`, con demostraciones de teleoperacion, y `sim-square-narrow-c01-auto-iql-n32-policy-rollouts`, con rollouts generados por una politica IQL previa (brazo `n32`). El nombre del brazo (`success-bc-n32`) sugiere un componente de imitation learning filtrado por exito sobre esos rollouts, aunque la model card no detalla la receta exacta; los ficheros de configuracion referenciados viven en el repositorio de codigo de Mulligan. Se publican cinco semillas (1 a 5) entrenadas hasta el paso 150001, lo que permite medir varianza entre ejecuciones.

## Capacidades

- Control robotico de insercion precisa en simulacion para la tarea `sim-square-narrow`.
- Politica de accion continua a partir de observaciones de estado; no procesa imagenes ni texto.
- Aprendizaje por refuerzo offline: no requiere interaccion en linea durante el entrenamiento.
- Evaluacion reproducible sobre rejilla de estados iniciales retenidos, con resultados por rollout publicados.
- Multiples semillas para analisis de estabilidad y comparacion estadistica.
- Sin soporte de tool calling, agentes de lenguaje, razonamiento multi-paso simbolico ni capacidades multilingues.

## Casos de uso

- Investigacion en RL offline: usar los cinco checkpoints como linea base reproducible para comparar nuevas recetas (por ejemplo, variantes de critico o de actor de difusion) sobre el mismo entorno y la misma rejilla de evaluacion.
- Estudio de varianza entre semillas: las tasas de exito por semilla (de 5645/8000 a 5984/8000) permiten estimar la dispersion del algoritmo y dimensionar correctamente experimentos futuros.
- Destilacion o imitation learning: el checkpoint puede actuar como profesor para generar rollouts etiquetados por exito, como ya se hizo en el dataset `c02`.
- Simulacion a gran escala: al ser una politica ligera basada en estado, puede ejecutarse en paralelo en muchos entornos simulados para generar datos sin coste de GPU elevado.
- Benchmarking de infraestructura: integrar el agente en el Policy Arena de Mulligan para validar pipelines de evaluacion y comparar brazos experimentales.
- Transferencia sim-to-real como paso previo: servir de punto de partida para experimentos de adaptacion al mundo real en tareas de insercion con holgura estrecha, aunque requeriria validacion adicional.

## Benchmarks y rendimiento

Resultados de evaluacion sobre la rejilla de estados iniciales retenidos del dataset `sim-square-narrow-r00-r03-eval`, con N=32 estados iniciales por semilla:

| Semilla | Estados iniciales (N) | Exitos / rollouts | Tasa de exito |
|---|---|---|---|
| seed-1 | 32 | 5984/8000 | 74,80 % |
| seed-2 | 32 | 5862/8000 | 73,28 % |
| seed-3 | 32 | 5645/8000 | 70,56 % |
| seed-4 | 32 | 5915/8000 | 73,94 % |
| seed-5 | 32 | 5872/8000 | 73,40 % |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; al tratarse de una politica de estado de red pequena, es esperable que quepa en cualquier GPU consumer, pero la model card no publica el numero de parametros ni el consumo medido.
- GPU recomendadas: no especificadas por el autor; cualquier GPU con soporte PyTorch es suficiente para inferencia.
- GPU consumer: previsiblemente si, dado el tamano reducido del checkpoint frente a los 1,4 GB totales del repositorio (que incluyen cinco semillas).
- Opciones de despliegue: carga directa de `policy.pt` con PyTorch en un entorno de confianza; no hay conversion a GGUF, ONNX ni integracion con vLLM, llama.cpp u Ollama, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tarea | Semillas | Tasa de exito | Licencia |
|---|---|---|---|---|---|
| Este modelo (`sim-square-narrow-r01-auto-iql-success-bc-n32-idql`) | IDQL (difusion + IQL) | sim-square-narrow | 5 | 70,56-74,80 % | MIT |
| Otros brazos de la campana Mulligan R1 | no disponible en la informacion | sim-square-narrow | no disponible | no disponible | MIT (previsiblemente) |
| Politicas IQL previas (`n32`) usadas como fuente de datos | IQL | sim-square-narrow | no disponible | no disponible | no disponible |

No se dispone de datos publicados de alternativas externas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: solo resuelve `sim-square-narrow` con observaciones de estado; no generaliza a otras tareas ni a entradas visuales o de lenguaje.
- Riesgo de sobreajuste al simulador: el rendimiento en el mundo real no esta validado y probablemente degrade por diferencias de dinamica y ruido de sensores.
- Varianza entre semillas de hasta 4,2 puntos porcentuales, relevante para decisiones de produccion.
- Los ficheros `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza; el autor lo advierte explicitamente.
- La receta de entrenamiento completa no esta en la model card, sino en el repositorio de codigo de Mulligan; sin el, la reproducibilidad queda condicionada.
- Licencia MIT permite uso comercial, pero no hay garantias de rendimiento ni soporte; el modelo se publica como material de investigacion.
- Sin informacion sobre sesgos, alucinacion o limitaciones de idioma, que no aplican a este tipo de modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r01-auto-iql-success-bc-n32-idql
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organizacion en Hugging Face: https://huggingface.co/mulligan
- Dataset de teleoperacion: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Dataset de rollouts IQL: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-auto-iql-n32-policy-rollouts
- Dataset de rollouts referenciado: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-auto-iql-success-bc-n32-policy-rollouts
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
