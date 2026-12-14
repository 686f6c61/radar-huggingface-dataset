# mulligan/sim-square-broad-r02-auto-iql-success-bc-n32-divl

## Resumen

`mulligan/sim-square-broad-r02-auto-iql-success-bc-n32-divl` es un agente de control robotico basado en estado (no en pixels) publicado por el autor `mulligan` dentro de su proyecto de investigacion Mulligan, orientado a la evaluacion sistematica de recetas de aprendizaje por refuerzo en entornos simulados. El modelo resuelve la tarea `sim-square-broad`, un escenario de manipulacion tipo "square" con variaciones amplias de condiciones iniciales, y pertenece a la ronda R2 de una campana experimental con multiples brazos (arms) y semillas.

Tecnicamente no es un modelo de lenguaje: es una politica (policy) compuesta por un actor de difusion congelado, heredado del checkpoint `sim-square-broad-r02-auto-iql-success-bc-n32-idql`, y un critico distribucional DIVL (Distributional Implicit Q-Learning) entrenado especificamente en esta variante. El artefacto publicado son pesos PyTorch (`policy.pt`) y estadisticas de normalizacion (`stats.json`), con cinco carpetas de semillas independientes y un paso de entrenamiento de 250001.

Su relevancia es metodologica: forma parte de un conjunto de experimentos reproducibles con evaluacion sobre una rejilla de estados iniciales retenidos (held-out) de 30000 rollouts por semilla, lo que permite comparar recetas de RL offline/offline-to-online con varianza controlada. No esta pensado para uso general fuera del entorno de simulacion de Mulligan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor de difusion congelado (heredado de la variante idql) + critico distribucional DIVL; agente basado en estado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; politica de control por paso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`.pt`), mas `stats.json` y `release.json` con SHA-256 |

## Arquitectura y entrenamiento

El modelo combina un actor de difusion congelado, tomado del checkpoint `sim-square-broad-r02-auto-iql-success-bc-n32-idql`, con un critico DIVL de naturaleza distribucional. La variante DIVL sustituye el critico escalar habitual por una representacion de la distribucion del retorno, lo que en IQL permite modelar la incertidumbre del valor sin recurrir a maximizacion directa sobre acciones fuera de distribucion. El agente opera sobre observaciones de estado del simulador, no sobre imagenes, y produce acciones de control.

El entrenamiento se realizo durante 250001 pasos y utiliza tres conjuntos de datos: una linea base de teleoperacion (`sim-square-broad-c00-teleop-baseline`), rollouts de una politica IQL automatica con 32 muestras (`sim-square-broad-c01-auto-iql-n32-policy-rollouts`) y rollouts filtrados por exito de esa misma politica con behavioral cloning (`sim-square-broad-c02-auto-iql-success-bc-n32-policy-rollouts`). Se publican cinco semillas (1 a 5), cada una con su configuracion de ejecucion en el repositorio de codigo de Mulligan, lo que permite medir varianza entre inicializaciones. No se documentan en la informacion disponible detalles sobre el volumen total de transiciones, la composicion exacta del dataset ni si hubo etapas adicionales de ajuste.

## Capacidades

- Control robotico en simulacion para la tarea `sim-square-broad`, con observaciones basadas en estado.
- Generalizacion sobre una rejilla amplia de estados iniciales retenidos (hasta 30000 rollouts de evaluacion por semilla).
- Aprendizaje por refuerzo offline con correccion por behavioral cloning sobre rollouts exitosos.
- Estimacion distribucional del valor mediante el critico DIVL.
- Reproducibilidad por semilla: cinco checkpoints independientes con configuraciones versionadas.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingues, vision, audio ni modos de razonamiento: es una politica de control, no un modelo generativo de proposito general.

## Casos de uso

- Investigacion en RL offline: servir como punto de comparacion reproducible frente a otras recetas (IQL, IDQL, behavioral cloning puro) sobre la misma tarea y rejilla de evaluacion.
- Estudio de criticos distribucionales: permite analizar el efecto de DIVL frente a criticos escalares manteniendo el actor congelado, aislando la contribucion del critico.
- Analisis de varianza entre semillas: las cinco carpetas publicadas permiten cuantificar la dispersion del exito (entre 15123 y 16060 exitos sobre 30000 por semilla) y estimar intervalos de confianza.
- Base para ajuste fino o destilacion en el simulador: al estar el actor congelado y el critico separado, es sencillo sustituir o reentrenar componentes en pipelines de investigacion.
- Generacion de datos sinteticos de politica: los rollouts del agente pueden emplearse como datos adicionales para entrenar variantes con behavioral cloning filtrado por exito.
- Validacion de infraestructura de evaluacion: integrable en arneses de test que verifiquen la reproducibilidad de checkpoints mediante los SHA-256 de `release.json`.
- Docencia y divulgacion: ejemplo compacto (1.4 GB) de un pipeline completo de RL offline con evaluacion estandarizada y datos publicados.

## Benchmarks y rendimiento

Los unicos resultados publicados son los de la rejilla de evaluacion retenida `sim-square-broad-r00-r03-eval`, con 30000 rollouts por semilla:

| Semilla | Rollouts (N) | Exitos | Tasa de exito |
|---|---|---|---|
| seed-1 | 30000 | 15804 | 52,68 % |
| seed-2 | 30000 | 15953 | 53,18 % |
| seed-3 | 30000 | 15611 | 52,04 % |
| seed-4 | 30000 | 16060 | 53,53 % |
| seed-5 | 30000 | 15123 | 50,41 % |

No se han publicado resultados de benchmarks comparativos con otras recetas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 1.4 GB e incluye cinco checkpoints, por lo que cada uno es sustancialmente menor.
- GPU recomendadas: no especificadas por el autor; al ser una politica basada en estado de pequeno tamano, es probable que quepa en GPUs de consumo, aunque no hay confirmacion en la informacion disponible.
- Cabe en GPU de consumo: no confirmado, pero el tamano del artefacto sugiere que si.
- Opciones de despliegue: carga directa con PyTorch (`.pt`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Actor | Critico | Semillas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (divl) | sim-square-broad | Difusion congelado | DIVL distribucional | 5 | MIT | Hugging Face |
| sim-square-broad-r02-auto-iql-success-bc-n32-idql | sim-square-broad | Difusion | IDQL | no disponible | MIT (presumible) | Hugging Face |
| Otras variantes de la campana R2 de Mulligan | sim-square-broad | no disponible | no disponible | no disponible | MIT (presumible) | Hugging Face |

No se dispone de datos de rendimiento de las variantes comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa mas alla de la identidad del critico y del origen del actor.

## Limitaciones y advertencias

- Dominio muy restringido: solo la tarea `sim-square-broad` en simulacion; no es transferible directamente a robotica real sin trabajo adicional.
- Entrada basada en estado, no en vision: no procesa imagenes ni texto.
- Tasa de exito moderada: en torno al 50-53 % en la rejilla de evaluacion, insuficiente para despliegues de produccion sin supervision.
- Varianza entre semillas apreciable (del 50,41 % al 53,53 %), lo que exige reportar medias y dispersiones, no un unico checkpoint.
- Los `.pt` son pickles de PyTorch: deben cargarse solo en entornos de confianza; verificar los SHA-256 de `release.json`.
- No hay informacion sobre sesgos, alucinacion o limitaciones idiomaticas porque no es un modelo de lenguaje; esos riesgos no aplican en el sentido habitual.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni soporte; la responsabilidad de validacion recae en el usuario.
- No se documentan limitaciones de contexto ni de idioma por la misma razon.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r02-auto-iql-success-bc-n32-divl
- Checkpoint del actor (idql): https://huggingface.co/mulligan/sim-square-broad-r02-auto-iql-success-bc-n32-idql
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Dataset de teleoperacion: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline
- Dataset de rollouts IQL: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-auto-iql-n32-policy-rollouts
- Dataset de rollouts IQL filtrados por exito: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-auto-iql-success-bc-n32-policy-rollouts
- Organizacion Mulligan en Hugging Face: https://huggingface.co/mulligan
- Proyecto Mulligan: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
