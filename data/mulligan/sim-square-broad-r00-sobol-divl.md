# mulligan/sim-square-broad-r00-sobol-divl

## Resumen

`sim-square-broad-r00-sobol-divl` es un agente de control basado en estado para la tarea de simulacion `sim-square-broad`, publicado por el usuario `mulligan` dentro de la iniciativa Mulligan. No es un modelo de lenguaje: es una politica de robotica (pipeline `robotics`) que combina un actor de difusion congelado, heredado de `sim-square-broad-r00-sobol-idql`, con un critico distribuicional DIVL. El artefacto publicado (`policy.pt`, `stats.json`) contiene cinco semillas de entrenamiento en carpetas independientes (`seed-1` a `seed-5`), todas en el paso de entrenamiento 250001.

El modelo resuelve el problema de aprender una politica de control robusta en un entorno simulado a partir de datos de teleoperacion (`sim-square-broad-c00-teleop-sobol`). Su relevancia es acotada: se trata de un checkpoint de investigacion en fase R0 de una campana de experimentacion, con evaluaciones sobre una rejilla de estados iniciales reservada y resultados de exito cercanos al 50 % en todos los seeds. El repositorio ocupa 1,4 GB y se distribuye bajo licencia MIT.

No se dispone de informacion sobre arquitectura de red, numero de parametros, contexto ni idiomas, ya que la model card no los detalla y el modelo no es de tipo linguistico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion congelado + critico distribuicional DIVL (agente basado en estado); detalles de red no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica; agente de control basado en estado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`) y `stats.json`; SHA-256 en `release.json` |
| Tarea | `sim-square-broad` |
| Ronda de modelo | R0 |
| Brazo experimental | sobol |
| Celula de campana | `square_broad_r0_sobol` |
| Semillas | 1, 2, 3, 4, 5 (una carpeta por semilla) |
| Paso de entrenamiento | 250001 |
| Tamano del repositorio | 1,4 GB |
| Pipeline | robotics |
| Dataset de entrenamiento | `mulligan/sim-square-broad-c00-teleop-sobol` |

## Arquitectura y entrenamiento

El agente combina dos componentes: un actor de difusion congelado, tomado del modelo `sim-square-broad-r00-sobol-idql`, y un critico distribuicional DIVL. La model card no especifica el numero de capas, dimensiones ni parametros de ninguno de los dos componentes. El entrenamiento se realizo sobre el dataset de teleoperacion `sim-square-broad-c00-teleop-sobol` y alcanzo el paso 250001 en los cinco seeds publicados.

Cada semilla tiene su propio fichero de configuracion de ejecucion (`release/run-configs/sim-square-broad-r00-sobol-divl__seed-N.json`), ubicado en el repositorio de codigo de Mulligan, donde las recetas permiten reentrenar cada checkpoint. No se documenta en la informacion disponible el numero de tokens, episodios o transiciones utilizadas, ni si hubo tecnicas de regularizacion o ajuste adicionales mas alla del esquema DIVL.

## Capacidades

- Control de politica en el entorno simulado `sim-square-broad` a partir de observaciones de estado.
- Ejecucion de una politica de difusion congelada guiada por un critico distribuicional DIVL.
- Evaluacion reproducible mediante rejilla de estados iniciales reservada y datos de rollouts por episodio.
- Multiples semillas entrenadas (cinco) para analizar varianza entre ejecuciones.
- No soporta generacion de texto, codigo, vision, audio, tool calling ni razonamiento multi-paso: no es un modelo de lenguaje.
- No dispone de capacidades multilingues.

## Casos de uso

- Evaluacion comparativa de algoritmos de aprendizaje por refuerzo: el checkpoint sirve como referencia R0 del brazo `sobol` para comparar DIVL frente a IDQL y otras variantes dentro de la misma campana, usando la rejilla de estados iniciales reservada.
- Analisis de varianza entre semillas: al publicar cinco seeds con el mismo paso de entrenamiento (250001), permite medir la dispersion de la tasa de exito entre ejecuciones (del 50,95 % al 55,45 % en los datos de evaluacion).
- Reproduccion de experimentos: las configuraciones de ejecucion y las recetas del repositorio de Mulligan permiten reentrenar cada checkpoint y verificar los resultados publicados.
- Punto de partida para ajuste fino o destilacion: al mantener el actor congelado y sustituir o reentrenar el critico DIVL, se puede estudiar el efecto del critico sobre una politica de difusion ya entrenada.
- Validacion de infraestructura de simulacion robotica: el entorno `sim-square-broad` y los rollouts asociados permiten probar pipelines de evaluacion antes de escalar a tareas mas complejas.
- Referencia en estudios de seleccion de politica: el critico distribuicional puede emplearse para puntuar acciones candidatas del actor en el entorno simulado, un caso de uso habitual en algoritmos de tipo actor-critico con actor de difusion.

## Benchmarks y rendimiento

La model card publica resultados de evaluacion sobre una rejilla de estados iniciales reservada (`sim-square-broad-r00-r03-eval`), con N = 32 por semilla y 30000 rollouts por semilla:

| Dataset | Semilla | N | Exitos |
|---|---|---|---|
| sim-square-broad-r00-r03-eval | seed-1 | 32 | 15620/30000 (52,07 %) |
| sim-square-broad-r00-r03-eval | seed-2 | 32 | 15284/30000 (50,95 %) |
| sim-square-broad-r00-r03-eval | seed-3 | 32 | 15744/30000 (52,48 %) |
| sim-square-broad-r00-r03-eval | seed-4 | 32 | 15551/30000 (51,84 %) |
| sim-square-broad-r00-r03-eval | seed-5 | 32 | 16635/30000 (55,45 %) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es de tipo linguistico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,4 GB, pero la model card no desglosa el tamano de cada checkpoint ni el consumo en memoria durante la inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; no se especifica si la politica puede ejecutarse en GPU consumer o requiere entorno de simulacion con GPU dedicada.
- Opciones de despliegue: carga directa de ficheros `.pt` con PyTorch en un entorno de confianza (la model card advierte que son pickles de PyTorch). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sim-square-broad-r00-sobol-divl | Agente de control (actor de difusion + critico DIVL) | no disponible | no aplica | Exito ~51-55 % en evaluacion reservada | MIT | Hugging Face |
| sim-square-broad-r00-sobol-idql | Agente de control (IDQL) | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Otros modelos de la campana Mulligan (R0) | Agentes de control | no disponible | no aplica | no disponible | no disponible | Hugging Face (organizacion `mulligan`) |

La unica alternativa identificada en la informacion disponible es el modelo padre `sim-square-broad-r00-sobol-idql`, del que procede el actor congelado. No se dispone de datos de rendimiento de ese modelo ni de otros comparables de la misma tarea.

## Limitaciones y advertencias

- Es un checkpoint de investigacion en fase R0, no un modelo listo para produccion.
- La tasa de exito en evaluacion reservada ronda el 50-55 %, lo que indica un rendimiento limitado y dependiente del entorno simulado.
- Los ficheros `.pt` son pickles de PyTorch; deben cargarse solo en entornos de confianza, segun advierte la propia model card.
- La arquitectura, el numero de parametros y los requisitos de hardware no estan documentados, lo que dificulta la reproduccion independiente.
- El modelo esta ligado a la tarea `sim-square-broad` y al dataset `sim-square-broad-c00-teleop-sobol`; no se ha validado su transferencia a otros entornos.
- No es un modelo de lenguaje: no tiene capacidades de generacion de texto, codigo, vision, tool calling ni multilingues.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del agente fuera del entorno de evaluacion.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de contexto porque no aplican a este tipo de artefacto; si aplican consideraciones de seguridad en robotica real que no se detallan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r00-sobol-divl
- Modelo padre (actor congelado): https://huggingface.co/mulligan/sim-square-broad-r00-sobol-idql
- Dataset de entrenamiento: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-sobol
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Organizacion Mulligan en Hugging Face: https://huggingface.co/mulligan
- Sitio del proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
