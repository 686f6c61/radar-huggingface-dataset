# anatolicvs/gr00t-n1-2b-cansort-finetunes

## Resumen

GR00T N1 2B es un modelo de vision-language-action (VLA) desarrollado originalmente por NVIDIA para control de robots, que combina percepción visual, comprensión de instrucciones en lenguaje natural y generación de acciones motoras. Este repositorio concreto, publicado por el usuario anatolicvs, contiene cuatro checkpoints resultantes de un post-entrenamiento (fine-tuning) del modelo base sobre 100 episodios de la tarea de simulación CanSort, con cuatro semillas de entrenamiento distintas.

El interés de esta ficha radica en que documenta un caso real de adaptación de un modelo VLA de 2.000 millones de parámetros a una tarea específica de manipulación robótica, con pesos en formato safetensors listos para inferencia y evaluación comparativa entre semillas. El modelo base procede de NVIDIA y se distribuye bajo una licencia no comercial, lo que condiciona su uso a investigación y evaluación.

La relevancia actual es acotada: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, orientado a reproducir experimentos de fine-tuning en robótica simulada más que a un despliegue productivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 2B (según el nombre del modelo base GR00T-N1-2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en safetensors en precisión nativa) |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA OneWay Noncommercial License (licencia "other", nombre declarado: nvidia-license) |
| Formato de pesos | safetensors (dos shards por semilla: 4,9 GB + 3,8 GB) |

Datos adicionales del repositorio: 29 archivos, 35,0 GB en total, cuatro carpetas `seed0` a `seed3`, cada una con `config.json`, `experiment_cfg`, `lesson_finetune.json`, `trainer_state.json`, `model.safetensors.index.json` y dos archivos safetensors.

## Arquitectura y entrenamiento

El modelo base es GR00T N1 2B de NVIDIA, un modelo de vision-language-action diseñado para robótica. La información disponible no detalla la arquitectura interna (tipo de transformer, mecanismo de atención, encoder visual o política de difusión), por lo que esos extremos quedan como no disponibles.

El post-entrenamiento se realizó con el script upstream de Isaac-GR00T sobre 100 episodios de la tarea CanSort del dataset NVIDIA GR00T X-Embodiment Sim. Se lanzaron cuatro entrenamientos independientes (uno por semilla) con 3.000 pasos cada uno, ejecutados mediante Slurm (job 26235944) con la configuración `slurms/gr00t_n1.sh` y el código del repositorio `vla/gr00t_n1` de anatolicvs. Cada carpeta de semilla contiene los pesos finales tras esos 3.000 pasos. No se indica si hubo RLHF, DPO ni otras técnicas de alineación, ni el número total de tokens o muestras procesadas.

## Capacidades

- Control robótico guiado por visión y lenguaje: el modelo recibe observaciones visuales e instrucciones y produce acciones motoras, en el marco de la tarea CanSort.
- Manipulación de objetos en simulación: entrenado específicamente para ordenar o clasificar latas en el entorno simulado de CanSort.
- Variabilidad entre semillas: se ofrecen cuatro checkpoints entrenados con semillas distintas, lo que permite evaluar robustez y reproducibilidad del fine-tuning.
- Capacidades de generación de texto general, razonamiento, código o matemáticas: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): visión sí (por la naturaleza VLA del modelo base); resto no disponible.

## Casos de uso

- Evaluación de reproducibilidad en fine-tuning robótico: comparar los cuatro checkpoints (seed0 a seed3) sobre el mismo conjunto de evaluación de CanSort para medir la varianza entre semillas y decidir si el pipeline de entrenamiento es estable.
- Investigación en aprendizaje por imitación: usar los pesos como punto de partida para estudiar cómo 100 episodios de demostración afectan a la política de un VLA de 2B en una tarea de manipulación concreta.
- Benchmark de políticas VLA en simulación: integrar los checkpoints en un entorno de evaluación de Isaac-GR00T para comparar el rendimiento post-entrenamiento frente al modelo base sin ajustar.
- Desarrollo de pipelines de entrenamiento distribuido: el repositorio documenta el uso de Slurm y scripts de configuración, útil como referencia para montar entrenamientos multi-semilla en clúster.
- Estudio de transferencia sim-to-real: aunque el modelo no se ha probado en un robot real, sirve como base para experimentos que analicen la brecha entre simulación y realidad en tareas de clasificación de objetos.
- Docencia y formación en robótica con IA: material práctico para explicar el ciclo completo de descarga de un modelo VLA, fine-tuning sobre un dataset de demostraciones y evaluación de checkpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de éxito de la tarea CanSort, tasas de acierto, ni comparaciones cuantitativas con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente. Como referencia orientativa, un modelo de 2B parámetros en precisión de 16 bits requiere aproximadamente 4-5 GB solo para los pesos, más el overhead del encoder visual y del entorno de simulación; los shards suman 8,7 GB por semilla, lo que sugiere pesos en precisión superior a 16 bits o componentes adicionales.
- GPU recomendadas: no disponible en la información proporcionada. El entrenamiento se ejecutó en un clúster con Slurm, lo que indica GPUs de centro de datos, pero no se especifica el modelo.
- Cabe en GPU de consumo: no disponible; no se confirma ni descarta.
- Opciones de despliegue: descarga mediante `hf download` y uso con el código de Isaac-GR00T (Apache-2.0). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no son el stack habitual para modelos VLA.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GR00T-N1-2B (base, NVIDIA) | 2B | no disponible | VLA robótica general | NVIDIA OneWay Noncommercial | Hugging Face (nvidia/GR00T-N1-2B) |
| anatolicvs/gr00t-n1-2b-cansort-finetunes | 2B | no disponible | VLA fine-tuned en CanSort | NVIDIA OneWay Noncommercial (derivada) | Hugging Face (este repo) |
| Otros VLA comparables (p. ej. RT-2, OpenVLA) | no disponible en la información proporcionada | no disponible | VLA robótica | no disponible | no disponible |

La única comparación directa documentada es con el modelo base de NVIDIA, del que este repositorio es un derivado post-entrenado. No se dispone de datos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Solo simulación: la model card indica explícitamente que la política nunca se ha ejecutado en un robot real; los pesos se entrenaron y evaluaron únicamente con datos simulados y grabados.
- Licencia no comercial: la NVIDIA OneWay Noncommercial License restringe el uso a investigación o evaluación; no se permite uso comercial sin autorización de NVIDIA.
- Herencia de licencias: el repositorio es derivado de nvidia/GR00T-N1-2B (licencia no comercial), del dataset CanSort (CC BY 4.0) y del código Isaac-GR00T (Apache-2.0); quien reciba los archivos debe respetar y transmitir esos términos.
- Alcance muy estrecho: el fine-tuning se limita a 100 episodios de una única tarea (CanSort), por lo que la generalización a otras tareas de manipulación no está demostrada.
- Sin métricas publicadas: no hay evidencia cuantitativa de éxito de la tarea ni comparación con el modelo base.
- Repositorio sin tracción: cero descargas y cero likes en el momento de la consulta; no hay validación externa de la comunidad.
- Sesgos y alucinaciones: no disponibles en la información proporcionada; en modelos VLA el riesgo relevante es la ejecución de acciones incorrectas en el entorno, no la generación de texto.
- Idiomas y contexto: no disponibles; no se puede asumir soporte multilingüe ni una ventana de contexto concreta.
- Caveat de producción: por licencia, falta de validación en hardware real y ausencia de benchmarks, no es apto para despliegue productivo sin evaluación adicional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anatolicvs/gr00t-n1-2b-cansort-finetunes
- Modelo base NVIDIA GR00T-N1-2B: https://huggingface.co/nvidia/GR00T-N1-2B
- Dataset NVIDIA GR00T X-Embodiment Sim: https://huggingface.co/datasets/nvidia/PhysicalAI-Robotics-GR00T-X-Embodiment-Sim
- Código Isaac-GR00T: https://github.com/NVIDIA/Isaac-GR00T
- Código del fine-tuning (vla/gr00t_n1): https://github.com/anatolicvs/intelligentmachinevision/tree/main/vla/gr00t_n1
