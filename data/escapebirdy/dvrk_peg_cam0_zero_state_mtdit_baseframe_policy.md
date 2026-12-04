# escapebirdy/dvrk_peg_cam0_zero_state_mtdit_baseframe_policy

## Resumen

`dvrk_peg_cam0_zero_state_mtdit_baseframe_policy` es una política de robótica (policy) entrenada con LeRobot para una tarea de manipulación con el sistema quirúrgico da Vinci Research Kit (dVRK): el ensartado de una clavija (peg) observado desde la cámara 0, con estado inicial a cero y en el marco de referencia base. No es un modelo de lenguaje: es un controlador neuronal que mapea observaciones (imágenes de cámara y estado del robot) a acciones de control de los brazos.

El modelo lo publica el usuario `escapebirdy` en Hugging Face bajo licencia Apache 2.0, con 220.584.714 parámetros en formato safetensors y un tamaño de repositorio de 0,9 GB. La arquitectura declarada es `multi_task_dit`, una variante de política basada en Diffusion Transformer (DiT) multitarea integrada en el ecosistema LeRobot, y se ha entrenado sobre el dataset `escapebirdy/dvrk_peg_cam012_baseframe`.

Su relevancia es acotada pero concreta: sirve como referencia reproducible para experimentos de imitation learning en cirugía robótica con dVRK, y como ejemplo de política DiT de tamaño medio (220 M de parámetros) que puede evaluarse con el stack estándar de LeRobot (`lerobot-record`). La model card no aporta detalles de arquitectura, datos de entrenamiento ni benchmarks, por lo que gran parte de las especificaciones figuran como no disponibles.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer multitarea (`multi_task_dit`), integrada en LeRobot |
| Parametros totales | 220.584.714 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no aplica; modelo de robótica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 0,9 GB) |

## Arquitectura y entrenamiento

La arquitectura declarada es `multi_task_dit`, es decir, una política de difusión basada en Transformer (DiT) con cabecera multitarea, empaquetada con la librería LeRobot. El nombre del repositorio indica además que la política opera en el marco de referencia base (`baseframe`), con cámara 0 (`cam0`) y con un estado inicial a cero (`zero_state`), lo que sugiere que la observación de estado propioceptivo se inicializa a cero o que el modelo se ha entrenado sin estado previo relevante al inicio del episodio. No se dispone de detalles sobre el número de capas, dimensión de los tokens de acción, mecanismo de atención ni esquema de difusión (DDPM, flow matching, etc.).

El entrenamiento se ha realizado sobre el dataset `escapebirdy/dvrk_peg_cam012_baseframe`, que aparentemente contiene episodios de demostración de la tarea de ensartado de clavija con dVRK grabados desde varias cámaras (cam0, cam1, cam2). No se especifican el número de episodios, el número de tokens o frames de entrenamiento, la composición del dataset, ni si se aplicó algún tipo de refinamiento (RLHF, DPO u otro). La model card es la plantilla por defecto de LeRobot y no incluye información técnica adicional.

## Capacidades

- Control robótico de imitación: genera acciones de control de los brazos del dVRK para la tarea de ensartado de clavija a partir de observaciones visuales y de estado.
- Política multitarea: la etiqueta `multi_task_dit` sugiere que el modelo está diseñado para compartir representación entre varias tareas o configuraciones, aunque la model card no detalla cuáles.
- Operación en marco de referencia base: las acciones se predicen en el sistema de coordenadas base del robot, lo que simplifica la integración con cinemática del dVRK.
- Compatibilidad con LeRobot: puede cargarse con `lerobot-record` y evaluarse con el pipeline estándar de la librería.
- No soporta tool calling, function calling, agentes multi-paso, generación de texto, visión general, audio ni razonamiento simbólico: es una política de control, no un modelo fundacional de propósito general.

## Casos de uso

- Investigación en imitation learning quirúrgico: usar la política como baseline reproducible para la tarea de ensartado de clavija con dVRK y comparar variantes de arquitectura DiT frente a ACT u otras políticas de LeRobot.
- Evaluación de políticas en simulación o laboratorio: cargar el checkpoint con `lerobot-record` y ejecutar episodios de evaluación sobre el robot so100_follower o el dVRK real para medir tasa de éxito en el ensartado.
- Generación de datos sintéticos de demostración: ejecutar la política en bucle para producir trayectorias adicionales que amplíen el dataset `dvrk_peg_cam012_baseframe` y reentrenar con más episodios.
- Estudio de robustez ante variaciones de cámara: al estar entrenada con cámara 0 y marco base, sirve para analizar la degradación de la política al cambiar la cámara o el punto de vista, comparando con la variante cam012.
- Prototipado de pipelines de control en tiempo real: integrar la política en un bucle de control de baja latencia sobre GPU consumer para medir throughput y latencia de inferencia en tareas de manipulación fina.
- Docencia y formación en robótica: ejemplo didáctico de entrenamiento y despliegue de una política DiT con LeRobot, desde la carga del dataset hasta la ejecución en robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito, métricas de error de posición, ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: con 220 M de parámetros en fp32, los pesos ocupan aproximadamente 0,88 GB; en fp16, unos 0,44 GB. A ello hay que sumar activaciones y buffers de imagen, por lo que se estima un consumo total de 2 a 4 GB en fp16, dependiendo del tamaño de las observaciones.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM es suficiente; se recomiendan RTX 3060/4060 o superiores para inferencia en tiempo real. Para entrenamiento, A100, H100 o RTX 4090 aceleran notablemente el proceso.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 8 GB o más (RTX 3060, 4060, 4070, 4090, etc.).
- Opciones de despliegue: LeRobot (`lerobot-record`), PyTorch nativo; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas de robótica.
- Latencia y throughput: no disponibles. Al ser una política DiT con 220 M de parámetros, se espera una latencia por paso de decenas de milisegundos en GPU consumer, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `escapebirdy/dvrk_peg_cam0_zero_state_mtdit_baseframe_policy` | 220,6 M | no aplica | Ensartado de clavija con dVRK (DiT) | Apache 2.0 | Hugging Face |
| Políticas ACT de LeRobot | no disponible | no aplica | Imitation learning general | Apache 2.0 | Hugging Face / LeRobot |
| Políticas Diffusion Policy (Chi et al.) | variable | no aplica | Manipulación robótica | MIT / Apache 2.0 | Repositorios académicos |
| `escapebirdy/dvrk_peg_cam012_baseframe` (variante multitarea) | no disponible | no aplica | Ensartado con tres cámaras | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Model card incompleta: es la plantilla por defecto de LeRobot y no documenta arquitectura, datos de entrenamiento, hiperparámetros ni métricas, lo que dificulta la reproducibilidad.
- Tarea muy específica: entrenada para ensartado de clavija con dVRK, cámara 0 y estado inicial a cero; no es una política generalizable a otras tareas o robots sin reentrenamiento.
- Riesgo de sobreajuste al entorno de entrenamiento: al no documentarse la variabilidad del dataset (iluminación, posiciones iniciales, texturas), la política puede fallar fuera de la distribución de demostraciones.
- Sin datos de sesgos ni de robustez: no se han publicado análisis de fallos, tasas de éxito ni comportamiento ante perturbaciones.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte; el uso en entornos quirúrgicos reales requiere validación independiente y cumplimiento normativo (no es un dispositivo médico).
- Idioma y contexto: no aplica, pero conviene señalar que el modelo no procesa lenguaje ni texto.
- Formato de pesos safetensors: requiere el stack de LeRobot o PyTorch para cargarse; no hay versiones GGUF ni ONNX publicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/escapebirdy/dvrk_peg_cam0_zero_state_mtdit_baseframe_policy
- Dataset de entrenamiento: https://huggingface.co/datasets/escapebirdy/dvrk_peg_cam012_baseframe
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot en GitHub: https://github.com/huggingface/lerobot
