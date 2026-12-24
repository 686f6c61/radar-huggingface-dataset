# eternalaudrey/CellTrack-Repair-Qwen4-35B-A3B-DPO

## Resumen

CellTrack-Repair-Qwen4-35B-A3B-DPO es un modelo vision-lenguaje derivado de Qwen/Qwen4-35B-A3B (revision `c93e56b88723044caa5fb44d752795e41f7a0cc8`) y publicado por el usuario eternalaudrey en Hugging Face. Su proposito es revisar y corregir seguimientos celulares (cell tracking) sobre secuencias de microscopia: inspecciona la imagen, sigue el movimiento y el linaje de las celulas, propone ediciones de tracking y cierra un episodio de reparacion. El propio harness (`celltrack-agent`) aplica esas ediciones y puntua el resultado.

El modelo se obtuvo mediante supervised fine-tuning seguido de Direct Preference Optimization (DPO) a nivel de trayectoria, con los pesos fusionados en un unico checkpoint. Se apoya en el modelo base Qwen4-35B-A3B, que por su nombre de familia corresponde a una arquitectura Mixture-of-Experts de 35.000 millones de parametros totales y aproximadamente 3.000 millones activos; no obstante, la model card no aporta ficha tecnica propia del backbone (longitud de contexto, tokenizador multilingue, etc.), por lo que esos datos se marcan como no disponibles.

Su relevancia es experimental y de nicho: automatiza una tarea de curacion cientifica normalmente manual (detectar errores de identidad de celulas, divisiones, fusiones y entradas/salidas de campo en peliculas de microscopia) y lo hace en modo agente con herramienta de edicion. El repositorio ocupa 113,7 GB en safetensors fusionados y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre de familia sugiere Mixture-of-Experts sobre transformer; el tag oficial es `qwen4_moe`) |
| Parametros totales | no disponible en la model card (el nombre del modelo indica 35B totales; el recuento de la ficha de HF no esta verificado) |
| Parametros activos | no disponible (el nombre del modelo indica A3B, es decir, alrededor de 3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors fusionados en precision original; no se documentan versiones GGUF ni AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards fusionados), configuracion del modelo y artefactos de tokenizer/processor; incluye la cabeza multi-token prediction de Qwen4 |
| Revision del modelo base | Qwen/Qwen4-35B-A3B `c93e56b88723044caa5fb44d752795e41f7a0cc8` |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| Tamano del repo | 113,7 GB |
| Descargas / likes | 63 / 0 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del backbone; el modelo hereda las de Qwen/Qwen4-35B-A3B, del que solo se indica que existe una cabeza de multi-token prediction cuyos ficheros compatibles se incluyen en el repositorio. Segun la nomenclatura del modelo, el backbone seria un Mixture-of-Experts con 35B de parametros totales y unos 3B activos, pero no hay ficha tecnica publicada en la informacion disponible que confirme capas, atencion o dimensiones.

El post-entrenamiento consta de supervised fine-tuning seguido de DPO a nivel de trayectoria, con los pesos fusionados. Los hiperparametros documentados del DPO son: 3.170 pares de entrenamiento y 249 pares de validacion, una epoca, learning rate 0,0001, beta 0,1, coeficiente RPO 0,2, LoRA con rango 8 y alpha 16,0. El entrenamiento se hizo sobre el dataset `eternalaudrey/CellTrack-Repair-Bench` y el modelo se opera con el harness `celltrack-agent`, que expone herramientas de evidencia y de aplicacion de ediciones (`apply_edit`) y puntua las trayectorias resultantes. No se documenta RLHF, ni el numero de tokens de vision o de texto usados, ni la composicion completa del dataset.

## Capacidades

- Razonamiento visual sobre peliculas de microscopia: inspeccion de imagenes y seguimiento de movimiento y linaje celular.
- Deteccion y propuesta de ediciones de tracking (correccion de identidades, asociaciones entre fotogramas, errores de division o de trayectoria).
- Modo agente con llamadas a herramientas: el modelo decide que evidencia consultar y cuando cerrar el episodio de reparacion; la evaluacion fijo un presupuesto de 16 llamadas a herramientas por episodio.
- Razonamiento de bajo esfuerzo con reintento opcional: la receta de evaluacion usa `--think-retry 4000`, es decir, reintento si el modelo no emite etiquetas think dentro de un presupuesto de 4000 tokens.
- Salida estructurada de ediciones consumible por el harness (`apply_edit`), con validacion posterior por parte del sistema externo.
- Capacidades de chat y de vision generales heredadas del modelo base Qwen4-35B-A3B; la model card no las detalla.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Soporte de audio, codigo o tool calling generico fuera del harness: no disponible.

## Casos de uso

- Curacion de tracking celular en laboratorios de bioimagen: el modelo revisa una pelicula de microscopia con su tracking inicial y propone ediciones concretas de asociaciones; el harness aplica los cambios y permite comprobar ahorro de tiempo frente a la revision manual.
- Filtrado previo en pipelines de analisis celular: insertado como agente de control de calidad antes de medir velocidades, trayectorias o linajes, elimina errores de identidad que contaminarian las metricas aguas abajo.
- Reparacion guiada por evidencia en datasets publicos: con las herramientas de evidencia del harness, el modelo puede comparar fotogramas y decidir entre editar una asociacion o rechazarla, usando el ratio de rechazo de ediciones como senal de fiabilidad.
- Benchmarking reproducible de agentes cientificos: el modelo puede servir como referencia de comparacion sobre CellTrack-Repair-Bench (647 casos, 881 errores objetivo, siete colecciones de microscopia) y sobre los 110 videos reservados.
- Evaluacion zero-shot en modalidades no vistas: en la particion OOD del benchmark, el modelo logra retirar el 57,2% de los errores objetivo con un 43,2% de episodios limpios, por lo que es util como punto de partida antes de anotar datos de un nuevo microscopio o tipo celular.
- Investigacion sobre DPO a nivel de trayectoria: con hiperparametros y receta documentados (3.170 pares, LoRA rango 8, beta 0,1, RPO 0,2), el modelo sirve de experimento reproducible para estudiar preferencia en tareas con herramienta.
- Generacion de ediciones candidatas para revision humana: el formato de salida del harness permite usar al modelo como asistente que propone y un experto que valida, con registro completo de llamadas y rechazos.

## Benchmarks y rendimiento

Evaluacion sobre CellTrack-Repair-Bench con razonamiento de bajo esfuerzo, razonamiento previo retenido, temperatura 0, presupuesto de 16 llamadas a herramientas por episodio y `--think-retry 4000`:

| Particion | Episodios puntuados | Errores objetivo eliminados | Episodios limpios | Errores introducidos | Tasa de rechazo de ediciones | Segundos medios por episodio |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| In-distribution | 387 | 373/511 (73,0%) | 231 (59,7%) | 182 | 16,2% | 26,5 |
| Zero-shot OOD | 259 | 211/369 (57,2%) | 112 (43,2%) | 139 | 18,7% | 35,9 |
| Todos los casos | 646 | 584/880 (66,4%) | 343 (53,1%) | 321 | 17,2% | 30,3 |

Un episodio limpio elimina todos los errores objetivo sin introducir ningun error nuevo de tracking. La tasa de rechazo de ediciones es la fraccion de llamadas a `apply_edit` rechazadas por el harness. El benchmark tiene 647 casos y 881 errores objetivo en siete colecciones de microscopia; un episodio de Qwen4 carece de puntuacion valida almacenada y queda registrado en `evaluation_results.json`. No se publican resultados comparativos con otros modelos en la informacion disponible; tampoco hay MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 113,7 GB en safetensors fusionados, lo que da una cota inferior del footprint de pesos en precision original, pero la model card no especifica el formato de pesos ni el numero de parametros por elemento.
- GPU recomendadas: no disponible en la informacion proporcionada. Con un repositorio de 113,7 GB, el despliegue en precision original exige varios aceleradores de gama alta con memoria agregada superior a ese tamano (por ejemplo, unidades A100 80GB o H100 80GB en configuracion multi-GPU), pero la informacion disponible no confirma configuraciones validadas.
- Cabe en GPU de consumo: no disponible. No se distribuyen cuantizaciones GGUF ni AWQ/GPTQ, por lo que el despliegue en tarjetas de 24 GB como la RTX 4090 no esta documentado.
- Opciones de despliegue: transformers como libreria declarada; el tag `endpoints_compatible` indica compatibilidad con los endpoints gestionados de Hugging Face. La receta de servicio y evaluacion se documenta en el repositorio `celltrack-agent` (ruta `experiments/agentic/qwen4`), no en la model card. Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: la evaluacion reporta 26,5 s/episodio in-distribution, 35,9 s/episodio en OOD y 30,3 s/episodio de media, pero dependen del hardware y de la configuracion de servicio, que no se detallan.
- Presupuesto de ejecucion del agente: 16 llamadas a herramientas por episodio y reintento de razonamiento con ventana de 4000 tokens (`--think-retry 4000`).

## Comparativa con modelos similares

No hay modelos comparables documentados en la informacion proporcionada. La model card no cita alternativas especializadas en reparacion de cell tracking con herramientas, y el benchmark solo reporta el resultado de este modelo (un episodio carente de puntuacion valida).

| Modelo | Parametros | Contexto | Rendimiento en CellTrack-Repair-Bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CellTrack-Repair-Qwen4-35B-A3B-DPO | no disponible en la model card (nombre: 35B totales, A3B activos) | no disponible | 66,4% de errores objetivo eliminados; 53,1% episodios limpios; 17,2% rechazo de ediciones | Apache 2.0 | Hugging Face (113,7 GB, safetensors) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Tarea cientifica estrecha: el modelo esta post-entrenado para revisar tracking celular en modo agente; no hay evidencia de su comportamiento en tareas generales de vision o texto. El uso fuera del dominio microscopia requeriria validacion propia.
- Riesgo de alucinacion y de dano: en la particion in-distribution se introdujeron 182 errores nuevos sobre 387 episodios, y en OOD 139 sobre 259. Las reparaciones pueden empeorar el tracking inicial.
- Variabilidad por dominio: el rendimiento cae de un 73,0% de errores objetivo eliminados en in-distribution a un 57,2% en zero-shot OOD, y el 18,7% de ediciones propuestas son rechazadas por el harness en OOD.
- Dependencia de un harness externo: el modelo no aplica los cambios por si mismo; necesita el repositorio `celltrack-agent`, la pelicula de microscopia, el tracking inicial, el caso de reparacion y las herramientas de evidencia. Sin ese entorno, las salidas no son directamente utiles.
- Licencia: Apache 2.0 heredada del modelo base, pero la model card advierte de que el benchmark adjunto contiene colecciones con sus propios terminos; hay que revisar esas condiciones antes de reutilizar datos o distribuir resultados.
- Idiomas y contexto: no disponibles en la informacion proporcionada, por lo que no se puede garantizar cobertura multilingue ni ventanas largas de conversacion.
- Datos de evaluacion incompletos: falta la puntuacion de un episodio de Qwen4; las cifras publicadas corresponden a 646 episodios y 880 objetivos puntuados frente a los 647 casos y 881 errores del benchmark.
- Modelo experimental con muy poca traccion: 63 descargas y 0 likes en la ficha de Hugging Face, creada el 20 de diciembre de 2026. No es un checkpoint con comunidad, herramientas de cuantizacion ni soporte amplios.
- Sin resultados de benchmarks generales: no hay MMLU, HumanEval ni GSM8K, de modo que el efecto del post-entrenamiento sobre las capacidades del backbone no esta cuantificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/eternalaudrey/CellTrack-Repair-Qwen4-35B-A3B-DPO
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del modelo base: `c93e56b88723044caa5fb44d752795e41f7a0cc8`
- Benchmark: https://huggingface.co/datasets/eternalaudrey/CellTrack-Repair-Bench
- Paper: https://arxiv.org/abs/2612.30657
- Repositorio del harness: https://github.com/audreyeternal/celltrack-agent
- Guia de ejecucion del agente: https://github.com/audreyeternal/celltrack-agent/blob/main/docs/running.md
- Recetas de servicio y evaluacion para Qwen4: https://github.com/audreyeternal/celltrack-agent/tree/main/experiments/agentic/qwen4
