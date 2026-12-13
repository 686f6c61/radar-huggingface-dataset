# mulligan/sim-square-narrow-r01-sobol-no-cf-idql

## Resumen

sim-square-narrow-r01-sobol-no-cf-idql es un agente de control robotico basado en aprendizaje por refuerzo offline, publicado por el proyecto Mulligan. No es un modelo de lenguaje: se trata de una politica entrenada para resolver la tarea de simulacion `sim-square-narrow`, presumiblemente una tarea de manipulacion robotica en la que un efector debe encajar o insertar una pieza cuadrada en un hueco estrecho. El modelo se distribuye como un checkpoint de PyTorch (`policy.pt`) acompanado de ficheros de normalizacion (`stats.json`), con un total de 1,4 GB en el repositorio.

Tecnicamente implementa IDQL (Implicit Diffusion Q-Learning), un algoritmo de RL offline que combina un actor generativo basado en difusion con un critico escalar derivado de Implicit Q-Learning (IQL). El actor de difusion modela la distribucion de acciones, mientras que el critico IQL permite seleccionar entre las muestras generadas sin necesidad de interaccion online con el entorno. El checkpoint publicado corresponde al paso de entrenamiento 150001 y se ofrece en cinco semillas independientes (seed-1 a seed-5).

La relevancia de esta ficha es acotada: es un artefacto de investigacion reproducible dentro del ecosistema Mulligan, util para quien quiera replicar o comparar algoritmos de RL offline en tareas de robotica simulada, pero sin aplicacion directa como modelo de proposito general. La informacion disponible sobre arquitectura interna, datos y rendimiento es escasa y se limita a lo declarado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IDQL: actor de difusion con critico escalar IQL (redes neuronales; detalles de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; el "contexto" es el estado de observacion del entorno) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en coma flotante; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no aplica; modelo de control robotico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`) y normalizadores `stats.json`; hashes SHA-256 en `release.json` |

## Arquitectura y entrenamiento

El modelo es un agente IDQL, siguiendo el esquema de actor de difusion mas critico IQL. El actor genera acciones mediante un proceso de difusion, lo que permite representar distribuciones de acciones multimodales, algo relevante en tareas de manipulacion con multiples soluciones validas. El critico escalar IQL se emplea para puntuar las muestras del actor y seleccionar la accion de mayor valor esperado, evitando la consulta al entorno durante el entrenamiento. El checkpoint corresponde al paso 150001 y se publica en cinco semillas, lo que permite estimar la varianza entre ejecuciones.

El entrenamiento es offline y se nutre de tres conjuntos de datos declarados: `sim-square-narrow-c00-teleop-sobol` (demostraciones de teleoperacion), `sim-square-narrow-c01-dagger-sobol-no-cf` (datos de DAgger, es decir, agregacion de conjuntos de datos con correcciones) y `sim-square-narrow-c01-sobol-policy-rollouts` (rollouts de la politica). El sufijo "sobol" sugiere el uso de secuencias de Sobol para la exploracion o el muestreo, y "no-cf" indica ausencia de una variante de correccion o filtrado cuyo significado exacto no se documenta. No se especifican el numero de transiciones, la composicion exacta del dataset ni si hubo etapas de ajuste adicionales.

## Capacidades

- Control robotico en la tarea simulada `sim-square-narrow`, con entrada basada en estado (no se documenta entrada visual).
- Generacion de acciones multimodales mediante actor de difusion.
- Seleccion de acciones guiada por critico IQL (evaluacion de valor sin entorno online).
- Entrenamiento offline a partir de demostraciones y datos de DAgger.
- Reproducibilidad mediante cinco semillas y configuraciones de ejecucion referenciadas.
- No soporta tool calling, function calling, razonamiento multi-paso en lenguaje natural, vision, audio ni capacidades multilingues.

## Casos de uso

- Reproduccion de experimentos de RL offline: cargar `policy.pt` y `stats.json` de cada semilla para replicar los resultados del paso 150001 y medir la varianza entre semillas en la tarea `sim-square-narrow`.
- Comparacion de algoritmos: usar este agente IDQL como referencia frente a otras variantes (por ejemplo, las de la campana R0-R3 evaluadas en `sim-square-narrow-r00-r03-eval`) para estudiar el efecto del actor de difusion frente a politicas deterministas.
- Estudio de DAgger en simulacion: analizar como los datos de `c01-dagger-sobol-no-cf` complementan las demostraciones de teleoperacion en el rendimiento final del agente.
- Base para ajuste fino offline: partir de este checkpoint y reentrenar con nuevos datasets de la misma tarea usando las recetas del repositorio de codigo de Mulligan.
- Investigacion sobre seleccion de acciones con critico IQL: instrumentar el critico para estudiar como puntua las muestras del actor de difusion en estados de contacto estrecho.
- Docencia en robotica y RL: ejemplo concreto y reproducible de un pipeline completo (teleoperacion, DAgger, rollouts, entrenamiento offline y evaluacion) en una tarea de insercion con tolerancias ajustadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de exito, retornos medios ni comparaciones numericas; solo referencia el dataset de evaluacion `sim-square-narrow-r00-r03-eval`, cuyos resultados no se detallan en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio completo ocupa 1,4 GB e incluye cinco semillas, por lo que un unico checkpoint es sustancialmente menor y cabe con holgura en cualquier GPU consumer moderna.
- GPU recomendadas: no se especifican; al tratarse de una politica de control de baja latencia, una GPU consumer (por ejemplo, RTX 3060 o superior) es probablemente suficiente, aunque no hay datos confirmados.
- Cabe en GPU consumer: si, segun el tamano del repositorio, aunque no se documenta el consumo exacto en inferencia.
- Opciones de despliegue: carga directa del checkpoint PyTorch (`policy.pt`) con `stats.json` para la normalizacion; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Algoritmo | Tarea | Semillas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sim-square-narrow-r01-sobol-no-cf-idql | IDQL (difusion + IQL) | sim-square-narrow | 5 | MIT | Hugging Face |
| Otras variantes de la campana R0-R3 de Mulligan | no disponible | sim-square-narrow | no disponible | no disponible | referenciadas en `sim-square-narrow-r00-r03-eval` |
| Alternativas externas de RL offline para robotica | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos numericos de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especifico de una unica tarea simulada (`sim-square-narrow`); no generaliza a otras tareas sin reentrenamiento.
- Entrada basada en estado: no se documenta percepcion visual, lo que limita su traslado directo a un robot real con sensores visuales.
- Entrenamiento exclusivamente offline: el rendimiento depende de la cobertura del dataset; fuera de la distribucion de estados puede degradarse.
- No se publican metricas de exito ni comparaciones, por lo que no es posible evaluar su calidad relativa sin ejecutar la evaluacion.
- Los ficheros `.pt` son pickles de PyTorch: deben cargarse solo en entornos de confianza, tal como advierte el autor.
- Licencia MIT: permite uso comercial, pero no se ofrece garantia alguna sobre el comportamiento del agente en sistemas fisicos.
- No es un modelo de lenguaje ni soporta texto, codigo, vision o audio; cualquier uso fuera del control robotico simulado queda fuera de su alcance.
- No se documentan sesgos, pero al derivarse de datos de teleoperacion humana pueden heredarse sesgos de las demostraciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r01-sobol-no-cf-idql
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organizacion en Hugging Face: https://huggingface.co/mulligan
- Dataset de teleoperacion: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-sobol
- Dataset de DAgger: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-dagger-sobol-no-cf
- Dataset de rollouts de politica: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-sobol-policy-rollouts
- Dataset de evaluacion R0-R3: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
