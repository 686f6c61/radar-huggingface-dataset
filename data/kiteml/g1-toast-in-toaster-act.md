# kiteml/g1-toast-in-toaster-act

## Resumen

`kiteml/g1-toast-in-toaster-act` es una política de robótica basada en la arquitectura ACT (Action Chunking with Transformers) entrenada desde cero para la tarea concreta de introducir pan en una tostadora usando un robot humanoide Unitree G1 con manos Dex3. El modelo lo publica el usuario kiteml a partir del dataset `unitreerobotics/G1_Dex3_ToastedBread_Dataset` y se distribuye en formato LeRobot, el framework de Hugging Face para políticas robóticas.

Se trata de un modelo de imitación (behavior cloning) de aproximadamente 51,7 millones de parámetros, que consume el estado propioceptivo del robot (28 dimensiones) junto con cuatro cámaras RGB de 480×640 (dos de cabeza y dos de muñeca) y produce una acción de 28 dimensiones. No es un modelo de lenguaje: es un checkpoint de control motor entrenado con 30.000 pasos y batch size 8.

Su relevancia es acotada pero práctica: sirve como ejemplo reproducible de entrenamiento de políticas ACT con LeRobot sobre hardware humanoide comercial (Unitree G1), y como punto de partida para experimentos de manipulación bimanual con manos diestras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers, paper arXiv:2304.13705) |
| Parametros totales | 51.713.692 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control; ventana de observación definida por la configuración ACT, no disponible) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 0,4 GB, librería lerobot) |

## Arquitectura y entrenamiento

ACT es un transformer codificador-decodificador con mecanismo de *action chunking*: en lugar de predecir una única acción por paso, predice un bloque de acciones futuras a partir de una ventana de observaciones, lo que reduce el error de acumulación típico del behavior cloning y suaviza la ejecución. La entrada combina el vector `observation.state` (28 dimensiones) con cuatro imágenes RGB de 480×640 —`cam_left_high`, `cam_right_high`, `cam_left_wrist` y `cam_right_wrist`— y la salida es un vector `action` de 28 dimensiones, coherente con el espacio de articulaciones y manos del Unitree G1 con manos Dex3.

El entrenamiento se realizó desde cero (sin inicialización desde pesos preentrenados) sobre el dataset `unitreerobotics/G1_Dex3_ToastedBread_Dataset`, durante 30.000 pasos con batch size 8, usando la plataforma Kite. La model card no documenta número de tokens, composición del dataset, aumento de datos ni técnicas de RLHF/DPO, que en este tipo de políticas de imitación no aplican.

## Capacidades

- Control motor de manipulación: genera comandos de acción de 28 dimensiones para un Unitree G1 con manos Dex3.
- Percepción visual multi-cámara: procesa cuatro flujos RGB simultáneos (dos cámaras de cabeza y dos de muñeca).
- Ejecución de una tarea específica: colocar pan en una tostadora, aprendida por imitación del dataset de demostraciones.
- Action chunking: predice secuencias de acciones, lo que mejora la estabilidad de la trayectoria frente a políticas paso a paso.
- Integración con LeRobot: carga mediante `get_policy_class("act").from_pretrained(...)` y pre/postprocesadores estándar.
- No soporta tool calling, agentes, razonamiento multi-paso, visión generalista ni capacidades multilingües: es un modelo de robótica, no un LLM.

## Casos de uso

- Reproducción de la tarea de tostadora en simulación o en un Unitree G1 real: cargar el checkpoint con LeRobot y ejecutar la política en bucle cerrado con las cuatro cámaras y el estado del robot, sirviendo como línea base de referencia para la tarea.
- Punto de partida para fine-tuning: reentrenar o adaptar la política a variantes de la tarea (otro tipo de pan, otra posición de la tostadora) usando el mismo pipeline de Kite y el dataset como base.
- Evaluación de políticas de imitación: usar el checkpoint como caso de estudio para medir el efecto del action chunking y de la fusión multi-cámara en tareas de manipulación bimanual.
- Generación de datos sintéticos de trayectorias: ejecutar la política en un entorno simulado para producir rollouts etiquetados que alimenten otros entrenamientos o análisis de fallos.
- Benchmark interno de hardware humanoide: comparar latencia de inferencia y estabilidad de la política en distintas configuraciones de GPU antes de desplegar en el robot.
- Docencia y prototipado en robótica: ejemplo completo y ligero (0,4 GB) de un pipeline LeRobot de principio a fin, desde la carga del dataset hasta la inferencia con pre/postprocesadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se publica tasa de éxito (*success rate*) para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; con 51,7 M de parámetros en safetensors (repo de 0,4 GB), el peso en FP32 ronda los 0,2 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM efectiva para el modelo y los buffers de las cuatro imágenes 480×640; no se especifican modelos concretos.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares; no hay datos oficiales de consumo.
- Opciones de despliegue: LeRobot (vía `lerobot.policies.factory`), con preprocesador y postprocesador incluidos en el repo. No se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / observacion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kiteml/g1-toast-in-toaster-act | 51,7 M | 28-dim state + 4 cámaras 480×640 | Sin tasa de éxito publicada | no disponible | Hugging Face (LeRobot) |
| Políticas ACT de LeRobot (referencia) | ~50-80 M típico | state + cámaras | Varía por dataset | Apache-2.0 (LeRobot) | GitHub / HF |
| Políticas Diffusion Policy (LeRobot) | Similar | state + cámaras | Varía por dataset | Apache-2.0 (LeRobot) | GitHub / HF |

No se dispone de comparativas publicadas específicas para esta tarea concreta (pan en tostadora con Unitree G1); los datos de filas distintas a la primera son orientativos de la familia de políticas LeRobot y no provienen de la información proporcionada.

## Limitaciones y advertencias

- Tarea extremadamente específica: la política está entrenada solo para colocar pan en una tostadora con un Unitree G1 y manos Dex3; no generaliza a otras tareas, objetos ni robots.
- Sin tasa de éxito publicada: no hay evidencia cuantitativa de fiabilidad en el mundo real, por lo que no debe asumirse un rendimiento en producción.
- Licencia no disponible: la ausencia de licencia explícita impide confirmar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier despliegue comercial.
- Riesgo de sobreajuste al dataset: al entrenarse desde cero con 30.000 pasos y batch size 8 sobre un único dataset, es probable que la política dependa fuertemente de las condiciones de iluminación, posiciones y variaciones presentes en las demostraciones.
- Sin cuantizaciones documentadas: no se ofrecen versiones cuantizadas ni formatos alternativos a safetensors.
- Dependencia de LeRobot: la carga requiere la librería LeRobot y sus pre/postprocesadores; no es un modelo autónomo fuera de ese ecosistema.
- Sin información sobre sesgos ni comportamiento ante entradas fuera de distribución: no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kiteml/g1-toast-in-toaster-act
- Dataset: https://huggingface.co/datasets/unitreerobotics/G1_Dex3_ToastedBread_Dataset
- Paper ACT: https://huggingface.co/papers/2304.13705
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Kite (plataforma de entrenamiento): https://kiteml.com
- Documentación de entrenamiento de Kite: https://docs.kiteml.com/platform-api/training-runs
