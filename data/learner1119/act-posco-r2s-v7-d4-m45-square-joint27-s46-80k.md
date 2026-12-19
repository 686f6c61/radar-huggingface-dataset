# learner1119/act-posco-r2s-v7-d4-m45-square-joint27-s46-80k

## Resumen

`act-posco-r2s-v7-d4-m45-square-joint27-s46-80k` es un checkpoint de política robótica basado en la arquitectura ACT (Action Chunking Transformer) implementada en LeRobot 0.4.4, publicado por el usuario `learner1119`. No es un modelo de lenguaje: es una política de imitación entrenada para una única tarea de manipulación con un brazo y una mano diestros, consistente en trasladar un saggar cuadrado (400 g) a la bandeja derecha. Las cámaras de entrada son head y muñeca derecha, ambas renderizadas desde un modelo MuJoCo real2sim.

El entrenamiento emplea el conjunto de datos `posco_r2s_v7_d4_m45_square_joint27`, que combina una demo de teleoperación más cercana (leave-one-out, D4) reajustada al nuevo layout con 45 layouts reales preservados por los siete conjuntos de la escalera v7. El modelo predice objetivos articulares absolutos de 27 dimensiones (7 del brazo derecho + 20 de la mano derecha) en chunks de 30 pasos.

Su relevancia es acotada: se trata de un artefacto de investigación con 0 descargas y 0 likes, sin model card de licencia ni idiomas declarados. Resulta útil únicamente como referencia reproducible de un pipeline ACT sobre datos real2sim para la tarea concreta descrita, no como modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de imitación; chunk de 30 pasos) |
| Tipos de cuantizacion | no disponible (checkpoint `model.pt` en punto flotante) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint-<step>/model.pt`, incluye pesos y estadísticas de normalización) |

## Arquitectura y entrenamiento

ACT es un transformer de chunking de acciones: codifica observaciones (imágenes de cámara head y muñeca derecha a 192 x 336 píxeles, más estado articular) y decodifica un bloque de 30 acciones futuras, lo que reduce el error de compuesta y suaviza la ejecución. La salida son objetivos articulares absolutos de 27 dimensiones (joint27 = brazo derecho 7 + mano derecha 20), con normalización mean/std.

El entrenamiento se realizó durante 80.000 pasos con AdamW a 5e-5, batch 32, semilla 46 y un checkpoint cada 10.000 pasos, sobre una única NVIDIA B200. El dataset `posco_r2s_v7_d4_m45_square_joint27` proviene de la escalera de datos POSCO v7: una demo de teleoperación D4 (leave-one-out) reajustada al nuevo layout y ejecutada, más 45 layouts reales que todos los siete conjuntos de la escalera conservaron. El entorno de simulación es un modelo MuJoCo real2sim con la pantalla derecha como muro de colisión y un saggar de 400 g. El script de entrenamiento referenciado es `posco_act_task_train.py`.

## Capacidades

- Política de imitación de una sola tarea: trasladar un saggar cuadrado con brazo y mano derechos hasta la bandeja derecha.
- Predicción de acciones en chunks de 30 pasos con objetivos articulares absolutos de 27 dimensiones.
- Entrada multimodal de observación: dos cámaras (head y muñeca derecha) renderizadas en MuJoCo más estado articular.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión generalista ni audio.

## Casos de uso

- Reproducción de experimentos ACT: el checkpoint permite replicar el pipeline de entrenamiento con LeRobot 0.4.4 y el script `posco_act_task_train.py` para validar resultados de la escalera POSCO v7.
- Evaluación de real2sim: sirve para medir la brecha entre políticas entrenadas en MuJoCo con la pantalla derecha como muro de colisión y su transferencia a un entorno físico con saggar de 400 g.
- Estudio de chunking de acciones: con chunk 30 y normalización mean/std, es un caso concreto para analizar el efecto del tamaño de chunk en tareas de manipulación de precisión.
- Benchmark de referencia para la tarea "square saggar a bandeja derecha": útil como línea base frente a políticas entrenadas con más demos o con otros layouts.
- Análisis de generalización a layouts: al entrenarse sobre 45 layouts reales, permite estudiar cómo varía el éxito al cambiar la posición inicial del saggar.
- Docencia y formación en robótica de imitación: ejemplo compacto (repo de 0,8 GB) de extremo a extremo con datos, simulación y checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 0,8 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo, pero no se especifica el pico de memoria.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una NVIDIA B200 durante 80.000 pasos, lo que no implica requisitos de inferencia.
- Compatibilidad con GPU de consumo: previsiblemente sí (RTX 4090, 3090 o inferiores) dado el tamaño del checkpoint, aunque no está confirmado en la información.
- Opciones de despliegue: LeRobot 0.4.4 (carga de `model.pt` con pesos y estadísticas); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia conceptual, ACT en LeRobot es la familia a la que pertenece este checkpoint; no hay datos de otros checkpoints POSCO v7 para comparar parámetros, contexto, rendimiento ni licencia.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza fuera de "saggar cuadrado a bandeja derecha" con brazo y mano derechos.
- Entrenado sobre 45 layouts reales y una demo D4; el riesgo de sobreajuste a esas configuraciones es alto y no se reportan métricas de éxito.
- Depende de un modelo MuJoCo real2sim con la pantalla derecha como muro de colisión; el comportamiento en el entorno físico real no está validado en la información disponible.
- Licencia no disponible: no puede asumirse uso comercial sin confirmación del autor.
- Sin idiomas ni pipeline declarados; no es un modelo de lenguaje y no debe evaluarse con benchmarks de texto.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de mantenimiento.
- El checkpoint incluye estadísticas de normalización; usar los pesos sin esas estadísticas produciría salidas inválidas.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d4-m45-square-joint27-s46-80k
