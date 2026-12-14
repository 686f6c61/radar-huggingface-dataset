# Jakgal9/Polaris-3.0

## Resumen

Polaris 3.0 es una política de imitación para robótica basada en la arquitectura ACT (Action Chunking with Transformers) y distribuida a través de la librería LeRobot de Hugging Face. El modelo está entrenado para controlar el brazo izquierdo de un robot ALOHA 2 en simulación MuJoCo, resolviendo una tarea concreta de clasificación de formas: el robot debe coger un bloque aleatorio (círculo, cuadrado o rectángulo) y encajarlo en el orificio correspondiente, con una holgura de solo 3,5 mm entre pieza y hueco.

Se trata de un proyecto académico de la asignatura de IA en robótica (UAM, 2026) que destaca por su enfoque de entrenamiento: un experto con bucle de realimentación que corrige la posición del bloque durante la inserción, datos aumentados con ruido DART (proceso de Ornstein-Uhlenbeck) y entradas visuales de 224×224 píxeles. Con 51,67 millones de parámetros y un tamaño de repositorio de 0,2 GB, es un modelo pequeño y muy específico, relevante como ejemplo reproducible de pipeline completo de imitación robótica en LeRobot.

La versión presentada alcanza un 92% de éxito en 90 episodios de evaluación (83/90) sin ensamblado temporal, y un 96% (86/90) cuando se aplica temporal ensembling con los mismos pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) con CVAE; encoder ResNet18 (ImageNet) + transformer de 4 capas encoder y 1 capa decoder |
| Parametros totales | 51.670.663 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: política de robótica) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería LeRobot) |

Otros parámetros técnicos relevantes: `d_model` 512, 8 cabezas de atención, FFN de 3200, chunk de acciones de 100, latente CVAE de 32 con peso KL de 10, entrada de estado y acción de 7 valores (6 articulaciones + pinza), dos cámaras (frontal y muñeca) a 224×224.

## Arquitectura y entrenamiento

La arquitectura es la ACT por defecto de LeRobot 0.6.1: un encoder visual ResNet18 preentrenado en ImageNet que procesa las dos cámaras, un transformer encoder de 4 capas y un decoder de 1 capa que genera chunks de 100 acciones, con un módulo CVAE (latente de 32 dimensiones, peso KL de 10) para modelar la multimodalidad de las demostraciones. El modelo predice posiciones objetivo de las articulaciones y la pinza.

El entrenamiento usó 250 episodios (83.750 fotogramas a 30 fps) generados por un experto con bucle de realimentación que mide el error de posición del bloque respecto al orificio y corrige el movimiento al soltarlo. Durante la grabación se añade ruido DART (proceso de Ornstein-Uhlenbeck, con fuerza aleatoria por episodio, aplicado solo en aproximación, elevación y transporte) mientras se almacena la acción limpia del experto. Se entrenó durante 100.000 pasos con batch 16 (aproximadamente 19 épocas), optimizador AdamW con lr 1e-5 (también en el backbone), weight decay 1e-4 y gradient clipping 10, en una RTX 5060 Laptop de 8 GB.

## Capacidades

- Generación de acciones de control robótico para el brazo izquierdo de ALOHA 2 en MuJoCo (6 articulaciones + pinza).
- Política de imitación (imitation learning) entrenada por comportamiento clonado con chunking de acciones.
- Percepción visual multimodal: dos cámaras (frontal y de muñeca) a 224×224.
- Ejecución de tareas de inserción de precisión con holgura de 3,5 mm.
- Soporte de temporal ensembling (modo Lens) con `temporal_ensemble_coeff = 0.01` y `n_action_steps = 1` para mejorar la precisión de inserción.
- No es un modelo de lenguaje: no tiene generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Investigación en imitación robótica: sirve como referencia reproducible de un pipeline completo en LeRobot (grabación de datos, entrenamiento ACT, evaluación en MuJoCo) para estudiar el efecto del ruido DART y del experto con realimentación.
- Benchmark de manipulación de precisión: la tarea de inserción con 3,5 mm de holgura permite comparar políticas de imitación bajo condiciones controladas y con semillas fijas (1000, 2000, 3000).
- Evaluación de temporal ensembling: los mismos pesos permiten comparar ejecución directa (92%) frente a ensamblado temporal (96%), útil para estudiar el compromiso entre latencia y tasa de éxito.
- Docencia y formación: proyecto académico de la asignatura de IA en robótica (UAM) que ilustra el ciclo completo de un sistema de aprendizaje por imitación.
- Base para fine-tuning en tareas de pick-and-place: el checkpoint puede servir como punto de partida para tareas similares de manipulación con ALOHA 2 en simulación.
- Estudio de sobreajuste y generalización: forma parte de una familia de modelos (Luna, Vega, Ikar, Polaris) que documenta la evolución del rendimiento y el sobreajuste en función de datos y pasos de entrenamiento.
- Prototipado de controladores en simulación: permite validar políticas antes de transferirlas a hardware real, reduciendo costes de experimentación.

## Benchmarks y rendimiento

Resultados de la tarea (éxito = bloque insertado en el orificio correcto), 30 episodios por semilla:

| Semilla | Sin ensamblado temporal | Con temporal ensembling (Lens) |
|---|---|---|
| 1000 | 25/30 | 27/30 |
| 2000 | 29/30 | 29/30 |
| 3000 | 29/30 | 30/30 |
| Total | 83/90 (92%) | 86/90 (96%) |

Desglose por forma (sin ensamblado temporal): semilla 1000: círculo 10/14, rectángulo 8/8, cuadrado 7/8; semilla 3000: círculo 8/8, rectángulo 10/11, cuadrado 11/11.

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible, por tratarse de un modelo de robótica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,67 millones de parámetros y un repositorio de 0,2 GB, la inferencia cabe holgadamente en cualquier GPU de consumo con al menos 2-4 GB de VRAM.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en una RTX 5060 Laptop de 8 GB, por lo que cualquier GPU consumer con 8 GB o más es suficiente para entrenar y ejecutar.
- Cabe en GPU consumer: sí, sin restricciones relevantes.
- Opciones de despliegue: LeRobot 0.6.1 mediante `ACTPolicy.from_pretrained("Jakgal9/Polaris-3.0")`; el entorno de simulación es MuJoCo con el robot ALOHA 2.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Éxito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Polaris 3.0 | 51,67 M | Sorter de formas en ALOHA 2 (MuJoCo) | 92% (96% con Lens) | no disponible | Hugging Face (LeRobot) |
| Polaris 3.5 | no disponible | Misma tarea, continuación del entrenamiento | no disponible en la información | no disponible | Hugging Face |
| Vega 2.5 | no disponible | Misma tarea, mejor checkpoint de la familia v2 | no disponible en la información | no disponible | Hugging Face |
| Ikar 2.6 | no disponible | Misma tarea, ejemplo de sobreajuste | no disponible en la información | no disponible | Hugging Face |

Los modelos comparables pertenecen a la misma familia del autor; no se dispone de datos de benchmarks de políticas ACT externas en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente específico: solo controla el brazo izquierdo de ALOHA 2 en simulación MuJoCo para la tarea de sorter de formas; no es reutilizable fuera de ese entorno sin reentrenamiento.
- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento, código ni multilingüismo.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier uso productivo.
- Evaluación limitada a 90 episodios en tres semillas; no hay datos de robustez ante perturbaciones fuera de la distribución de entrenamiento.
- Riesgo de sobreajuste documentado en la familia de modelos (Ikar 2.6 se presenta explícitamente como ejemplo de sobreajuste).
- Dependencia de la versión de LeRobot (0.6.1) y de los ficheros de preprocesador/postprocesador para la normalización de estadísticas; sin ellos la política no funciona correctamente.
- El temporal ensembling mejora el éxito pero incrementa la latencia al ejecutar con `n_action_steps = 1`.
- Entrenado en una única configuración de hardware (RTX 5060 Laptop) y con un único experto; no hay validación en robot real.

## Enlaces

- Hugging Face: https://huggingface.co/Jakgal9/Polaris-3.0
- Luna 1.0: https://huggingface.co/Jakgal9/Luna-1.0
- Vega 2.0: https://huggingface.co/Jakgal9/Vega-2.0
- Vega 2.5: https://huggingface.co/Jakgal9/Vega-2.5
- Ikar 2.6: https://huggingface.co/Jakgal9/Ikar-2.6
- Polaris 3.5: https://huggingface.co/Jakgal9/Polaris-3.5
