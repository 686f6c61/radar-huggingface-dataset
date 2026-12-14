# Jakgal9/Vega-2.0

## Resumen

Vega 2.0 es una política de robótica basada en ACT (Action Chunking with Transformers) entrenada con la librería LeRobot 0.6.1 para controlar el brazo izquierdo de un robot ALOHA 2 en el simulador MuJoCo. El autor, Jakgal9, la desarrolló como proyecto de la asignatura de IA en robótica (UAM, 2026). La tarea consiste en un clasificador de formas: en cada episodio aparece un bloque aleatorio (círculo, cuadrado o rectángulo) en una posición aleatoria y el robot debe cogerlo e insertarlo en el orificio correspondiente, con una holgura de 3,5 mm entre pieza y orificio.

El modelo es una política de imitación (imitation learning) que consume el estado del robot (7 valores: 6 articulaciones más pinza) y dos cámaras (frontal y de muñeca, 128×128) para predecir posiciones objetivo de las articulaciones en bloques de 100 acciones (action chunking). Cuenta con 51.670.663 parámetros y un repositorio de 0,2 GB en formato safetensors. Frente a su versión anterior (Luna 1.0), duplica aproximadamente los datos de entrenamiento (250 episodios frente a 150) y extiende el entrenamiento a 100.000 pasos (unas 20 épocas) frente a 40.000.

Su relevancia radica en que demuestra un pipeline completo de entrenamiento de políticas robóticas en hardware de consumo (una RTX 5060 Laptop de 8 GB) con LeRobot, alcanzando un 60 % de éxito base y un 70 % con temporal ensembling (variante Lens), lo que lo convierte en un caso de estudio reproducible para aprendizaje por imitación en robótica manipulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers): ResNet18 (ImageNet) como backbone visual, d_model 512, 8 cabezas, FFN 3200, encoder de 4 capas, decoder de 1 capa, chunk de 100 acciones, CVAE con latente de 32 dimensiones y peso KL 10 |
| Parametros totales | 51.670.663 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de robótica; ventana de observación por paso, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

Vega 2.0 implementa la arquitectura ACT por defecto de LeRobot: un encoder visual ResNet18 preentrenado en ImageNet procesa las imágenes de las cámaras frontal y de muñeca (128×128), que se combinan con el vector de estado de 7 dimensiones (6 articulaciones más pinza). El transformer tiene d_model 512, 8 cabezas de atención, FFN de 3200, 4 capas de encoder y 1 capa de decoder, y predice chunks de 100 acciones (posiciones objetivo de las articulaciones). Incorpora un CVAE con latente de 32 dimensiones y peso KL de 10 para modelar la multimodalidad de las demostraciones.

El entrenamiento se realizó con LeRobot 0.6.1 sobre 250 episodios (80.000 fotogramas a 30 fps), con 100.000 pasos de optimización, batch de 16 (aproximadamente 20 épocas), optimizador AdamW con learning rate de 1e-5 (también en el backbone), weight decay de 1e-4 y grad clip de 10. Todo el entrenamiento se ejecutó en una RTX 5060 Laptop de 8 GB. Respecto a Luna 1.0, esta versión amplía el dataset de 150 a 250 episodios y el entrenamiento de 40.000 a 100.000 pasos. La variante Lens no cambia los pesos: aplica temporal ensembling en inferencia con `temporal_ensemble_coeff = 0.01` y `n_action_steps = 1`.

## Capacidades

- Control robótico de manipulación: predice posiciones objetivo de las 6 articulaciones del brazo izquierdo de ALOHA 2 más la pinza.
- Percepción visual multimodal: procesa simultáneamente cámara frontal y cámara de muñeca a 128×128.
- Action chunking: genera secuencias de 100 acciones por inferencia, lo que reduce la frecuencia de replanificación.
- Aprendizaje por imitación: reproduce políticas aprendidas de demostraciones teleoperadas, sin refuerzo explícito.
- Clasificación de formas e inserción de precisión: resuelve la tarea de insertar un bloque en su orificio con 3,5 mm de holgura.
- Temporal ensembling opcional (variante Lens): promedia predicciones solapadas para mejorar la estabilidad del movimiento.
- No soporta tool calling, agentes, razonamiento textual ni capacidades multilingües: es un modelo exclusivamente de robótica.

## Casos de uso

- Benchmark de aprendizaje por imitación en robótica: usar Vega 2.0 como referencia reproducible para comparar algoritmos de imitation learning (ACT frente a difusión o VLA) en la tarea de inserción de formas con MuJoCo y ALOHA 2, gracias a sus métricas públicas de éxito por semilla.
- Docencia y proyectos académicos: el modelo sirve como ejemplo completo de pipeline LeRobot (dataset, entrenamiento, evaluación y temporal ensembling) entrenable en una GPU de 8 GB, adecuado para asignaturas de IA en robótica.
- Estudio de precisión en manipulación: la holgura de 3,5 mm permite analizar el error de posicionamiento de políticas ACT y calibrar la contribución del temporal ensembling (60 % frente a 70 % de éxito).
- Base para fine-tuning en tareas de pick-and-place: los pesos ACT con backbone ResNet18 pueden reentrenarse con nuevos episodios para tareas de inserción o clasificación en entornos simulados similares.
- Evaluación de robustez ante aleatoriedad de escena: el modelo está entrenado con posiciones y formas aleatorias, por lo que sirve para medir la generalización de políticas de imitación ante variaciones de posición y geometría del objeto.
- Integración en pipelines de simulación MuJoCo: puede cargarse con `ACTPolicy.from_pretrained("Jakgal9/Vega-2.0")` dentro de bucles de evaluación automatizados para generar curvas de éxito por semilla.

## Benchmarks y rendimiento

| Configuración | Semilla 1000 | Semilla 2000 | Total |
|---|---|---|---|
| Vega 2.0 (base) | 20/30 | 16/30 | 36/60 (60 %) |
| Vega 2.0 Lens (temporal ensembling) | 25/30 | 17/30 | 42/60 (70 %) |

Criterio de éxito: bloque insertado en el orificio correcto. Evaluación sobre 30 episodios por semilla de aleatorización.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,2 GB y el modelo tiene 51,7 M de parámetros, por lo que la inferencia cabe holgadamente en cualquier GPU consumer actual (estimación inferior a 1 GB en fp32, sin contar buffers de LeRobot).
- GPU recomendadas para entrenamiento: RTX 5060 Laptop de 8 GB (hardware usado por el autor); para inferencia basta una GPU consumer básica o incluso CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos unos pocos GB de VRAM.
- Opciones de despliegue: LeRobot 0.6.1 con `ACTPolicy.from_pretrained`; evaluación en MuJoCo con el entorno ALOHA 2; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Éxito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vega 2.0 | 51,7 M | Inserción de formas, ALOHA 2, MuJoCo | 60 % (70 % con Lens) | no disponible | Hugging Face (Jakgal9) |
| Luna 1.0 | no disponible | Misma tarea, 150 episodios y 40.000 pasos | no disponible | no disponible | Hugging Face (Jakgal9/Luna-1.0) |
| Vega 2.5 | no disponible | Mejor checkpoint del entrenamiento extendido de v2 | no disponible | no disponible | Hugging Face (Jakgal9/Vega-2.5) |
| Polaris 3.0 | no disponible | Modelo final de la familia | no disponible | no disponible | Hugging Face (Jakgal9/Polaris-3.0) |

La comparativa se limita a la propia familia del autor, ya que no se dispone de datos de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- Tarea muy acotada: solo resuelve la inserción de formas (círculo, cuadrado, rectángulo) en el entorno MuJoCo de ALOHA 2; no generaliza a otras tareas sin reentrenamiento.
- Tasa de éxito moderada: un 60 % base y un 70 % con temporal ensembling implica que entre 3 y 4 de cada 10 episodios fallan; no es apto para producción sin mejora.
- Entrenamiento limitado en datos: 250 episodios y 80.000 fotogramas a 30 fps; la variabilidad de escenas es reducida.
- Resolución baja de entrada (128×128): puede limitar la precisión en tareas que requieran detalles finos.
- Licencia no especificada: no hay información sobre permisos de uso comercial ni redistribución; debe consultarse con el autor antes de cualquier uso fuera de ámbito académico.
- Proyecto académico (UAM, 2026): no hay garantía de mantenimiento, soporte ni actualizaciones.
- Sin información sobre sesgos ni alucinación en el sentido habitual: al ser un modelo no lingüístico, estos riesgos no aplican, pero sí existe riesgo de fallos de política por sobreajuste (el propio autor documenta Ikar 2.6 como ejemplo de sobreajuste en la familia).
- El temporal ensembling (Lens) no cambia los pesos, solo la estrategia de inferencia; requiere configurar `temporal_ensemble_coeff = 0.01` y `n_action_steps = 1`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jakgal9/Vega-2.0
- Luna 1.0: https://huggingface.co/Jakgal9/Luna-1.0
- Luna 1.0 Lens: https://huggingface.co/Jakgal9/Luna-1.0-Lens
- Vega 2.0 Lens: https://huggingface.co/Jakgal9/Vega-2.0-Lens
- Vega 2.5: https://huggingface.co/Jakgal9/Vega-2.5
- Vega 2.5 Lens: https://huggingface.co/Jakgal9/Vega-2.5-Lens
- Ikar 2.6: https://huggingface.co/Jakgal9/Ikar-2.6
- Polaris 3.0: https://huggingface.co/Jakgal9/Polaris-3.0
