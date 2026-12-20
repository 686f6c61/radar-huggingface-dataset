# MakinoKF/rebot_push_pick_nut_dataset_20261220_095818_wrist_cam_groot-n1.7-policy-v1

## Resumen

Esta ficha describe una política robótica de imitación entrenada con LeRobot sobre la arquitectura GR00T N1.7 de NVIDIA y publicada por el usuario MakinoKF en Hugging Face. El modelo consume el estado proprioceptivo del robot (vector de 7 dimensiones) y una imagen de cámara de muñeca de 480x640 píxeles, y predice una acción de 7 dimensiones, formando un bucle de control visual-motor para una tarea concreta: empujar y recoger una tuerca ("push and pick the nut.").

La política está especializada en un único robot, el `rebot_b601_follower`, y en un único dataset de 130 episodios y 107.431 fotogramas grabados a 30 FPS. No es un modelo de propósito general, sino un artefacto de aprendizaje por imitación derivado de un modelo fundacional de robótica: el backbone y el transformador de acciones provienen de GR00T N1.7, que combina un modelo de visión-lenguaje Cosmos-Reason2/Qwen3-VL con un transformador de acciones entrenado por flow matching.

El interés de esta publicación es doble: por un lado, documenta un flujo de trabajo reproducible de extremo a extremo con LeRobot 0.6.0 (grabación, entrenamiento y despliegue con `lerobot-rollout`); por otro, sirve como ejemplo de cómo un modelo fundacional de robótica de miles de millones de parámetros se adapta mediante ajuste fino a una tarea de manipulación concreta. El repositorio ocupa 12,6 GB y los metadatos del Hub declaran 3.144.016.000 parámetros en los pesos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GR00T N1.7: backbone visión-lenguaje Cosmos-Reason2/Qwen3-VL + transformador de acciones con flow matching |
| Parámetros totales | 3.144.016.000 (según metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (el modelo no es de texto; la tarea se especifica con la cadena "push and pick the nut.") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |

Datos adicionales del repositorio:

| Parámetro | Valor |
|---|---|
| Tipo de robot | `rebot_b601_follower` |
| Cámaras | `right` (una cámara, 480x640, 3 canales) |
| Entrada `observation.state` | vector de 7 dimensiones |
| Entrada `observation.images.right` | tensor (3, 480, 640) |
| Salida `action` | vector de 7 dimensiones |
| Tamaño del repositorio | 12,6 GB |
| Librería | lerobot 0.6.0 |
| Pipeline | robotics |
| Fecha de creación | 2026-12-20 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GR00T N1.7 de NVIDIA, un modelo fundacional de robótica de tipo visión-lenguaje-acción (VLA). El backbone es Cosmos-Reason2/Qwen3-VL, que procesa las observaciones visuales y la instrucción en lenguaje natural; sobre él se sitúa un transformador de acciones que predice las acciones mediante flow matching, condicionado por visión, lenguaje y propriocepción. La salida es un vector de acción de 7 dimensiones, coherente con un brazo manipulador de 7 grados de libertad.

El ajuste fino se realizó con LeRobot 0.6.0 sobre el dataset `MakinoKF/rebot_push_pick_nut_dataset_20261220_095818`, compuesto por 130 episodios y 107.431 fotogramas a 30 FPS, con la tarea "push and pick the nut.". La configuración de entrenamiento documentada es: 220.000 pasos, tamaño de lote 1, optimizador AdamW, tasa de aprendizaje 0,0001 y semilla 42. No se documenta el número de tokens de entrenamiento, la composición del dataset más allá del recuento de episodios y fotogramas, ni si hubo etapas de RLHF o DPO; en un flujo de imitación como este, el entrenamiento es supervisado sobre demostraciones.

## Capacidades

- Control visual-motor de un brazo manipulador de 7 grados de libertad a partir de una única cámara de muñeca y del estado proprioceptivo.
- Ejecución de la tarea de manipulación "push and pick the nut." mediante imitación de demostraciones.
- Condicionamiento por instrucción en lenguaje natural: la tarea se pasa como cadena de texto (`--task="push and pick the nut."`).
- Política reactiva a 30 FPS, coherente con la frecuencia de grabación del dataset.
- Integración nativa con el ecosistema LeRobot: comandos `lerobot-rollout` para despliegue y `lerobot-train` para reentrenamiento.
- No se documentan capacidades de tool calling, razonamiento multi-paso, diálogo multi-turno, visión general, audio ni modo de pensamiento; el modelo es una política de acción, no un asistente conversacional.

## Casos de uso

- Automatización de una celda de manipulación con el robot `rebot_b601_follower`: la política se despliega con `lerobot-rollout --strategy.type=base` y ejecuta el ciclo empujar-y-recoger sobre la tuerca durante el tiempo indicado en `--duration`, sin necesidad de programar trayectorias explícitas.
- Punto de partida para reentrenar con datos propios: el comando `lerobot-train --policy.type=groot` permite ajustar el modelo sobre un dataset nuevo, reutilizando el backbone GR00T N1.7 ya adaptado a manipulación.
- Investigación en aprendizaje por imitación: el repositorio documenta de forma completa el dataset (130 episodios, 107.431 fotogramas), la configuración de entrenamiento y la versión de LeRobot, lo que facilita reproducir y comparar experimentos.
- Evaluación de modelos fundacionales de robótica en tareas de precisión: empujar y recoger un objeto pequeño es una tarea sensible a la coordinación fina, útil para medir la calidad de la política en condiciones controladas.
- Integración en pipelines de robótica con LeRobot: la política se carga como `policy.path` en los scripts de la librería, por lo que puede insertarse en flujos existentes de grabación, entrenamiento y despliegue.
- Docencia y formación en robótica de imitación: el flujo completo (instalación, calibración de hardware, grabación, entrenamiento y rollout) está enlazado en la model card y sirve como ejemplo didáctico de extremo a extremo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una sección de evaluación con la nota explícita de que todavía no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 12,6 GB y los pesos declarados son 3.144.016.000 parámetros; en precisión de 16 bits los pesos ocuparían aproximadamente 6,3 GB, pero no se documenta el consumo real de memoria en ejecución.
- GPU recomendadas: no disponible. El entrenamiento de referencia usa `--policy.device=cuda`, sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: no disponible; no se indica si la política cabe en tarjetas como RTX 4090.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con el robot `rebot_b601_follower` y una cámara OpenCV a 640x480 y 30 FPS. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles; la política está pensada para operar a 30 FPS, en línea con la frecuencia del dataset, pero no se publican mediciones de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta política (GR00T N1.7 ajustada, `rebot_b601_follower`) | 3.144.016.000 | no disponible | sin resultados de evaluación publicados | Apache 2.0 | Hugging Face, librería LeRobot |
| GR00T N1.7 base (NVIDIA) | no disponible en la información | no disponible | no disponible | no disponible en la información | GitHub de NVIDIA Isaac-GR00T |
| Otras políticas LeRobot (p. ej. ACT, Diffusion Policy) | no disponible | no disponible | no disponible | no disponible | Hugging Face, librería LeRobot |

La comparación se limita a señalar que esta política es una especialización de GR00T N1.7 sobre un robot y una tarea concretos; no se dispone de datos de rendimiento ni de especificaciones detalladas de las alternativas en la información proporcionada.

## Limitaciones y advertencias

- La política está entrenada para un único robot (`rebot_b601_follower`), una única cámara (`right`) y una única tarea ("push and pick the nut."); no se espera generalización a otros robots, cámaras, objetos o instrucciones.
- No hay resultados de evaluación publicados, por lo que no existe evidencia cuantitativa de tasa de éxito en el mundo real.
- El dataset de entrenamiento es pequeño (130 episodios), lo que aumenta el riesgo de sobreajuste a posiciones, iluminación y condiciones de la escena de grabación.
- No se documentan sesgos ni comportamientos de alucinación en el sentido de modelos de lenguaje; el riesgo relevante es la ejecución de acciones incorrectas o inseguras sobre el robot.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base GR00T N1.7 y sus dependencias (Cosmos-Reason2/Qwen3-VL) tienen sus propias condiciones que deben verificarse antes de un despliegue comercial.
- Los nombres de cámara y las claves de observación deben coincidir exactamente con los del entrenamiento (`observation.images.right`, `observation.state`); un desajuste provoca fallos de ejecución.
- El repositorio tiene 0 descargas y 0 likes y fue creado en 2026-12-20; es un artefacto reciente y sin validación comunitaria.
- No se documentan requisitos de memoria ni latencia, lo que dificulta planificar el despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MakinoKF/rebot_push_pick_nut_dataset_20261220_095818_wrist_cam_groot-n1.7-policy-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/MakinoKF/rebot_push_pick_nut_dataset_20261220_095818
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=MakinoKF/rebot_push_pick_nut_dataset_20261220_095818
- Repositorio GR00T de NVIDIA: https://github.com/NVIDIA/Isaac-GR00T
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de GR00T en LeRobot: https://huggingface.co/docs/lerobot/main/en/groot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento de políticas: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
