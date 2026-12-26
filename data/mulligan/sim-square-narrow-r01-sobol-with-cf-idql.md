# mulligan/sim-square-narrow-r01-sobol-with-cf-idql

## Resumen

`sim-square-narrow-r01-sobol-with-cf-idql` es un agente de aprendizaje por refuerzo offline de tipo IDQL (*Implicit Diffusion Q-Learning*) para robótica, publicado por el usuario `mulligan` dentro del proyecto Mulligan (arXiv:2610.05882). El modelo resuelve la tarea simulada `sim-square-narrow`, probablemente una variante de inserción de una pieza cuadrada en una ranura estrecha, y se distribuye como checkpoint de PyTorch (`policy.pt`) junto con ficheros de normalización (`stats.json`).

El agente combina un actor de difusión con un crítico escalar IQL, un patrón habitual en RL offline para políticas multimodales sobre datos de demostración. La release corresponde a la ronda R1, brazo `sobol-with-cf`, con cinco semillas independientes (1 a 5), 150.001 pasos de entrenamiento y un tamaño de repositorio de 1,4 GB. Se entrenó exclusivamente con conjuntos de datos de teleoperación, DAgger con *cf* y rollouts de política del mismo entorno.

Su relevancia es de nicho: no es un modelo de lenguaje, sino una política de control entrenada para un entorno concreto. Es útil para investigadores de RL offline y manipulación robótica que quieran reproducir experimentos del benchmark Mulligan o comparar variantes de recogida de datos (teleoperación frente a DAgger) y algoritmos (IDQL). La licencia MIT facilita la reutilización, aunque los checkpoints son pickles de PyTorch y deben cargarse en entornos de confianza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion con critico escalar IQL (IDQL, RL offline) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (agente de control robotico) |
| Licencia | MIT |
| Formato de pesos | PyTorch checkpoint (`policy.pt`) y normalizadores JSON (`stats.json`) |

## Arquitectura y entrenamiento

El modelo es un agente IDQL: un actor generativo basado en difusion que modela la distribucion de acciones condicionada al estado, acoplado a un critico escalar entrenado con *Implicit Q-Learning*. Este esquema permite aprender politicas multimodales a partir de datos offline sin necesidad de interaccion en linea, seleccionando acciones de alta calidad mediante el critico. El checkpoint se acompaña de `stats.json`, que contiene las estadísticas de normalización de observaciones y acciones empleadas durante el entrenamiento.

Los datos de entrenamiento provienen de tres conjuntos del proyecto Mulligan: `sim-square-narrow-c00-teleop-sobol` (teleoperación), `sim-square-narrow-c01-dagger-sobol-with-cf` (DAgger con *cf*) y `sim-square-narrow-c01-sobol-policy-rollouts` (rollouts de política). La release incluye cinco semillas (1 a 5), cada una en su propia carpeta, con configuraciones de ejecución referenciadas en el repositorio de código de Mulligan (`release/run-configs/...`). El paso de entrenamiento registrado es 150.001. No se detalla en la información disponible el número de tokens, el volumen de episodios ni si se emplearon técnicas adicionales de regularización.

## Capacidades

- Generacion de acciones de control robotico en el entorno simulado `sim-square-narrow` a partir del estado de la observacion.
- Politica multimodal mediante actor de difusion, capaz de representar distribuciones de acciones no unimodales.
- Seleccion de acciones de alta calidad a partir de datos offline mediante el critico escalar IQL.
- Reproducibilidad por semilla: cinco checkpoints independientes (semillas 1-5).
- Evaluacion en el ecosistema Mulligan y registro de resultados en Policy Arena.
- Integracion con las recetas de reentrenamiento del repositorio de codigo de Mulligan.
- Soporte de tool calling: no aplica.
- Capacidades de agentes y razonamiento multi-paso: no disponible (es una politica de RL, no un LLM).
- Capacidades multilingues: no aplica.
- Capacidades especiales: no disponible (no se documentan modos adicionales en la informacion proporcionada).

## Casos de uso

- Investigacion en RL offline: usar el checkpoint como linea base IDQL para el entorno `sim-square-narrow` y comparar con otras variantes del proyecto Mulligan (por ejemplo, distintos brazos de recogida de datos).
- Reproduccion de experimentos del paper arXiv:2610.05882: cargar `policy.pt` y `stats.json` para replicar las metricas publicadas en Policy Arena.
- Comparacion de estrategias de datos: evaluar el efecto de combinar teleoperacion, DAgger y rollouts de politica en el rendimiento de la politica final.
- Estudio de robustez por semilla: analizar la varianza entre los cinco checkpoints (semillas 1-5) para estimar la estabilidad del entrenamiento IDQL.
- Generacion de datos sinteticos de politica: desplegar el agente en el simulador para generar rollouts adicionales que alimenten nuevos ciclos de entrenamiento o DAgger.
- Analisis de politicas multimodales: inspeccionar las muestras del actor de difusion para estudiar modos de accion en una tarea de insercion estrecha.
- Integracion en pipelines de evaluacion automatizada: conectar el checkpoint con el entorno de simulacion y el registro de metricas del proyecto Mulligan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a Policy Arena (`https://arena.mulligan.page`) y al conjunto de evaluacion `mulligan/sim-square-narrow-r00-r03-eval`, pero no se proporcionan cifras concretas de exito, recompensa o tasa de finalizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio es de 1,4 GB, lo que incluye los cinco checkpoints y los ficheros auxiliares.
- GPU recomendadas: no disponible; el modelo es una politica de control de tamano moderado, por lo que cualquier GPU con suficiente memoria para cargar `policy.pt` y ejecutar el simulador deberia ser suficiente.
- GPU de consumo: probablemente asequible en GPU consumer (RTX 4090, RTX 3090, etc.), aunque no se especifica en la informacion proporcionada.
- Opciones de despliegue: carga directa en PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada sobre otros modelos IDQL o politicas para el mismo entorno. El proyecto Mulligan publica otros brazos y rondas (por ejemplo, `sim-square-narrow-r00-r03-eval`), pero no se detallan sus metricas ni caracteristicas en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sim-square-narrow-r01-sobol-with-cf-idql` | no disponible | no disponible | no disponible | MIT | Hugging Face |
| Otras variantes del proyecto Mulligan | no disponible | no disponible | no disponible | MIT (presumible) | Hugging Face |

## Limitaciones y advertencias

- Modelo especifico de una tarea y un entorno: no es una politica generalizable sin reentrenamiento o adaptacion.
- No se documentan sesgos, pero al entrenarse con datos de teleoperacion y DAgger puede heredar los sesgos de las demostraciones humanas.
- Riesgo de alucinacion: no aplica en el sentido de LLM, pero la politica puede generar acciones fuera de distribucion ante estados no vistos.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa lenguaje natural.
- Licencia MIT: permite uso comercial y modificacion, pero sin garantias.
- Los ficheros `.pt` son pickles de PyTorch; deben cargarse solo en entornos de confianza, tal como advierte el autor.
- No se proporcionan metricas de rendimiento ni detalles de hardware en la informacion disponible.
- El modelo es offline y no incorpora mecanismos de seguridad para despliegue en robots fisicos sin validacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r01-sobol-with-cf-idql
- Paper: https://arxiv.org/abs/2610.05882
- Codigo: https://github.com/ankile/mulligan
- Proyecto: https://mulligan.page
- Policy Arena: https://arena.mulligan.page
- Datasets:
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-sobol
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-sobol-with-cf
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-sobol-policy-rollouts
  - https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Organizacion: https://huggingface.co/mulligan
