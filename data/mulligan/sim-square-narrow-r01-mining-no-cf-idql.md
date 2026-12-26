# mulligan/sim-square-narrow-r01-mining-no-cf-idql

## Resumen

`sim-square-narrow-r01-mulligan-no-cf-idql` es un agente de control robotico basado en estados publicado por el autor `mulligan` dentro del proyecto Mulligan (arXiv:2610.05882), un marco de investigacion para el aprendizaje por refuerzo offline en tareas de manipulacion simulada. El modelo resuelve la tarea `sim-square-narrow`, un escenario de manipulacion (insercion en un cuadrado estrecho) del entorno de simulacion, y esta disenado para producir acciones a partir de observaciones de estado, sin vision.

Tecnicamente es una implementacion de IDQL (Implicit Q-Learning con actor de difusion): combina un actor de politica generativa por difusion con un critico escalar IQL. Se distribuye como checkpoint de PyTorch (`policy.pt`) acompanado de `stats.json` con los normalizadores, y contiene cinco semillas de entrenamiento (seed-1 a seed-5), cada una en su propia carpeta, todas en el paso de entrenamiento 150001.

Es relevante ahora porque forma parte de una campana experimental reproducible y abierta: los run-configs permiten reentrenar cada checkpoint, los datasets de entrenamiento estan publicados en la organizacion `mulligan` de Hugging Face y las evaluaciones se consultan en Policy Arena. La licencia MIT facilita su reutilizacion en investigacion y produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion (diffusion policy) con critico escalar IQL (IDQL), agente basado en estado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (agente de control; observacion de estado por paso) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en precision nativa) |
| Idiomas soportados | no disponible (modelo no linguistico; no aplica) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`) y normalizadores en `stats.json`; tamano del repo 1.4 GB |

## Arquitectura y entrenamiento

El modelo sigue el esquema IDQL: un actor de politica generativa basado en difusion que modela la distribucion de acciones, y un critico escalar entrenado con Implicit Q-Learning (IQL) que evalua acciones sin require estimar explicitamente el valor fuera de distribucion. La politica es state-based: consume observaciones del estado del entorno en lugar de imagenes, lo que reduce el coste computacional y la dependencia de datos visuales.

El entrenamiento corresponde a la campana `square_narrow_r1_mulligan_no_cf_human_only`, con el brazo `mulligan-no-cf` (sin "cf", segun la denominacion del autor) y datos de tres fuentes: `sim-square-narrow-c00-teleop-sobol` (teleoperacion con SOBOL), `sim-square-narrow-c01-dagger-mulligan-no-cf` (datos DAgger del propio Mulligan) y `sim-square-narrow-c01-sobol-policy-rollouts` (rollouts de politica). Se entrenan cinco semillas independientes (1 a 5) hasta el paso 150001, lo que permite medir la varianza entre semillas. No se proporciona informacion sobre el numero total de tokens o transiciones, la composicion exacta del dataset ni el uso de RLHF/DPO (no aplica en un agente de control).

## Capacidades

- Control robotico en simulacion: genera acciones para la tarea `sim-square-narrow` a partir de observaciones de estado.
- Politica generativa por difusion: modela distribuciones multimodales de acciones, adecuada para tareas con multiples estrategias validas.
- Aprendizaje por refuerzo offline: entrenado con datos de teleoperacion, DAgger y rollouts sin interaccion online durante el entrenamiento.
- Evaluacion por semillas: cinco checkpoints independientes para analisis de robustez y varianza.
- Reproducibilidad: run-configs asociados a cada semilla para reentrenar los checkpoints desde el codigo de Mulligan.
- No soporta tool calling, agentes linguisticos, razonamiento simbolico, vision ni capacidades multilingues (no es un modelo de lenguaje).

## Casos de uso

- Insercion de precision en simulacion: usar el agente para controlar un brazo robotico en la tarea `sim-square-narrow`, aprovechando el actor de difusion para manejar la incertidumbre en la alineacion.
- Evaluacion comparativa de algoritmos de RL offline: emplear los cinco checkpoints como linea base IDQL frente a otros brazos de la campana Mulligan (por ejemplo, variantes con "cf" o SOBOL).
- Generacion de datos de politica: los rollouts del agente pueden alimentar iteraciones de DAgger para mejorar la cobertura del dataset de entrenamiento.
- Validacion de pipelines de simulacion: integrar el checkpoint en el entorno simulado para comprobar la reproducibilidad de los resultados antes de pasar a hardware real.
- Investigacion en politicas de difusion para robotica: analizar el comportamiento del actor de difusion y del critico IQL en tareas de manipulacion con espacios de accion continuos.
- Benchmarking de eficiencia de entrenamiento: comparar el coste de entrenamiento de IQL+diffusion frente a alternativas como SAC o TD3+BC en el mismo entorno.
- Analisis de varianza entre semillas: usar los cinco seeds para cuantificar la estabilidad del algoritmo en una tarea de dificultad conocida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a Policy Arena (`https://arena.mulligan.page`) y al dataset de evaluacion `sim-square-narrow-r00-r03-eval` para consultar las metricas de la campana, pero los valores numericos no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 1.4 GB e incluye cinco checkpoints, por lo que cada checkpoint individual es considerablemente menor.
- GPU recomendadas: no disponible. Al ser un agente state-based con actor de difusion, es esperable que quepa en GPU consumer (RTX 3060/4070/4090), aunque no hay datos confirmados.
- Cabe en consumer GPU: probablemente si, pero no confirmado en la informacion disponible.
- Opciones de despliegue: carga directa en PyTorch (`policy.pt` + `stats.json`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un checkpoint de politica).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sim-square-narrow-r01-mulligan-no-cf-idql` | IDQL (actor difusion + critico IQL) | no disponible | no aplica | MIT | Hugging Face, 5 seeds |
| Otros brazos de la campana Mulligan (`cf`, SOBOL) | Variantes del mismo marco | no disponible | no aplica | MIT | Hugging Face (organizacion `mulligan`) |
| Alternativas de RL offline para robotica (SAC, TD3+BC, CQL) | Algoritmos de RL offline | no disponible | no aplica | variable | Implementaciones en el repo de Mulligan y literatura |

La comparativa detallada con numeros no esta disponible en la informacion proporcionada; las alternativas mas directas son los otros brazos de la misma campana Mulligan y los algoritmos de RL offline clasicos implementados en el codigo del proyecto.

## Limitaciones y advertencias

- Modelo especifico de una unica tarea (`sim-square-narrow`) y de un entorno simulado; no generaliza a otras tareas sin reentrenamiento.
- Basado en estado: no procesa imagenes ni texto, por lo que no sirve para tareas con observaciones visuales.
- Los checkpoints `.pt` son pickles de PyTorch: deben cargarse solo en entornos de confianza, tal como advierte la model card.
- No hay datos publicados de rendimiento en la informacion disponible; la calidad debe verificarse en Policy Arena o mediante el dataset de evaluacion.
- No se especifican sesgos, limitaciones de idioma ni restricciones adicionales de licencia mas alla de MIT (permite uso comercial con atribucion).
- El entrenamiento se limita a 150001 pasos y cinco semillas; puede no reflejar el rendimiento en regimenes mas largos o con mas datos.

## Enlaces

- Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r01-mining-no-cf-idql
- Paper: https://arxiv.org/abs/2610.05882
- Codigo: https://github.com/ankile/mulligan
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organizacion de datasets: https://huggingface.co/mulligan
- Dataset de teleoperacion: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-sobol
- Dataset DAgger: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-mulligan-no-cf
- Dataset de rollouts: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-sobol-policy-rollouts
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
