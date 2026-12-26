# mulligan/sim-square-narrow-r03-auto-iql-success-bc-n32-divl

## Resumen

`mulligan/sim-square-narrow-r03-auto-iql-success-bc-n32-divl` es un agente basado en estado para la tarea de robotica simulada `sim-square-narrow`, publicado por el proyecto Mulligan dentro de su campana de experimentacion. El modelo combina un actor difusion congelado, heredado del checkpoint `sim-square-narrow-r03-auto-iql-success-bc-n32-idql`, con un critico distribucional DIVL; los pesos se distribuyen en `policy.pt` junto con `stats.json`.

Pertenece a la ronda R3 y al brazo `auto-iql-success-bc-n32`, con cinco semillas (una carpeta por semilla) y un total de 150001 pasos de entrenamiento. El repo ocupa 1,4 GB e incluye una evaluacion sobre una rejilla de estados iniciales held-out con 8000 rollouts por semilla, en la que los cinco checkpoints logran entre el 76,6 % y el 78,7 % de exito.

Es relevante como artefacto reproducible de investigacion en aprendizaje por refuerzo offline y por imitacion: el codigo, los datos de entrenamiento y las configuraciones de ejecucion estan publicados bajo licencia MIT, lo que permite auditar y reentrenar cada checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion congelado con critico distribucional DIVL (no es un LLM; agente basado en estado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (politica sobre estado, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`policy.pt`), mas `stats.json` y `release.json` con SHA-256 |

## Arquitectura y entrenamiento

El modelo es un agente de control para la tarea `sim-square-narrow` que toma observaciones de estado y produce acciones. El actor es un modelo de difusion congelado procedido del checkpoint `sim-square-narrow-r03-auto-iql-success-bc-n32-idql`; sobre esa politica se entrena un critico de valor distribucional DIVL, una variante de aprendizaje de valores para refuerzo offline y por imitacion. No se dispone de detalles sobre el numero de capas, dimensiones de la red ni funcion de perdida en la informacion publicada.

El entrenamiento se realizo en 150001 pasos y se documentan cinco semillas independientes (`seed-1` a `seed-5`), cada una con su configuracion JSON en `release/run-configs/`. Los datos proceden de cuatro conjuntos publicados por la organizacion mulligan: `c00-teleop-baseline`, `c01-auto-iql-n32-policy-rollouts`, `c02-auto-iql-success-bc-n32-policy-rollouts` y `c03-auto-iql-success-bc-n32-policy-rollouts`. El autor no detalla el numero total de transiciones ni la composicion exacta de cada dataset.

## Capacidades

- Control robotico en simulacion para la tarea de ajuste de un cuadrado en un espacio estrecho (`sim-square-narrow`).
- Aprendizaje por refuerzo offline e imitacion a partir de demostraciones de teleoperado y rollouts de politica.
- Estimacion de valor distribucional mediante critico DIVL.
- Ejecucion reproducible con cinco semillas y configuraciones de ejecucion publicadas.
- Evaluacion sistematica sobre rejillas de estados iniciales held-out (8000 rollouts por semilla).
- No soporta generacion de texto, codigo, vision ni tool calling: es una politica de accion, no un modelo generativo de lenguaje.

## Casos de uso

- Investigacion en refuerzo offline: usar el checkpoint como linea base DIVL sobre actor de difusion congelado para comparar metodos de aprendizaje de valor en la tarea `sim-square-narrow`.
- Reproduccion de resultados: descargar los cinco seeds y las configuraciones de `release/run-configs` para reentrenar y verificar la tasa de exito reportada.
- Comparacion de campanas: contrastar el brazo `auto-iql-success-bc-n32` con otros brazos de la misma ronda R3 del proyecto Mulligan usando la misma rejilla de evaluacion.
- Analisis de sensibilidad a semilla: medir la varianza entre seeds (72,1 % a 78,7 % en la rejilla compartida) para estudiar la estabilidad del entrenamiento.
- Entorno de simulacion para politicas de manipulacion: integrar `policy.pt` en el simulador y evaluar rollouts sobre nuevos estados iniciales.
- Docencia y formacion: ejemplo end-to-end de aprendizaje offline con datos de teleoperado y rollouts sinteticos, con codigo y datos abiertos.

## Benchmarks y rendimiento

Resultados de evaluacion publicados por el autor sobre el dataset `sim-square-narrow-r00-r03-eval` (rejilla de estados iniciales held-out, 32 rollouts por estado, 8000 rollouts por semilla):

| Semilla | Evaluacion | Rollouts | Exitos | Tasa de exito |
|---|---|---|---|---|
| seed-1 | sim-square-narrow-r00-r03-eval | 8000 | 6128 | 76,6 % |
| seed-2 | sim-square-narrow-r00-r03-eval | 8000 | 6151 | 76,9 % |
| seed-3 | sim-square-narrow-r00-r03-eval | 8000 | 6179 | 77,2 % |
| seed-4 | sim-square-narrow-r00-r03-eval | 8000 | 6298 | 78,7 % |
| seed-5 | sim-square-narrow-r00-r03-eval | 8000 | 6189 | 77,4 % |

No se han publicado resultados de MMLU, HumanEval ni GSM8K, que no aplican a este tipo de modelo. No se han publicado comparativas con otros brazos u otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible; el repo tiene 1,4 GB, pero el tamaño de los pesos por semilla y la memoria en tiempo de ejecucion no se detallan.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable con la informacion publicada.
- Opciones de despliegue: no hay integracion declarada con vLLM, llama.cpp, Ollama o TGI, que no aplican; la carga se realiza con PyTorch desde `policy.pt` dentro del entorno de simulacion del proyecto Mulligan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sim-square-narrow-r03-auto-iql-success-bc-n32-divl | no disponible | no aplica (control sobre estado) | 76,6-78,7 % de exito, 5 seeds, 8000 rollouts cada una | MIT | Hugging Face |
| sim-square-narrow-r03-auto-iql-success-bc-n32-idql | no disponible | no aplica | no disponible | no disponible | Hugging Face (actor padre) |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es una politica especifica de la tarea `sim-square-narrow` en simulacion; no generaliza a otras tareas sin reentrenar.
- Los archivos `.pt` son pickles de PyTorch: deben cargarse solo en un entorno de confianza y verificando los SHA-256 de `release.json`.
- No es un modelo de linguaje: no tiene capacidades de conversacion, codigo, vision, tool calling ni multilingue.
- No se documentan sesgos, riesgos de alucinacion ni comportamientos fuera de distribucion, pero al ser un modelo de refuerzo offline puede fallar en estados iniciales alejados de los datos de entrenamiento.
- La tasa de exito no es del 100 %: entre el 21,3 % y el 23,4 % de los rollouts fallan en la rejilla de evaluacion.
- La licencia MIT permite uso comercial, pero el proyecto no ofrece garantias ni soporte para produccion.
- No se detallan los datos de entrenamiento ni la arquitectura interna, lo que limita la reproducibilidad completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r03-auto-iql-success-bc-n32-divl
- Paper: https://arxiv.org/abs/2610.05882
- Codigo: https://github.com/ankile/mulligan
- Proyecto Mulligan: https://mulligan.page
- Evaluaciones: https://arena.mulligan.page
- Organizacion en Hugging Face: https://huggingface.co/mulligan
- Actor padre: https://huggingface.co/mulligan/sim-square-narrow-r03-auto-iql-success-bc-n32-idql
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Dataset de teleoperado: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Dataset de rollouts IQL: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-auto-iql-n32-policy-rollouts
- Dataset de rollouts BC IQL: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-auto-iql-success-bc-n32-policy-rollouts
- Dataset de rollouts BC IQL (c03): https://huggingface.co/datasets/mulligan/sim-square-narrow-c03-auto-iql-success-bc-n32-policy-rollouts
