# DAVIAN-Robotics/PointmapVLA-Longer-RoboCasa

## Resumen

PointmapVLA-Longer-RoboCasa es un checkpoint de robótica de tipo vision-language-action (VLA) desarrollado por DAVIAN-Robotics, orientado a control de manipulación en las 24 tareas de cocina del benchmark RoboCasa. Se construye sobre el backbone vision-language Qwen3.5-4B al que se añade un codificador de pointmaps (una copia de la torre de visión alimentada con nubes de puntos métricas en el sistema de referencia de la base del robot) y un experto de acción DiT de 32 capas con flow-matching por capas, que ejecuta 4 pasos de Euler en inferencia. El modelo completo tiene 6,08 B de parámetros en bf16.

Esta variante concreta se diferencia de PointmapVLA-RoboCasa únicamente en la inicialización: parte de PointmapVLA-Longer-Pretrained, con una Fase 2 de preentrenamiento de 150.000 pasos en lugar de 50.000, y se ajusta con la misma receta sobre los 24 tasks de Robocasa (MimicGen-300). El checkpoint predice bloques de 16 acciones RoboCasa de 15 dimensiones a partir de tres vistas de cámara (izquierda, derecha, muñeca), la instrucción y un estado de 18 dimensiones.

Su relevancia actual es acotada: es un checkpoint de benchmark en simulación que reporta una tasa de éxito del 79,3 % en una reproducción propia (el paper cita 79,4 ± 0,7), y no ha sido validado en robots físicos. Está pensado para evaluar y reproducir resultados de investigación en RoboCasa, no como política lista para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM Qwen3.5-4B + codificador de pointmap + experto de accion DiT de 32 capas con flow-matching por capas (4 pasos de Euler) |
| Parametros totales | 6,08 B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos liberados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos derivados de Qwen3.5-4B, Apache 2.0; ver NOTICE) |
| Formato de pesos | safetensors (3 shards, ~11 GB en bf16) |

## Arquitectura y entrenamiento

La arquitectura combina tres componentes. El backbone es Qwen3.5-4B en su variante vision-language; el codificador de pointmap es una copia de la torre de visión que consume pointmaps XYZ métricos en el sistema de referencia de la base del robot y suma sus características por parches a los tokens RGB; el experto de acción es un DiT de 32 capas con flow-matching por capas y 4 pasos de Euler en inferencia. A partir de tres vistas (izquierda, derecha, muñeca), la instrucción y un estado de 18 dimensiones, se extrae un ancla de efector de 11 dimensiones que alimenta al experto de acción, que devuelve bloques de 16 acciones de 15 dimensiones.

El entrenamiento parte de PointmapVLA-Longer-Pretrained (Fase 1 de 50.000 pasos y Fase 2 de 150.000 pasos sobre 76,3 M de frames de robot y 10,7 M de muestras de VQA espacial 3D). El ajuste fino usa 20.000 pasos de optimizador, batch global 128 (4 GPU x 32), AdamW, planificador coseno con 1.000 pasos de calentamiento, learning rates de 1e-5 (backbone y codificador de pointmap) y 1e-4 (experto de acción y proyecciones), DeepSpeed ZeRO-2 y bf16. Los datos son robocasa-MG_300-r6 y robocasa-MG_300-pointmap (7.200 episodios, 2,08 M de frames, 3 cámaras). Al cargar el checkpoint preentrenado se remapean los cuatro tensores de cabeza de acción dependientes del layout (los slots compartidos de efector y pinza se copian; los nuevos se inicializan desde cero); el resto de pesos se transfieren sin cambios. El prompt utilizado es `Task: {instruction} Mode: <end_effector> Pointmap_origin: <robot>` con `enable_thinking: false` (bloque think vacío explícito).

## Capacidades

- Generación de acciones de manipulación robótica: predice bloques de 16 acciones de 15 dimensiones (posición del efector 3 | rotación r6 6 | pinza 1 | movimiento de base 4 | modo de control 1) para tareas de cocina en RoboCasa.
- Entrada multimodal: tres vistas de cámara (izquierda, derecha, muñeca a 224 x 224), instrucción en lenguaje natural, estado de 18 dimensiones y pointmaps métricos (256 x 256, tres canales, con máscara de validez).
- Condicionamiento espacial explícito: el codificador de pointmap inyecta geometría métrica 3D en el dominio del backbone VLM en lugar de depender solo de la imagen RGB.
- Generación condicionada por instrucción: el modelo responde a instrucciones textuales de tarea con el prefijo de prompt indicado.
- Inferencia determinista por semilla de ruido: `predict_action(examples, noise_seed=0)`.
- Capacidad de modo thinking: el prompt exige `enable_thinking: false`; no hay evidencia en la información disponible de que el modo de razonamiento se use en esta tarea.
- No se reportan capacidades de tool calling, agentes o visión general más allá de lo descrito.

## Casos de uso

- Reproducción de resultados de investigación en RoboCasa: el servicio de política del repositorio (`server_policy.py`) expone el checkpoint en un puerto y gestiona la desnormalización y la conversión r6 a eje-ángulo, lo que permite reproducir la tasa de éxito publicada de forma directa.
- Evaluación comparativa de técnicas de preentrenamiento: al diferir solo en la inicialización de PointmapVLA-RoboCasa, sirve para aislar el efecto de prolongar la Fase 2 de 50.000 a 150.000 pasos sobre las mismas 24 tareas.
- Aprendizaje por imitación en simulación: el checkpoint y la receta de ajuste fino (20.000 pasos, batch 128, DeepSpeed ZeRO-2) se pueden reutilizar como punto de partida para otras tareas en el mismo simulador.
- Investigación en condicionamiento mediante pointmaps: el diseño del codificador de pointmap sobre tokens RGB permite estudiar qué aporta la geometría métrica 3D frente al solo RGB en tareas de manipulación.
- Generación de datos y demostraciones sintéticas: las políticas entrenadas sobre demos MimicGen-300 pueden producir trayectorias adicionales en el simulador para investigación de planificación o de aprendizaje por refuerzo.
- Integración en pipelines de simulación: el formato de carga (`PointmapVLA.from_pretrained`, tensores de salida normalizados y `dataset_statistics.json`) permite conectar el modelo a harness de evaluación o a bucle de control simulado con estado y cámaras.

## Benchmarks y rendimiento

| Benchmark | Paper | Reproduccion propia |
|---|---|---|
| RoboCasa kitchen-24, tasa de éxito (%) | 79,4 ± 0,7 | 79,3 (1 repetición) |

Protocolo: 24 tareas x 50 episodios, máximo 720 pasos, bloque de 16 acciones ejecutado completo, 4 pasos de Euler, semilla de entorno 42 (episodio i usa `42*100000 + i`), tres repeticiones en el paper. La reproducción propia es una sola repetición del código liberado con semilla de ruido de política 0; una repetición suele caer a unas ±1,3 puntos de la media. No hay otros datos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint pesa ~11 GB en bf16, por lo que se requiere al menos VRAM igual a los pesos más la caché de activaciones (que no está documentada).
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? no disponible; no se indica en la información.
- Opciones de despliegue: el repositorio incluye `deployment/model_server/server_policy.py` con flag `--use_bf16` y puerto configurable; no se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Entrenamiento: receta con 4 GPU x 32 de batch global (usando DeepSpeed ZeRO-2 y bf16); el YAML `_80gb.yaml` indica GPU de 80 GB con acumulación de gradiente, pero no se detalla el modelo exacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Backbone | Parametros | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PointmapVLA-Longer-RoboCasa | Qwen3.5-4B | 6,08 B | VLA con pointmap + DiT flow-matching | MIT | Hugging Face (este checkpoint) |
| PointmapVLA-RoboCasa | Qwen3.5-4B | 6,08 B | Misma receta y datos, inicialización distinta | no disponible en la información | Hugging Face |
| PointmapVLA-Longer-Pretrained | Qwen3.5-4B | no disponible | Checkpoint preentrenado base (Fases 1 y 2) | no disponible en la información | Hugging Face |

No se dispone de datos de comparación con otros modelos VLA (por ejemplo de la familia RT o similares) en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de benchmark en simulación para las 24 tareas de cocina de RoboCasa (Panda-Omron, distribución MG-300); no está validado en robots físicos.
- Layouts fijos: acción de 15 dimensiones y horizonte 16; estado de 18 dimensiones. Para otro robot o layout hay que ajustar PointmapVLA-Longer-Pretrained.
- Requiere profundidad métrica con intrínsecos conocidos y extrínsecos cámara-mundo para construir el pointmap; el modelo se entrenó siempre con pointmaps presentes.
- No se han reportado análisis de sesgos ni de alucinación en la información disponible; al basarse en Qwen3.5-4B hereda las consideraciones propias del backbone, que no se detallan aquí.
- Idiomas soportados no disponibles; el entrenamiento se realizó con instrucciones de las tareas RoboCasa.
- Licencia MIT para este release (código y pesos), pero los pesos derivan de Qwen3.5-4B, distribuido bajo Apache 2.0; hay que revisar el NOTICE del repositorio para las condiciones combinadas en uso comercial.
- La validación del resultado se hizo con una única repetición en la reproducción propia, con variabilidad esperada de unos ±1,3 puntos.
- El prompt requiere `enable_thinking: false`; desviarse del formato de prompt documentado puede degradar la salida de acciones.

## Enlaces

- Hugging Face: https://huggingface.co/DAVIAN-Robotics/PointmapVLA-Longer-RoboCasa
- Repositorio de código: https://github.com/DAVIAN-Robotics/PointmapVLA
- Checkpoint preentrenado base: https://huggingface.co/DAVIAN-Robotics/PointmapVLA-Longer-Pretrained
- Checkpoint de referencia de la receta: https://huggingface.co/DAVIAN-Robotics/PointmapVLA-RoboCasa
- Dataset robocasa-MG_300-r6: https://huggingface.co/datasets/DAVIAN-Robotics/robocasa-MG_300-r6
- Dataset robocasa-MG_300-pointmap: https://huggingface.co/datasets/DAVIAN-Robotics/robocasa-MG_300-pointmap
- Paper: no disponible (en revisión por pares con doble ciego; BibTeX pendiente en camera-ready)
