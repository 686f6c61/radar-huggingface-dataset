# Myungkyu/rldximg_robodojo_b128_60k

## Resumen

rldximg_robodojo_b128_60k es un modelo de visión-lenguaje-acción (VLA) para robótica, desarrollado por el usuario Myungkyu. Se trata de un ajuste fino (fine-tuning) del modelo base RLWRLD/RLDX-1-PT sobre el conjunto de datos RoboDojo-Benchmark/RoboDojo, y se presenta explícitamente como un "baseline vanilla" para el entorno de simulación RoboDojo. El modelo toma como entrada imágenes de tres cámaras (cabeza y muñecas izquierda y derecha), un vector de estado articular de 14 dimensiones y una instrucción de tarea en lenguaje natural, y produce como salida objetivos articulares absolutos de 14 dimensiones.

Con 6.912.896.320 parámetros (aproximadamente 6,9 mil millones), el modelo se sitúa en la gama media de los VLA actuales y está pensado como referencia reproducible para experimentos de manipulación bimanual con robots duales ARX X5. Su relevancia radica en que proporciona un punto de partida estandarizado y documentado para comparar futuras variantes sobre el mismo benchmark, con un protocolo de entrenamiento concreto (batch 128, 60.000 pasos).

La información pública disponible es limitada: no se especifican licencia, idiomas soportados, resultados de benchmarks ni detalles completos del dataset de entrenamiento más allá de la referencia a RoboDojo. Esta ficha refleja únicamente los datos verificables de la model card y los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RLDX-1-PT (VLA; video length 4 / stride 2, tres vistas de cámara, horizonte de acción 50) |
| Parametros totales | 6.912.896.320 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura RLDX-1-PT, un modelo de visión-lenguaje-acción que procesa secuencias de vídeo (longitud 4, stride 2) junto con tres vistas de cámara (cabeza y muñecas izquierda/derecha), un estado articular de 14 dimensiones y una instrucción de tarea. La salida es un conjunto de objetivos articulares absolutos de 14 dimensiones con un horizonte de acción de 50 pasos. El ajuste fino se realizó sobre el checkpoint base RLWRLD/RLDX-1-PT con el código del repositorio RLWRLD/RLDX en el commit myungkyu/jitter-patch 21f674b4.

El entrenamiento utilizó el conjunto RoboDojo-Benchmark/RoboDojo en configuración de co-entrenamiento de simulación: 35 tareas con 100 episodios cada una, sobre robots duales ARX X5 con exportación oficial de LeRobot. Se aplicaron técnicas de regularización específicas: enmascaramiento de ruido en la dimensión de padding (action_noise_mask_dim=14) y dropout de estado con probabilidad 0,5. El optimizador se configuró con batch 128 durante 60.000 pasos, y el checkpoint publicado corresponde al estado final sin el estado del optimizador. No se detalla la composición completa del dataset, el número total de tokens ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de acciones robóticas: produce objetivos articulares absolutos de 14 dimensiones a partir de observaciones visuales y estado articular.
- Percepción multimodal: procesa simultáneamente tres vistas de cámara (cabeza y muñecas) junto con el estado propioceptivo del robot.
- Seguimiento de instrucciones en lenguaje natural: condiciona la política de acción a una instrucción de tarea.
- Manipulación bimanual: diseñado para robots duales ARX X5 con dos brazos.
- Planificación con horizonte de acción de 50 pasos.
- Co-entrenamiento multi-tarea: entrenado sobre 35 tareas distintas del benchmark RoboDojo.
- No se documentan capacidades de tool calling, agentes multi-paso, thinking mode, visión general, audio ni multilingüismo.

## Casos de uso

- Baseline reproducible para investigación en VLA: sirve como referencia estandarizada para comparar nuevas variantes sobre el benchmark RoboDojo, al estar entrenado con un protocolo documentado (batch 128, 60.000 pasos) y sobre el mismo conjunto de datos.
- Manipulación bimanual en simulación: el modelo puede ejecutar tareas de pick-and-place y ensamblaje con robots duales ARX X5 en el simulador RoboDojo, aprovechando las tres vistas de cámara y el horizonte de acción de 50 pasos.
- Evaluación de técnicas de regularización: al incorporar enmascaramiento de ruido y dropout de estado, permite estudiar el impacto de estas técnicas en el rendimiento de políticas VLA.
- Transferencia sim-a-real como punto de partida: un investigador puede partir de este checkpoint para ajustar sobre datos reales de un robot ARX X5, reduciendo el coste de entrenamiento desde cero.
- Estudio de co-entrenamiento multi-tarea: con 35 tareas y 100 episodios por tarea, es útil para analizar cómo afecta la diversidad de tareas a la generalización de la política.
- Desarrollo de pipelines de evaluación robótica: integrable en flujos de evaluación automatizada que comparan checkpoints sobre el mismo benchmark con métricas de éxito por tarea.
- Análisis de robustez ante ruido de estado: el dropout de estado 0,5 durante el entrenamiento permite estudiar la tolerancia del modelo a estimaciones propioceptivas imperfectas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 6,9 mil millones de parámetros en safetensors (13,8 GB de repo), la inferencia en FP16 requiere aproximadamente 14 GB de VRAM solo para los pesos, más el overhead de las tres cámaras y el procesamiento de vídeo; en FP32 se superarían los 27 GB.
- GPU recomendadas: A100 (40/80 GB) o H100 para entrenamiento y evaluación a batch alto; para inferencia en FP16, una RTX 4090 (24 GB) o A6000 (48 GB) puede ser suficiente según el overhead del pipeline de visión.
- Cabe en GPU de consumo: probablemente sí en RTX 4090 con FP16, aunque no se dispone de datos confirmados de consumo real; en GPUs con menos de 16 GB requeriría cuantización, cuyos formatos no están documentados.
- Opciones de despliegue: no se especifican; al ser un modelo de robótica con pipeline "robotics", el despliegue típico sería mediante el código de RLWRLD/RLDX y el stack LeRobot, no mediante servidores de inferencia de texto como vLLM o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| rldximg_robodojo_b128_60k | 6,9 B | no disponible | no disponible | Hugging Face (29 descargas) |
| RLWRLD/RLDX-1-PT (modelo base) | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas VLA de tamano similar | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones completas de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; es imprescindible contactar con el autor antes de cualquier despliegue en producción.
- Ámbito restringido: es un baseline de simulación entrenado exclusivamente sobre RoboDojo con robots ARX X5; su comportamiento fuera de ese entorno o con otro hardware no está validado.
- Idiomas no documentados: se desconoce qué lenguas admiten las instrucciones de tarea.
- Sin benchmarks publicados: no hay métricas de éxito por tarea que permitan evaluar su rendimiento real frente a alternativas.
- Riesgo de sobreajuste al simulador: al entrenarse solo en simulación, es probable una brecha sim-a-real significativa que requeriría ajuste fino adicional.
- Checkpoint sin estado del optimizador: solo permite reanudar inferencia o ajuste fino desde cero del optimizador, no continuar el entrenamiento original de forma exacta.
- Dataset limitado: 35 tareas con 100 episodios cada una es una cobertura reducida frente a datasets robóticos a gran escala.
- Sin garantías de soporte: modelo con 0 likes y 29 descargas, publicado por un autor individual, sin documentación de mantenimiento.
- Riesgo de alucinación de acciones: como política generativa, puede producir trayectorias no físicamente plausibles ante observaciones fuera de distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Myungkyu/rldximg_robodojo_b128_60k
- Modelo base: https://huggingface.co/RLWRLD/RLDX-1-PT
- Repositorio de código RLWRLD/RLDX: https://github.com/RLWRLD/RLDX (referenciado en la model card, commit myungkyu/jitter-patch 21f674b4)
- Dataset RoboDojo: https://huggingface.co/datasets/RoboDojo-Benchmark/RoboDojo
