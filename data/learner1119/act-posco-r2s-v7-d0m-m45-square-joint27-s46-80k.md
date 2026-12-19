# learner1119/act-posco-r2s-v7-d0m-m45-square-joint27-s46-80k

## Resumen

`act-posco-r2s-v7-d0m-m45-square-joint27-s46-80k` es un checkpoint de política robótica de una sola tarea entrenado con el algoritmo ACT (Action Chunking with Transformers) sobre la librería LeRobot 0.4.4. Lo publica el usuario `learner1119` dentro de una escalera de datos denominada POSCO v7, y resuelve una tarea concreta de manipulación: colocar con el brazo y la mano derechos una pieza denominada saggar (bandeja refractaria de 400 g) sobre la bandeja derecha, en un entorno simulado en MuJoCo con el modelo real2sim `posco_r2s_v7_d0m_m45_square_joint27`.

No es un modelo de lenguaje: es un policy de control que mapea observaciones (dos cámaras renderizadas en MuJoCo, cabeza y muñeca derecha, a 192 x 336 píxeles) y estado articular a objetivos articulares absolutos de 27 grados de libertad (7 del brazo derecho y 20 de la mano derecha). El repositorio pesa 1,7 GB y contiene checkpoints `model.pt` con pesos y estadísticas de normalización.

Su relevancia es acotada pero clara para quien trabaje en aprendizaje por imitación robótica: documenta una ablación sistemática del conjunto de datos (D0M frente a D0 y D1, 45 layouts reales, velocidad de movimiento de D1 con las esperas de D0) y publica el punto de control intermedio de 80 000 pasos de una escalera que guarda checkpoint cada 10 000 pasos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), implementación de LeRobot 0.4.4 |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; horizonte de chunk de 30 pasos de acción |
| Tipos de cuantización | no disponible (pesos en `model.pt`, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | no aplica (política de control robótico, sin entrada/salida de texto) |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (PyTorch), con pesos y estadísticas de normalización en el mismo fichero |
| Tamaño del repositorio | 1,7 GB |
| Entrada de observación | 2 cámaras MuJoCo (cabeza + muñeca derecha), 192 x 336 px, más estado articular |
| Salida | objetivos articulares absolutos, 27 GDL (brazo derecho 7 + mano derecha 20) |
| Semilla | 46 |
| Pasos de entrenamiento | 80 000 (checkpoint cada 10 000) |
| Hardware de entrenamiento | 1 x NVIDIA B200 |
| Normalización | media/desviación típica (mean/std) |
| Optimizador | AdamW, learning rate 5e-5, batch 32 |

## Arquitectura y entrenamiento

ACT es un transformer con encoder visual y decoder autorregresivo que predice bloques (chunks) de 30 acciones futuras a partir de la observación actual, lo que reduce el error de composición típico de las políticas paso a paso. En este caso la observación combina dos vistas renderizadas en MuJoCo (cabeza y muñeca derecha) con el estado articular, y la acción es un vector de 27 objetivos articulares absolutos. El entrenamiento se hizo con el script `posco_act_task_train.py` de LeRobot 0.4.4, con normalización mean/std, AdamW a 5e-5, batch de 32, imágenes redimensionadas a 192 x 336 y semilla 46, durante 80 000 pasos en una única NVIDIA B200.

El dato diferencial está en la composición del conjunto de datos, `posco_r2s_v7_d0m_m45_square_joint27`. La variante D0M combina las partes móviles de D1 con la temporización de D1, pero conserva las esperas de D0 y elimina las retenciones (holds) de D1. Se usan 45 layouts reales, los 45 que sobrevivieron en los siete conjuntos de la escalera. El modelo real2sim de MuJoCo incluye la pantalla derecha como pared de colisión y modela el saggar con 400 g de masa. No se documenta en la información disponible el número de episodios, la duración total de las demostraciones ni si hubo aumento de datos o refuerzo adicional.

## Capacidades

- Control de manipulación de una sola tarea: transporte y colocación del saggar de 400 g sobre la bandeja derecha con brazo y mano derechos.
- Predicción de chunks de 30 acciones, lo que permite ejecutar políticas con replanificación cada cierto número de pasos.
- Entrada multimodal de bajo nivel: dos cámaras (cabeza y muñeca derecha) más estado articular de 27 GDL.
- Salida de objetivos articulares absolutos, directamente consumibles por un controlador de posición articular.
- Robustez limitada a los 45 layouts reales presentes en el conjunto de entrenamiento; no se documenta capacidad de generalización a objetos, tareas o brazos distintos.
- Sin soporte de tool calling, agentes, razonamiento multi-paso, visión semántica ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Evaluación de ablaciones de datos en aprendizaje por imitación: el checkpoint permite comparar D0M frente a D0 y D1 en la misma tarea y con la misma semilla, aislando el efecto de la velocidad de movimiento y de las retenciones sobre la tasa de éxito.
- Reproducción de experimentos de la escalera POSCO v7: al estar disponibles checkpoints cada 10 000 pasos hasta 80 000, se puede trazar la curva de aprendizaje y elegir el punto de control que mejor equilibra éxito y coste de inferencia.
- Validación de pipelines real2sim: sirve como política de referencia en el modelo MuJoCo con la pantalla derecha como pared de colisión, para comprobar que la simulación reproduce las colisiones observadas en el entorno real.
- Integración en un bucle de control robótico con LeRobot: cargando `model.pt` con las estadísticas de normalización incluidas, se puede ejecutar la política sobre observaciones de cámara y estado articular en un robot de 7 GDL de brazo más mano de 20 GDL.
- Estudio de transferencia sim-a-real en tareas de pick-and-place con objetos de masa conocida (400 g): el checkpoint permite medir la degradación al pasar del render de MuJoCo a cámaras reales.
- Línea base para comparar arquitecturas de política: al ser un ACT canónico con hiperparámetros documentados (chunk 30, AdamW 5e-5, batch 32, 192 x 336), es un punto de partida reproducible frente a difusión o flow matching en la misma tarea.
- Docencia y formación en robótica de imitación: el repositorio incluye el script de entrenamiento y la especificación completa del conjunto de datos, lo que facilita reproducir el flujo de extremo a extremo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,7 GB, pero incluye varios checkpoints; el tamaño de un único `model.pt` no se detalla. Por el orden de magnitud del repositorio, la inferencia de un solo checkpoint debería caber con holgura en GPU de consumo, aunque no hay cifra confirmada.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una NVIDIA B200; no se documentan requisitos de inferencia.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del artefacto, pero sin datos publicados que lo confirmen.
- Opciones de despliegue: carga directa con LeRobot 0.4.4 (`model.pt` con pesos y estadísticas) y ejecución en el bucle de control; no se publican exportaciones a ONNX, TensorRT ni integraciones con vLLM, llama.cpp, Ollama o TGI, que además no aplican a una política de control.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye resultados de otros modelos ni referencias a políticas comparables en la misma tarea POSCO.

## Limitaciones y advertencias

- Política de una sola tarea y un solo objeto (saggar de 400 g sobre bandeja derecha): no debe esperarse generalización a otras tareas, objetos o configuraciones de brazo.
- Entrenada sobre 45 layouts reales concretos; el comportamiento fuera de esa distribución no está caracterizado.
- Observaciones renderizadas en MuJoCo: el rendimiento con cámaras reales no está documentado y puede degradarse por la brecha sim-a-real.
- Licencia no disponible: no se puede asumir uso comercial ni redistribución sin consultar al autor.
- Sin model card con métricas de éxito, curvas de pérdida ni evaluación: no hay evidencia publicada de la calidad del checkpoint de 80 000 pasos.
- El nombre del repositorio sugiere una escalera experimental con múltiples variantes; es fácil confundir checkpoints de distintas etapas o configuraciones de datos.
- El aviso de la model card y el propio README no documentan sesgos, pero al ser un modelo entrenado con datos de una tarea física concreta, cualquier sesgo relevante sería de distribución (layouts, masas, iluminación) más que social.
- Riesgo de alucinación no aplica en el sentido habitual; el riesgo equivalente es la ejecución de trayectorias plausibles pero incorrectas cuando la observación se aleja del conjunto de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d0m-m45-square-joint27-s46-80k
- LeRobot 0.4.4: no se proporciona enlace en la información disponible
- Script de entrenamiento `posco_act_task_train.py`: mencionado en la model card, sin enlace disponible
- Paper de ACT (Action Chunking with Transformers): no se proporciona enlace en la información disponible
