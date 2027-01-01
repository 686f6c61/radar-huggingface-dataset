# mulligan/sim-square-broad-r02-mulligan-idql

## Resumen

`mulligan/sim-square-broad-r02-mulligan-idql` es un agente de control robotico basado en estados (state-based) entrenado con el algoritmo IDQL (Implicit Q-Learning con actor de difusion) para la tarea simulada `sim-square-broad`. Forma parte del proyecto Mulligan, una campana de experimentacion en robotica que compara distintas recetas de aprendizaje por refuerzo offline y por imitacion sobre un conjunto comun de tareas y evaluaciones. El modelo lo publica la organizacion `mulligan` en Hugging Face y se distribuye con licencia MIT.

El repositorio contiene cinco checkpoints, uno por semilla (seed-1 a seed-5), en formato PyTorch (`policy.pt`) junto con ficheros `stats.json` de normalizacion. Cada checkpoint corresponde a un paso de entrenamiento de 250001 y a la celda de campana `square_broad_r2_mulligan_with_cf_human_only`. El pipeline declarado es `robotics` y el tamano total del repositorio es de 1.4 GB.

Su relevancia actual es metodologica: ofrece una referencia reproducible de IDQL (actor de difusion con critico escalar IQL) sobre datos que combinan teleoperacion, DAgger y rollouts de politica, con evaluaciones publicadas sobre una rejilla de estados iniciales no vistos (30000 episodios por semilla, con tasas de exito en torno al 82 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion con critico escalar IQL (IDQL), agente state-based |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre observaciones de estado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`, pickle de PyTorch) + `stats.json` |

## Arquitectura y entrenamiento

El modelo implementa IDQL: un actor generativo de tipo diffusion policy que modela la distribucion de acciones condicionada al estado, acoplado a un critico escalar entrenado con Implicit Q-Learning (IQL). La extraccion de acciones se realiza muestreando del actor de difusion y seleccionando las candidatas con mayor valor segun el critico. El agente es state-based, es decir, consume observaciones de estado del simulador en lugar de imagenes. No se dispone en la informacion proporcionada de detalles sobre el numero de capas, dimensiones de las redes, pasos de difusion ni hiperparametros concretos.

El entrenamiento se realizo durante 250001 pasos sobre cinco datasets: `sim-square-broad-c00-teleop-sobol` (teleoperacion), `sim-square-broad-c01-dagger-mulligan` y `sim-square-broad-c02-dagger-mulligan` (datos DAgger), y `sim-square-broad-c01-sobol-policy-rollouts` y `sim-square-broad-c02-mulligan-policy-rollouts` (rollouts de politica). La celda de campana es `square_broad_r2_mulligan_with_cf_human_only`. Se publican cinco semillas (1 a 5), cada una en su propia carpeta, con su configuracion de ejecucion referenciada en el repositorio de codigo de Mulligan. No se indica en la informacion disponible el numero total de transiciones, la composicion exacta del dataset ni si se aplicaron tecnicas adicionales de filtrado o reetiquetado.

## Capacidades

- Control robotico en simulacion para la tarea `sim-square-broad` a partir de observaciones de estado.
- Generacion de acciones multimodales mediante actor de difusion, adecuada para tareas con demostraciones heterogeneas.
- Seleccion de acciones guiada por valor (critico IQL), lo que permite filtrar acciones fuera de distribucion en datos offline.
- Entrenamiento offline y offline-to-online sobre mezclas de teleoperacion, DAgger y rollouts de politica.
- Evaluacion reproducible mediante rejilla de estados iniciales no vistos (30000 episodios por semilla).
- No soporta tool calling, agentes conversacionales, vision, audio ni capacidades multilingues.

## Casos de uso

- Investigacion en aprendizaje por refuerzo offline: usar los cinco checkpoints como linea base reproducible de IDQL para comparar con otras recetas (IQL, CQL, diffusion policy pura) sobre la misma tarea y rejilla de evaluacion.
- Desarrollo de politicas de manipulacion en simulador: emplear el agente como politica inicial para tareas de tipo `square` antes de transferir a un entorno real o a un simulador de mayor fidelidad.
- Generacion de datos sinteticos de rollout: ejecutar la politica en el simulador para producir trayectorias adicionales que alimenten nuevas rondas de DAgger o de entrenamiento offline.
- Estudio de robustez entre semillas: los cinco checkpoints permiten medir varianza de rendimiento entre semillas (tasas de exito entre 24547/30000 y 24829/30000) y analizar estabilidad del entrenamiento.
- Integracion en pipelines de evaluacion automatica: el formato `policy.pt` + `stats.json` se carga directamente en PyTorch, lo que facilita su inclusion en scripts de evaluacion por lotes sobre la rejilla de estados iniciales.
- Analisis de mezcla de datos: comparar el efecto de combinar teleoperacion, DAgger y rollouts de politica frente a recetas con solo datos humanos, reutilizando la misma configuracion de campana.
- Reproduccion de articulos: los run-configs del repositorio de codigo permiten reentrenar cada checkpoint y verificar los resultados publicados en Policy Arena.

## Benchmarks y rendimiento

Evaluacion sobre la rejilla de estados iniciales no vistos del dataset `sim-square-broad-r00-r03-eval` (30000 episodios por semilla):

| Semilla | Episodios | Exitos | Tasa de exito |
|---|---|---|---|
| seed-1 | 30000 | 24664 | 82,21 % |
| seed-2 | 30000 | 24829 | 82,76 % |
| seed-3 | 30000 | 24547 | 81,82 % |
| seed-4 | 30000 | 24601 | 82,00 % |
| seed-5 | 30000 | 24587 | 81,96 % |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con otras recetas en la misma tabla) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio ocupa 1.4 GB en disco repartidos entre cinco checkpoints, por lo que cada checkpoint individual es previsiblemente pequeno (del orden de cientos de MB), pero no se confirma el tamano exacto por checkpoint.
- GPU recomendadas: no disponible; al tratarse de un agente state-based con actor de difusion, es esperable que funcione en GPU de gama media, pero no hay datos publicados.
- Encaje en GPU de consumo: no confirmado; no se especifica.
- Opciones de despliegue: carga directa en PyTorch (`policy.pt` y `stats.json`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible. El coste por accion dependera del numero de pasos de difusion y del muestreo de candidatas, datos no publicados.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mulligan/sim-square-broad-r02-mulligan-idql | IDQL state-based (actor de difusion + critico IQL) | no disponible | no aplica | ~82 % de exito en 30000 episodios por semilla | MIT | Hugging Face (5 semillas) |
| Otras recetas de la campana Mulligan (misma tarea, mismo round) | no disponible en la informacion proporcionada | no disponible | no aplica | no disponible | no disponible | no disponible |
| Diffusion Policy estandar | no disponible (no se aportan datos) | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al entrenarse con datos de teleoperacion y DAgger de una unica tarea (`sim-square-broad`), la politica puede heredar sesgos de las demostraciones humanas y de la distribucion de estados visitada.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero si existe riesgo de generalizacion fuera de distribucion cuando el estado observado se aleja de los datos de entrenamiento.
- Limitaciones de contexto o idioma: el modelo no procesa texto ni lenguaje; no tiene ventana de contexto. Su ambito es exclusivamente la tarea simulada indicada.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificacion y redistribucion con atribucion y sin garantia. Verificar los terminos de los datasets asociados antes de reutilizarlos en productos.
- Caveat de seguridad: los ficheros `.pt` son pickles de PyTorch; deben cargarse solo en entornos de confianza, tal como advierte la propia model card.
- Reproducibilidad: los run-configs viven en el repositorio de codigo de Mulligan, no en el repositorio de Hugging Face; sin ellos no se puede reentrenar exactamente.
- Ausencia de datos: no se publican numero de parametros, hiperparametros de difusion, requisitos de hardware ni latencias, lo que limita la evaluacion de coste en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r02-mulligan-idql
- Proyecto Mulligan: https://mulligan.page
- Articulo (arXiv:2610.05882): https://arxiv.org/abs/2610.05882
- Codigo: https://github.com/ankile/mulligan
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organizacion en Hugging Face: https://huggingface.co/mulligan
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Dataset c00 teleop: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol
- Dataset c01 DAgger: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-mulligan
- Dataset c01 rollouts: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-sobol-policy-rollouts
- Dataset c02 DAgger: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-dagger-mulligan
- Dataset c02 rollouts: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-mulligan-policy-rollouts
