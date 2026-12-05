# Alliiance/bird-rlvr-qwen3-4b-checkpoints

## Resumen

Alliiance/bird-rlvr-qwen3-4b-checkpoints es un repositorio de checkpoints intermedios de entrenamiento, no un modelo listo para inferencia. Contiene el estado completo de dos ejecuciones de GRPO (Group Relative Policy Optimization) con refuerzo por verificacion (RLVR) sobre la tarea de text-to-SQL del benchmark BIRD, partiendo de Qwen/Qwen3-4B (revision `1cfa9a7`). Lo publica el usuario Alliiance con el objetivo explicito de permitir continuar el entrenamiento en otra cuenta, no de servir como modelo desplegable.

El repositorio incluye dos ramas experimentales: Teacher-Clean, entrenada sobre etiquetas de BIRD corregidas por ReViSQL (1.974 preguntas), y Noisy-Original, entrenada sobre BIRD con etiquetas originales (8.580 preguntas). Ambas buscan aislar el efecto del ruido en las etiquetas de entrenamiento sobre el aprendizaje por refuerzo. Los checkpoints corresponden a 30 y 23 pasos respectivamente, sobre un objetivo declarado de 500 pasos, por lo que representan estados tempranos del entrenamiento.

La relevancia es metodologica: el repositorio documenta de forma reproducible el pipeline (veRL vendorizado, rama `bird-experiments`), el estado FSDP, el optimizador, el estado del dataloader y el historial de validacion, con manifiesto de hashes SHA-256. Su tamano de 349,4 GB refleja que almacena estado de entrenamiento completo, no pesos finales cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B); entrenamiento GRPO/RLVR sobre veRL |
| Parametros totales | 4 mil millones (modelo base Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no especificada en la informacion; heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el repositorio contiene estado FSDP en precision de entrenamiento, no pesos cuantizados) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (sin licencia elegida para los checkpoints; el modelo base Qwen3 es Apache-2.0 y BIRD es CC BY-SA 4.0) |
| Formato de pesos | Shards FSDP de veRL (`global_step_N/actor/`) mas `run-state.tar.gz`; no hay safetensors ni GGUF listos para inferencia |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B, un transformer decoder-only de 4.000 millones de parametros. Sobre el se aplica GRPO con recompensa verificable (RLVR) usando la precision de ejecucion set-match de BIRD como senal. El entrenamiento se ejecuta con una version vendorizada de veRL (rama `bird-experiments`, receta `noisy_distill/recipes/bird`), con thinking desactivado, 64 prompts por paso y 16 respuestas por prompt, una actualizacion de optimizador por paso, learning rate 1e-6 y FSDP con world size 2 (dos GPUs).

La innovacion principal es el diseno experimental de dos brazos para medir el impacto del ruido en las etiquetas: Teacher-Clean usa 1.974 preguntas con etiquetas corregidas por ReViSQL, mientras que Noisy-Original usa las 8.580 preguntas de BIRD con etiquetas originales. La validacion se realiza sobre un conjunto held-out corregido por ReViSQL de 374 preguntas sobre bases de datos de BIRD-train, con media de 4 muestras a temperatura 0,6. El repositorio guarda estado FSDP completo, optimizador, estado RNG, dataloader, historial de validacion, mejor checkpoint, metricas y rollouts, lo que permite reanudar exactamente en 2 GPUs.

## Capacidades

- Generacion de SQL a partir de lenguaje natural sobre esquemas de bases de datos (text-to-SQL), objetivo del entrenamiento.
- Razonamiento guiado por recompensa verificable en tareas de ejecucion SQL.
- Capacidades generales heredadas de Qwen3-4B (generacion de texto, codigo, matematicas), aunque no se documentan ni se evaluan en este repositorio.
- Soporte de tool calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Modo thinking: desactivado durante el entrenamiento segun la model card.

## Casos de uso

- Investigacion sobre ruido en etiquetas: comparar los brazos Teacher-Clean y Noisy-Original permite medir como afecta la calidad de las etiquetas de BIRD al aprendizaje RLVR en text-to-SQL.
- Reproducibilidad de experimentos GRPO: el estado completo (FSDP, optimizador, RNG, dataloader) permite reanudar exactamente las ejecuciones en 2 GPUs y verificar resultados.
- Continuacion de entrenamientos largos: los checkpoints intermedios (pasos 30 y 23 de un objetivo de 500) sirven para retomar runs sin reiniciar desde el modelo base.
- Estudio de recetas veRL: la rama `bird-experiments` y la receta `noisy_distill/recipes/bird` documentan un pipeline concreto de RLVR sobre text-to-SQL reutilizable en otros dominios.
- Auditoria de integridad de checkpoints: el `manifest.json` con SHA-256 y el script `fetch_checkpoint.py` permiten validar la descarga y la instalacion de cada checkpoint.
- Base para evaluacion de text-to-SQL: los pesos resultantes (tras exportar el estado FSDP) pueden evaluarse sobre BIRD y compararse con el modelo base Qwen3-4B sin ajuste.

## Benchmarks y rendimiento

Resultados de validacion reportados en la model card (precision de ejecucion set-match en BIRD, media de 4 muestras a temperatura 0,6, conjunto held-out ReViSQL de 374 preguntas):

| Brazo | Paso | Validation mean@4 |
|---|---|---|
| Teacher-Clean | 0 | 0,618 |
| Teacher-Clean | 10 | 0,633 |
| Teacher-Clean | 20 | 0,652 |
| Teacher-Clean | 30 (mejor) | 0,653 |
| Noisy-Original | 0 | 0,618 |
| Noisy-Original | 10 | 0,618 |
| Noisy-Original | 20 (mejor) | 0,627 |
| Noisy-Original | 23 (ultimo) | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- El repositorio contiene estado de entrenamiento FSDP, no pesos de inferencia; para desplegar hay que exportar el estado del actor a safetensors y cuantizar.
- Reanudacion del entrenamiento: exactamente 2 GPUs con FSDP world size 2, segun la model card.
- VRAM estimada para inferencia tras exportar a BF16: aproximadamente 8-9 GB para 4.000 millones de parametros, mas overhead de KV cache segun contexto.
- En cuantizacion de 4 bits (GGUF/AWQ) cabria en GPUs de consumo como RTX 3060 12 GB, RTX 4070 o superiores; en 8 bits, en RTX 4090 o A100.
- Opciones de despliegue tras exportar: vLLM, llama.cpp, Ollama o TGI, ninguna documentada en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bird-rlvr-qwen3-4b-checkpoints | 4B | no disponible | Checkpoints GRPO/RLVR para text-to-SQL | no disponible | Hugging Face (estado de entrenamiento) |
| Qwen/Qwen3-4B | 4B | no disponible en la informacion | Modelo base generalista | Apache-2.0 | Hugging Face |
| Modelos text-to-SQL especializados de 4B | no disponible | no disponible | Fine-tuning supervisado o RL | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo desplegable: son checkpoints intermedios de entrenamiento (pasos 30 y 23 de 500) en formato FSDP, no pesos listos para inferencia.
- Sin licencia definida para los checkpoints; el uso comercial queda en un limbo legal hasta que el autor la establezca. El modelo base es Apache-2.0 y BIRD es CC BY-SA 4.0, lo que puede imponer condiciones adicionales sobre datos derivados.
- Rendimiento temprano: las mejoras de validacion son modestas (0,618 a 0,653 en Teacher-Clean; 0,618 a 0,627 en Noisy-Original) y no representan el rendimiento final del entrenamiento.
- Reanudacion restringida a 2 GPUs por el world size de FSDP; no es portable a otras configuraciones sin reempaquetar el estado.
- Riesgo de alucinacion en SQL generado: no se documentan tasas de error ni auditorias de seguridad sobre las consultas producidas.
- Sesgos conocidos: no disponibles en la informacion.
- Limitaciones de contexto e idioma: no disponibles en la informacion.
- El repositorio ocupa 349,4 GB, lo que encarece el almacenamiento y la descarga; conviene validar hashes con `fetch_checkpoint.py`.

## Enlaces

- Hugging Face: https://huggingface.co/Alliiance/bird-rlvr-qwen3-4b-checkpoints
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio veRL (rama `bird-experiments`, receta `noisy_distill/recipes/bird`): no disponible como enlace directo en la informacion
- Benchmark BIRD: no disponible como enlace directo en la informacion
- ReViSQL: no disponible como enlace directo en la informacion
