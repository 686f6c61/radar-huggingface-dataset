# mulligan/sim-square-narrow-r02-auto-iql-success-bc-n32-divl

## Resumen

`sim-square-narrow-r02-auto-iql-success-bc-n32-divl` es un agente robotico basado en estado (no en imagen) desarrollado por el equipo del proyecto Mulligan. Corresponde a la ronda R2 de la campana `auto-iql-success-bc-n32` para la tarea de simulacion `sim-square-narrow` (insercion de una pieza cuadrada en una cavidad estrecha). El modelo combina un actor de difusion congelado, heredado del checkpoint `sim-square-narrow-r02-auto-iql-success-bc-n32-idql`, con un critico distribucional DIVL (Distributional Inverse/Value Learning) entrenado con datos de rollouts etiquetados por exito.

El artefacto publicado no es un modelo de lenguaje, sino un conjunto de checkpoints de politica (`policy.pt` y `stats.json`) para 5 semillas de entrenamiento (1 a 5), evaluados en una rejilla de estados iniciales reservada. El propio autor reporta tasas de exito entre el 71,75 % y el 75,6 % sobre 8000 rollouts por semilla, lo que lo convierte en una referencia cuantitativa util para investigaciones en aprendizaje por refuerzo offline y distribucional aplicado a manipulacion robotica.

Su relevancia radica en el contexto experimental: forma parte de una campana reproducible del proyecto Mulligan (arXiv:2610.05882) con configuraciones de ejecucion, semillas multiples, datos fuentes trazables y evaluaciones abiertas en el Policy Arena, lo que permite comparar variantes de criticos y metodos de entrenamiento en igualdad de condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agente de politica basado en estado con actor de difusion congelado y critico distribucional DIVL (no se especifica el backbone concreto) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo de robotica, no secuencial) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de robotica sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch pickles `.pt` (`policy.pt`) y `stats.json` |

Especificaciones adicionales del artefacto:

| Propiedad | Valor |
|---|---|
| Tarea | `sim-square-narrow` |
| Ronda del modelo | R2 |
| Brazo (arm) | `auto-iql-success-bc-n32` |
| Celda de campana | `square_narrow_r2_auto_iql_success_bc_n32` |
| Semillas incluidas | 1, 2, 3, 4, 5 (una carpeta por semilla) |
| Paso de entrenamiento | 150001 |
| Tamano del repositorio | 1,4 GB |
| Tipo de agente | Basado en estado (state-based), no en vision |

## Arquitectura y entrenamiento

El modelo es un agente basado en estado que reutiliza el actor de difusion congelado del checkpoint `sim-square-narrow-r02-auto-iql-success-bc-n32-idql`. Sobre esa politica congela se entrena un critico distribucional DIVL, que estima la distribucion de retornos en lugar de unicamente el valor esperado. Los artefactos publicados por semilla son `policy.pt` y `stats.json`; el autor no detalla en la model card ni el tamano de la red, ni los hiperparametros concretos, ni el numero de pasos de difusion.

El entrenamiento se realizo hasta el paso 150001 en cinco semillas independientes (1 a 5). Los datos proceden de tres conjuntos: demostraciones de teleoperacion (`sim-square-narrow-c00-teleop-baseline`) y rollouts de politicas auto-etiquetados con IQL (`sim-square-narrow-c01-auto-iql-n32-policy-rollouts` y `sim-square-narrow-c02-auto-iql-success-bc-n32-policy-rollouts`). No se indica en la informacion disponible si hubo pasos adicionales de RLHF, DPO u otras tecnicas de preferencia; se trata de aprendizaje por refuerzo offline sobre datos etiquetados por exito.

## Capacidades

- Ejecucion de la tarea de manipulacion simulada `sim-square-narrow` en un robot simulado (insercion de una pieza cuadrada en una cavidad estrecha).
- Politica de control continuo basada en estado del entorno, sin percepcion visual directa.
- Actor de difusion congelado, lo que implica politica multimodal y no determinista en la generacion de acciones.
- Critico distribucional DIVL entrenado para estimar retornos bajo datos offline.
- No dispone de generacion de texto, codigo, razonamiento linguistico, tool calling, agentes multimodales, vision, audio ni capacidades multilingues.

## Casos de uso

- Investigacion en aprendizaje por refuerzo offline distribucional: el modelo sirve como referencia reproducible para comparar criticos DIVL frente a alternativas (validacion de articulos sobre criticos distribuidos en RL offline).
- Evaluacion comparativa de metodos (benchmarking): con 5 semillas y rejilla comun de estados iniciales, se puede medir varianza entre semillas y la ventaja frente a otros brazos de la campana Mulligan.
- Generacion de datos sinteticos de rollouts: la politica puede ejecutarse en simulacion para recolectar trayectorias adicionales que alimenten otro entrenamiento o proceso de destilacion.
- Estudio de robustez y generalizacion: la tasa de exito sobre una rejilla reservada permite analizar la sensibilidad de una politica de difusion a cambios en las condiciones iniciales.
- Punto de partida para fine-tuning de manipulacion robotica: el actor congelado y el critico DIVL pueden usarse como inicializacion en tareas de insercion o apilado mas complejas en simulacion.
- Validacion de tuberias de entrenamiento: el repositorio incluye `release.json` con SHA-256 de cada archivo y configuraciones de ejecucion en el repositorio de codigo, lo que permite reproducir la campana completa en CI.
- Verificacion de implementaciones propias: las tasas de exito reportadas por semilla actuan como ground truth para validar simuladores o baterias de evaluacion internas.

## Benchmarks y rendimiento

Evaluacion en rejilla de estados iniciales reservada (`sim-square-narrow-r00-r03-eval`), 8000 rollouts por semilla:

| Semilla | N de estados iniciales | Exitos |
|---|---|---|
| seed-1 | 32 | 5837/8000 |
| seed-2 | 32 | 6048/8000 |
| seed-3 | 32 | 5969/8000 |
| seed-4 | 32 | 5838/8000 |
| seed-5 | 32 | 5740/8000 |

Tasas de exito implicitamente derivadas de los conteos (cálculo propio sobre los datos de la model card): 72,96 % (seed-1), 75,60 % (seed-2), 74,61 % (seed-3), 72,98 % (seed-4) y 71,75 % (seed-5).

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, al no tratarse de un modelo de texto.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. El repositorio ocupa 1,4 GB en total, pero ese tamano incluye 5 semillas, `stats.json` y metadatos; la memoria real de inferencia depende del tamano del actor de difusion y del critico DIVL, no especificados.
- GPUs recomendadas: no disponible. Para ejecutar politicas de difusion en simulacion robotica, es habitual requerir GPU con CUDA; se recomienda al menos una GPU con soporte PyTorch reciente (por ejemplo, RTX 3090/4090 o superiores) para evitar latencias de inferencia altas.
- Cabeza en GPU de consumo: probablemente si, dado que los pesos totales del repositorio son 1,4 GB, pero el dato exacto de VRAM por semilla no esta publicado.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, TGI, llama.cpp, Ollama no son aplicables). El despliegue esperado es cargar `policy.pt` con PyTorch directamente, en un entorno de confianza.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Dominio | Licencia | Disponibilidad | Rendimiento en `sim-square-narrow` |
|---|---|---|---|---|---|
| `sim-square-narrow-r02-auto-iql-success-bc-n32-divl` (este) | No disponible | Robotica simulada | MIT | Hugging Face | 71,75 %-75,60 % segun semilla |
| `sim-square-narrow-r02-auto-iql-success-bc-n32-idql` | No disponible | Robotica simulada | MIT (misma campana) | Hugging Face | No disponible en la informacion proporcionada |
| Otros brazos de la campana Mulligan (R0-R3) | No disponible | Robotica simulada | MIT | Hugging Face y Policy Arena | No disponible en la informacion proporcionada |

La model card referencia explicitamente el Policy Arena (`https://arena.mulligan.page`) como lugar donde consultar evaluaciones comparativas entre brazos. Fuera de esa campana no se han proporcionado modelos comparables con datos verificables.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la documentacion del modelo; al ser una politica entrenada con demostraciones de teleoperacion y rollouts filtrados por exito, hereda las limitaciones de esos datos (posibles sesgos hacia trayectorias cercanas a las demostraciones).
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero al ser un actor de difusion puede generar acciones fuera de distribucion cerca de estados no vistos.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto ni lenguaje natural.
- Restricciones de licencia: licencia MIT, sin restricciones declaradas para uso comercial; aun asi, la model card advierte que los `.pt` son pickles de PyTorch y deben cargarse solo en entornos de confianza por motivos de seguridad.
- Caveat de evaluacion: los resultados se han medido en una rejilla de estados iniciales de 32 puntos por semilla y 8000 rollouts, lo que reduce la varianza estadistica pero no garantiza comportamiento equivalente fuera de la simulacion `sim-square-narrow` ni en robots fisicos.
- Cifras de exito auto-reportadas por el autor en la model card; no se ha verificado de forma externa en la informacion disponible.
- Se desconoce si el critico DIVL se usa solo para entrenamiento o tambien en tiempo de inferencia; los artefactos publicados son `policy.pt` y `stats.json`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mulligan/sim-square-narrow-r02-auto-iql-success-bc-n32-divl
- Modelo base del actor congelado: https://huggingface.co/mulligan/sim-square-narrow-r02-auto-iql-success-bc-n32-idql
- Articulo: https://arxiv.org/abs/2610.05882
- Repositorio de codigo: https://github.com/ankile/mulligan
- Pagina del proyecto: https://mulligan.page
- Policy Arena (evaluaciones): https://arena.mulligan.page
- Organizacion de datasets: https://huggingface.co/mulligan
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-narrow-r00-r03-eval
- Dataset de teleoperacion: https://huggingface.co/datasets/mulligan/sim-square-narrow-c00-teleop-baseline
- Dataset de rollouts IQL: https://huggingface.co/datasets/mulligan/sim-square-narrow-c01-auto-iql-n32-policy-rollouts
- Dataset de rollouts IQL etiquetados por exito: https://huggingface.co/datasets/mulligan/sim-square-narrow-c02-auto-iql-success-bc-n32-policy-rollouts
