# learner1119/gr00t-n1.7-plate-fn-fun3-h30

## Resumen

gr00t-n1.7-plate-fn-fun3-h30 es un ajuste fino (fine-tuning) del modelo fundacional de robotica GR00T N1.7 de NVIDIA, en su variante de 3B parametros (nvidia/GR00T-N1.7-3B). Lo publica el usuario learner1119 en Hugging Face y esta especializado en una unica tarea de manipulacion: trasladar un plato desde una estanteria de rejilla (rack) a un estante (shelf) en el entorno de simulacion FFW SH5. No es un modelo de lenguaje general, sino una politica visomotora (vision-language-action, VLA) que recibe observaciones de camaras y estado articular y emite acciones de control del robot.

El ajuste se ha realizado sobre el checkpoint base con el VLM y el codificador visual congelados, entrenando unicamente las cabezas de accion durante 10.000 pasos con batch 32 y learning rate 1e-4 (warmup 0.05, scheduler coseno, semilla 42). El modelo usa chunks de accion de 30 pasos y un estado/accion compuesto por brazo derecho (7 dimensiones), mano derecha (20), cabeza (2), en posiciones articulares absolutas, con dos camaras: cam_head y cam_wrist_right.

Su relevancia es acotada pero representativa del ecosistema actual de robotica open source: demuestra el flujo de trabajo de especializar un VLA fundacional de NVIDIA en una tarea concreta mediante configuracion de modalidades y un embodiment tag propio (NEW_EMBODIMENT). El repositorio pesa 73,3 GB y contiene solo los pesos del modelo (sin estado del optimizador), en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) derivada de GR00T N1.7 (backbone VLM Cosmos-Reason2-2B) |
| Parametros totales | 3B (variante base GR00T-N1.7-3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 73,3 GB |
| Tarea | Manipulacion robotica: mover un plato del rack al estante (FFW SH5) |
| Chunk de accion | 30 pasos |
| Espacio de estado/accion | Brazo derecho (7) + mano derecha (20) + cabeza (2), posiciones articulares absolutas |
| Camaras | cam_head, cam_wrist_right |
| Entrenamiento | 10.000 pasos, batch 32, lr 1e-4 (warmup 0.05, coseno), semilla 42, VLM y encoder visual congelados |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de GR00T N1.7 de NVIDIA, un modelo fundacional visomotoro que combina un backbone de vision-lenguaje (en este caso Cosmos-Reason2-2B, segun indican los ficheros config.json y processor_config.json) con cabezas de accion que generan trayectorias articulares. En este fine-tuning, tanto el VLM como el codificador visual permanecen congelados; solo se entrenan las capas de accion, lo que reduce el coste de adaptacion y preserva el conocimiento visosemantico del modelo base.

El entrenamiento se realizo sobre el dataset plate_fn_fun3, compuesto por 80 episodios de simulacion con planificacion de movimiento, uno por layout, de los cuales 72 incluyen secciones fuera de trayectoria (off-path) dentro del episodio. Los layouts 1, 3, 5, 20, 23, 38, 47 y 62 se reservan como conjunto de validacion (held out). Se emplea un embodiment tag NEW_EMBODIMENT para identificar la configuracion fisica concreta (brazo, mano y cabeza con las dimensiones indicadas). Los checkpoints publicados contienen solo los pesos del modelo, sin estado del optimizador. La configuracion de modalidades se distribuye en el fichero gr00t_ffw_sh5_plate_h30_config.py, y el fichero modality.json debe colocarse en el directorio meta/ del dataset. Los ficheros config.json y processor_config.json referencian el backbone mediante una ruta de servidor que debe sustituirse por nvidia/Cosmos-Reason2-2B o una copia local.

## Capacidades

- Generacion de acciones de manipulacion robotica: produce chunks de 30 pasos de posiciones articulares absolutas para brazo derecho, mano derecha y cabeza.
- Percepcion multimodal: procesa imagenes de dos camaras (cam_head y cam_wrist_right) junto con el estado articular.
- Ejecucion de una tarea especifica: mover un plato desde un rack hasta un estante en el entorno FFW SH5.
- Generalizacion limitada a layouts no vistos: el conjunto de validacion incluye ocho layouts reservados.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues; al ser una politica VLA, estas capacidades no aplican en el sentido habitual de un LLM.
- No se documentan modos especiales (thinking, vision general, audio) mas alla del uso visomotor previsto.

## Casos de uso

- Investigacion en manipulacion robotica simulada: el modelo sirve como punto de partida para reproducir el experimento de traslado de plato en FFW SH5 y comparar variantes de fine-tuning.
- Evaluacion de generalizacion a layouts no vistos: los ocho layouts reservados permiten medir la capacidad del modelo para operar en configuraciones de escena no presentes en entrenamiento.
- Base para nuevos fine-tunings: al mantener congelado el VLM, el coste de adaptar GR00T N1.7 a otras tareas de pick-and-place es reducido; este checkpoint puede servir de referencia de configuracion (modality.json, embodiment tag).
- Estudio de chunking de acciones: con chunks de 30 pasos, es util para analizar el equilibrio entre reactividad y suavidad de trayectorias en control articular absoluto.
- Benchmarking de politicas VLA en entornos simulados: permite comparar el rendimiento de GR00T N1.7 frente a otras politicas en la misma tarea FFW SH5.
- Docencia y prototipado en robotica: ilustra el flujo completo de especializacion de un modelo fundacional (dataset, configuracion de modalidades, checkpoints) para cursos o laboratorios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio pesa 73,3 GB en safetensors, lo que sugiere pesos en precision alta (probablemente bf16/fp32 con copias del backbone). Para inferencia en bf16 de un modelo de 3B se estiman en torno a 6-8 GB solo de pesos, pero el tamano real del repositorio indica componentes adicionales que elevan el requisito.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del backbone (2B) y las cabezas de accion, una GPU con 16-24 GB (RTX 4090, A100 40 GB) seria un punto de partida razonable, aunque no esta confirmado.
- Cabe en GPU de consumo: no confirmado; probablemente si en RTX 4090 si se reduce la precision, pero no hay datos oficiales.
- Opciones de despliegue: no se documentan en la model card; el ecosistema GR00T de NVIDIA suele usar sus propias herramientas de inferencia, no vLLM/llama.cpp/Ollama (orientados a LLMs).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-plate-fn-fun3-h30 | 3B (base) | no disponible | VLA, tarea plato FFW SH5 | no disponible | Hugging Face (learner1119) |
| nvidia/GR00T-N1.7-3B | 3B | no disponible | VLA fundacional general | no disponible en la informacion | Hugging Face (NVIDIA) |
| Otras politicas VLA open source (p. ej. variantes de OpenVLA) | no disponible | no disponible | manipulacion general | no disponible | no disponible |

La comparativa detallada con alternativas concretas no esta disponible en la informacion proporcionada; el unico punto de referencia claro es el modelo base nvidia/GR00T-N1.7-3B, del que este checkpoint es un fine-tuning especializado.

## Limitaciones y advertencias

- Especializacion extrema: el modelo solo ha sido entrenado para la tarea de trasladar un plato del rack al estante en FFW SH5; no se espera que funcione en otras tareas sin reentrenamiento.
- Dependencia de la configuracion: config.json y processor_config.json apuntan a una ruta de servidor para el backbone; es obligatorio sustituirla por nvidia/Cosmos-Reason2-2B o una copia local antes de usar el modelo.
- Requiere ficheros auxiliares: modality.json debe copiarse al directorio meta/ del dataset y la configuracion de modalidades esta en gr00t_ffw_sh5_plate_h30_config.py; sin ellos el modelo no es utilizable.
- Checkpoints sin estado del optimizador: no permiten reanudar el entrenamiento tal cual; solo sirven para inferencia o fine-tuning desde cero del optimizador.
- Licencia no declarada: no se especifica licencia, lo que impide determinar si el uso comercial esta permitido; debe consultarse con el autor antes de cualquier uso en produccion.
- Idiomas no disponibles: al ser un modelo visomotor, la dimension linguistica no esta documentada.
- Riesgo de sobreajuste a layouts: con solo 80 episodios y ocho layouts reservados, la generalizacion a escenas nuevas es incierta.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en la informacion disponible.
- Fecha de creacion futura (2026-12-06): dato atipico que conviene verificar antes de confiar en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-plate-fn-fun3-h30
- Modelo base referenciado: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Backbone VLM referenciado: https://huggingface.co/nvidia/Cosmos-Reason2-2B
