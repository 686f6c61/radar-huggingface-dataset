# JordiHugging/spark-ds41f-loop-adapter

## Resumen

`spark-ds41f-loop-adapter` es un adaptador LoRA de profundidad recurrente (recurrent-depth loop adapter) para el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1017`, desarrollado por el usuario JordiHugging. Su proposito es anadir capas de bucle recurrentes entrenadas sobre las capas `L24–35` del transformer base, de forma que el modelo pueda reutilizar representaciones internas en multiples pasadas (`T=2, T=3, T=4`) y mejorar la perplejidad en tareas de razonamiento y generacion de codigo sin modificar los pesos originales.

El adaptador se entrena con el framework MIT `jasontitus/mlx-stq-trainer` sobre Apple Silicon (M3 Ultra 512 GB) y se distribuye en formato `sushi-dsv41-loop-v1`, compatible con los runtimes `christopherowen/spark-ds41f` (CUDA/TileLang) y `beamivalice/sushi`. El checkpoint recomendado (`v2-super-coda2-step000600`) contiene 33,0 M de parametros entrenables con rango LoRA 32 y cinco targets fusionables (`wq_a, wkv, wq_b, wo_b, shexp_w2`).

La relevancia actual del adaptador reside en su enfoque de "clean-room" con licencia MIT completa (pesos base MIT, datos MIT/Apache-2.0/CC-BY-4.0, sin ShareAlike ni NonCommercial) y en la publicacion de todas las trazas de entrenamiento y scripts de evaluacion, lo que permite reproducibilidad total. El repositorio ocupa 0,3 GB y el checkpoint principal pesa 126 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer con profundidad recurrente (looped-transformer); capas core `L24–35`, coda `L36–37` con `L38–39` congeladas |
| Parametros totales | No disponible (adaptador: 33,0 M entrenables; checkpoint 126 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base en MXFP4/MXFP8; adaptador en safetensors (precision no especificada) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (layout `sushi-dsv41-loop-v1`) |

## Arquitectura y entrenamiento

El adaptador implementa un esquema de profundidad recurrente sobre el transformer `DeepSeek-V4.1-Flash-1017`. Se anaden modulos LoRA en cinco proyecciones (`wq_a, wkv, wq_b, wo_b, shexp_w2`) de las capas `L24–35`, con `rank=32` y `entry-rank=64`. La coda (`L36–37`) tambien recibe LoRA, mientras que las capas `L38–39` bajo `lm_head` permanecen congeladas (`--coda-lora-layers 2`), una tecnica portada del trabajo previo del autor Jason Titus sobre Qwen3.8-Flash-Next. El entrenamiento usa `--max-train-passes 4` con `T={2,3,4}`, `--t2-prob 0.55`, `--ret-frac 0.25`, `--lam-kl 0.2`, `--lam-stop 0.1` y `--stop-ce-mask-below 250`.

El dataset `loopdata_v2` contiene 1.690 filas verificadas con licencias MIT/Apache-2.0/CC-BY-4.0 (1,89 M de tokens), con decontaminacion dual de 13-gramas y cero contaminacion reportada. El entrenamiento se realizo en una Apple M3 Ultra de 512 GB con el framework `mlx-stq-trainer`. La innovacion principal es el bucle recurrente con ancla KL libre (`T=1`) y la posibilidad de aplicar `LoopCD-Hidden` con peso `ω` en inferencia, que reduce aun mas la NLL sin reentrenar.

## Capacidades

- Generacion de texto autorregresiva sobre el modelo base DeepSeek-V4.1-Flash.
- Razonamiento multi-paso mediante pasadas recurrentes (`T=2, T=3, T=4`) que reutilizan el estado oculto.
- Trazas de razonamiento largo (long-CoT): el conjunto de validacion incluye 29 trazas long-CoT.
- Tool calling / function calling: se evalua en la categoria `toolcall` y en 3 trayectorias de agente `run_python`.
- Soporte de agentes multi-turno con ejecucion de codigo (categoria `agent`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no confirmado en la informacion disponible.
- Vision y audio: no disponibles.

## Casos de uso

- Razonamiento con presupuesto variable: el adaptador permite elegir `T=2`, `T=3` o `T=4` segun la dificultad de la tarea, obteniendo la mayor ganancia de NLL (`+0.00639` en `T=2`) con coste computacional controlado.
- Generacion de codigo asistida por agente: las 3 trayectorias `run_python` del conjunto de validacion muestran mejora de NLL de `0.20789` a `0.17952` en `T=2`, lo que lo hace adecuado para pipelines de ejecucion de codigo con verificacion.
- Investigacion en arquitecturas recurrentes: al publicarse `log.jsonl`, `run.json` y scripts de evaluacion, sirve como banco de pruebas reproducible para estudiar el efecto del bucle en la perplejidad.
- Despliegue en hardware Apple Silicon: al haberse entrenado con MLX y distribuirse en safetensors, puede integrarse en flujos de inferencia local en Mac Studio/M3 Ultra.
- Fine-tuning sobre dominio especifico: el bajo numero de parametros entrenables (33,0 M) permite reentrenar el adaptador sobre datasets propios sin tocar el modelo base.
- Evaluacion de tecnicas de congelacion de coda: util para estudiar el efecto de congelar `L38–39` frente a entrenarlas, con metricas publicadas paso a paso.
- Servicio de inferencia con runtimes CUDA: compatible con `spark-ds41f` (Apache-2.0) y su ruta rapida MXFP8 fusionada de 5 targets.

## Benchmarks y rendimiento

Los datos publicados son de validacion interna (NLL sobre 48 filas held-out), no benchmarks estandar como MMLU o HumanEval.

| Metrica | `T=1` stock | `T=2` | `T=3` | `T=4` | `T=2` + LoopCD `ω=0.25` |
|---|---:|---:|---:|---:|---:|
| NLL 48 filas | 0,48193 | 0,38165 | 0,38317 | 0,38478 | 0,38001 |
| NLL tokens | 0,31075 | 0,26562 | no disponible | no disponible | 0,26430 |
| 16 filas directas | 0,75900 | 0,53371 | no disponible | no disponible | 0,53091 |
| 29 trazas long-CoT | 0,35741 | 0,31866 | no disponible | no disponible | 0,31759 |
| 3 filas agente | 0,20789 | 0,17952 | no disponible | no disponible | 0,17851 |
| Categoria `reasoning` | 0,33191 | 0,28290 | no disponible | no disponible | 0,28099 |
| Categoria `toolcall` | 0,03902 | 0,03737 | no disponible | no disponible | 0,03811 |
| Categoria `content` | 0,24096 | 0,22388 | no disponible | no disponible | 0,22444 |

Ganancias de bucle reportadas: `T=2` `+0,00639`, `T=3` `+0,00486`, `T=4` `+0,00326`; ganancia de estado `T=2` `+0,00260`. Con `LoopCD ω=0.25` la NLL de `T=2` baja a `0,38001`.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador aislado; depende del modelo base `DeepSeek-V4.1-Flash-1017` (no se publican sus requisitos en la informacion disponible).
- GPU recomendadas: no disponibles. El adaptador se entreno en Apple M3 Ultra 512 GB; el runtime `spark-ds41f` esta orientado a CUDA/TileLang.
- Cabe en GPU consumer: no confirmado; el adaptador (126 MB) es ligero, pero el modelo base determina el requisito real.
- Opciones de despliegue: `christopherowen/spark-ds41f` (CUDA/TileLang, ruta rapida MXFP8 fusionada), `beamivalice/sushi` (`--loop <dir>`), `jasontitus/mlx-stq-trainer` (MLX en Apple Silicon).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | NLL 48 filas | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| `spark-ds41f-loop-adapter` (`v2`) | 33,0 M entrenables | no disponible | 0,38001 (`T=2` + LoopCD) | MIT | Hugging Face |
| `spark-ds41f-loop-adapter` (`v1b`) | 33,0 M entrenables | no disponible | 0,30895 (`T=2`) | MIT | Hugging Face |
| Modelo base `DeepSeek-V4.1-Flash-1017` | no disponible | no disponible | 0,48193 (`T=1`) | MIT | Hugging Face |

No se dispone de comparativas con adaptadores de bucle alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador solo funciona sobre el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1017`; no es un modelo autonomo.
- Los benchmarks publicados son NLL sobre 48 filas held-out internas, no benchmarks estandar; la extrapolacion a tareas reales es limitada.
- El checkpoint recomendado `v2` tiene peor NLL absoluta que el `v1b` (`0,38165` vs `0,30895` en `T=2`), aunque el autor lo marca como recomendado por su mayor ganancia de bucle; conviene verificar cual se ajusta al caso de uso.
- La categoria `toolcall` empeora ligeramente con `LoopCD ω=0.25` (`0,03811` vs `0,03737` en `T=2` sin gates), por lo que el ajuste de `ω` debe validarse por tarea.
- No hay informacion sobre sesgos, alucinacion o cobertura idiomatica del adaptador ni del modelo base en la informacion proporcionada.
- El repositorio tiene 0 descargas, por lo que no existe validacion externa de la comunidad.
- La licencia MIT permite uso comercial sin restricciones, pero debe respetarse la licencia del modelo base y de los datos de entrenamiento citados.
- El adaptador se entreno en Apple Silicon con MLX; el rendimiento en CUDA puede diferir del reportado.

## Enlaces

- Hugging Face: https://huggingface.co/JordiHugging/spark-ds41f-loop-adapter
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Datos y recibos de entrenamiento: https://github.com/JordiPosthumus/spark-ds41f-loop-data
- Runtime CUDA/TileLang: https://github.com/christopherowen/spark-ds41f
- Framework de entrenamiento MLX: https://github.com/jasontitus/mlx-stq-trainer
- Herramienta de evaluacion: https://github.com/jasontitus/dsv41-loop-eval
