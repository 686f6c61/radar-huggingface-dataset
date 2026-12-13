# aia-k5-t005-grasp-transfer/franka-shelf-turbovla-pool-plus40k-040000

## Resumen

`franka-shelf-turbovla-pool-plus40k-040000` es un checkpoint de política robótica de tipo visión-lenguaje-acción (VLA) entrenado para el brazo Franka FR3 en una tarea de recogida de objetos de una estantería (shelf-picking) dentro de un entorno simulado en Isaac Sim. Lo publica el equipo `aia-k5-t005-grasp-transfer`, perteneciente al proyecto GraspTransfer (equipo T005, AI20K), y corresponde al paso de entrenamiento 40.000 de una tanda de entrenamiento de la que no se conserva la configuración original.

El modelo sigue el formato `turbovla` de la librería LeRobot y consume como entrada un vector de estado de 8 dimensiones junto con dos cámaras (frontal y de muñeca), produciendo una acción de 8 dimensiones. Con 106.591.768 parámetros (unos 106,6 millones) y un tamaño de repositorio de 0,4 GB en safetensors, es un modelo compacto orientado a control de manipulación, no a generación de lenguaje general.

Su relevancia es acotada pero concreta: se trata de un artefacto de investigación reproducible para experimentos de transferencia de agarre y para comparar checkpoints intermedios de una misma tanda de entrenamiento. La model card advierte de que el `config.json` fue reconstruido a partir de otro checkpoint (el de 80.000 pasos) porque el repositorio de pesos original solo contenía `model.safetensors` y el normalizador, y de que no existe `train_config.json`, por lo que se desconocen dataset, hiperparámetros y número de pasos reales del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | turbovla (política VLA de LeRobot; detalles internos no disponibles) |
| Parametros totales | 106.591.768 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (no aplica como contexto de texto; entrada de estado 8-D + 2 cámaras) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin interfaz de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`), más fichero de normalización y `config.json` reconstruido |
| Entrada | vector de estado de 8 dimensiones; cámaras `front` y `wrist` |
| Salida | vector de acción de 8 dimensiones |
| Plan de chunks | predice 16 pasos, ejecuta 16 pasos |
| Paso de entrenamiento | 40.000 |
| Librería | lerobot |
| Tamaño del repo | 0,4 GB |

## Arquitectura y entrenamiento

No se dispone de la especificación interna de la arquitectura `turbovla` en la información proporcionada; la model card solo indica el tipo de modelo, las dimensiones de entrada y salida y el esquema de predicción por chunks (16 pasos predichos, 16 ejecutados). Por el nombre y el ecosistema (LeRobot, `safetensors`, políticas de acción) se trata de una política de imitación para control robótico, pero no se detalla si usa transformer, difusión u otra cabeza de acción, ni el número de capas o dimensión oculta.

Respecto al entrenamiento, solo consta que es el checkpoint del paso 40.000 de una tanda cuyo origen son los pesos crudos del repositorio `a100-raw-weights` (commit `71697f14`, carpeta `franka_shelf_turbovla_2026_12_06_pool_plus40k/040000`). No hay información sobre el número de tokens o episodios, la composición del dataset, ni si hubo RLHF, DPO o cualquier etapa de ajuste posterior. El `config.json` incluido no es el original: se reconstruyó copiando la estructura del checkpoint de 80.000 pasos del mismo proyecto, comprobando que todos los tensores coinciden en nombre y forma. Tampoco existe `train_config.json`.

## Capacidades

- Control de manipulación robótica: genera acciones de 8 dimensiones para el brazo Franka FR3 a partir de estado propioceptivo y dos vistas de cámara.
- Recogida en estantería (shelf-picking): la tarea declarada es agarrar objetos colocados en una estantería en simulación (Isaac Sim).
- Política por chunks: predice y ejecuta secuencias de 16 acciones, lo que reduce la frecuencia de inferencia respecto a políticas paso a paso.
- Entrada multimodal sensorial: combina estado de 8 dimensiones con imágenes de cámara frontal y de muñeca.
- Integración con LeRobot: el checkpoint sigue el formato de la librería, lo que facilita cargarlo con sus utilidades de evaluación e inferencia.
- No se documentan capacidades de lenguaje, tool calling, razonamiento multi-paso, visión general, audio ni modo de pensamiento; es un modelo específico de robótica.

## Casos de uso

- Evaluación de checkpoints intermedios: cargar este paso 40.000 junto con el de 80.000 para estudiar la curva de aprendizaje de la política en la tarea de shelf-picking y decidir en qué punto conviene detener el entrenamiento.
- Reproducción de experimentos de transferencia de agarre: el proyecto GraspTransfer se centra en transferencia; este checkpoint sirve como referencia base para comparar estrategias de transferencia entre entornos o brazos.
- Baseline en simulación Isaac Sim: usar la política como línea base en un pipeline de evaluación automatizada que mida tasa de éxito de agarre en la estantería simulada.
- Estudio del esquema de chunks: al predecir y ejecutar 16 pasos, permite analizar el compromiso entre frecuencia de inferencia y suavidad de la trayectoria en un brazo Franka.
- Docencia e investigación en VLA: modelo pequeño (106,6 M de parámetros, 0,4 GB) adecuado para laboratorios con recursos limitados que quieran experimentar con políticas VLA sin infraestructura grande.
- Prueba de integración con LeRobot: validar pipelines de carga, normalización y despliegue de políticas en el ecosistema LeRobot usando un checkpoint real de una tarea de manipulación.
- No debe usarse en producción física sin validación previa: el entrenamiento es en simulación y no hay evidencia de transferencia al mundo real en la información disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 106,6 M de parámetros en precisión completa (fp32) el peso ronda los 0,43 GB; en fp16/bf16 unos 0,21 GB. A ello hay que sumar el coste de los dos encoders de imagen, que no se detalla. En la práctica, menos de 2-4 GB de VRAM para el modelo, dependiendo del backend y del tamaño de las cámaras.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM debería bastar para inferencia; una RTX 3060, RTX 4060 o superior es suficiente. Para entrenamiento o evaluación masiva en paralelo se recomiendan A100 o H100, que es el entorno sugerido por el nombre del repositorio de pesos crudos (`a100-raw-weights`).
- Cabe en GPU de consumo: sí, con margen amplio, dado el tamaño del checkpoint (0,4 GB en repo).
- Opciones de despliegue: LeRobot (librería nativa del checkpoint); para el resto de backends (vLLM, llama.cpp, Ollama, TGI) no hay soporte documentado, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles. La política ejecuta 16 pasos por cada inferencia, lo que amortigua el coste por acción, pero no se publican cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| franka-shelf-turbovla-pool-plus40k-040000 (este) | 106.591.768 | estado 8-D + 2 cámaras | shelf-picking Franka FR3 en Isaac Sim | no disponible | Hugging Face, 0 descargas |
| franka-shelf-turbovla-pool-plus80k | no disponible (mismo proyecto, presumiblemente misma arquitectura) | estado 8-D + 2 cámaras | misma tarea, paso 80.000 | no disponible | Hugging Face |
| Políticas VLA genéricas de LeRobot (p. ej. ACT, Diffusion Policy) | variable según configuración | estado + cámaras | manipulación general | variable | Hugging Face / LeRobot |

La comparación con alternativas externas no está disponible con datos verificables en la información proporcionada; el único comparable directo documentado es el checkpoint de 80.000 pasos del mismo proyecto, del que se tomó la estructura de `config.json`.

## Limitaciones y advertencias

- Configuración reconstruida: el `config.json` no es el original, sino una copia estructural del checkpoint de 80.000 pasos; aunque los tensores coinciden en nombre y forma, no hay garantía de que los hiperparámetros de inferencia sean los del entrenamiento real.
- Falta de trazabilidad del entrenamiento: no existe `train_config.json` ni registro de dataset, número de pasos o hiperparámetros, lo que impide reproducir el entrenamiento.
- Solo simulación: la tarea se declara en Isaac Sim; no hay evidencia de transferencia al mundo real ni de robustez ante variaciones físicas.
- Licencia no disponible: no se puede confirmar el uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- Idiomas no disponibles: no es un modelo de lenguaje, por lo que no aplica soporte multilingüe ni evaluación de sesgos lingüísticos.
- Riesgo de sobreajuste a la tarea: al ser un checkpoint intermedio de una tarea muy concreta (shelf-picking con Franka FR3), su generalización a otras tareas, objetos o brazos es incierta.
- Sin benchmarks ni métricas publicadas: no hay tasa de éxito, error de posición ni comparaciones cuantitativas que permitan juzgar su calidad.
- Cero descargas y cero likes: no hay evidencia de uso o validación por parte de la comunidad.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de acciones erróneas o inseguras en un robot físico si se despliega sin supervisión.

## Enlaces

- Hugging Face: https://huggingface.co/aia-k5-t005-grasp-transfer/franka-shelf-turbovla-pool-plus40k-040000
- Repositorio de pesos crudos: https://huggingface.co/aia-k5-t005-grasp-transfer/a100-raw-weights
- Checkpoint de referencia (80.000 pasos): https://huggingface.co/aia-k5-t005-grasp-transfer/franka-shelf-turbovla-pool-plus80k
