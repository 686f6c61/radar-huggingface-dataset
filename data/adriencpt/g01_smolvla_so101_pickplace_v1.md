# AdrienCpt/g01_smolvla_so101_pickplace_v1

## Resumen

SmolVLA es un modelo compacto de visión-lenguaje-acción (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, diseñado para controlar robots manipuladores a partir de observaciones visuales y del estado de las articulaciones. La ficha que nos ocupa, `AdrienCpt/g01_smolvla_so101_pickplace_v1`, es un fine-tuning del checkpoint base `lerobot/smolvla_base` sobre un dataset concreto de 20 episodios de la tarea "coger un vaso y colocarlo sobre el círculo de una funda de teléfono", ejecutada con un robot SO-101 (tipo `so_follower`).

El modelo resuelve un problema muy específico: la política de imitación para una tarea de pick-and-place sobre un único robot y un único entorno. No es un modelo de propósito general, sino una política entrenada con aprendizaje por imitación que consume dos cámaras (muñeca y frontal), el estado de 6 articulaciones y produce comandos de acción de 6 dimensiones. Su relevancia radica en que demuestra el flujo completo de LeRobot: grabar datos, entrenar una política VLA compacta y desplegarla en hardware de consumo.

Con 450 millones de parámetros y un repositorio de 1,8 GB, el modelo está pensado para ejecutarse en GPUs de consumo, lo que lo hace accesible para laboratorios y aficionados que trabajan con el brazo SO-101. La licencia Apache 2.0 permite uso comercial y modificación sin restricciones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) compacta, basada en SmolVLA |
| Parámetros totales | 450.046.176 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo de robótica, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | lerobot/smolvla_base |
| Tipo de robot | so_follower (SO-101) |
| Cámaras | wrist, front (3 canales visuales de 256x256) |
| Entrada de estado | observation.state, shape (6,) |
| Salida de acción | action, shape (6,) |
| Dataset de entrenamiento | nchph/so101_pickplace_v1 |
| Tamaño del repositorio | 1,8 GB |

## Arquitectura y entrenamiento

SmolVLA es una arquitectura de visión-lenguaje-acción que combina un codificador visual, un codificador de lenguaje y un cabezal de acciones, todo ello en un tamaño compacto (450 M de parámetros) para permitir inferencia en hardware de consumo. La política consume tres flujos visuales de 256x256 píxeles (dos cámaras físicas más una tercera entrada visual declarada en la model card) junto con un vector de estado de 6 dimensiones, y emite un vector de acción de 6 dimensiones por paso de tiempo.

El entrenamiento de este checkpoint concreto se realizó mediante fine-tuning del modelo base `lerobot/smolvla_base` sobre el dataset `nchph/so101_pickplace_v1`, compuesto por 20 episodios y 13.300 fotogramas a 30 FPS, con una única tarea: "Pick the cup and place it on the circle of the phone case". La configuración de entrenamiento reportada es de 32.000 pasos, batch size 4, optimizador AdamW, learning rate 1e-4, semilla 1000 y LeRobot 0.7.0. No se especifica el número total de tokens de entrenamiento ni si hubo etapas de RLHF o DPO; al tratarse de aprendizaje por imitación sobre demostraciones, el paradigma es de behavioral cloning, no de ajuste por preferencias.

## Capacidades

- Control robótico de manipulación: genera comandos de acción de 6 dimensiones para un brazo SO-101 a partir de observaciones visuales y de estado articular.
- Percepción visual multi-cámara: procesa entradas de cámara de muñeca y frontal (más una tercera entrada visual declarada) a 256x256.
- Ejecución de una tarea de pick-and-place concreta: coger un vaso y colocarlo sobre el círculo de una funda de teléfono.
- Aprendizaje por imitación: la política se ha entrenado sobre demostraciones humanas teleoperadas, no sobre refuerzo.
- Despliegue en hardware de consumo: el tamaño compacto permite ejecutarlo en GPUs no empresariales.
- Integración con el ecosistema LeRobot: comandos `lerobot-rollout` y `lerobot-train` para ejecución y reentrenamiento.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingües en el sentido de los LLM; es un modelo de robótica, no un modelo de lenguaje conversacional.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo ejecuta la tarea de coger un vaso y depositarlo sobre una diana visual, útil como banco de pruebas para validar el pipeline completo de LeRobot antes de escalar a tareas más complejas.
- Prototipado rápido de políticas de imitación: con solo 20 episodios y 13.300 fotogramas, sirve como ejemplo de cuántos datos hacen falta para una tarea sencilla y como plantilla para grabar y entrenar políticas propias.
- Docencia y formación en robótica: al ejecutarse en GPUs de consumo y con licencia Apache 2.0, es adecuado para cursos que enseñan VLA, aprendizaje por imitación y despliegue en robots de bajo coste como el SO-101.
- Validación de hardware SO-101: permite comprobar la calibración de cámaras, articulaciones y puerto del robot usando una política ya entrenada antes de invertir tiempo en grabar datos propios.
- Base para fine-tuning en tareas similares: al partir de `lerobot/smolvla_base`, se puede reentrenar con `lerobot-train` sobre un dataset propio de pick-and-place y comparar la curva de aprendizaje con este checkpoint.
- Investigación en generalización de políticas: sirve como referencia de política sobreajustada a un entorno concreto para estudiar degradación ante cambios de iluminación, posición de objetos o distractores.
- Demostraciones reproducibles: la model card incluye el comando exacto de `lerobot-rollout` con la tarea en lenguaje natural, lo que facilita replicar el experimento en otro robot del mismo tipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No se reportan tasas de éxito, número de ensayos ni condiciones de evaluación en robot real.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 M de parámetros en safetensors (fp32) el peso ronda 1,8 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo con 8 GB o más.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; el comando de entrenamiento de la model card usa `--policy.device=cuda`. Para entrenamiento se recomienda al menos una RTX 3090/4090 o superior; para inferencia basta una GPU de gama media.
- Cabe en GPU de consumo: sí, por tamaño de parámetros y de repositorio.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia, `lerobot-train` para entrenamiento). No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles. La model card no reporta frecuencia de inferencia ni latencia por paso; el dataset se grabó a 30 FPS, pero no se confirma que la política opere a esa tasa.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AdrienCpt/g01_smolvla_so101_pickplace_v1 | 450 M | VLA (fine-tuning) | Pick-and-place SO-101 | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible en la información | VLA (base) | Política general base para fine-tuning | no disponible en la información | Hugging Face |
| Políticas ACT / Diffusion Policy en LeRobot | no disponible en la información | Políticas de imitación | Manipulación diversa | no disponible en la información | LeRobot |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada; la comparación se limita a categoría, licencia y disponibilidad.

## Limitaciones y advertencias

- Sobreajuste al entorno de entrenamiento: entrenado con solo 20 episodios y una única tarea, es probable que falle ante cambios de iluminación, posición de objetos, fondo o tipo de vaso no vistos durante la grabación.
- Sin evaluación publicada: no hay tasa de éxito reportada, por lo que no se puede afirmar su fiabilidad en producción.
- Dependencia del hardware exacto: la política espera un robot `so_follower` y cámaras con nombres y calibración concretos; un robot distinto o cámaras mal calibradas degradarán el comportamiento.
- Sin capacidades de lenguaje general: no es un LLM; no admite tool calling, agentes ni conversación multi-turno.
- Idiomas: no aplica; la única entrada textual es la descripción de la tarea en el comando de rollout.
- Riesgo de alucinación en el sentido de acciones erráticas: como toda política de imitación, puede generar comandos fuera de distribución si el estado observado se aleja del dataset.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; el despliegue en producción es responsabilidad del integrador.
- Fecha de creación y actualización del repositorio (diciembre de 2026) posteriores a la publicación del paper de SmolVLA; conviene verificar la versión de LeRobot (0.7.0) para reproducir el entrenamiento.
- Sin variantes cuantizadas publicadas: no hay GGUF ni otros formatos que faciliten despliegue en CPU o GPUs muy limitadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AdrienCpt/g01_smolvla_so101_pickplace_v1
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/nchph/so101_pickplace_v1
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=nchph/so101_pickplace_v1
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
