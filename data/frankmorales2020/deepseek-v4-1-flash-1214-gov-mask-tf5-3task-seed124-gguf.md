# frankmorales2020/DeepSeek-V4.1-Flash-1214-gov-mask-tf5-3task-seed124-gguf

## Resumen

DeepSeek-V4.1-Flash-1214-gov-mask-tf5-3task-seed124-gguf es un checkpoint derivado del modelo base cuantizado `unsloth/DeepSeek-V4.1-Flash-1214-GGUF` (formato GGUF, cuantización `UD-IQ1_S`) publicado por el usuario `frankmorales2020`. No es un modelo fundacional nuevo, sino un experimento de *continual learning* sobre un modelo congelado al que se le han añadido adaptadores de cuello de botella (*bottleneck adapters*) en los bloques 36-39 de 40, con dimensión interna 5120 y 128 unidades por capa.

El objetivo del checkpoint es demostrar aprendizaje continuo sin olvido catastrófico sobre tres tareas secuenciales y solapadas derivadas del dataset AG News (A: World vs Sports, B: Business vs Sci/Tech, C: World vs Sci/Tech). Cada tarea posee unidades propias congeladas (verificadas por SHA-256, deriva 0.0000) y su propia cabeza de clasificación binaria. La variante **gov_mask_tf5** añade enrutamiento sin identidad de tarea en tiempo de inferencia, es decir, el modelo decide qué tarea atender sin recibir la etiqueta de tarea.

Su relevancia es metodológica más que de producto: muestra que es posible adaptar un modelo grande cuantizado a 1 bit (`UD-IQ1_S`) con un coste de adaptación reducido (19 tensores `govmask.*`) manteniendo un rendimiento medio del 87,49 % en clasificación de AG News con un olvido medio (FGT) de 2,93 puntos. La ficha se publica con 855 descargas y 2 likes.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base DeepSeek-V4.1-Flash-1214 en formato GGUF, adaptado con bottleneck adapters en los bloques 36-39 de 40 (d = 5120, 128 unidades por capa) y cabezas binarias por tarea |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado y el autor no lo declara) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluación usa `max_len=96`) |
| Tipos de cuantizacion | GGUF `UD-IQ1_S` (base), con 19 tensores `govmask.*` adicionales en el shard 1 |
| Idiomas soportados | inglés (`en` en los metadatos; dataset AG News) |
| Licencia | no disponible |
| Formato de pesos | GGUF (repo de 233,0 GB; shard 1 con los tensores `govmask.*`) |
| Modelo base | unsloth/DeepSeek-V4.1-Flash-1214-GGUF (UD-IQ1_S) |
| Dataset de ajuste | fancyzhx/ag_news |
| Repo | 233,0 GB |
| Librería | gguf |
| Semilla destacada | seed 124 (mejor validación entre 3 seeds) |

## Arquitectura y entrenamiento

El modelo mantiene congelado el base `DeepSeek-V4.1-Flash-1214` en cuantización `UD-IQ1_S` y añade adaptadores de tipo *bottleneck* tras los bloques 36-39 (40 bloques en total), con dimensión 5120 y 128 unidades por capa. Cada tarea tiene su propio conjunto de unidades congeladas —verificadas por SHA-256 con deriva 0.0000— y su propia cabeza de dos clases. El método se denomina `gov_mask` porque enmascara las unidades por tarea para evitar interferencia.

El entrenamiento se realizó en una sola A100 sobre tres tareas binarias solapadas de AG News: A (World vs Sports), B (Business vs Sci/Tech) y C (World vs Sci/Tech). La variante `gov_mask_tf5` añade un router sin identidad de tarea, seleccionado por semilla sobre los textos de validación con votación de reglas (`ml_maha_cal`, `fmaha_cal+maha_cal`, `fproto_cal+fmaha_cal`). No se informa de RLHF ni DPO; el procedimiento es de ajuste supervisado de adaptadores con evaluación por semilla.

## Capacidades

- Clasificación binaria de texto en inglés sobre categorías de AG News (World, Sports, Business, Sci/Tech) mediante cabezas de dos clases por tarea.
- Enrutamiento sin identidad de tarea (`tf5`), permitiendo que el modelo decida la tarea sin etiqueta explícita.
- Aprendizaje continuo en tres tareas secuenciales con olvido catastrófico bajo (FGT de 0,00 en `gov_mask` con identidad de tarea y 2,93 ± 0,71 en `tf5`).
- Aplicación de adaptadores mediante hooks en PyTorch sobre los bloques 36-39.
- Inferencia por un único forward pass con las unidades y cabeza de la tarea enrutada.
- No se han documentado capacidades de generación abierta, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes multi-paso en la model card.

## Casos de uso

- **Evaluación de métodos de *continual learning***: este checkpoint sirve como artefacto reproducible para medir olvido catastrófico en clasificación de texto en un modelo cuantizado a 1 bit, con resultados por seed y verificación por hash de las unidades.
- **Investigación en enrutamiento sin identidad de tarea**: la variante `tf5` permite estudiar mecanismos de selección de tarea en fase de test (sin etiqueta de tarea) y comparar con enrutamiento supervisado (`gov_mask`).
- **Clasificación de noticias en flujos de bajo coste**: con un modelo cuantizado a `UD-IQ1_S`, es posible ejecutar clasificación binaria de noticias en inglés sobre categorías AG News en entornos con restricciones de memoria.
- **Estudio de adaptación sobre modelos congelados de gran escala**: muestra cómo añadir adaptadores ligeros (19 tensores `govmask.*`) a un modelo GGUF sin re-entrenar el base, útil para diseñar experimentos de adaptación de bajo coste.
- **Análisis de drift en cuantización de 1 bit**: el protocolo reporta diferencias de 0,5-1,1 puntos entre el log de entrenamiento y el recálculo sobre los checkpoints, debido al batching y al padding en un modelo cuantizado, lo que sirve como referencia para medir ruido de evaluación.
- **Base didáctica de aprendizaje continuo**: los cuadernos y el artículo referenciados permiten replicar el procedimiento completo (tres tareas solapadas, selección de regla por validación, certificación por hash) en una sola A100.

## Benchmarks y rendimiento

Datos de clasificación por clase AG News sobre el split de test (500 textos por clase, 3 seeds, una A100):

| Configuración | ACC (%) | FGT | Última tarea (%) |
|---|---|---|---|
| gov_mask con identidad de tarea (log de entrenamiento) | 91,96 ± 0,36 | 0,00 | 93,40 ± 0,26 |
| gov_mask con identidad de tarea (recalculado desde checkpoints) | 92,32 ± 0,21 | 0,00 | 93,70 ± 0,35 |
| gov_mask_tf5 sin identidad de tarea (regla completa) | 87,49 ± 1,04 | 2,93 ± 0,71 | 87,90 ± 1,60 |
| Seed 124 (checkpoint de este repo) | 88,37 | 2,45 | 89,50 |

Comprobación de inferencia a través del GGUF (seed 124, enrutamiento `tf5` guardado, 40 textos de test de AG News, 10 por clase): 87,5 % de *accuracy* y misma clase que el run `tf5` guardado en el 97,5 % de los textos. Con 40 textos el error de muestreo es de unos 5 puntos, por lo que el resultado de referencia es la tabla de 2000 textos.

Protocolo: tres tareas solapadas, evaluación por clase, una A100. La regla por seed se eligió sobre los textos de validación de esa misma seed. Las tres seeds cumplen certificación (última tarea ≥ 85, FGT ≤ 10 y hashes de unidades sin cambios).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Tamaño del repo: 233,0 GB, por lo que el almacenamiento necesario es de al menos 233 GB (el autor indica 233 GB para el base en shards 2-5 y ~20 MB adicionales para `tf5/seed124/`).
- Entrenamiento documentado en una única A100 (protocolo del autor); no se detalla el resto de la configuración.
- VRAM de inferencia: no disponible de forma detallada; el modelo carga desde el base GGUF (`UD-IQ1_S`) con el loader de Unsloth (`FastLanguageModel.from_pretrained(..., gguf_file=<shard 1>, gguf_packed=True)`) y los 19 tensores `govmask.*` se leen con `gguf-py` desde el shard 1 del repo.
- No se reporta si cabe en GPU de consumo (RTX 4090 u otras); no disponible.
- Opciones de despliegue: ruta probada con Unsloth como loader del base GGUF más hooks en PyTorch en los bloques 36-39. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Advertencia del autor: la carga del modelo usando el shard 1 de este repo con el loader de Unsloth no ha sido probada; la ruta probada usa los shards 2-5 del repo de Unsloth.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`gov-mask-tf5-3task-seed124`) | no disponible | no disponible | ACC 87,49-92,32 en AG News (clasificación binaria) | no disponible | Hugging Face, GGUF, 855 descargas |
| `unsloth/DeepSeek-V4.1-Flash-1214-GGUF` (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| No se ha identificado en la información disponible otro checkpoint comparable de continual learning sobre el mismo base | — | — | — | — | — |

## Limitaciones y advertencias

- El router `tf5` no guarda las estadísticas de ajuste (medias de clase, covarianzas, prototipos), solo las puntuaciones de enrutamiento de los 2000 textos de test: la inferencia `tf5` funciona sobre esos 2000 textos y no de forma general sobre textos nuevos arbitrarios.
- La inferencia `tf5` se ha validado con 40 textos de test (error de muestreo ~5 puntos); la cifra robusta es la de 2000 textos.
- El meta de parámetros y la licencia no están disponibles; conviene verificar la licencia del modelo base antes de cualquier uso comercial.
- Repo de 233,0 GB: no se ha documentado que quepa en GPU de consumo.
- Riesgo de alucinación no cuantificado: el modelo se evalúa únicamente como clasificador binario en inglés; no se ha validado para generación abierta ni para otros idiomas distintos del inglés.
- Las métricas recalculadas difieren de 0,5 a 1,1 puntos por tarea respecto al log de entrenamiento, por batching y padding sobre un modelo cuantizado: los decimales son aproximados.
- La ruta de carga desde el propio repo con el loader de Unsloth no está probada.
- No se documentan sesgos específicos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/frankmorales2020/DeepSeek-V4.1-Flash-1214-gov-mask-tf5-3task-seed124-gguf
- Modelo base: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF
- Dataset: https://huggingface.co/datasets/fancyzhx/ag_news
- Cuaderno de entrenamiento: https://github.com/frank-morales2020/AST/blob/main/gov_mak_tf5_deepseek_v4p1_flash_1214.ipynb
- Cuaderno de inferencia: https://github.com/frank-morales2020/AST/blob/main/GOV_DS.ipynb
- Artículo: https://medium.com/ai-simplified-in-plain-english/three-tasks-zero-forgetting-continual-learning-on-a-frozen-1-bit-class-deepseek-5a36f6730e18
