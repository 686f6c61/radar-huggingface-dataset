# mulligan/sim-square-broad-r02-auto-iql-n32-divl

## Resumen

`sim-square-broad-r02-auto-iql-n32-divl` es un agente basado en estado para la tarea de robotica simulada `sim-square-broad`, publicado por el autor mulligan dentro del proyecto Mulligan (arXiv:2610.05882). No es un modelo de lenguaje: es una politica de control que combina un actor difusion congelado (heredado del checkpoint `sim-square-broad-r02-auto-iql-n32-idql`) con un critico distribuional DIVL, entrenado en el paso 250001 sobre datos de teleoperacion y rollouts de politica.

El modelo se enmarca en la campana `square_broad_r2_auto_iql_n32` y se publica con cinco semillas independientes (seed-1 a seed-5), cada una en su propia carpeta con `policy.pt` y `stats.json`. Su relevancia es metodologica: permite reproducir y comparar variantes de aprendizaje por refuerzo offline (IQL con N=32 y criticos DIVL) sobre una misma tarea y un mismo actor congelado, con evaluaciones abiertas en el dataset `sim-square-broad-r00-r03-eval`.

El repo ocupa 1,4 GB e incluye los pesos de las cinco semillas. La licencia es MIT y el pipeline declarado en Hugging Face es `robotics`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente basado en estado: actor difusion congelado + critico distribuional DIVL |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (politica de control por paso, sin ventana de texto) |
| Tipos de cuantizacion | no disponible (pesos PyTorch `.pt`, sin variantes GGUF ni cuantizadas) |
| Idiomas soportados | no aplica (modelo de robotica, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickle (`policy.pt`) y `stats.json` por semilla |

## Arquitectura y entrenamiento

El agente es una politica basada en estado (observaciones del simulador, no imagenes ni texto) que mantiene el actor de difusion congelado del modelo padre `sim-square-broad-r02-auto-iql-n32-idql` y anade un critico distribuional DIVL. La variante corresponde al brazo `auto-iql-n32` con N=32, dentro de la ronda R2 de la campana `square_broad_r2_auto_iql_n32`. Se publican cinco checkpoints, uno por semilla (1 a 5), todos en el paso de entrenamiento 250001, con sus configuraciones de ejecucion referenciadas en `release/run-configs/` del repositorio de codigo.

El entrenamiento utiliza tres conjuntos de datos: `sim-square-broad-c00-teleop-baseline` (teleoperacion base), `sim-square-broad-c01-auto-iql-n32-policy-rollouts` y `sim-square-broad-c02-auto-iql-n32-policy-rollouts` (rollouts de politica). No se detalla en la informacion disponible el numero de transiciones, la composicion exacta ni si hubo fases adicionales de ajuste; tampoco se describe el mecanismo interno del critico DIVL mas alla de su caracter distribuional.

## Capacidades

- Control de robotica simulado en la tarea `sim-square-broad` a partir de observaciones de estado.
- Politica difusion para generacion de acciones, con critico distribuional DIVL para estimacion de valor.
- Evaluacion reproducible por semilla: cinco checkpoints independientes con resultados por rollout.
- Integracion con el ecosistema Mulligan: configuraciones de ejecucion, datasets de entrenamiento y evaluacion enlazados.
- No soporta generacion de texto, codigo, vision, tool calling, agentes multi-paso ni capacidades multilingues.

## Casos de uso

- Reproduccion de experimentos de RL offline: cargar cada semilla y reevaluar sobre la rejilla de estados iniciales del dataset `sim-square-broad-r00-r03-eval` para verificar las tasas de exito publicadas.
- Comparacion de metodos de critico: usar este checkpoint DIVL frente a la variante IDQL del modelo padre con el mismo actor congelado para aislar el efecto del critico.
- Estudio de varianza entre semillas: los cinco checkpoints permiten medir la dispersion de resultados (de 16757/30000 a 18585/30000 en exito) y calibrar la significancia de mejoras.
- Generacion de datos de rollout: ejecutar la politica en el simulador para producir nuevos datasets de rollouts etiquetados por exito.
- Analisis de fallos en robotica: inspeccionar los rollouts fallidos del dataset de evaluacion para identificar modos de fallo de la politica en `sim-square-broad`.
- Linea base en campanas de investigacion: emplear la configuracion `auto-iql-n32` como referencia al probar recetas alternativas en la misma tarea y presupuesto de entrenamiento.

## Benchmarks y rendimiento

Evaluacion en la rejilla de estados iniciales held-out del dataset `sim-square-broad-r00-r03-eval`, con N=32 por semilla:

| Semilla | Dataset | N | Exitos |
|---|---|---|---|
| seed-1 | sim-square-broad-r00-r03-eval | 32 | 16964/30000 |
| seed-2 | sim-square-broad-r00-r03-eval | 32 | 16757/30000 |
| seed-3 | sim-square-broad-r00-r03-eval | 32 | 17025/30000 |
| seed-4 | sim-square-broad-r00-r03-eval | 32 | 18585/30000 |
| seed-5 | sim-square-broad-r00-r03-eval | 32 | 17551/30000 |

No se han publicado resultados de benchmarks de lenguaje (MMLU, HumanEval, GSM8K u otros) porque el modelo no es de lenguaje. No hay comparaciones numericas con otros metodos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repo pesa 1,4 GB en total para cinco semillas mas metadatos, lo que sugiere pesos pequenos por checkpoint, pero no se publica el desglose.
- GPU recomendadas: no disponible; el modelo es una politica de control de simulacion, no requiere GPUs de gran formato necesariamente.
- Cabe en GPU consumer: probablemente si, dado el tamano del repo, aunque no hay confirmacion en la informacion disponible.
- Opciones de despliegue: carga directa de `policy.pt` con PyTorch en entorno de confianza; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sim-square-broad-r02-auto-iql-n32-divl | Politica actor difusion + critico DIVL | no disponible | no aplica | 16757-18585/30000 en eval (5 semillas) | MIT | Hugging Face |
| sim-square-broad-r02-auto-iql-n32-idql | Politica actor difusion + critico IDQL (modelo padre) | no disponible | no aplica | no disponible en esta ficha | MIT (segun repo Mulligan) | Hugging Face |
| Otros metodos de la campana square_broad_r2 | Variantes de RL offline | no disponible | no aplica | no disponible | MIT (segun repo Mulligan) | Policy Arena / Hugging Face |

La comparativa se limita a variantes del mismo proyecto Mulligan; no se dispone de datos de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en una unica tarea (`sim-square-broad`) y no generaliza a otras tareas sin reentrenamiento.
- Los archivos `.pt` son pickles de PyTorch: deben cargarse solo en entornos de confianza, tal como advierte la model card.
- La varianza entre semillas es apreciable (de 16757 a 18585 exitos sobre 30000), por lo que una sola semilla no es representativa.
- No hay informacion sobre sesgos, riesgos de alucinacion ni limitaciones de idioma porque el modelo no procesa lenguaje.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en entornos reales fuera del simulador.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar despliegues en produccion.
- El modelo no incluye integracion directa con frameworks de inferencia estandar (vLLM, Ollama); requiere el codigo del proyecto Mulligan para ejecutar la politica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r02-auto-iql-n32-divl
- Modelo padre (actor congelado): https://huggingface.co/mulligan/sim-square-broad-r02-auto-iql-n32-idql
- Paper: https://arxiv.org/abs/2610.05882
- Codigo: https://github.com/ankile/mulligan
- Proyecto: https://mulligan.page
- Evaluaciones: https://arena.mulligan.page
- Organizacion en Hugging Face: https://huggingface.co/mulligan
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Dataset c00: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline
- Dataset c01: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-auto-iql-n32-policy-rollouts
- Dataset c02: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-auto-iql-n32-policy-rollouts
