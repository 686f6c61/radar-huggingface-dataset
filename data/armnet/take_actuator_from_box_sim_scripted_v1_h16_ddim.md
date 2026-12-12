# armnet/take_actuator_from_box_sim_scripted_v1_h16_ddim

## Resumen

Take an actuator out of its box es una política de imitación (Diffusion Policy) entrenada con la librería LeRobot sobre 50 demostraciones scriptadas generadas en simulación MuJoCo. El modelo resuelve una tarea concreta de manipulación bimanual: el brazo derecho extrae un actuador de su caja y lo coloca en vertical sobre una alfombrilla, mientras el brazo izquierdo permanece plegado y fijado en su posición inicial. Lo publica el usuario `armnet` como parte de una familia de experimentos de robótica simulada.

La arquitectura es una política de difusión con horizonte de predicción de 16 pasos y muestreo DDIM de 10 pasos en inferencia, apoyada en tres codificadores visuales ResNet-18 independientes (vista superior, muñeca izquierda, muñeca derecha) inicializados con pesos de ImageNet. El modelo tiene 102.529.330 parámetros y se distribuye en safetensors (0,4 GB), sin estado de optimizador.

Es relevante como referencia técnica para quien trabaja en imitation learning con LeRobot: documenta con precisión la interfaz de observación/acción (14 dimensiones, 20 Hz, acciones absolutas), el pipeline de preprocesado y el protocolo de replanificación, lo que facilita reproducir la evaluación en simulación. No hay datos de rendimiento en hardware real ni benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (LeRobot), con codificadores ResNet-18 separados por vista |
| Parametros totales | 102.529.330 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (horizonte de difusión de 16 pasos; dos observaciones consecutivas como entrada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo de robótica, sin interfaz de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de una Diffusion Policy para control robótico: un modelo generativo que produce secuencias de acciones condicionadas por observaciones visuales y de estado. La entrada combina dos observaciones consecutivas a 20 Hz con tres flujos RGB (`observation.images.top`, `observation.images.left_wrist`, `observation.images.right_wrist`), cada uno procesado por su propio ResNet-18 inicializado desde ImageNet. El vector `observation.state` y la salida `action` tienen 14 valores: seis posiciones articulares por brazo normalizadas de −100 a 100, más una apertura de pinza de 0 a 100 por brazo, con el brazo izquierdo primero. Las acciones son comandos absolutos, no incrementales.

El entrenamiento se realizó con LeRobot 0.5.1, batch size 32, semilla 1000 y precisión mixta, sobre 50 demostraciones scriptadas en MuJoCo, sin demostraciones de robot real ni refuerzo. Se usaron 100 pasos de difusión en entrenamiento y 10 pasos DDIM en inferencia, con aumento de datos de imagen. Las imágenes de entrenamiento son una copia H.264 all-intra a 320 × 180 de los vídeos originales de 1280 × 720, preservando la temporización de fotogramas. El checkpoint publicado es el paso 6.000, seleccionado por número de pasos antes de evaluar, y el repositorio contiene solo el checkpoint de inferencia y su configuración.

## Capacidades

- Manipulación robótica bimanual en simulación: extracción de un actuador de una caja y colocación vertical sobre una alfombrilla.
- Generación de trayectorias de acción absolutas de 14 dimensiones a partir de observaciones visuales multi-cámara y estado articular.
- Predicción de horizonte de 16 pasos con replanificación cada 0,4 s (ejecuta ocho comandos por ciclo).
- Condicionamiento multimodal: tres vistas RGB más estado propioceptivo.
- No soporta tool calling, function calling ni razonamiento multi-paso simbólico.
- No dispone de capacidades multilingües, visión general, audio ni modo de razonamiento textual.

## Casos de uso

- Investigación en imitation learning: servir como línea base reproducible de Diffusion Policy en LeRobot para comparar variantes de horizonte, pasos DDIM o codificadores visuales sobre la misma tarea.
- Evaluación de pipelines de simulación MuJoCo: validar el bucle completo de observación a 20 Hz, preprocesado, inferencia y postprocesado con acciones absolutas antes de escalar a otras tareas.
- Estudio de selección de checkpoints: analizar el efecto de elegir el paso 6.000 por conteo frente a criterios basados en éxito de la tarea, dado que el autor no evaluó antes de seleccionar.
- Pruebas de robustez ante variaciones de layout: el modelo solo vio cajas con centro en y ≤ −0,290 m, por lo que sirve para medir degradación al desplazar el objeto fuera de esa región.
- Referencia de ingeniería para despliegue con LeRobot: el repositorio documenta claves de observación, normalización y reinicio de política entre episodios, útil para integrar el modelo en un runner de evaluación propio.
- Docencia y divulgación: ejemplo compacto (0,4 GB, 102,5 M de parámetros) de política de difusión con múltiples cámaras para explicar el flujo completo de entrenamiento y despliegue en robótica simulada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error de posición ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 0,4 GB en safetensors; en FP32 la inferencia requiere aproximadamente 0,5-1 GB, más el coste de los tres ResNet-18 y de los búferes de imagen (320 × 180 por vista). En la práctica, menos de 4 GB de VRAM para inferencia.
- GPU recomendadas: cualquier GPU con al menos 4 GB, incluidas RTX 3060, RTX 4060, RTX 4090; para entrenamiento o evaluación por lotes conviene A100 o H100.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 4 GB o más.
- Opciones de despliegue: LeRobot 0.5.1 (librería nativa del modelo); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles. El protocolo exige replanificar cada 0,4 s ejecutando ocho comandos, lo que fija un requisito de inferencia por debajo de ese intervalo, pero no se publican medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| armnet/take_actuator_from_box_sim_scripted_v1_h16_ddim | 102.529.330 | Horizonte 16, DDIM 10 pasos | Manipulación bimanual simulada | no disponible | Hugging Face |
| Otras Diffusion Policy de LeRobot | no disponible | Configurable | Manipulación genérica | Apache-2.0 en el framework | Hugging Face / GitHub |
| Políticas ACT de LeRobot | no disponible | Chunking de acciones | Manipulación genérica | Apache-2.0 en el framework | Hugging Face / GitHub |

No se dispone de datos de rendimiento de alternativas en esta misma tarea, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Entrenado exclusivamente con diseños de caja en el lado derecho y con un único movimiento scriptado por layout; no generaliza a otras posiciones u orientaciones.
- El centro de la caja se restringió a y ≤ −0,290 m en el marco de simulación, lo que limita la validez fuera de esa región.
- Solo se usaron demostraciones exitosas; no hay aprendizaje por refuerzo ni corrección de errores.
- El rendimiento en hardware real no está establecido: el modelo está pensado para investigación en simulación.
- El brazo izquierdo se mantiene fijado en su objetivo inicial durante la evaluación, de modo que el modelo no aprende coordinación bimanual real.
- Riesgo de sobreajuste a las 50 demostraciones y a la apariencia concreta de las cámaras de entrenamiento (resolución 320 × 180, H.264).
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- No se publican métricas de éxito ni análisis de fallos, lo que dificulta estimar fiabilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/armnet/take_actuator_from_box_sim_scripted_v1_h16_ddim
- Dataset de entrenamiento: https://huggingface.co/datasets/armnet/take_actuator_from_box_sim_scripted_v1/tree/fc37b2bf3002611937472e742409760461d57974
- LeRobot (librería): https://github.com/huggingface/lerobot
- Diffusion Policy (paper original): no disponible en la información proporcionada
- Demo o blog del autor: no disponible
