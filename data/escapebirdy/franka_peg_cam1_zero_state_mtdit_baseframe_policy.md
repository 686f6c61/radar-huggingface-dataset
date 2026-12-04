# escapebirdy/franka_peg_cam1_zero_state_mtdit_baseframe_policy

## Resumen

`franka_peg_cam1_zero_state_mtdit_baseframe_policy` es una política de control robótico entrenada con LeRobot y publicada por el usuario escapebirdy en Hugging Face. No es un modelo de lenguaje: es un modelo de imitación (imitation learning) orientado a la manipulación robótica, concretamente a la tarea de inserción de una clavija (peg insertion) sobre un brazo Franka, usando una única cámara (cam1) y el estado cero como condición inicial. El pipeline declarado es `robotics` y la arquitectura interna se etiqueta como `multi_task_dit` (multi-task diffusion transformer).

El modelo resuelve el problema de mapear observaciones (imágenes de cámara y estado del robot) a acciones de control de bajo nivel, de forma que un brazo Franka pueda ejecutar la tarea de ensamblaje de forma autónoma. Es relevante en el contexto de la robótica de imitación porque demuestra el uso de un transformer de difusión multi-tarea entrenado sobre un dataset propio (escapebirdy/franka_peg_cam012_baseframe) y distribuido con la librería LeRobot, lo que permite reproducir entrenamiento e inferencia con comandos estándar.

El checkpoint tiene 220.732.170 parámetros (dato real de los safetensors) y un tamaño de repositorio de 0,9 GB. La model card es una plantilla sin rellenar en su mayor parte, por lo que muchos detalles técnicos (composición del dataset, hiperparámetros, resultados) no están documentados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | multi_task_dit (transformer de difusión multi-tarea, según etiqueta del autor) |
| Parametros totales | 220.732.170 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura se declara como `multi_task_dit`, es decir, un diffusion transformer (DiT) orientado a múltiples tareas, integrado en el ecosistema LeRobot. El modelo consume observaciones de una cámara (cam1) junto con el estado del robot y produce acciones de control. El nombre del checkpoint indica que se entrena sobre el dataset `escapebirdy/franka_peg_cam012_baseframe`, que aparentemente contiene episodios de la tarea de inserción de clavija con tres cámaras (cam0, cam1, cam2), aunque esta política concreta use solo cam1 y el estado cero como condición.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF, DPO o fine-tuning por refuerzo. La model card es una plantilla genérica de LeRobot que no ha sido completada por el autor, y el comando de entrenamiento de ejemplo usa `--policy.type=act`, lo que no coincide con la arquitectura declarada (`multi_task_dit`), probablemente por copia de la plantilla. No hay innovaciones técnicas documentadas (decodificación especulativa, atención lineal, etc.) más allá del uso de difusión para generación de acciones.

## Capacidades

- Control robótico de manipulación: genera acciones de bajo nivel para un brazo Franka en la tarea de inserción de clavija (peg insertion).
- Condicionamiento por visión: utiliza observaciones de una cámara (cam1) como entrada.
- Condicionamiento por estado: usa el estado del robot (zero state) como parte de la observación.
- Entrenamiento multi-tarea: la etiqueta `multi_task_dit` sugiere capacidad de abordar varias tareas, aunque no se detallan cuáles.
- Integración con LeRobot: compatible con los comandos `lerobot-train` y `lerobot-record` para entrenamiento y evaluación.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Automatización de ensamblaje de precisión: la política se usa para que un brazo Franka inserte una clavija en un orificio, una tarea clásica de benchmark en manipulación fina; el modelo mapea imagen y estado a acciones de control.
- Investigación en imitation learning: sirve como checkpoint de referencia para comparar políticas DiT frente a ACT u otras arquitecturas en LeRobot, usando el mismo dataset y protocolo de evaluación.
- Reproducción de experimentos: al estar publicada con LeRobot y licencia Apache-2.0, permite reproducir el entrenamiento con `lerobot-train` y la evaluación con `lerobot-record` sobre hardware Franka.
- Prototipado de pipelines de robótica: se puede integrar en un bucle de control que reciba imágenes de cam1 y estado del robot y emita comandos de articulación, útil para validar infraestructura antes de escalar a tareas más complejas.
- Evaluación de robustez ante variaciones de cámara: al usar solo cam1, permite estudiar cómo afecta la reducción de vistas (frente a un modelo con cam0/cam1/cam2) al éxito de la tarea.
- Docencia y formación: como ejemplo didáctico de política de difusión multi-tarea en robótica, con un repositorio pequeño (0,9 GB) y comandos estándar de LeRobot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 220,7 M de parámetros en safetensors (probablemente fp32), el peso ocupa aproximadamente 0,9 GB; en fp16 rondaría 0,45 GB. La VRAM total dependerá del tamaño de las imágenes de entrada y del batching, pero se estima por debajo de 4 GB en fp16 para inferencia en tiempo real.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para inferencia; para entrenamiento se recomienda una GPU con 16 GB o más (RTX 4090, A100, H100) según el tamaño del dataset y el batch.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, siempre que se ajuste el batch.
- Opciones de despliegue: LeRobot (`lerobot-record` para evaluación/inferencia), con backend PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a políticas robóticas).
- Latencia y throughput: no disponibles; dependen del hardware, la frecuencia de control del robot y el preprocesado de imagen.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| franka_peg_cam1_zero_state_mtdit_baseframe_policy | 220,7 M | no aplica | Peg insertion (Franka, cam1) | Apache-2.0 | Hugging Face (LeRobot) |
| Políticas ACT en LeRobot | no disponible | no aplica | Imitation learning genérico | según checkpoint | Hugging Face (LeRobot) |
| Políticas Diffusion Policy | no disponible | no aplica | Manipulación visomotora | según checkpoint | Repositorios académicos |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada; la comparación se limita a categoría, licencia y disponibilidad.

## Limitaciones y advertencias

- Model card incompleta: la plantilla no está rellenada, por lo que faltan detalles de entrenamiento, dataset, hiperparámetros y evaluación.
- Inconsistencia en la documentación: el comando de entrenamiento de ejemplo usa `--policy.type=act`, que no coincide con la arquitectura declarada `multi_task_dit`; debe verificarse antes de reentrenar.
- Especificidad de hardware: entrenada para un brazo Franka con una cámara concreta (cam1); no se garantiza transferencia a otros robots, cámaras o configuraciones.
- Sin datos de generalización: no hay resultados publicados sobre éxito de la tarea, robustez ante cambios de iluminación, posición inicial o variaciones del objeto.
- Riesgo de sobreajuste al dataset: al ser una política de imitación sobre un dataset propio, puede fallar fuera de la distribución de demostraciones.
- Sin capacidades lingüísticas: no debe usarse para tareas de texto, código o razonamiento; los campos de idiomas no aplican.
- Licencia Apache-2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte; conviene revisar la licencia del dataset asociado.
- Sesgos: no documentados; en robótica, los sesgos provienen de la distribución de demostraciones (posiciones, objetos, condiciones de cámara).

## Enlaces

- Hugging Face: https://huggingface.co/escapebirdy/franka_peg_cam1_zero_state_mtdit_baseframe_policy
- Dataset asociado: https://huggingface.co/datasets/escapebirdy/franka_peg_cam012_baseframe
- LeRobot (repositorio): https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
