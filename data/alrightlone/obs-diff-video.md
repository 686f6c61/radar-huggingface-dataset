# Alrightlone/OBS-Diff-Video

## Resumen

OBS-Diff-Video es un conjunto de checkpoints podados del modelo de generacion de video texto-a-video Wan2.1-T2V-1.3B, publicado por el usuario Alrightlone en Hugging Face. El modelo aplica una poda estructurada en una sola pasada (one-shot structured pruning) mediante el metodo OBS-Diff, descrito en el articulo arXiv:2510.06751, y no recibe ningun finetuning posterior a la poda. Se incluyen tambien dos checkpoints de referencia basados en poda por magnitud L1 con la misma tasa de dispersidad, para poder comparar metodos.

El modelo base es Wan2.1-T2V-1.3B-Diffusers, un difusion transformer para generacion de video con aproximadamente 1.300 millones de parametros. La propuesta de esta ficha es reducir el coste computacional del modelo original manteniendo la calidad perceptual: con una dispersidad del 15% se reducen un 15,5% los MACs y un 12,1% los parametros, con una aceleracion medida de 1,17x; con el 25% de dispersidad se reducen un 23,8% los MACs y un 19,5% los parametros, con una aceleracion de 1,27x.

Es relevante ahora porque demuestra que es posible comprimir modelos de difusion para video sin reentrenamiento, un escenario muy util cuando el presupuesto de computo de inferencia es limitado. El repositorio ocupa 9,6 GB e incluye los cuatro checkpoints podados (15% y 25%, con OBS-Diff y con L1), la especificacion exacta de indices podados y los hashes SHA256 de todos los ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) para texto-a-video, derivado de Wan2.1-T2V-1.3B, con 30 bloques podados de forma estructurada |
| Parametros totales | Aproximadamente 1.300 millones en el modelo denso de referencia; reduccion del 12,1% con dispersidad del 15% y del 19,5% con el 25% (cifra exacta tras la poda no disponible) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de difusion; no aplica una ventana de contexto de lenguaje) |
| Tipos de cuantizacion | No disponible (los checkpoints se distribuyen en bfloat16; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Ingles (etiqueta de idioma `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de diffusers compatibles con la estructura de Wan; el repositorio ocupa 9,6 GB e incluye SHA256SUMS |

Estructura de poda por bloque:

| Carpeta | Cabezas de atencion attn1 | Cabezas de atencion attn2 | Neuronas FFN |
|---|---|---|---|
| `obs_s15/`, `l1_s15/` | 10 / 12 | 10 / 12 | 7616 / 8960 |
| `obs_s25/`, `l1_s25/` | 9 / 12 | 9 / 12 | 6720 / 8960 |

Los 30 bloques se podan con la misma proporcion y el fichero `prune_spec.json` registra los indices exactos que se conservan.

## Arquitectura y entrenamiento

El modelo es un diffusion transformer (DiT) de Wan2.1 para generacion de video a partir de texto, con 30 bloques que combinan atencion con normalizacion RMSNorm y redes feed-forward. Sobre ese backbone se aplica una poda estructurada one-shot con OBS-Diff: se eliminan cabezas de atencion (en ambos tipos de atencion, attn1 y attn2) y neuronas de las capas FFN, empleando la informacion de segundo orden de la matriz Hessiana para decidir que se poda. No hay recuperacion posterior ni finetuning, de modo que los pesos restantes son los del modelo base sin cambios de entrenamiento.

Una particularidad tecnica importante es que Wan normaliza Q y K con una unica RMSNorm sobre todas las cabezas. Por eso, eliminar las filas Q/K de una cabeza rescatalaria a todas las cabezas supervivientes. Para evitarlo, las filas Q/K de las cabezas eliminadas se conservan al final de `to_q` y `to_k`, de modo que la estadistica de normalizacion sigue siendo exacta, pero esas filas nunca intervienen en la atencion. Ese es tambien el motivo de que la reduccion de parametros sea menor que la de MACs. Los checkpoints no se pueden cargar directamente con `from_pretrained`: hay que reestructurar los bloques a las formas podadas mediante la utilidad `load_pruned_transformer` del paquete `obs_diff_video`.

## Capacidades

- Generacion de video a partir de texto (text-to-video) a 480p y 81 fotogramas con 50 pasos de inferencia y guidance scale 5.
- Inferencia con prompt negativo, usando por defecto el prompt negativo estandar de Wan.
- Rendimiento evaluado en las seis dimensiones de VBench: consistencia del sujeto, consistencia del fondo, suavidad del movimiento, grado dinamico, calidad estetica y calidad de imagen.
- Compatibilidad con el pipeline `WanPipeline` de diffusers y con el VAE `AutoencoderKLWan`.
- Reproduccion determinista con semillas fijas (evaluado con 5 muestras por prompt).
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento: es exclusivamente un modelo generativo texto-a-video.

## Casos de uso

- Generacion de prototipos de video con presupuesto de computo ajustado: el checkpoint `obs_s15` reduce un 15,5% los MACs frente al modelo denso y mantiene practicamente intactas las metricas de calidad de imagen (0,6889 frente a 0,6819) y estetica (0,5727 frente a 0,6135), lo que permite iterar prompts con menor coste por generacion.
- Investigacion en compresion de modelos de difusion: los cuatro checkpoints (OBS-Diff y L1 a 15% y 25%) y `prune_spec.json` sirven como referencia reproducible para comparar tecnicas de poda estructurada en video.
- Produccion de clips cortos para redes sociales: el modelo genera clips de 480p y 81 fotogramas con prompts de escena natural; la version `obs_s25` es la mas rapida de las publicadas con una aceleracion de 1,27x.
- Evaluacion de compromisos calidad-latencia: las tablas de VBench por dimension permiten decidir entre el modelo denso (342 s por video en una H20), el podado al 15% (292 s) y el podado al 25% (269 s).
- Integracion en pipelines de diffusers: la utilidad `load_pruned_transformer` se usa dentro de `WanPipeline`, por lo que se puede sustituir el transformer denso por uno podado sin reescribir el codigo de generacion.
- Docencia y demostraciones de pruning: el repositorio incluye un blog con figuras y analisis completo que documenta el efecto de la poda sobre cada metrica de VBench, util para explicar la diferencia entre artefactos de metrica y degradacion real.

## Benchmarks y rendimiento

Evaluacion en VBench (6 dimensiones, 5 muestras por prompt, 480p, 81 fotogramas, 50 pasos, CFG 5, tiempo por video en una sola H20):

Dispersidad del 15%:

| Carpeta | Metodo | Tiempo aprox. | SC | BC | MS | DD | AQ | IQ |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| — | Denso (referencia) | 342 s | 0,9445 | 0,9647 | 0,9808 | 0,6222 | 0,6135 | 0,6819 |
| `l1_s15/` | L1 (baseline) | 292 s | 0,9000 | 0,9675 | 0,9417 | 0,9222 | 0,2695 | 0,4592 |
| `obs_s15/` | OBS-Diff | 292 s | 0,9617 | 0,9749 | 0,9885 | 0,3861 | 0,5727 | 0,6889 |

Dispersidad del 25%:

| Carpeta | Metodo | Tiempo aprox. | SC | BC | MS | DD | AQ | IQ |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| — | Denso (referencia) | 342 s | 0,9445 | 0,9647 | 0,9808 | 0,6222 | 0,6135 | 0,6819 |
| `l1_s25/` | L1 (baseline) | 269 s | 0,9108 | 0,9554 | 0,9273 | 1,0000 | 0,2413 | 0,5411 |
| `obs_s25/` | OBS-Diff | 269 s | 0,9621 | 0,9786 | 0,9913 | 0,3417 | 0,5230 | 0,6808 |

Las siglas corresponden a sujeto (SC), fondo (BC), suavidad del movimiento (MS), grado dinamico (DD), calidad estetica (AQ) e calidad de imagen (IQ). El valor DD debe leerse con cuidado: en el caso de L1 el 1,0000 es un artefacto porque sus salidas colapsan a ruido de alta frecuencia, lo que infla la metrica basada en flujo optico mientras la calidad estetica cae un 61% y el bitrate sube 4,8x. El DD mas bajo de OBS-Diff es, en cambio, una perdida real de movimiento con la calidad de fotograma intacta. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- Inferencia evaluada en una GPU NVIDIA H20 con el modelo en bfloat16; los tiempos medidos son 342 s (denso), 292 s (15% de dispersidad) y 269 s (25% de dispersidad) por video de 480p, 81 fotogramas y 50 pasos.
- Los checkpoints deben usarse en bfloat16; la model card advierte de que sin `torch_dtype=torch.bfloat16` la generacion es mucho mas lenta y los numeros de la tabla no coinciden.
- Fijar el VAE en float32 (`torch_dtype=torch.float32` en `AutoencoderKLWan`) segun el ejemplo de uso de la model card.
- No se ha documentado la VRAM exacta ni ejecuciones en GPUs de consumo (RTX 4090, etc.); con un backbone de 1.300 millones de parametros en bfloat16 el peso ocupa varios GB, pero el dato no esta publicado en la informacion disponible.
- Opciones de despliegue: pipeline `WanPipeline` de diffusers cargando el transformer podado con `load_pruned_transformer` del paquete `obs_diff_video` (instalable via `pip install git+https://github.com/Alrightlone/OBS-Diff-Video`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: unicamente los tiempos por video citados anteriormente en una sola H20; no hay datos de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OBS-Diff-Video `obs_s15` | ~1.300 M reducidos un 12,1% | 480p, 81 fotogramas, 50 pasos | SC 0,9617, BC 0,9749, MS 0,9885, DD 0,3861, AQ 0,5727, IQ 0,6889 | Apache 2.0 | Hugging Face |
| OBS-Diff-Video `obs_s25` | ~1.300 M reducidos un 19,5% | 480p, 81 fotogramas, 50 pasos | SC 0,9621, BC 0,9786, MS 0,9913, DD 0,3417, AQ 0,5230, IQ 0,6808 | Apache 2.0 | Hugging Face |
| Wan2.1-T2V-1.3B denso (modelo base) | ~1.300 M | 480p, 81 fotogramas, 50 pasos | SC 0,9445, BC 0,9647, MS 0,9808, DD 0,6222, AQ 0,6135, IQ 0,6819 | Apache 2.0 | Hugging Face |
| Baseline L1 `l1_s15` | ~1.300 M reducidos un 12,1% | 480p, 81 fotogramas, 50 pasos | SC 0,9000, BC 0,9675, MS 0,9417, DD 0,9222, AQ 0,2695, IQ 0,4592 | Apache 2.0 | Hugging Face |

No se dispone en la informacion proporcionada de comparativas con otros modelos de generacion de video de terceros.

## Limitaciones y advertencias

- Solo se ha validado un backbone: Wan2.1-T2V-1.3B, y unicamente para texto-a-video. No se ha probado en modelos de 14.000 millones ni en image-to-video.
- El 25% de dispersidad esta por encima del punto de funcionamiento comodo: la calidad estetica cae un 15% y la fidelidad al prompt se degrada en algunas muestras. La model card recomienda el 15%.
- Los resultados son de una sola pasada de poda, sin finetuning de recuperacion; la degradacion por encima del 15% es irreparable sin reentrenar.
- La metrica DD puede inducir a error: un valor mas alto no implica mejor calidad, como demuestra el colapso de L1 a ruido de alta frecuencia.
- Los checkpoints no se pueden cargar directamente con `from_pretrained`; requieren la utilidad `load_pruned_transformer` y reestructurar los bloques.
- Debe usarse bfloat16 en el pipeline; en otro tipo de dato la velocidad y los resultados no coinciden con los publicados.
- El modelo solo esta etiquetado para ingles (`en`).
- Riesgo de alucinacion y sesgo: no se documentan evaluaciones especificas de sesgo ni de fidelidad textual mas alla de las dimensiones de VBench.
- Licencia Apache 2.0, sin restricciones comerciales documentadas adicionales.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y el autor es un usuario individual, sin validacion externa del proyecto.

## Enlaces

- [Hugging Face: Alrightlone/OBS-Diff-Video](https://huggingface.co/Alrightlone/OBS-Diff-Video)
- [Modelo base: Wan-AI/Wan2.1-T2V-1.3B-Diffusers](https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers)
- [Articulo OBS-Diff: arXiv:2510.06751](https://arxiv.org/abs/2510.06751)
- [Repositorio GitHub: OBS-Diff-Video](https://github.com/Alrightlone/OBS-Diff-Video)
- [Blog con figuras y analisis completo](https://github.com/Alrightlone/OBS-Diff-Video/blob/main/docs/blog.md)
