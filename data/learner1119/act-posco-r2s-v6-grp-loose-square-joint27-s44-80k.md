# learner1119/act-posco-r2s-v6-grp-loose-square-joint27-s44-80k

## Resumen

`act-posco-r2s-v6-grp-loose-square-joint27-s44-80k` es un checkpoint de política robótica de una sola tarea entrenado con la arquitectura ACT (Action Chunking with Transformers) sobre el framework LeRobot 0.4.4. Lo publica el usuario `learner1119` y resuelve una tarea concreta de manipulación: coger el "square saggar" (una bandeja o cazoleta cuadrada) con el brazo y la mano derechos y depositarlo sobre la bandeja derecha. El modelo consume observaciones multimodales (cámara de cabeza y cámara de muñeca) más el estado articular y produce objetivos articulares absolutos de 27 grados de libertad repartidos entre 7 articulaciones del brazo y 20 de la mano.

El interés práctico reside en que ilustra el flujo completo de entrenamiento real-a-simulación (real2sim) con datos MuJoCo aumentados mediante perturbaciones gaussianas de trayectoria (sigma 0,15 rad, longitud de escala 1 s) y con variación de la pose de agarre entre episodios. Se entrenó durante 80.000 pasos con semilla 44 en una NVIDIA B200, generando un checkpoint cada 10.000 pasos, y el repositorio ocupa 1,0 GB. No es un modelo de lenguaje: es un checkpoint de robótica con pesos y estadísticas de normalización, sin licencia ni idiomas declarados en la ficha de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (modelo de política robótica) |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (PyTorch, incluye pesos y estadísticas de normalización) |

## Arquitectura y entrenamiento

La arquitectura es ACT, un transformer de *action chunking* que predice bloques de acciones futuras en lugar de una única acción. En esta configuración el chunk es de 30 pasos, las imágenes de entrada se redimensionan a 192 x 336 píxeles y se usan dos cámaras: la de cabeza y la de la muñeca operativa (renderizadas en MuJoCo). El espacio de estado y acción es `joint27`: 7 articulaciones del brazo operativo más 20 de la mano, con objetivos articulares absolutos y normalización media/desviación estándar. El entrenamiento usó AdamW con tasa de aprendizaje 5e-5, batch de 32, semilla 44 y 80.000 pasos con checkpoints cada 10.000.

Los datos provienen del conjunto `MP_MuJoCo_GRP loose v6`: episodios de la política MP v6 ejecutados con una banda gaussiana aleatoria de trayectoria (sigma 0,15 rad, longitud de escala 1 s) aplicada a todo el episodio salvo durante el cierre y apertura de la mano. La pose de agarre varía por episodio (apertura de palma medida en el agarre de aproximadamente 1 a 2 cm, conservada solo si el episodio termina limpio). La etiqueta es el comando ejecutado (`posco_square_round_tray_mp_grp_loose_real2sim_mujoco_v6`), con los layouts v6 (`layout_real_v6.json`, sha256 961b7a1b...) y los episodios cuadrados de los layouts compartidos (`meta/episodes.jsonl`, `real_episode`). Se reservan 10 layouts reales por tarea como conjunto de validación.

## Capacidades

- Política de manipulación de una sola tarea: agarrar el square saggar con brazo y mano derechos y colocarlo sobre la bandeja derecha.
- Control articular absoluto de 27 grados de libertad (7 del brazo, 20 de la mano) con predicción de chunks de 30 acciones.
- Fusión de dos vistas de cámara (cabeza y muñeca) con el estado articular propioceptivo.
- Generalización limitada a variaciones de trayectoria y de pose de agarre dentro de la distribución de entrenamiento (banda gaussiana sigma 0,15 rad).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de pensamiento, visión general ni audio fuera de las cámaras de entrada del simulador.

## Casos de uso

- Automatización de una celda de pick-and-place en simulación: el checkpoint se carga en LeRobot 0.4.4 y se ejecuta en MuJoCo para depositar el square saggar en la bandeja derecha, aprovechando el chunk de 30 acciones para reducir la frecuencia de inferencia.
- Generación de datos sintéticos para entrenamiento posterior: al ejecutar la política sobre layouts v6 se obtienen trayectorias adicionales que pueden etiquetarse y reincorporarse al conjunto de entrenamiento.
- Validación de pipelines real2sim: sirve como referencia para medir la brecha entre los layouts reales reservados (10 por tarea) y los episodios simulados con perturbación gaussiana.
- Estudio de robustez al agarre: la variación de apertura de palma (1-2 cm) permite evaluar cuánto tolera la política errores de posicionamiento de la mano antes de fallar el agarre.
- Benchmark interno de checkpoints ACT: al existir un checkpoint cada 10.000 pasos, se pueden comparar curvas de éxito frente al número de pasos para elegir el punto de parada.
- Base para ajuste fino en una tarea hermana: los pesos y estadísticas de normalización de `joint27` se pueden reutilizar como inicialización para tareas de la misma familia POSCO v6 (TP, MP, GRP).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card describe la composición del conjunto de datos y los hiperparámetros, pero no reporta tasas de éxito ni métricas de evaluación sobre los 10 layouts reales reservados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,0 GB, lo que da una cota superior del orden de 1 GB para los pesos en precisión de entrenamiento, pero no se especifica el tamaño exacto del modelo ni el pico de memoria en ejecución.
- GPU recomendadas: no disponibles. El entrenamiento se realizó en una NVIDIA B200; para inferencia de un transformer ACT de este tamaño cualquier GPU con al menos unos pocos GB de VRAM debería ser suficiente, aunque no hay datos publicados.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del repositorio (1,0 GB), pero no está confirmado en la información disponible.
- Opciones de despliegue: LeRobot 0.4.4 (script `posco_act_task_train.py`), carga directa de `checkpoint-<step>/model.pt` con PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye referencias a otros checkpoints ACT, políticas de manipulación comparables ni métricas que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a objetos, bandejas ni brazos distintos de los definidos en los layouts v6.
- Entrenado íntegramente en simulación (MuJoCo) con datos real2sim; el rendimiento en un robot físico no está validado en la información disponible.
- La licencia no está declarada, por lo que no se puede asumir uso comercial sin consultar al autor.
- No hay métricas de éxito publicadas, ni sobre entrenamiento ni sobre los 10 layouts reales reservados.
- El espacio de acción está fijado a `joint27` con objetivos absolutos; cualquier cambio en la cinemática del robot o en el número de articulaciones invalida el checkpoint.
- Depende de la versión de LeRobot 0.4.4 y del formato `model.pt` con estadísticas de normalización embebidas; versiones distintas del framework pueden requerir adaptación.
- La resolución de entrada está fijada a 192 x 336 y a dos cámaras concretas (cabeza y muñeca); otras configuraciones de cámara no son compatibles sin reentrenamiento.
- Riesgo de sobreajuste a la distribución de perturbaciones (sigma 0,15 rad): trayectorias fuera de esa banda no están cubiertas por el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v6-grp-loose-square-joint27-s44-80k
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
