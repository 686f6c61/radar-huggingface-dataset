# levossadtchi/HTLM-B-Base-8K-Full-states

## Resumen

HTLM-B-Base-8K-Full-states es un repositorio de artefactos de investigación publicado por el usuario levossadtchi en Hugging Face. No contiene un modelo listo para inferencia, sino los estados de entrenamiento reanudables (`resume.pt`) de las ejecuciones completas de mid-training del modelo HTLM-B-Base-8K-Clean, capturados en el paso 480 652. Cada estado incluye pesos, estado del optimizador, estados aleatorios del entrenador propio del proyecto y ficheros auxiliares (`progress.json` con la evaluación sobre el conjunto congelado, `steps.json` y el final del log del entrenador).

El repositorio está pensado como copia de seguridad temporal de las ejecuciones en curso: un temporizador sobrescribe los estados cada pocas horas para no depender de las máquinas alquiladas, y el repositorio se eliminará cuando las ejecuciones finalizadas se publiquen en HTLM-B-Base-8K-Fork. Las dos variantes incluidas, `C/resume.pt` y `A/resume.pt`, se diferencian por el calendario de learning rate: la primera aplica un plateau y un coseno hasta cero partiendo de hasta un tercio del pico de la ejecución original, mientras que la segunda aplica un coseno desde las tasas finales del modelo padre hasta cero.

Aunque la model card no lo declara explícitamente como modelo desplegable, el nombre sugiere un transformer con ventana de contexto de 8 000 tokens y el tamaño del repositorio (2.2 GB) corresponde a pesos más estado de optimizador de un modelo de tamaño pequeño-medio, no a un modelo de gran escala. Su relevancia es puramente de investigación reproducible: permite inspeccionar y reanudar el mid-training de la familia HTLM-B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card no describe la arquitectura; el nombre indica base model con contexto de 8K) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 8 000 tokens (indicado en el nombre del modelo) |
| Tipos de cuantizacion | No disponible (los artefactos son estados de entrenamiento en `resume.pt`, no pesos cuantizados) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | `resume.pt` (estado del entrenador: pesos, optimizador y estados aleatorios); no hay safetensors ni GGUF publicados |

Datos adicionales del repositorio:

| Dato | Valor |
|---|---|
| Paso de entrenamiento publicado | 480 652 |
| Variantes incluidas | `C/resume.pt` y `A/resume.pt` |
| Ficheros auxiliares | `progress.json`, `steps.json`, final del log del entrenador |
| Tamano del repo | 2.2 GB |
| Descargas / likes | 0 / 0 |
| Creado / actualizado | 2026-12-24 |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna (tipo de atención, normalización, tokenizador ni número de capas). Lo que sí documenta es el procedimiento de entrenamiento: se trata de ejecuciones completas de mid-training del modelo HTLM-B-Base-8K-Clean, partiendo de ese modelo y continuando hasta el paso 480 652. Las dos variantes publicadas difieren en el calendario de learning rate: `C/resume.pt` usa un learning rate de hasta un tercio del pico de la ejecución clean, con un plateau seguido de un coseno hasta cero; `A/resume.pt` aplica un coseno desde las tasas finales del modelo padre hasta cero.

El estado guardado es el del entrenador propio del proyecto, no un checkpoint convertible directamente a formatos de inferencia estándar. La evaluación asociada se registra en `progress.json` sobre un conjunto congelado y las métricas de pasos en `steps.json`. No se indican datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto: no verificable con los artefactos publicados, ya que el repositorio no está destinado a carga en inferencia.
- Razonamiento, código y matemáticas: no disponibles.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Multilingüismo: no disponible.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponibles.
- Capacidad específica de este repositorio: reanudación de ejecuciones de mid-training con learning rate schedules configurables (variantes C y A).

## Casos de uso

- Reproducción de experimentos de mid-training: un investigador puede cargar `C/resume.pt` o `A/resume.pt` en el entrenador del proyecto para continuar exactamente desde el paso 480 652, incluyendo estado del optimizador y generadores aleatorios, lo que permite comparar los dos calendarios de learning rate.
- Auditoría de la curva de aprendizaje: los ficheros `progress.json` y `steps.json` permiten revisar la evolución de las métricas sobre el conjunto congelado sin necesidad de reentrenar.
- Recuperación ante fallos en clústeres alquilados: como el autor indica que un temporizador copia el estado cada pocas horas, el repositorio sirve de punto de restauración ante la pérdida de instancias de entrenamiento.
- Análisis de estabilidad del optimizador: al incluir los estados del optimizador, se pueden inspeccionar magnitudes de momentos, tasas efectivas y posibles divergencias en el mid-training.
- Comparación entre forks de la familia HTLM-B: el repositorio permite cruzar estados con HTLM-B-Base-8K-Clean y, cuando esté publicado, con HTLM-B-Base-8K-Fork.
- Docencia y formación en entrenamiento distribuido: los ficheros del log y de progreso permiten estudiar cómo se implementa un temporizador de checkpoints y un schedule de learning rate sobre un modelo base pequeño.

No se propone ningún caso de uso productivo (inferencia, atención al cliente, generación de código) porque el repositorio, según su propia model card, no contiene un modelo cargable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona únicamente una evaluación sobre un conjunto congelado registrada en `progress.json`, sin ofrecer las métricas en el texto.

## Requisitos de hardware

- Inferencia: no aplica directamente, al no publicarse pesos en formato de inferencia (safetensors o GGUF). Para cargar `resume.pt` es necesario el entrenador del proyecto, cuyo código no se enlaza en la model card.
- Reanudación de entrenamiento: el repo ocupa 2.2 GB por variante (pesos + estado de optimizador + estados aleatorios), por lo que el estado en memoria de entrenamiento suele requerir entre 3 y 4 veces ese tamaño según precisión y activaciones; no se detalla el modelo (entrenamiento) ni el tamaño de los activadores.
- GPU recomendadas: no disponibles; para el tamaño implícito de los artefactos (2.2 GB totales para dos estados) bastarían probablemente GPU de 16-24 GB, pero es una estimación no confirmada por el autor.
- Despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI en su forma actual, porque no hay pesos exportados a esos formatos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no relaciona este repositorio con otros modelos comparables ni existen referencias públicas a la familia HTLM-B fuera de los enlaces indicados. La comparación más directa es interna, entre las dos variantes del propio repositorio:

| Variante | Learning rate schedule | Uso principal |
|---|---|---|
| C/resume.pt | Hasta un tercio del pico de la ejecución clean, plateau y coseno a cero | Reanudar un mid-training con LR diferencial respecto al original |
| A/resume.pt | Coseno desde las tasas finales del modelo padre a cero | Reanudar con LR continuista del modelo padre |

## Limitaciones y advertencias

- El repositorio no es un modelo cargable: la model card lo advierte expresamente (`Not a model to load`). No intentes usarlo con librerías de inferencia estándar.
- El contenido se sobrescribe cada pocas horas por un temporizador, por lo que el estado puede cambiar sin aviso y no se garantiza la coherencia entre ficheros.
- El repositorio está previsto para ser eliminado cuando finalicen las ejecuciones y se publiquen en HTLM-B-Base-8K-Fork, así que los enlaces no son persistentes.
- Licencia no disponible: no hay información sobre condiciones de uso comercial o redistribución; se debe asumir uso únicamente investigador hasta que el autor indique lo contrario.
- Idiomas no indicados: no se puede determinar qué lenguas cubre el tokenizador ni la calidad del modelo en castellano.
- Sin benchmarks públicos: no se puede evaluar el rendimiento del modelo en tareas estándar sin ejecutar evaluaciones propias sobre el modelo base o el fork.
- Riesgo de alucinación y sesgos: no evaluables con los artefactos disponibles.
- Los ficheros `progress.json`, `steps.json` y el log final son los únicos datos de entrenamiento; la model card no documenta el dataset ni la cantidad de tokens, lo que limita la reproducibilidad completa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/levossadtchi/HTLM-B-Base-8K-Full-states
- Modelo base relacionado: https://huggingface.co/levossadtchi/HTLM-B-Base-8K-Clean
- Repositorio de resultados finales: https://huggingface.co/levossadtchi/HTLM-B-Base-8K-Fork
