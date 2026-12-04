# ethanCSL/robotwin_franka_stack_blocks_two_lerobot_source_10

## Resumen

SmolVLA es un modelo compacto de visión-lenguaje-acción (VLA) desarrollado por Hugging Face y presentado en el paper arXiv:2506.01844. Está disenado para control robótico mediante imitación, combinando percepción visual, comprensión del lenguaje natural y generación de acciones motoras en un único modelo de aproximadamente 450 millones de parámetros. Su propuesta central es alcanzar un rendimiento competitivo frente a modelos VLA mucho mayores con un coste computacional reducido, permitiendo despliegue en hardware de consumo.

Esta ficha concreta corresponde a un fine-tuning específico de `lerobot/smolvla_base` realizado por el usuario ethanCSL sobre un dataset de demostraciones del simulador RoboTwin. La tarea aprendida es apilar dos bloques (uno rojo y otro verde) con un robot Franka Panda de doble brazo, usando tres cámaras (una cenital y dos en las muñecas). El dataset de entrenamiento contiene solo 10 episodios y 2024 fotogramas a 30 FPS, lo que lo convierte en un ejemplo de ajuste fino de bajo coste sobre una política preentrenada.

El modelo es relevante como muestra práctica del flujo de trabajo de LeRobot: grabar demostraciones, ajustar una política VLA preentrenada y desplegarla con `lerobot-rollout`. No obstante, por su naturaleza de política de imitación y el reducido volumen de datos, está pensado para experimentación en simulación o laboratorio, no para producción generalista.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SmolVLA (visión-lenguaje-acción, transformer multimodal con experto de acciones) |
| Parámetros totales | 450.046.176 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (las instrucciones de tarea están en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

SmolVLA es un modelo de visión-lenguaje-acción que combina un codificador visual, un codificador de lenguaje y un cabezal de acciones que genera trayectorias motoras condicionadas por la observación visual y la instrucción textual. El modelo base `lerobot/smolvla_base` se preentrena sobre datos de robótica diversos y después se ajusta por imitación a la tarea concreta. Esta variante se ha afinado sobre el dataset `ethanCSL/robotwin_franka_stack_blocks_two_lerobot_source_10`, que contiene 10 episodios y 2024 fotogramas a 30 FPS del simulador RoboTwin con un Franka Panda de doble brazo.

La configuración de entrenamiento reportada es: 20.000 pasos, batch size de 8, optimizador AdamW, learning rate 1e-4, semilla 1000 y LeRobot 0.6.2. No se especifica en la información disponible el número de tokens de preentrenamiento, la composición del dataset original ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones como decodificación especulativa o atención lineal.

Las entradas del modelo son el estado del robot (vector de 6 dimensiones) y tres imágenes de 3x256x256 píxeles (`cam_high`, `cam_left_wrist`, `cam_right_wrist`). La salida es un vector de acción de 16 dimensiones.

## Capacidades

- Control robótico por imitación: genera acciones de 16 dimensiones para un Franka Panda de doble brazo a partir de observaciones visuales y estado articular.
- Percepción visual multi-cámara: procesa tres flujos de imagen simultáneos (vista cenital y dos muñecas) a 256x256.
- Condicionamiento por instrucción en lenguaje natural: la tarea se especifica mediante texto (por ejemplo, "Relocate red block to the middle and place green block on it.").
- Manipulación bimanual: las demostraciones incluyen movimientos coordinados de ambos brazos para apilar bloques.
- Ejecución en hardware de consumo: el tamaño de 450 M de parámetros permite inferencia en GPU de gama media según la model card.
- Integración con LeRobot: compatible con `lerobot-rollout` para despliegue y `lerobot-train` para reentrenamiento.
- No soporta tool calling, function calling, agentes multi-paso ni generación de texto general; es una política motora, no un modelo de lenguaje conversacional.

## Casos de uso

- Investigación en imitación robótica: sirve como referencia reproducible de un pipeline completo LeRobot (grabación, entrenamiento, despliegue) para estudiar cómo se comporta SmolVLA con datasets pequeños.
- Prototipado de tareas de apilamiento en simulación: el modelo puede ejecutar la tarea de apilar bloques en RoboTwin o en un Franka real calibrado, útil para validar entornos antes de invertir en datasets mayores.
- Evaluación de generalización con pocos datos: con solo 10 episodios, permite analizar el sobreajuste y la varianza de políticas VLA en escenarios de bajo volumen.
- Base para fine-tuning posterior: al derivar de `smolvla_base`, puede reajustarse con nuevos datasets de manipulación bimanual sin partir de cero.
- Docencia y formación en robótica de aprendizaje: ejemplo práctico para enseñar visión-lenguaje-acción, calibración de cámaras y despliegue con LeRobot.
- Benchmark de hardware de consumo: permite medir latencia y throughput de un VLA de 450 M en GPUs asequibles para tareas de control a 30 FPS.
- Pruebas de integración en laboratorio: validación de la cadena de percepción (tres cámaras) y acción (16 dimensiones) antes de escalar a tareas más complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de éxito, tasas de acierto ni comparaciones numéricas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 M de parámetros en precisión FP32 el peso ronda 1,8 GB, y en FP16/BF16 alrededor de 0,9 GB, más overhead de activaciones y tres cámaras.
- GPU recomendadas: no especificadas en la información; por tamaño, una GPU de consumo con al menos 4-8 GB de VRAM debería ser suficiente, aunque no se confirma.
- Cabe en GPU de consumo: la model card afirma que SmolVLA puede desplegarse en hardware de consumo, pero no detalla modelos concretos.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte de política vía `--policy.path`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política motora.
- Latencia y throughput: no disponibles. La frecuencia de control del dataset es de 30 FPS, pero no se reporta latencia real de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolVLA (esta variante) | 450 M | no disponible | VLA para manipulación bimanual | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | VLA base preentrenado | Apache 2.0 | Hugging Face |
| OpenVLA | no disponible en la información | no disponible | VLA generalista | no disponible | no disponible |
| RT-2 | no disponible en la información | no disponible | VLA generalista | no disponible | no disponible |

No se dispone de datos numéricos de rendimiento para establecer una comparación cuantitativa con OpenVLA o RT-2. La comparación se limita a categoría y licencia.

## Limitaciones y advertencias

- Dataset de entrenamiento muy reducido: 10 episodios y 2024 fotogramas, lo que implica alto riesgo de sobreajuste y baja generalización a variaciones de posición, iluminación o textura.
- Especialización estrecha: la política solo se ha entrenado para apilar bloques rojo y verde en el centro de la mesa; no es un modelo generalista.
- Dependencia de calibración: requiere que las cámaras y el robot coincidan con los nombres y la configuración de observación usados en el entrenamiento (`cam_high`, `cam_left_wrist`, `cam_right_wrist`).
- Sin benchmarks publicados: no hay evidencia cuantitativa de tasa de éxito ni de robustez.
- Riesgo de alucinación motora: como política de imitación, puede generar acciones erráticas fuera de la distribución de entrenamiento, con riesgo físico en un robot real.
- Idiomas: las instrucciones de tarea están en inglés; no se documenta soporte multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías y el modelo base puede tener sus propias condiciones que conviene revisar.
- Sin soporte de texto general, tool calling ni agentes: no debe confundirse con un LLM; su salida es un vector de acción, no lenguaje.
- Fecha de creación futura en los metadatos (2026-12-02): conviene verificar la procedencia y vigencia del repositorio antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ethanCSL/robotwin_franka_stack_blocks_two_lerobot_source_10
- Dataset de entrenamiento: https://huggingface.co/datasets/ethanCSL/robotwin_franka_stack_blocks_two_lerobot_source_10
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ethanCSL/robotwin_franka_stack_blocks_two_lerobot_source_10
