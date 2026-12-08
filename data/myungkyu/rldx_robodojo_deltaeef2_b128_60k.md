# Myungkyu/rldx_robodojo_deltaeef2_b128_60k

## Resumen

rldx_robodojo_deltaeef2_b128_60k es un modelo de visión-lenguaje-acción (VLA) para robótica, publicado por el usuario Myungkyu en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo base RLWRLD/RLDX-1-PT sobre el conjunto de datos RoboDojo-Benchmark/RoboDojo, orientado a control de brazos robóticos duales ARX X5 mediante deltas de efector final. El modelo consume imágenes de tres cámaras (cabeza y muñecas izquierda y derecha), un estado de efector final de 16 dimensiones y una instrucción de tarea en lenguaje natural, y produce objetivos de acción de 14 dimensiones por paso.

El interés de esta ficha reside en que documenta una variante concreta de espacio de acciones (delta end-effector, segunda iteración con corrección de etiquetas de estado siguiente) dentro de un esfuerzo de co-entrenamiento en simulación con 35 tareas y 100 episodios por tarea. Con 6.912.896.320 parámetros y un repositorio de 13,8 GB en safetensors, es un modelo de escala media pensado para investigación en manipulación robótica, no para despliegue conversacional.

Es relevante ahora porque los modelos VLA están pasando de prototipos a baselines reproducibles sobre benchmarks estandarizados como RoboDojo, y esta variante sirve como referencia comparativa para quienes trabajan en espacios de acción alternativos (absoluto frente a delta) y en robustez frente a ruido de acciones y dropout de estado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RLDX-1-PT (VLA; longitud de vídeo 4 / stride 2, tres vistas de cámara, horizonte de acción 50) |
| Parametros totales | 6.912.896.320 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (ventana de vídeo de 4 fotogramas con stride 2; horizonte de acción 50) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (instrucciones de tarea en lenguaje natural, idioma no especificado) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | RLWRLD/RLDX-1-PT |
| Dataset de ajuste | RoboDojo-Benchmark/RoboDojo (35 tareas x 100 episodios) |
| Entradas | imágenes cabeza + muñeca izquierda + muñeca derecha, estado EEF de 16-d, instrucción de tarea |
| Salidas | 14-d por paso (por brazo: delta de posición, delta de vector de rotación, gripper absoluto) |
| Entrenamiento | batch 128, 60.000 pasos, checkpoint final sin estado del optimizador |
| Código | RLWRLD/RLDX @ myungkyu/jitter-patch 21f674b4 |

## Arquitectura y entrenamiento

El modelo parte del backbone RLDX-1-PT, un VLA que procesa secuencias de vídeo de longitud 4 con stride 2 y tres vistas de cámara simultáneas, y que predice un horizonte de acción de 50 pasos. Sobre esa base se aplica un ajuste fino con dos técnicas de regularización declaradas: enmascaramiento de ruido en la dimensión de padding (action_noise_mask_dim=14) y dropout de estado con probabilidad 0,5. El entrenamiento usa batch 128 durante 60.000 pasos sobre el conjunto RoboDojo en configuración de co-entrenamiento en simulación, con 35 tareas y 100 episodios por tarea, exportación oficial de LeRobot y robots duales ARX X5.

La innovación principal de esta variante es el espacio de acciones: en lugar de objetivos absolutos, el modelo emite deltas de efector final por paso (delta de posición, delta de vector de rotación y gripper absoluto) para cada brazo, lo que suma 14 dimensiones por paso. Además, esta es la segunda ejecución delta-EEF: las raíces delta de RoboDojo se reconstruyeron con una corrección de etiqueta de estado siguiente. El estado de entrada es de 16 dimensiones (por brazo: posición xyz, cuaternión wxyz y gripper). No se detalla en la información disponible la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Control robótico de manipulación bimanual mediante predicción de deltas de efector final a partir de imágenes e instrucciones.
- Percepción visual multi-cámara: integra vista de cabeza y vistas de muñeca izquierda y derecha en una única política.
- Condicionamiento por instrucción de tarea en lenguaje natural.
- Predicción de secuencias de acción con horizonte de 50 pasos.
- Manejo de estado propioceptivo de efector final (posición, orientación y gripper por brazo).
- Robustez entrenada frente a ruido de acciones en la dimensión de padding y frente a dropout de estado.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Baseline de investigación en manipulación bimanual: sirve como referencia reproducible para comparar espacios de acción delta frente a absolutos sobre RoboDojo, gracias a su configuración de entrenamiento documentada (batch 128, 60.000 pasos).
- Evaluación de políticas VLA en simulación: el modelo puede desplegarse en el benchmark RoboDojo con las tareas y episodios declarados para medir tasas de éxito por tarea.
- Estudio de robustez frente a ruido: el enmascaramiento de ruido en la dimensión 14 y el dropout de estado 0,5 permiten analizar cómo afectan estas técnicas a la estabilidad de la política en entornos con sensores imperfectos.
- Transferencia sim-to-real en brazos ARX X5: al entrenarse sobre exportación LeRobot con robots duales ARX X5, es un punto de partida para experimentos de transferencia a hardware real con la misma morfología.
- Reentrenamiento con correcciones de etiquetas: la variante incorpora una corrección de etiqueta de estado siguiente, útil como caso de estudio de cómo los errores de etiquetado afectan al aprendizaje de políticas delta.
- Investigación en representación de acciones: permite comparar la formulación de 14 dimensiones por paso (posición, rotación y gripper) frente a otras parametrizaciones en tareas de alcance y agarre.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 6.912.896.320 parámetros, en precisión de 16 bits los pesos ocuparían aproximadamente 13,8 GB, lo que deja poco margen en GPUs de 16 GB y requiere 24 GB o más para trabajar con holgura.
- GPU recomendadas: no especificadas por el autor; por tamaño, una A100 o H100 de 40/80 GB es la opción conservadora para inferencia con margen, y una RTX 4090 de 24 GB podría ser suficiente en 16 bits si el resto del pipeline (procesado de tres cámaras y tokenizador) no consume demasiada memoria.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) en 16 bits; en GPUs de 16 GB o menos requeriría cuantización, para la que no se documentan formatos.
- Opciones de despliegue: no se indican en la model card; el código de referencia es RLWRLD/RLDX con el parche myungkyu/jitter-patch 21f674b4, por lo que el despliegue está ligado a ese repositorio más que a servidores genéricos como vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Espacio de accion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rldx_robodojo_deltaeef2_b128_60k | 6.912.896.320 | no disponible | delta EEF 14-d por paso | no disponible | Hugging Face, 38 descargas |
| RLWRLD/RLDX-1-PT (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otras variantes RoboDojo del mismo autor | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier despliegue productivo.
- Modelo de investigación: es un baseline sobre un benchmark de simulación, no un sistema validado para operación en robots reales.
- Dominio restringido: entrenado sobre 35 tareas de RoboDojo con robots duales ARX X5; el rendimiento fuera de esa morfología o de esas tareas no está caracterizado.
- Idiomas no declarados: no se especifica en qué idioma se proporcionan las instrucciones de tarea, lo que limita el uso multilingüe.
- Checkpoint final sin estado del optimizador: no es reanudable para continuar el entrenamiento tal cual.
- Riesgo de alucinación y de acciones inseguras: como política de control, puede generar trayectorias inválidas ante entradas fuera de distribución; requiere límites de seguridad externos.
- Sesgos: no documentados por el autor; al entrenarse solo en simulación, puede heredar sesgos de las distribuciones de RoboDojo.
- Sin datos de benchmarks publicados: no es posible verificar su rendimiento frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Myungkyu/rldx_robodojo_deltaeef2_b128_60k
- Modelo base: https://huggingface.co/RLWRLD/RLDX-1-PT
- Código de referencia: https://github.com/RLWRLD/RLDX (rama/parche myungkyu/jitter-patch, commit 21f674b4)
- Dataset: https://huggingface.co/datasets/RoboDojo-Benchmark/RoboDojo
