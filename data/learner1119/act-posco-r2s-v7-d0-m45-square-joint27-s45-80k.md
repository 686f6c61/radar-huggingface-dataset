# learner1119/act-posco-r2s-v7-d0-m45-square-joint27-s45-80k

## Resumen

`act-posco-r2s-v7-d0-m45-square-joint27-s45-80k` es un checkpoint de política robótica basado en ACT (Action Chunking Transformer, implementado sobre LeRobot 0.4.4) publicado por el usuario `learner1119`. No es un modelo de lenguaje: es una política de imitación entrenada para una única tarea de manipulación concreta, descrita en la model card como "square saggar with the right arm and hand onto the right tray", es decir, trasladar un saggar cuadrado con el brazo y la mano derechos a la bandeja derecha.

El entrenamiento se realizó sobre el conjunto de datos sintético `posco_r2s_v7_d0_m45_square_joint27`, generado con un planificador de movimiento de la versión v7 (con pared de colisión y margen de 5 cm) y un modelo real2sim de MuJoCo que incluye la pantalla derecha como muro de colisión y un saggar de 400 g. Las observaciones son renders de MuJoCo desde dos cámaras (cabeza y muñeca derecha), y el espacio de estado/acción es `joint27` (7 articulaciones del brazo derecho más 20 de la mano derecha, en objetivos absolutos de articulación).

El checkpoint corresponde al paso 80.000 de un entrenamiento de 80.000 pasos con semilla 45, con checkpoints cada 10.000 pasos, y ocupa 1,0 GB. Su relevancia es acotada: sirve como referencia reproducible para pipelines de aprendizaje por imitación en manipulación robótica con ACT y LeRobot, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de chunking de acciones, chunk = 30) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (PyTorch, pesos + estadísticas de normalización) |

## Arquitectura y entrenamiento

ACT es una política de imitación basada en transformer con *action chunking*: en lugar de predecir una única acción, predice un bloque de 30 acciones consecutivas (chunk 30), lo que reduce el error de composición y mejora la estabilidad en tareas de manipulación de precisión. La entrada combina observaciones visuales de dos cámaras (cabeza y muñeca derecha, renders de MuJoCo a resolución 192 x 336) con el estado articular, y la salida son objetivos absolutos de articulación sobre el espacio `joint27` (7 del brazo derecho y 20 de la mano derecha).

El entrenamiento usó normalización media/desviación estándar, optimizador AdamW con tasa de aprendizaje 5e-5, batch de 32 y 80.000 pasos totales con semilla 45, ejecutado en una única NVIDIA B200. Los datos provienen del conjunto `posco_r2s_v7_d0_m45_square_joint27`, que combina planificación de movimiento simple (D0, planificador v7 con pared de colisión y margen de 5 cm) y 45 disposiciones reales conservadas por los siete conjuntos de la escalera de datos. El modelo real2sim de MuJoCo modela la pantalla derecha como pared de colisión y un saggar de 400 g. El script de entrenamiento citado es `posco_act_task_train.py`.

## Capacidades

- Ejecución de una única tarea de manipulación: trasladar un saggar cuadrado con el brazo y la mano derechos hasta la bandeja derecha.
- Predicción de bloques de 30 acciones articulares absolutas (`joint27`) a partir de observaciones visuales y de estado.
- Procesamiento de dos flujos de imagen simultáneos (cámara de cabeza y cámara de muñeca derecha) a 192 x 336 píxeles.
- Control de mano articulada de 20 grados de libertad junto con brazo de 7 grados de libertad.
- No dispone de generación de texto, razonamiento, código, tool calling, capacidades multilingües ni modo de pensamiento.

## Casos de uso

- Reproducción de experimentos de aprendizaje por imitación: el checkpoint permite replicar el resultado del paso 80.000 con semilla 45 sobre el conjunto `posco_r2s_v7_d0_m45_square_joint27` y comparar curvas de entrenamiento con los checkpoints intermedios cada 10.000 pasos.
- Evaluación de políticas ACT en simulación: puede cargarse en un entorno MuJoCo que replique el modelo real2sim descrito (pantalla derecha como pared de colisión, saggar de 400 g) para medir tasa de éxito en la tarea de traslado.
- Línea base para comparativas de arquitecturas: sirve como referencia de ACT frente a otras políticas (diffusion policy, VLA) en la misma tarea y mismo conjunto de datos.
- Estudio de la escalera de datos v7: al estar entrenado con las 45 disposiciones comunes a los siete conjuntos, permite analizar el efecto de la composición del dataset en el rendimiento.
- Validación de pipelines LeRobot 0.4.4: el formato `checkpoint-<step>/model.pt` con pesos y estadísticas de normalización facilita probar la carga, el preprocesado de imágenes 192 x 336 y la normalización media/desviación en flujos de entrenamiento e inferencia.
- Análisis de robustez ante variaciones de disposición: las 45 disposiciones reales del conjunto permiten estudiar la generalización de la política dentro de ese rango de configuraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,0 GB, lo que da una cota superior del espacio en disco de los pesos; la VRAM real depende del tamaño del modelo ACT, no especificado.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una NVIDIA B200, pero no se indica el requisito mínimo de inferencia.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: carga directa en PyTorch mediante LeRobot 0.4.4 (`checkpoint-<step>/model.pt`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia conceptual de la misma categoría (políticas de imitación para manipulación robótica) podrían citarse Diffusion Policy o las propias variantes de ACT en LeRobot, pero no hay datos de parámetros, contexto, rendimiento ni licencia para establecer una comparación rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-d0-m45-square-joint27-s45-80k | no disponible | no disponible (chunk 30) | no disponible | no disponible | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de un solo propósito: entrenado para una única tarea (saggar cuadrado a bandeja derecha) y un único espacio de acción (`joint27`); no generaliza a otras tareas ni a otros robots sin reentrenamiento.
- Entrenado íntegramente en simulación (renders de MuJoCo): el gap sim-to-real no está cuantificado en la información disponible.
- Dependencia de la configuración exacta del entorno: el modelo real2sim asume la pantalla derecha como pared de colisión y un saggar de 400 g; cambios en masa, fricción o geometría pueden degradar el rendimiento.
- Licencia no especificada: no hay información sobre restricciones de uso comercial.
- Sin datos de benchmarks ni de tasa de éxito: no es posible evaluar su rendimiento sin ejecutar la política en el entorno.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no aplica (no es un modelo generativo de texto).
- Limitaciones de contexto o idioma: no aplica.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d0-m45-square-joint27-s45-80k
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
