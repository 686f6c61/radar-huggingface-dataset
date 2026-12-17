# Jakgal9/Vega-2.5

## Resumen

Vega 2.5 es una política robótica basada en ACT (Action Chunking with Transformers) entrenada con la librería LeRobot 0.6.1 para controlar el brazo izquierdo de un robot ALOHA 2 en el simulador MuJoCo. La desarrolla Jakgal9 como proyecto de la asignatura de IA en robótica (UAM, 2026) y resuelve una tarea concreta de manipulación: un clasificador de formas en el que el robot debe coger un bloque aleatorio (círculo, cuadrado o rectángulo) y encajarlo en el orificio correspondiente con una tolerancia de 3,5 mm.

El modelo es relevante como ejemplo reproducible de aprendizaje por imitación en robótica con hardware asequible: se entrenó en una RTX 5060 Laptop de 8 GB durante 150 000 pasos (unas 30 épocas) sobre 250 episodios y 80 000 fotogramas a 30 fps. Con 51,67 millones de parámetros y un repositorio de 0,2 GB, alcanza un 73 % de éxito (44/60 episodios) en los dos conjuntos de evaluación publicados, lo que lo convierte en una referencia práctica para quien quiera evaluar políticas ACT en tareas de inserción de precisión.

No es un modelo de lenguaje: no genera texto, no tiene ventana de contexto conversacional ni soporte multilingüe. Su entrada son observaciones de estado articular (7 valores) e imágenes de dos cámaras (frontal y de muñeca, 128×128), y su salida son posiciones objetivo de las articulaciones y el gripper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) con CVAE: ResNet18 (ImageNet) como backbone visual, encoder de 4 capas, decoder de 1 capa, d_model 512, 8 cabezas, FFN 3200, chunk de 100 acciones, latente CVAE de 32 con peso KL 10 |
| Parametros totales | 51.670.663 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; modelo de robótica) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería LeRobot, pipeline robotics) |

## Arquitectura y entrenamiento

La política sigue la implementación por defecto de ACT en LeRobot: un backbone ResNet18 preentrenado en ImageNet procesa las imágenes de las cámaras frontal y de muñeca (128×128), un encoder transformer de 4 capas con d_model 512, 8 cabezas de atención y FFN de 3200 fusiona las representaciones visuales con el estado articular, y un decoder de 1 capa predice chunks de 100 acciones. Incorpora un CVAE con latente de 32 dimensiones y peso KL de 10, que modela la variabilidad de las demostraciones durante el entrenamiento y se descarta en inferencia.

El entrenamiento se realizó con LeRobot 0.6.1 sobre 250 episodios (80 000 fotogramas a 30 fps) grabados en MuJoCo, con observaciones de estado y acción de 7 valores (6 articulaciones más el gripper; la acción son posiciones objetivo). Se usó AdamW con lr 1e-5 también en el backbone, weight decay 1e-4 y grad clip 10, durante 150 000 pasos con batch 16 (unas 30 épocas), en una RTX 5060 Laptop de 8 GB. Esta versión es el mejor checkpoint de un entrenamiento prolongado respecto a Vega 2.0, con el mismo conjunto de datos.

## Capacidades

- Manipulación robótica de precisión en simulación: agarre de bloques y su inserción en orificios con holgura de 3,5 mm.
- Control del brazo izquierdo de ALOHA 2 en MuJoCo mediante predicción de chunks de 100 acciones.
- Política de imitación de una sola tarea (clasificador de formas: círculo, cuadrado, rectángulo) con posición y forma aleatorias en cada episodio.
- Fusión de dos vistas visuales (frontal y de muñeca) más estado propioceptivo de 7 valores.
- Soporte de temporal ensembling (denominado Lens en la model card) con `temporal_ensemble_coeff = 0.01` y `n_action_steps = 1`, usando los mismos pesos.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Evaluación de políticas de imitación en robótica: el modelo sirve como referencia reproducible para comparar variantes de ACT (por ejemplo, con y sin temporal ensembling) sobre la misma tarea y los mismos conjuntos de evaluación.
- Benchmark de inserción de precisión: la tarea de encaje con holgura de 3,5 mm permite medir la precisión de control de una política en un escenario con contacto físico exigente, útil para validar simuladores o pipelines de evaluación.
- Base para transferencia a robot real: al estar entrenado en MuJoCo con ALOHA 2 y observaciones de dos cámaras, puede servir de punto de partida para experimentos de sim-to-real en brazos de bajo coste.
- Docencia y proyectos académicos: es un ejemplo completo y documentado de entrenamiento de una política ACT con LeRobot en una GPU de consumo de 8 GB, replicable en un portátil.
- Estudio de sobreajuste y regularización: junto con los modelos de la misma familia (Ikar 2.6 como ejemplo de sobreajuste, Polaris 3.0 y 3.5 como variantes más avanzadas), permite analizar el efecto del número de datos y de pasos de entrenamiento.
- Prototipado de pipelines de datos robóticos: el formato de observaciones y estadísticas de normalización incluido en los ficheros de preprocesador y postprocesador sirve de plantilla para construir conjuntos de datos propios compatibles con LeRobot.

## Benchmarks y rendimiento

Resultados publicados en la model card. Éxito = bloque insertado en el orificio correcto; 30 episodios por semilla.

| Configuración | Semilla 1000 | Semilla 2000 | Total |
|---|---|---|---|
| Vega 2.5 (sin temporal ensembling) | 25/30 | 19/30 | 44/60 (73 %) |
| Vega 2.5 con temporal ensembling (Lens) | 22/30 | 20/30 | 42/60 (70 %) |

Desglose por forma (configuración sin temporal ensembling): círculo 21/23, cuadrado 12/21, rectángulo 11/16.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,67 millones de parámetros en fp32 los pesos ocupan unos 0,2 GB, por lo que la inferencia cabe holgadamente en cualquier GPU de consumo.
- Entrenamiento: se realizó en una RTX 5060 Laptop de 8 GB, lo que indica que el entrenamiento completo es viable en GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 8 GB para entrenamiento; para inferencia, GPU de consumo de gama media o incluso CPU son suficientes.
- Opciones de despliegue: librería LeRobot (`lerobot.policies.act.modeling_act.ACTPolicy`), con pesos en safetensors; el entorno de simulación es MuJoCo con ALOHA 2.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Éxito publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vega 2.5 | 51,67 M | Clasificador de formas, ALOHA 2 (MuJoCo) | 73 % (44/60) | no disponible | Hugging Face (Jakgal9) |
| Vega 2.0 | no disponible | Misma tarea, menos datos y entrenamiento más corto | no disponible | no disponible | Hugging Face (Jakgal9) |
| Polaris 3.5 | no disponible | Experto con realimentación, DART, 224 px | no disponible | no disponible | Hugging Face (Jakgal9) |
| Luna 1.0 | no disponible | Primera versión funcional de la familia | no disponible | no disponible | Hugging Face (Jakgal9) |

No se dispone de datos de benchmarks de políticas ACT externas a la familia en la información proporcionada.

## Limitaciones y advertencias

- Es una política de una sola tarea y un solo brazo (izquierdo) de ALOHA 2; no generaliza a otras tareas ni a otros robots sin reentrenamiento.
- Entrenada únicamente en simulación (MuJoCo); el rendimiento en robot real no está documentado.
- La tasa de éxito del 73 % implica que aproximadamente uno de cada cuatro episodios falla; el cuadrado es la forma con peor desempeño (12/21).
- La licencia no está especificada en la información disponible, por lo que no se puede confirmar el uso comercial.
- El temporal ensembling (Lens) reduce ligeramente el éxito global (70 % frente a 73 %), aunque mejora la semilla 2000 (20/30 frente a 19/30).
- Las entradas visuales son de baja resolución (128×128); la variante Polaris 3.0 usa 224 px, lo que sugiere que la resolución puede ser una limitación para tareas más finas.
- Proyecto académico con 48 descargas y 0 likes; no hay evidencia de validación externa ni mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jakgal9/Vega-2.5
- Luna 1.0: https://huggingface.co/Jakgal9/Luna-1.0
- Vega 2.0: https://huggingface.co/Jakgal9/Vega-2.0
- Ikar 2.6: https://huggingface.co/Jakgal9/Ikar-2.6
- Polaris 3.0: https://huggingface.co/Jakgal9/Polaris-3.0
- Polaris 3.5: https://huggingface.co/Jakgal9/Polaris-3.5
