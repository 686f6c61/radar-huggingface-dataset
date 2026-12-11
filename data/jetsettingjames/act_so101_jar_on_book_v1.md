# JetsettingJames/act_so101_jar_on_book_v1

## Resumen

ACT (Action Chunking Transformer) es una política de imitación entrenada para controlar un brazo robótico seguidor SO-101 en una tarea de manipulación concreta: coger un tarro de tapa verde y colocarlo sobre un libro naranja. El modelo lo publica el usuario JetsettingJames en Hugging Face bajo la librería LeRobot 0.6.1, y se apoya en el dataset de demostraciones teleoperadas `so101_box_to_book_1_20261109_215225`. No es un modelo de lenguaje: es un policy de robótica que mapea observaciones visuales y de articulaciones a comandos motores.

La arquitectura es la del ACT original de Tony Z. Zhao et al. (2023), un transformer con encoder visual y decoder que predice chunks de acciones de longitud 100. El modelo tiene 51,67 millones de parámetros y un tamaño de repositorio de 0,2 GB en formato safetensors, lo que lo hace muy ligero para inferencia en hardware modesto.

Es relevante ahora porque ejemplifica el flujo de trabajo actual de robótica de imitación con LeRobot: pocos datos (50 episodios, 20.364 frames), una sola cámara, entrenamiento corto (25.000 pasos) y despliegue directo con `ACTPolicy.from_pretrained`. Su estado es experimental: el propio autor indica que no se ha probado en el brazo real y que no hay tasa de éxito medida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observacion de un frame + chunk de 100 acciones) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un transformer encoder-decoder diseñado para imitación visomotora. El encoder procesa la imagen frontal (640x480) y las 6 posiciones articulares del SO-101; el decoder genera un chunk de 100 acciones (6 objetivos de articulación) de una sola pasada, lo que reduce el error de acumulación típico de políticas que predicen paso a paso. El modelo se entrenó con 50 episodios teleoperados, 20.364 frames a 30 fps, una única cámara frontal, durante 25.000 pasos con batch 8 y semilla 1000, usando LeRobot 0.6.1.

No se documenta el uso de RLHF, DPO ni refuerzo; es imitación supervisada pura sobre demostraciones. El autor advierte que la cadena de tarea del dataset menciona "small box" aunque el objeto real es el tarro, y que ACT ignora el texto de la tarea, por lo que esa inconsistencia no afecta al entrenamiento. No hay innovaciones adicionales declaradas más allá del chunking de acciones propio de ACT.

## Capacidades

- Control visomotor de un brazo SO-101: predice 6 objetivos articulares a partir de imagen frontal y 6 posiciones actuales.
- Ejecución de una tarea de pick-and-place concreta: coger un tarro de tapa verde y depositarlo sobre un libro naranja.
- Predicción en chunks de 100 acciones, lo que permite ejecutar secuencias sin replanificar en cada frame.
- Integración nativa con LeRobot: carga mediante `ACTPolicy.from_pretrained` y uso de pre/post-procesadores guardados.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento textual ni capacidades multilingües.
- No tiene visión general: la cámara está fijada a una pose concreta y el modelo no generaliza a otras vistas.

## Casos de uso

- Reproducción de una tarea de pick-and-place en laboratorio: usar el modelo como baseline para comparar variantes de ACT o de recogida de datos en el mismo montaje SO-101.
- Docencia y formación en robótica de imitación: sirve como ejemplo mínimo (51,7 M de parámetros, 0,2 GB) para enseñar el pipeline completo de LeRobot desde teleoperación hasta despliegue.
- Prueba de infraestructura de despliegue: validar `lerobot-rollout`, pre/post-procesadores y latencia de inferencia en un brazo real antes de escalar a tareas más complejas.
- Generación de datos sintéticos de evaluación: ejecutar la política en simulación o en el brazo para medir tasas de éxito y alimentar futuros entrenamientos.
- Punto de partida para fine-tuning: reentrenar con más episodios o nuevas posiciones del tarro y del libro para ampliar la generalización.
- Prototipado de automatización de laboratorio: como paso intermedio hacia tareas de manipulación de objetos pequeños con un brazo de bajo coste.
- Comparación de políticas: servir de referencia frente a Diffusion Policy u otras alternativas en el mismo dataset de 50 episodios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que el modelo está entrenado pero no probado en el brazo real y que no existe tasa de éxito.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 dado el tamaño de 51,7 M de parámetros (≈207 MB de pesos); en la práctica dominan la imagen de entrada y los buffers de LeRobot.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también cabe en CPU para pruebas lentas.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: LeRobot (`ACTPolicy.from_pretrained` + `lerobot-rollout`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles; dependen del hardware y del bucle de control del SO-101 a 30 fps.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_so101_jar_on_book_v1 | 51,7 M | chunk de 100 acciones | Pick-and-place SO-101 | Apache 2.0 | Hugging Face (LeRobot) |
| ACT original (Zhao et al.) | no disponible | chunk configurable | Manipulación ALOHA | MIT (código) | Repo público |
| Diffusion Policy (Chi et al.) | no disponible | horizonte configurable | Manipulación visomotora | MIT (código) | Repo público |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Una sola escena, una sola pose de cámara, un solo tarro y una sola posición del libro: no generaliza fuera de ese montaje.
- Solo 50 demostraciones, conjunto pequeño que limita la robustez frente a variaciones de iluminación, posición o textura.
- Estado experimental: no probado en el brazo real y sin tasa de éxito publicada; no apto para producción sin validación previa.
- La cadena de tarea del dataset dice "small box" aunque el objeto es el tarro; ACT ignora el texto, pero puede confundir a quien reutilice el dataset.
- Riesgo de sobreajuste a la política de teleoperación y a la cámara concreta; cambios de calibración del SO-101 pueden degradar el comportamiento.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de validación real hace desaconsejable su despliegue sin evaluación propia.
- No es un modelo de lenguaje: no tiene sesgos lingüísticos ni riesgo de alucinación textual, pero sí puede ejecutar acciones erróneas o inseguras en el brazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JetsettingJames/act_so101_jar_on_book_v1
- Dataset de entrenamiento: https://huggingface.co/datasets/JetsettingJames/so101_box_to_book_1_20261109_215225
- LeRobot (framework): https://github.com/huggingface/lerobot
- Paper original de ACT: https://arxiv.org/abs/2304.13705
- Paper de Diffusion Policy (alternativa): https://arxiv.org/abs/2303.04137
