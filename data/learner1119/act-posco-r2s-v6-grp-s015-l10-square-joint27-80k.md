# learner1119/act-posco-r2s-v6-grp-s015-l10-square-joint27-80k

## Resumen

`act-posco-r2s-v6-grp-s015-l10-square-joint27-80k` es un checkpoint de política robótica entrenado con el algoritmo ACT (Action Chunking with Transformers) sobre la librería LeRobot 0.4.4. Lo publica el usuario `learner1119` en Hugging Face y está especializado en una única tarea de manipulación: colocar el "saggar" cuadrado (una bandeja refractaria industrial) con el brazo y la mano derechos sobre la bandeja derecha. No es un modelo de lenguaje ni un modelo fundacional generalista: es una política de imitación que mapea observaciones visuales y estado articular a comandos de articulaciones absolutos.

El modelo forma parte de una familia de experimentos denominada POSCO v6, en la que se comparan tres variantes de generación de datos (TP, MP y GRP). Este checkpoint concreto corresponde a la variante GRP, en la que los episodios de entrenamiento se generan ejecutando trayectorias planificadas con una banda gaussiana aleatoria alrededor de la ruta nominal (sigma 0,15 rad, escala de longitud 1,0 s), lo que introduce variabilidad realista en la ejecución. El resultado es un dataset aumentado que busca mejorar la robustez de la política frente a desviaciones de trayectoria.

La relevancia es acotada pero clara para quien trabaja en robótica de imitación: el repositorio documenta de forma explícita la configuración de entrenamiento (80.000 pasos, batch 32, AdamW con learning rate 5e-5, imágenes de 192 x 336, semilla 42) y el esquema de estado/acción (27 articulaciones: 7 del brazo y 20 de la mano), lo que lo convierte en un artefacto reproducible dentro de un pipeline LeRobot. El tamaño del repositorio es de 0,4 GB y no consta licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; chunk de acción de 30 pasos |
| Tipos de cuantizacion | no disponible (checkpoint en `model.pt`) |
| Idiomas soportados | no aplica (política robótica, sin entrada de texto) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch) por checkpoint, con estadísticas de normalización incluidas |
| Entrada de estado/acción | joint27: 7 articulaciones del brazo + 20 de la mano, objetivos absolutos |
| Resolución de imagen | 192 x 336 (cámara de cabeza + muñeca en funcionamiento) |
| Entrenamiento | 80.000 pasos, checkpoint cada 10.000, semilla 42 |
| Hardware de entrenamiento | 1 x NVIDIA B200 |

## Arquitectura y entrenamiento

ACT es un transformer encoder-decoder diseñado para imitación visomotora que predice bloques (chunks) de acciones futuras en lugar de una sola acción por paso. En este caso el chunk es de 30 pasos y la salida son objetivos articulares absolutos para 27 grados de libertad. La entrada combina imágenes de dos cámaras (cabeza y muñeca del brazo en funcionamiento, renderizadas en MuJoCo) con el estado articular, y el modelo aplica normalización media/desviación estándar sobre las acciones.

El entrenamiento se realizó sobre el dataset MP_MuJoCo_GRP v6, en el que cada episodio se genera ejecutando la trayectoria planificada con una banda gaussiana aleatoria (sigma 0,15 rad, escala de longitud 1,0 s, con banda lejana y banda cercana al agarre) y etiquetando con el comando efectivamente ejecutado. Se usan los layouts v6 (`layout_real_v6.json`) y los episodios cuadrados de los layouts compartidos de entrenamiento, reservando 10 layouts reales por tarea como conjunto de validación. La optimización emplea AdamW con learning rate 5e-5 y batch de 32 durante 80.000 pasos.

## Capacidades

- Ejecución de una única tarea de manipulación: coger el saggar cuadrado con el brazo y la mano derechos y depositarlo sobre la bandeja derecha.
- Predicción de chunks de 30 acciones articulares absolutas para un espacio de 27 articulaciones (brazo de 7 + mano de 20).
- Fusión de observación visual multi-cámara (cabeza y muñeca) con estado propioceptivo.
- Tolerancia a desviaciones de trayectoria derivada del entrenamiento con banda gaussiana (variante GRP).
- No soporta tool calling, function calling, razonamiento multi-paso simbólico, capacidades multilingües ni modos de pensamiento: es una política puramente reactiva visomotora.

## Casos de uso

- Manipulación industrial de precisión: el modelo puede colocarse en lazo cerrado sobre un brazo real para depositar piezas refractarias en bandejas designadas, aprovechando que la política predice objetivos articulares absolutos y evita acumulación de error relativo.
- Banchmark interno de generación de datos sintéticos: sirve como referencia de la variante GRP frente a TP y MP dentro de la familia POSCO v6, permitiendo medir si la aumentación con banda gaussiana mejora la tasa de éxito en el mundo real.
- Evaluación de pipelines LeRobot: al documentar hiperparámetros, semilla y esquema de checkpoint, es útil para validar la reproducibilidad de un flujo de entrenamiento ACT de extremo a extremo.
- Investigación en imitación con MuJoCo: permite estudiar la brecha sim-to-real usando renders de MuJoCo como entrada y comparar con los 10 layouts reales reservados.
- Automatización de tareas repetitivas de pick-and-place en líneas de producción donde la variabilidad de la trayectoria es alta y se requiere robustez frente a perturbaciones.
- Base para fine-tuning en tareas análogas: al estar entrenado con 27 articulaciones y dos cámaras, puede adaptarse a otras colocaciones de saggares o bandejas con un conjunto pequeño de episodios adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error articular ni comparaciones cuantitativas con las variantes TP o MP.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,4 GB, lo que sugiere un modelo pequeño, pero no se especifica el número de parámetros.
- GPU de entrenamiento declarada: 1 x NVIDIA B200.
- GPU recomendadas para inferencia: no disponibles; por el tamaño del checkpoint es plausible que quepa en GPUs de consumo (RTX 3060 en adelante), pero no está confirmado.
- Opciones de despliegue: LeRobot 0.4.4 con PyTorch cargando `checkpoint-<step>/model.pt`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a una política ACT).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto / chunk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v6-grp-s015-l10-square-joint27-80k | ACT (LeRobot 0.4.4) | no disponible | chunk 30 | no disponible | Hugging Face, 0 descargas |
| Variantes TP y MP de POSCO v6 | ACT (LeRobot 0.4.4) | no disponible | chunk 30 (presumible) | no disponible | no verificadas en la información |
| Otros checkpoints ACT de LeRobot | ACT | variable | variable | variable | Hugging Face Hub |

No se dispone de datos cuantitativos para comparar rendimiento con alternativas.

## Limitaciones y advertencias

- Modelo de tarea única: no generaliza a otras tareas, objetos ni configuraciones de bandeja sin reentrenamiento.
- Entrenado principalmente sobre datos sintéticos de MuJoCo con banda gaussiana; el gap sim-to-real no está cuantificado en la información disponible.
- Sin licencia declarada: no se puede asumir uso comercial permitido; es necesario contactar con el autor.
- Sin métricas publicadas de éxito, robustez o seguridad, lo que impide evaluar su idoneidad para producción.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.
- Dependencia de la versión exacta de LeRobot (0.4.4) y del esquema de 27 articulaciones; cambios en el robot o en la cámara invalidan el checkpoint.
- Riesgo de sobreajuste a los layouts de entrenamiento pese a los 10 layouts reales reservados; no se documenta el resultado de esa validación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v6-grp-s015-l10-square-joint27-80k
- LeRobot (librería): https://github.com/huggingface/lerobot
- Paper de ACT (Action Chunking with Transformers): https://arxiv.org/abs/2304.13705
