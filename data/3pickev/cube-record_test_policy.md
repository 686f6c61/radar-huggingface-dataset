# 3pickev/cube-record_test_policy

## Resumen

`3pickev/cube-record_test_policy` es una política de aprendizaje por imitación para robótica basada en ACT (Action Chunking with Transformers), publicada en Hugging Face a través de la librería LeRobot de Hugging Face. El modelo predice secuencias cortas de acciones (chunks) en lugar de pasos individuales, una técnica que mejora la estabilidad y la tasa de éxito en tareas de manipulación aprendidas a partir de demostraciones teleoperadas. Está entrenado específicamente para la tarea "Place the red cube into the box" sobre un robot de tipo `so_follower` con una única cámara web.

El modelo tiene 51.668.614 parámetros (aproximadamente 51,7 millones) y consume observaciones compuestas por el estado del robot (vector de 6 dimensiones) y una imagen RGB de 480x640 píxeles, produciendo como salida un vector de acción de 6 dimensiones. Es, por tanto, un modelo pequeño orientado a control robótico en tiempo real, no un modelo de lenguaje.

Su relevancia es limitada: se trata de un artefacto de prueba con solo 4 episodios de entrenamiento, 3.086 fotogramas y 100 pasos de entrenamiento, sin resultados de evaluación publicados. Resulta útil como ejemplo reproducible del flujo de trabajo de LeRobot/ACT, pero no debe considerarse un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decoder de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política de control; ventana de observación definida por el chunk de acciones) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de robótica, no lingüístico) |
| Licencia | No disponible |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT combina un backbone visual (encoder de imágenes) con un transformer encoder-decoder que predice un chunk de acciones futuras a partir de las observaciones actuales. La innovación principal del método es la predicción de chunks de acciones en lugar de acciones individuales, lo que reduce el error de compounding y suaviza el control. El modelo consume `observation.state` (6,) y `observation.images.webcam` (3, 480, 640) y emite `action` (6,).

El entrenamiento se realizó con LeRobot 0.7.2 sobre el dataset `3pickev/cube-record_test`, compuesto por 4 episodios, 3.086 fotogramas a 30 FPS y la tarea "Place the red cube into the box". La configuración fue de 100 pasos de entrenamiento, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documenta el uso de RLHF, DPO ni datos adicionales. El volumen de datos y de pasos es extremadamente reducido, lo que sugiere un modelo de prueba más que un sistema entrenado para robustez.

## Capacidades

- Control robótico por imitación: genera comandos de acción de 6 dimensiones para un robot `so_follower`.
- Percepción visual monocular: procesa imágenes de una cámara web a 480x640.
- Predicción de chunks de acciones para control suave y estable.
- Ejecución de una única tarea concreta: "Place the red cube into the box".
- Integración con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Reproducción de un pipeline de imitation learning: sirve como ejemplo didáctico para entrenar y desplegar una política ACT con LeRobot sobre un robot SO-100/SO-101.
- Prueba de integración de hardware: permite validar la cadena cámara-robot-control antes de entrenar políticas reales.
- Benchmark de referencia interna: útil como línea base mínima para comparar con políticas mejor entrenadas en la misma tarea.
- Docencia y talleres: ilustra el flujo completo grabación de dataset, entrenamiento y rollout en robótica de bajo coste.
- Depuración de configuración de cámaras y calibración: al tener una sola cámara y una tarea simple, aísla problemas de setup.
- Prototipado rápido de tareas de pick-and-place: punto de partida para escalar a datasets mayores con la misma receta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con ~51,7 M de parámetros, el modelo cabe holgadamente en cualquier GPU consumer (menos de 1 GB en fp32, del orden de 100-200 MB en fp16).
- GPU recomendadas: cualquier GPU con CUDA, incluidas RTX 3060, RTX 4090, A100 o H100; también es viable en CPU para inferencia.
- Cabe en GPU consumer: sí, en cualquier GPU moderna e incluso en sistemas embebidos con suficiente memoria.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- Latencia y throughput: no disponibles. El control opera a 30 FPS según el dataset, pero no se publican métricas de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto/datos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 3pickev/cube-record_test_policy (ACT) | 51,7 M | Pick-and-place cubo rojo | 4 episodios, 3.086 frames | No disponible | Hugging Face |
| Políticas ACT de referencia en LeRobot | ~50 M (típico) | Manipulación genérica | Datasets mayores (cientos de episodios) | Apache-2.0 (LeRobot) | Hugging Face |
| Políticas Diffusion Policy | Variable (decenas de M) | Manipulación | Datasets variables | Según implementación | Hugging Face / repos |

La comparación cuantitativa de rendimiento no está disponible porque este modelo no publica evaluación. Frente a políticas ACT de referencia, la principal diferencia es el volumen de datos (4 episodios frente a cientos) y la ausencia de métricas de éxito.

## Limitaciones y advertencias

- Entrenado con solo 4 episodios y 100 pasos: altísima probabilidad de sobreajuste y baja generalización.
- Sin resultados de evaluación: no hay evidencia de tasa de éxito en el mundo real.
- Específico de una única tarea y un único robot (`so_follower`) con una cámara web concreta.
- Sensible a cambios de iluminación, posición de objetos, calibración de cámara y port del robot.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- No es un modelo de lenguaje: no soporta texto, razonamiento ni instrucciones en lenguaje natural más allá de la etiqueta de tarea.
- Riesgo de comportamiento errático fuera de la distribución de entrenamiento.
- Adecuado solo para pruebas, docencia o prototipado, no para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/3pickev/cube-record_test_policy
- Dataset: https://huggingface.co/datasets/3pickev/cube-record_test
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=3pickev/cube-record_test
