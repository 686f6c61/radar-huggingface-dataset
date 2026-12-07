# 5hadytru/so101_bench_GR00T_N1.7-3B

## Resumen

so101_bench_GR00T_N1.7-3B es un modelo de visión-lenguaje-acción (VLA) para robótica, resultado del ajuste fino de nvidia/GR00T-N1.7-3B sobre el conjunto de tareas de manipulación de mesa del benchmark SO-101 Bench. Lo publica el usuario 5hadytru como artefacto asociado al artículo "SO-101 Bench: Accessible Spatial Manipulation" (arXiv 2610.36420) y está pensado para controlar un brazo robótico SO-101 de bajo coste en tareas de colocación espacial: depositar objetos en un contenedor, en un contenedor con nombre, junto a una referencia, entre dos objetos o desplazamientos direccionales.

El modelo conserva la arquitectura de GR00T N1.7: un backbone VLM (Cosmos-Reason2-2B) congelado durante el ajuste fino y una cabeza de acción entrenada que genera chunks de 16 pasos de acciones conjuntas. El resultado es un checkpoint de 3.144.016.000 parámetros (unos 6,9 GB en safetensors) que consume cuatro flujos de vídeo a 640×480, el estado articular de 6 grados de libertad y una instrucción en lenguaje natural.

Su relevancia es práctica: demuestra que un modelo fundacional de robótica de 3B puede adaptarse a un brazo educativo con unas 36 horas de entrenamiento en 4× A100-80GB y alcanzar un 48,7 % de éxito en el conjunto de validación del benchmark, con resultados comparables entre los checkpoints 12k, 14k y 16k. Es un punto de partida reproducible para quien quiera replicar o extender el benchmark, no un modelo de propósito general listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA: backbone VLM Cosmos-Reason2-2B (congelado) + cabeza de acción con projector, modelo de difusión y VLLN |
| Parametros totales | 3.144.016.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la entrada es una observación por paso con horizonte de acción de 16 pasos) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16) |
| Idiomas soportados | no disponible (instrucciones de tarea en lenguaje natural; el dataset usa descripciones de tarea, idioma no declarado) |
| Licencia | other (remite a la licencia de nvidia/GR00T-N1.7-3B) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 6,9 GB |
| Pipeline | robotics |
| Libreria | gr00t |
| Embodiment | NEW_EMBODIMENT |
| Entradas | video: overhead, wrist, overhead_init, wrist_init (640×480); state: single_arm (5) + gripper (1); language: task_description |
| Salidas | action: single_arm (relativa al estado) + gripper (absoluta), horizonte de 16 pasos |
| Checkpoint | 16000 (final de la ejecución) |

## Arquitectura y entrenamiento

El modelo parte de GR00T N1.7-3B, un VLA compuesto por un backbone de visión-lenguaje Cosmos-Reason2-2B y una cabeza de acción específica del embodiment. Durante el ajuste fino solo se entrenaron los módulos de la cabeza de acción (projector, modelo de difusión y VLLN), mientras que el LLM y la torre de visión del backbone VLM permanecieron congelados. La cabeza produce chunks de 16 pasos: las cinco articulaciones del brazo se predicen en forma relativa al estado actual y el gripper en forma absoluta, en unidades calibradas de LeRobot.

Los datos de entrenamiento proceden del dataset 5hadytru/so101_bench_sim_WM, convertido de LeRobot v3.0 a v2.1: 3.629 episodios y 1.996.120 fotogramas a 30 fps simulados en Isaac Lab. Cada episodio incluye cuatro cámaras (overhead, wrist y sus versiones _init, que son los fotogramas asentados al inicio y se mantienen fijos como memoria de trabajo), estado y acción de 6 dimensiones y una descripción de tarea en lenguaje natural. El ajuste se hizo con el código NVIDIA/Isaac-GR00T en el commit 51d4c89, batch global de 640 (160 por GPU en 4 GPU), LR pico 1e-4 con cosine y 5 % de warmup, weight decay 1e-5, precisión bf16, AdamW y DeepSpeed ZeRO-2, durante 16.000 pasos (unas 36 horas en 4× A100-SXM4-80GB, ~8 s por paso). El preprocesado de imagen reduce el lado corto a 256, recorta a 230×230 (fracción 0,95) y reescala a 256×256, con color jitter como aumento. El schedule se recalculó a mitad de ejecución (de 51.000 a 20.000 pasos tras un reinicio desde el paso 4.000) y el entrenamiento se detuvo en 16.000 por presupuesto de cómputo; la configuración resuelta está en experiment_cfg/conf.yaml.

## Capacidades

- Control de manipulación robótica en tareas de mesa: bin, named bin, next-to, between y directional move sobre un brazo SO-101 de 6 grados de libertad (5 articulaciones más pinza).
- Generación de acciones en chunks de 16 pasos, con brazo en coordenadas relativas y gripper en absolutas.
- Condicionamiento por lenguaje natural: la instrucción de tarea se pasa como texto y guía la política.
- Fusión de cuatro vistas de cámara, incluidas dos imágenes de referencia fijas (overhead_init, wrist_init) que actúan como memoria de trabajo del estado inicial de la escena.
- Robustez parcial a cambios de apariencia: en validación rinde mejor con fondos y colores de robot aleatorizados (11/19) que en apariencia canónica (8/20).
- Generalización limitada a objetos no vistos: 6/13 en objetos no vistos de clases vistas y 4/13 en clases no vistas.
- No soporta tool calling, function calling, agentes multi-paso ni otras capacidades de texto: es una política robótica, no un asistente conversacional.
- No se declaran capacidades de audio ni modo de razonamiento extendido.

## Casos de uso

- Evaluación reproducible del benchmark SO-101 Bench: servir el modelo con el servidor de inferencia de GR00T y ejecutar scripts/groot_eval.py para obtener las tasas de éxito por tarea y comparar con otros checkpoints o políticas.
- Base para ajuste fino en nuevos brazos educativos: al mantener congelado el backbone VLM y entrenar solo la cabeza de acción, sirve como inicialización para adaptar GR00T a otros embodiments de bajo coste con presupuestos de cómputo modestos.
- Investigación en manipulación espacial: las cinco tareas (bin, named bin, next-to, between, directional move) permiten estudiar cómo varía el éxito según relaciones espaciales y presencia de distractores.
- Estudio de robustez visual: el conjunto de validación separa apariencia canónica y aleatorizada (fondos y colores de robot), de modo que el modelo sirve para medir la sensibilidad de una política VLA a cambios de dominio visual.
- Docencia y laboratorios de robótica: con 6,9 GB de pesos y simulación en Isaac Lab, es viable montar prácticas de VLA sin acceso a hardware físico.
- Referencia para pipelines de datos: el par dataset v2.1 y configuración de embodiment NEW_EMBODIMENT documenta el formato exacto (cámaras, estado, acción, horizonte) que espera un modelo GR00T, útil para preparar nuevos datasets.
- Línea base en comparativas de políticas: sus resultados por split (vistos 9/13, no vistos de clases vistas 6/13, clases no vistas 4/13) sirven como referencia para nuevas políticas entrenadas con los mismos datos.

## Benchmarks y rendimiento

Validación en SO-101 Bench simulado, conjunto retenido real_gr00t_val_v2 (39 episodios, 13 por split, 138 objetos del benchmark, aproximadamente la mitad con fondos y colores aleatorizados, horizonte de acción 16, IC del 95 % de ±16 pp):

| Checkpoint | Éxito global | between | 4-obj bin | move | named bin | next-to |
|---|---|---|---|---|---|---|
| 16000 (este) | 19/39 (48,7 %) | 3/9 | 0/3 | 6/9 | 6/9 | 4/9 |
| 12000 | 22/39 | no disponible | no disponible | no disponible | no disponible | no disponible |
| 14000 | 22/39 | no disponible | no disponible | no disponible | no disponible | no disponible |

Desglose por split del checkpoint 16000: objetos vistos 9/13, objetos no vistos de clases vistas 6/13, clases no vistas 4/13. Por apariencia: canónica 8/20, aleatorizada 11/19. Las pruebas pareadas entre 16k y 12k/14k no muestran diferencias significativas (McNemar p ≈ 0,5). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de texto en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 3.144.016.000 parámetros en bf16 los pesos ocupan unos 6,3 GB, a los que hay que sumar el backbone Cosmos-Reason2-2B (acceso restringido en nvidia/Cosmos-Reason2-2B), las activaciones de las cuatro cámaras y el estado. En la práctica se recomienda una GPU con al menos 24 GB para margen operativo.
- GPU recomendadas: A100-SXM4-80GB (la usada en entrenamiento, 4 unidades), H100 y A100 de 40 GB para servicio; RTX 4090 (24 GB) como opción consumer probable pero no verificada en la información disponible.
- Cabe en GPU consumer: no confirmado; por tamaño de pesos es plausible en RTX 4090 o RTX 3090, pero requiere validación empírica y acceso al modelo base restringido.
- Opciones de despliegue: servidor de inferencia oficial de Isaac-GR00T (gr00t/eval/run_gr00t_server.py con --embodiment-tag NEW_EMBODIMENT --device cuda --port 5555) en el commit 51d4c89. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Como referencia de cómputo, el entrenamiento consumió unas 36 horas en 4× A100-80GB con ~8 s por paso y batch global de 640.
- Requisito adicional: el cliente de SO-101 Bench (source/so101_bench/so101_bench/utils/groot.py y scripts/groot_eval.py) implementa el mapeo de articulaciones sim ↔ LeRobot y el envío de las claves de observación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| so101_bench_GR00T_N1.7-3B (este) | 3,14 B | horizonte de acción 16 pasos | 48,7 % en SO-101 Bench sim (19/39) | other (heredera de GR00T N1.7) | Hugging Face, 64 descargas |
| nvidia/GR00T-N1.7-3B | 3 B (aproximado, no confirmado) | no disponible | no disponible en este benchmark | otra, definida por NVIDIA | Hugging Face, modelo base |
| Políticas específicas del benchmark SO-101 Bench | no disponible | no disponible | no disponible en la información proporcionada | no disponible | no disponible |

No se dispone de datos publicados de otras políticas comparables en el mismo conjunto de validación dentro de la información proporcionada, por lo que la comparación cuantitativa con alternativas queda como no disponible.

## Limitaciones y advertencias

- Rendimiento moderado: 48,7 % de éxito global y 0/3 en la tarea 4-obj bin; no es adecuado para operación autónoma sin supervisión.
- Generalización limitada: cae a 4/13 en clases de objetos no vistas y a 0/3 en bin con cuatro objetos, lo que indica dependencia de la apariencia y la disposición de los objetos.
- Entrenado únicamente en simulación (Isaac Lab); el salto a un SO-101 físico no está validado en la información disponible.
- Requiere mantener fijas las imágenes overhead_init y wrist_init repetidas en cada consulta; un uso incorrecto de estas claves degrada la política.
- Dependencia del backbone Cosmos-Reason2-2B, cuyo acceso está restringido en Hugging Face; sin acceso no se puede servir el modelo.
- Licencia "other" que remite a la de nvidia/GR00T-N1.7-3B: es imprescindible revisar sus términos antes de cualquier uso comercial, ya que no se declara permiso explícito.
- Idiomas soportados no declarados; las instrucciones de tarea provienen del dataset y no hay evaluación multilingüe.
- Riesgo de alucinación en el sentido de acciones plausibles pero incorrectas: la cabeza de difusión puede generar trayectorias que no cumplen la instrucción, especialmente con objetos o configuraciones fuera de distribución.
- Sesgos no evaluados: no se han publicado análisis de sesgo por forma, color o material de los objetos, aunque el desglose por apariencia sugiere sensibilidad a colores y fondos.
- Reproducibilidad condicionada: el schedule de LR se modificó a mitad de entrenamiento y hubo un reinicio desde el paso 4.000; la configuración resuelta está en experiment_cfg/conf.yaml, pero los resultados dependen del commit 51d4c89 del código.
- Checkpoint detenido en 16.000 pasos frente a los 20.000 previstos, con LR aún en ~1,1e-5; los checkpoints 12k y 14k obtuvieron 22/39, sin diferencia significativa, lo que sugiere que el modelo puede estar cerca de su meseta con estos datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/5hadytru/so101_bench_GR00T_N1.7-3B
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia del modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dataset de entrenamiento: https://huggingface.co/datasets/5hadytru/so101_bench_sim_WM
- Artículo (arXiv 2610.36420): https://huggingface.co/papers/2610.36420
- Página del proyecto: https://so101-bench.github.io/
- Código del benchmark: https://github.com/5hadytru/so101_bench
- Código de entrenamiento e inferencia: https://github.com/NVIDIA/Isaac-GR00T
- Backbone VLM (acceso restringido): https://huggingface.co/nvidia/Cosmos-Reason2-2B
