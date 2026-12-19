# learner1119/act-posco-r2s-v7-d5-m45-square-joint27-80k

## Resumen

`act-posco-r2s-v7-d5-m45-square-joint27-80k` es una política robótica de una sola tarea entrenada con el algoritmo ACT (Action Chunking Transformer) mediante la librería LeRobot 0.4.4. El autor es el usuario de Hugging Face `learner1119` y el modelo forma parte de una escalera de datos experimental ("POSCO v7 data ladder") orientada a una tarea concreta de manipulación: colocar un saggar cuadrado (una bandeja cerámica de 400 g) con el brazo y la mano derechos sobre la bandeja derecha.

El modelo no es un modelo de lenguaje, sino un policy de control continuo que mapea observaciones (dos cámaras: cabeza y muñeca derecha, renderizadas en MuJoCo) y un estado articular de 27 dimensiones (7 del brazo derecho más 20 de la mano derecha) a objetivos articulares absolutos, en chunks de 30 pasos. Se entrenó durante 80 000 pasos en una única NVIDIA B200 con el conjunto `posco_r2s_v7_d5_m45_square_joint27`, que incluye 45 layouts reales y excursiones de hasta 0,075 rad con etiquetas que retornan a la trayectoria de la demo (estilo DART).

Su relevancia es metodológica: documenta una receta reproducible de entrenamiento de políticas ACT con aumento de datos etiquetado y un modelo real2sim de MuJoCo, útil para investigadores que trabajan en manipulación robótica de precisión con manos articuladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control; chunk de 30 pasos de acción) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (PyTorch, pesos + estadísticas de normalización) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT (Action Chunking Transformer), un transformer que predice secuencias de acciones (chunks) de 30 pasos a partir de observaciones visuales y del estado articular. Las observaciones son dos imágenes de 192 x 336 píxeles (cámara de cabeza y cámara de muñeca derecha, renderizadas en MuJoCo) más el estado `joint27` (7 articulaciones del brazo derecho y 20 de la mano derecha). Las acciones son objetivos articulares absolutos en el mismo espacio de 27 dimensiones, con normalización media/desviación estándar.

El entrenamiento usó AdamW con tasa de aprendizaje 5e-5, batch de 32, semilla 42 y 80 000 pasos, con un checkpoint cada 10 000 pasos, en una NVIDIA B200. El dataset `posco_r2s_v7_d5_m45_square_joint27` corresponde al nivel D5 de la escalera de datos: D4 más excursiones de hasta 0,075 rad (ninguna a menos de 0,5 s de las fases de cierre y apertura) con etiquetas que retornan a la trayectoria de la demo (estilo DART), sobre 45 layouts reales que las siete configuraciones de la escalera conservaron. El entorno real2sim en MuJoCo modela la pantalla derecha como muro de colisión y un saggar de 400 g.

## Capacidades

- Control robótico de una sola tarea: colocar un saggar cuadrado sobre la bandeja derecha con el brazo y la mano derechos.
- Predicción de chunks de 30 pasos de acción en espacio articular absoluto (`joint27`).
- Fusión de dos vistas de cámara (cabeza y muñeca derecha) con estado propioceptivo articular.
- Generalización limitada a los 45 layouts reales del conjunto de entrenamiento y a las perturbaciones de hasta 0,075 rad incluidas en D5.
- No dispone de generación de texto, razonamiento lingüístico, tool calling, capacidades multilingües ni modo de pensamiento.

## Casos de uso

- Investigación en manipulación robótica de precisión: el modelo sirve como política de referencia para comparar recetas de aumento de datos (escalera D1-D5) en una tarea de colocación con mano articulada de 20 grados de libertad.
- Evaluación de real2sim: al haberse entrenado con un modelo MuJoCo que incluye la pantalla derecha como muro de colisión, permite medir la brecha sim-a-real en una tarea con contacto y peso conocido (saggar de 400 g).
- Reproducción de experimentos ACT: los checkpoints cada 10 000 pasos y la configuración de entrenamiento (AdamW 5e-5, batch 32, semilla 42) permiten reproducir curvas de aprendizaje y estudiar la influencia de las excursiones etiquetadas estilo DART.
- Generación de datos sintéticos: la política puede ejecutarse en el entorno MuJoCo para producir rollouts adicionales y ampliar el conjunto de entrenamiento de políticas más grandes.
- Benchmark de robustez a perturbaciones articulares: las excursiones de hasta 0,075 rad permiten evaluar la recuperación de la política ante desviaciones controladas cerca de las fases de cierre y apertura.
- Integración en pipelines de LeRobot: al guardarse como `checkpoint-<step>/model.pt` con estadísticas de normalización, se carga directamente en LeRobot 0.4.4 para despliegue en bucle de control con chunks de 30 pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,8 GB, lo que sugiere que la inferencia cabe holgadamente en cualquier GPU consumer moderna, aunque no se especifica el tamaño exacto del checkpoint.
- GPU recomendadas: no disponible; el entrenamiento se realizó en una NVIDIA B200.
- GPU consumer: previsiblemente compatible con RTX 3090, RTX 4090 y similares por el tamaño del repositorio, pero no confirmado en la información disponible.
- Opciones de despliegue: LeRobot 0.4.4 (carga de `model.pt` con estadísticas de normalización); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. Como referencia de categoría, ACT es la arquitectura base de LeRobot para políticas de imitación, pero no se dispone de datos de otros checkpoints de la misma escalera ni de métricas para comparar.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras tareas, objetos ni configuraciones de cámara fuera de las del conjunto `posco_r2s_v7_d5_m45_square_joint27`.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Entrenado íntegramente en simulación (MuJoCo real2sim): el rendimiento en el robot real no está documentado y puede degradarse por diferencias de dinámica, fricción o calibración de cámaras.
- Dependencia de las estadísticas de normalización incluidas en `model.pt`: usar los pesos sin ellas produce acciones incorrectas.
- Sensibilidad a las condiciones de iluminación y renderizado: las cámaras son renders de MuJoCo, por lo que la transferencia a imágenes reales no está garantizada.
- Sin información sobre sesgos, alucinación o multilingüismo, que no aplican a un modelo de control robótico.
- El checkpoint concreto no está identificado en el nombre del repositorio (se indica "80k" en el ID, pero el autor menciona checkpoints cada 10 000 pasos).

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d5-m45-square-joint27-80k
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
