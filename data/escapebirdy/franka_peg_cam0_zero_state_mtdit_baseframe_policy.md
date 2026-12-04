# escapebirdy/franka_peg_cam0_zero_state_mtdit_baseframe_policy

## Resumen

`franka_peg_cam0_zero_state_mtdit_baseframe_policy` es una política de control robótico entrenada con LeRobot, la librería de Hugging Face para aprendizaje por imitación en robótica. La desarrolla el usuario escapebirdy y se distribuye bajo licencia Apache 2.0. El modelo resuelve una tarea concreta de manipulación: inserción de una clavija (peg insertion) en un entorno Franka, usando únicamente la imagen de la cámara 0 como entrada visual y un estado inicial cero (zero state), con las observaciones expresadas en el marco de referencia de la base del robot.

La arquitectura es un `multi_task_dit` (Multi-Task Diffusion Transformer), un transformer de difusión condicionado por observaciones multimodales que genera secuencias de acciones. El checkpoint contiene 220.732.170 parámetros en formato safetensors, con un repositorio de 0,9 GB. Está entrenado sobre el dataset `escapebirdy/franka_peg_cam012_baseframe`, que recoge demostraciones de teleoperación en las tres cámaras del montaje.

Es relevante para quienes investigan políticas de imitación en robótica de manipulación fina: la inserción de clavijas es una tarea de contacto con tolerancias milimétricas, y este modelo demuestra el uso de difusión sobre transformers para generar trayectorias multimodales estables a partir de una sola vista. No es un modelo de lenguaje ni un modelo generalista: es un artefacto de control específico para un robot y una tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multi-Task Diffusion Transformer (multi_task_dit) |
| Parametros totales | 220.732.170 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Librería | LeRobot |
| Pipeline | robotics |
| Dataset de entrenamiento | escapebirdy/franka_peg_cam012_baseframe |
| Tamaño del repositorio | 0,9 GB |
| Descargas | 26 |
| Fecha de creación | 2026-11-30 |

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer multi-tarea: un transformer que actúa como red de denoising en un proceso de difusión, condicionado por la observación del robot (imagen de la cámara 0 más el estado propioceptivo en el marco de la base). La generación de acciones se realiza por muestreo iterativo, lo que permite representar distribuciones multimodales de trayectorias, algo útil en tareas de contacto donde existen varias estrategias válidas de aproximación e inserción.

El entrenamiento se realizó con LeRobot sobre el dataset `franka_peg_cam012_baseframe`, que contiene episodios de teleoperación de la tarea de inserción de clavija capturados con tres cámaras. Esta política concreta consume solo la cámara 0 y parte de un estado inicial cero, lo que la hace adecuada para arranques desde una pose fija o calibrada. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron etapas de RLHF, DPO u optimización posterior; la model card no los detalla.

## Capacidades

- Generación de acciones de control continuo para un robot Franka en la tarea de inserción de clavija.
- Condicionamiento visual a partir de una única cámara (cámara 0), con observaciones en el marco de referencia de la base.
- Política multi-tarea dentro del paradigma `multi_task_dit`, aunque la tarea efectiva del checkpoint es la inserción de clavija.
- Integración nativa con el ecosistema LeRobot: entrenamiento, evaluación y grabación de episodios mediante `lerobot-train` y `lerobot-record`.
- Soporte de tool calling / function calling: no aplica (modelo de robótica).
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingües: no aplica.
- Capacidades especiales (thinking mode, visión general, audio): no disponibles; la visión se limita a la imagen de la cámara 0 del montaje.

## Casos de uso

- Inserción de clavija en línea de montaje: la política genera la secuencia de acciones de aproximación e inserción a partir de la imagen de la cámara 0, adecuada para tareas de ensamblaje con tolerancias ajustadas.
- Evaluación de políticas de imitación en investigación: sirve como referencia reproducible para comparar variantes de difusión frente a políticas tipo ACT en la misma tarea y dataset.
- Arranque desde pose fija calibrada: el uso de estado cero permite desplegarla en celdas donde el robot parte siempre de una pose homing definida, simplificando la puesta en marcha.
- Reentrenamiento con datos propios: al estar en LeRobot y Apache 2.0, se puede afinar con nuevos episodios de teleoperación del mismo montaje para adaptarla a variaciones de pieza o iluminación.
- Docencia y prototipado en robótica: ejemplo completo de pipeline entrenar-evaluar-grabar con LeRobot sobre una tarea de contacto bien definida.
- Base para políticas multi-cámara: el dataset original incluye tres cámaras, por lo que esta política de una sola vista puede servir de punto de partida para estudiar el efecto de añadir vistas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito, métricas de error de posición ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: con 220,7 millones de parámetros en safetensors, los pesos ocupan aproximadamente 0,88 GB en fp32 y unos 0,44 GB en fp16. La VRAM total depende del tamaño de las activaciones del transformer de difusión y del número de pasos de muestreo; no disponible con precisión.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 4-8 GB de VRAM debería bastar para inferencia; se recomienda una RTX 3060/4060 o superior para entrenamiento y una RTX 4090 o A100 para reentrenamiento con lotes grandes.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna con 8 GB o más.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), con backend CUDA; no se han publicado conversiones a llama.cpp, Ollama, vLLM ni TGI, que además no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles. Dependen del número de pasos de difusión y de la frecuencia de control del robot.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| franka_peg_cam0_zero_state_mtdit_baseframe_policy | 220,7 M | no aplica | Inserción de clavija, 1 cámara | Apache 2.0 | Hugging Face (26 descargas) |
| Políticas ACT de LeRobot | no disponible | no aplica | Imitación general por comportamiento | Apache 2.0 | Hugging Face / LeRobot |
| Políticas de difusión (Diffusion Policy) | no disponible | no aplica | Control visuomotor por difusión | MIT / Apache 2.0 según implementación | Repositorios académicos |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico de tarea y robot: entrenado para inserción de clavija en un Franka con la cámara 0; no generaliza a otras tareas, objetos o montajes sin reentrenamiento.
- Dependencia de calibración: el uso de estado cero y del marco de la base exige que la pose inicial y la calibración de la cámara coincidan con las del entrenamiento.
- Una sola vista: la oclusión de la clavija o del orificio en la cámara 0 puede degradar el rendimiento; el dataset original tiene tres cámaras, pero esta política solo usa una.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero la difusión puede generar trayectorias plausibles pero incorrectas en estados fuera de distribución.
- Sesgos: limitados a la distribución del dataset de teleoperación (iluminación, posiciones, velocidades del operador); no disponibles detalles sobre su composición.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución; conviene conservar el aviso de licencia y verificar la licencia del dataset asociado.
- Madurez: 26 descargas y 0 likes; sin benchmarks publicados, no hay evidencia cuantitativa de tasa de éxito en producción.
- Sin soporte de lenguaje, tool calling ni agentes: no debe confundirse con un modelo de propósito general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/escapebirdy/franka_peg_cam0_zero_state_mtdit_baseframe_policy
- Dataset de entrenamiento: https://huggingface.co/datasets/escapebirdy/franka_peg_cam012_baseframe
- LeRobot (repositorio): https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
