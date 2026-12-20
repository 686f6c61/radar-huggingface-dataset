# learner1119/act-posco-r2s-v7-d0ngt-m45-square-joint27-s44-80k

## Resumen

`act-posco-r2s-v7-d0ngt-m45-square-joint27-s44-80k` es un checkpoint de política robótica de una sola tarea entrenado con el algoritmo ACT (Action Chunking with Transformers) sobre la librería LeRobot 0.4.4, publicado por el usuario `learner1119`. La tarea consiste en manipular un "square saggar" (bandeja refractaria cuadrada) con el brazo y la mano derechos hasta depositarlo en la bandeja derecha, dentro de un entorno de simulación MuJoCo derivado de datos reales (real2sim) denominado POSCO v7.

El modelo no es un modelo de lenguaje: es una política de imitación que mapea observaciones (dos cámaras MuJoCo render, cabeza y muñeca derecha, a 192 x 336 píxeles) y un estado articular de 27 dimensiones a objetivos articulares absolutos del mismo tamaño (7 del brazo derecho + 20 de la mano derecha). Se entrenó durante 80.000 pasos con semilla 44 en una única NVIDIA B200, con checkpoints cada 10.000 pasos.

Su relevancia es acotada pero concreta: documenta un peldaño concreto de una "escalera de datos" (data ladder) de 45 layouts reales, útil como referencia reproducible para investigación en manipulación robótica sim2real, chunking de acciones y evaluación de políticas ACT en tareas de precisión con objetos de 400 g. El repositorio ocupa 1,7 GB y no presenta descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; chunk de acciones = 30) |
| Tipos de cuantizacion | no disponible (pesos en `model.pt`, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint-<step>/model.pt`, pesos + estadísticas de normalización) |

## Arquitectura y entrenamiento

ACT es una política de imitación basada en transformer con decodificación por chunks: predice una secuencia de 30 acciones futuras (chunk 30) a partir de la observación actual, lo que reduce el error de acumulación típico de las políticas paso a paso. La entrada combina dos vistas de cámara (cabeza y muñeca derecha, renderizadas en MuJoCo a 192 x 336 píxeles) con un vector de estado articular de 27 dimensiones; la salida son objetivos articulares absolutos de 27 dimensiones (brazo derecho 7 + mano derecha 20). La normalización de entradas y salidas es mean/std, con estadísticas guardadas junto a los pesos en `model.pt`.

El entrenamiento se realizó con AdamW a tasa de aprendizaje 5e-5, batch 32, semilla 44 y 80.000 pasos totales, guardando un checkpoint cada 10.000 pasos. El conjunto de datos `posco_r2s_v7_d0ngt_m45_square_joint27` corresponde a un nivel de la escalera de datos POSCO v7: 45 layouts reales (los 45 que conservaron los siete conjuntos de la escalera), con el tiempo de cada fase escalado por layout (D0NGT = D0NG con tiempos escalados, trayectoria sin cambios). El entorno MuJoCo es un modelo real2sim que incluye la pantalla derecha como pared de colisión y un saggar de 400 g. No se documenta uso de RLHF, DPO ni datos adicionales fuera de esta recolección.

## Capacidades

- Generación de acciones articulares para el brazo y la mano derechos (27 dimensiones, objetivos absolutos).
- Predicción en chunks de 30 acciones, adecuada para control a frecuencia de política en manipulación.
- Procesamiento de dos vistas visuales simultáneas (cabeza y muñeca derecha) renderizadas en MuJoCo a 192 x 336 píxeles.
- Condicionamiento sobre estado articular propio (joint27) para control preciso.
- Ejecución de una única tarea: transporte del saggar cuadrado a la bandeja derecha.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión general ni capacidades multilingües.

## Casos de uso

- Investigación en imitación con chunking: el checkpoint permite reproducir el efecto del tamaño de chunk (30) sobre el error de seguimiento en una tarea de precisión con objeto de 400 g, comparando checkpoints cada 10.000 pasos.
- Evaluación sim2real en MuJoCo: sirve como política de referencia en el entorno real2sim con la pantalla derecha modelada como pared de colisión, para medir la brecha entre simulación y datos reales de los 45 layouts.
- Estudio de escaleras de datos (data ladder): al corresponder a un nivel concreto (D0NGT, 45 layouts, tiempos escalados), permite aislar el efecto de escalar los tiempos de fase sobre el éxito de la tarea.
- Control de manos articuladas de 20 grados de libertad: el modelo produce objetivos para una mano derecha completa, útil para probar control fino de agarre en simulación con objetos de masa conocida (400 g).
- Generación de datos sintéticos de trayectorias: las predicciones del checkpoint pueden usarse como demostraciones sintéticas para preentrenar o aumentar políticas en tareas de manipulación de bandejas.
- Banco de pruebas de normalización y estadísticas: al incluir las estadísticas mean/std en `model.pt`, sirve para validar pipelines de LeRobot 0.4.4 y la carga de checkpoints con normalización embebida.
- Reproducción de experimentos: con semilla 44, 80.000 pasos y batch 32 documentados, el checkpoint permite auditar la reproducibilidad de un entrenamiento en una sola NVIDIA B200.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, errores de seguimiento ni comparaciones numéricas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1,7 GB en disco, lo que sugiere un modelo pequeño que cabe con holgura en GPUs de consumo, pero no se publica el desglose por checkpoint ni el uso de memoria.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una NVIDIA B200, pero no se indica hardware mínimo de inferencia.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del repositorio (1,7 GB), aunque no está confirmado por el autor.
- Opciones de despliegue: carga mediante PyTorch y LeRobot 0.4.4 (`checkpoint-<step>/model.pt`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a una política ACT).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-d0ngt-m45-square-joint27-s44-80k | no disponible | chunk 30 | Manipulación de saggar cuadrado (POSCO v7) | no disponible | Hugging Face, 0 descargas |
| ACT original (Zhao et al., 2023) | no disponible en la informacion | chunk variable | Manipulación bimanual ALOHA | código y pesos públicos | Repositorio de investigación |
| Políticas ACT de LeRobot | no disponible en la informacion | configurable | Tareas de imitación diversas | según repositorio | LeRobot Hub |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de una sola tarea: solo ejecuta el transporte del saggar cuadrado a la bandeja derecha; no generaliza a otras tareas ni objetos.
- Entrenado en simulación MuJoCo (real2sim): el rendimiento en el robot real no está documentado y puede degradarse por la brecha sim2real.
- Licencia no disponible: no se puede asumir uso comercial sin contactar al autor.
- Sin métricas publicadas: no hay tasas de éxito ni curvas de entrenamiento que permitan juzgar la calidad de los checkpoints.
- Dependencia de la versión de LeRobot (0.4.4) y de las estadísticas de normalización embebidas en `model.pt`; cargar los pesos sin ellas produce salidas incorrectas.
- Estado y acción en objetivos articulares absolutos: requiere un robot con la misma cinemática (brazo derecho de 7 grados de libertad y mano de 20) y el mismo orden de articulaciones.
- Repositorio sin descargas ni likes: no hay evidencia comunitaria de validación ni mantenimiento.
- Riesgo de sobreajuste a los 45 layouts y a los tiempos de fase escalados de D0NGT; no se documenta evaluación en layouts no vistos.
- No es un modelo de lenguaje: no tiene capacidades de texto, código, razonamiento ni multilingües.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d0ngt-m45-square-joint27-s44-80k
- LeRobot (librería referenciada, versión 0.4.4): no se proporciona enlace en la información disponible.
- Paper de ACT (Zhao et al., 2023): no se proporciona enlace en la información disponible.
- Script de entrenamiento `posco_act_task_train.py`: mencionado en la model card, sin enlace disponible.
