# helen9975/pi05_telearms_v5_full_recap0

## Resumen

`pi05_telearms_v5_full_recap0` es un checkpoint de política robótica (visión-lenguaje-acción) publicado por el usuario `helen9975` en Hugging Face, derivado por *fine-tuning* completo de `helen9975/pi05_telearms_v5_full`. Se enmarca en la familia pi*0.6 y aplica *post-training* con acondicionamiento por ventaja (RECAP round 0): cada *prompt* de entrenamiento recibe un sufijo `, Advantage: positive` o `, Advantage: negative` derivado de etiquetas por fotograma de un crítico de estado y ventaja Monte Carlo.

El modelo resuelve el problema de control robótico bimanual (plataforma `bimanual-yam`, tarea de cubo) a partir de observaciones de tres cámaras y de una instrucción en lenguaje natural, generando *chunks* de 50 acciones. Su relevancia es metodológica: demuestra el uso de etiquetas de ventaja como condicionamiento explícito de la política en un *dataset* de gran escala (864.347 episodios, 1.050 millones de fotogramas a 30 Hz) entrenado sobre 16 GPU H100.

El repositorio contiene únicamente el directorio `pretrained_model/` del checkpoint final (paso 20.000), con 4.143.404.816 parámetros y un tamaño de 9,4 GB en formato `safetensors`, gestionado mediante la librería LeRobot 0.6.1. No se ha publicado evaluación en simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política visión-lenguaje-acción pi*0.6 (LLM + codificador visual + experto de acción), no disponible el detalle interno |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16 durante el entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (directorio `pretrained_model/` de LeRobot) |

## Arquitectura y entrenamiento

La política sigue el diseño pi*0.6: un modelo de lenguaje que procesa la instrucción, un codificador visual que consume tres cámaras con *letterbox* a 224x224 y un experto de acción que produce *chunks* de 50 acciones. Las acciones son relativas con pinzas absolutas. El *fine-tuning* es completo, abarcando LLM, visión y experto de acción, en bf16 con *gradient checkpointing* y variantes de *prompt* por tarea.

El entrenamiento parte de `helen9975/pi05_telearms_v5_full` (paso 195.313) con optimizador y planificador reiniciados. Se usan 16 H100 (2 nodos de 8), lote de 64 por GPU (global 1.024), 20.000 pasos (20,48 millones de muestras), AdamW con betas (0,9; 0,95) y *weight decay* 0,01, LR máximo 2,5e-5, 1.000 pasos de *warmup* y decaimiento coseno. El *dataset* es `mliu48/telearms-yam-cube-v5-realistic` (revisión `052e5550`), con 864.347 episodios y 1.050 millones de fotogramas a 30 Hz, sin episodios reservados para validación.

La innovación principal es el acondicionamiento por ventaja: las etiquetas provienen de `mliu48/telearms-yam-cube-v5-realistic-recap` (revisión `a5a03058`), con un crítico de estado y ventaja Monte Carlo que marca como positivos el 30 % superior de fotogramas por tarea (314.951.852 fotogramas positivos y 734.968.528 negativos). La etiqueta se omite en el 30 % de las muestras. El control entrenado de forma idéntica sin etiquetas es `helen9975/pi05_telearms_v5_full_recap0_bc`.

## Capacidades

- Generación de acciones robóticas en *chunks* de 50 pasos a partir de instrucciones en lenguaje natural.
- Control bimanual sobre la plataforma `bimanual-yam` en la tarea de cubo.
- Procesamiento de tres cámaras de entrada con *letterbox* a 224x224.
- Condicionamiento explícito por ventaja mediante el sufijo `, Advantage: positive` en el *prompt*.
- Política de flujo/difusión de acción (experto de acción acoplado a un LLM), según la familia pi*0.6.
- No se documentan capacidades de *tool calling*, agentes multi-paso, visión generalista ni audio.

## Casos de uso

- Manipulación bimanual en laboratorio: el modelo puede ejecutar la tarea de cubo sobre `bimanual-yam` recibiendo la instrucción en lenguaje natural y las tres vistas de cámara, generando *chunks* de 50 acciones con pinzas absolutas.
- Investigación en *post-training* con ventaja: sirve como referencia para reproducir el esquema RECAP comparando este checkpoint con su control `pi05_telearms_v5_full_recap0_bc` bajo el mismo *dataset* y planificador.
- Estudio de condicionamiento por *prompt*: permite medir el efecto de alternar `, Advantage: positive` y `, Advantage: negative` en la distribución de acciones generadas.
- Evaluación de escalado de datos robóticos: con 864.347 episodios y 1.050 millones de fotogramas, es un punto de partida para analizar el efecto del volumen de datos en políticas pi*0.6.
- Integración en *pipelines* LeRobot 0.6.1: el checkpoint se carga como `pretrained_model/` y puede conectarse a un bucle de control a 30 Hz para experimentos de imitación.
- Base para *fine-tuning* adicional: al ser un *fine-tune* completo con optimizador reiniciable, puede reentrenarse sobre tareas nuevas de la misma plataforma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La *model card* indica explícitamente que el modelo aún no ha sido evaluado en simulación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 4.143.404.816 parámetros en bf16, el peso ronda los 8,3 GB, por lo que se requiere al menos una GPU con más de 10 GB de VRAM para cargar los pesos, más memoria para activaciones y búferes de cámara.
- GPU de entrenamiento utilizadas: 16 x H100 (2 nodos x 8), lote de 64 por GPU.
- GPU recomendadas para inferencia: no especificadas; por tamaño de pesos, cabría en GPUs de consumo con 12-16 GB o más (por ejemplo, RTX 4090), aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: LeRobot 0.6.1 con el parche del repositorio `frodobots-org/telearms-roboplayground` (rama `v5-realistic`, commit `1f331e0`). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `helen9975/pi05_telearms_v5_full_recap0` | 4.143.404.816 | no disponible | sin evaluar en simulación | no disponible | Hugging Face, 0 descargas |
| `helen9975/pi05_telearms_v5_full` (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| `helen9975/pi05_telearms_v5_full_recap0_bc` (control) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el *dataset* está restringido a la tarea de cubo sobre `bimanual-yam`, por lo que la política no generaliza a otras tareas ni plataformas.
- Riesgo de alucinación: no aplica en el sentido de texto libre, pero sí existe riesgo de acciones fuera de distribución si el *prompt* no incluye el sufijo de ventaja esperado.
- Limitaciones de contexto e idioma: no disponibles; las instrucciones se manejan en inglés según los ejemplos de la *model card*.
- Restricciones de licencia: la licencia no está declarada, por lo que no puede asumirse uso comercial sin consultar al autor.
- El modelo debe invocarse con `, Advantage: positive` tras la instrucción (sufijo `TELEARMS_PROMPT_SUFFIX` del repositorio upstream); omitirlo cambia el comportamiento respecto al entrenamiento.
- No hay episodios reservados para validación en el *dataset*, por lo que no existe una métrica de generalización publicada.
- El checkpoint corresponde al paso 20.000 de una ronda RECAP; no se documenta si hay rondas posteriores.
- El repositorio contiene solo `pretrained_model/`; no se incluyen scripts de evaluación ni configuración de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/helen9975/pi05_telearms_v5_full_recap0
- Modelo base: https://huggingface.co/helen9975/pi05_telearms_v5_full
- Control sin etiquetas de ventaja: https://huggingface.co/helen9975/pi05_telearms_v5_full_recap0_bc
- Dataset de entrenamiento: https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-realistic
- Dataset con etiquetas RECAP: https://huggingface.co/datasets/mliu48/telearms-yam-cube-v5-realistic-recap
- Repositorio de código: `frodobots-org/telearms-roboplayground`, rama `v5-realistic`, commit `1f331e0` (sin URL directa en la información proporcionada)
- Librería LeRobot 0.6.1, commit `e40b58a8` (sin URL directa en la información proporcionada)
