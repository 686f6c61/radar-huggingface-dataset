# cxy147/s1-act-purple-cube-60k

## Resumen

`cxy147/s1-act-purple-cube-60k` es una política de robótica basada en ACT (Action Chunking with Transformers) entrenada para la tarea de recoger y colocar un cubo morado (pick & place) con el brazo robótico Theseus S1. Lo publica el usuario cxy147 en Hugging Face dentro del ecosistema LeRobot, la librería de robótica de código abierto impulsada por Hugging Face, y se distribuye como checkpoint de pesos en formato safetensors listo para ser cargado con la librería `lerobot`.

El modelo tiene unos 51,67 millones de parámetros y se entrenó durante 60.000 pasos con un dataset de 50 episodios teleoperados (27.101 frames) grabados con dos cámaras RGB a 640x480 y 30 fps. No es un modelo de lenguaje: es un modelo de imitación (behavior cloning) que mapea observaciones visuales y el estado del robot a una secuencia de acciones de 7 grados de libertad (6 del brazo más 1 del gripper).

Su relevancia es acotada pero clara: sirve como ejemplo reproducible de un pipeline completo de entrenamiento y despliegue de políticas ACT con LeRobot sobre un robot concreto (Theseus S1), y como punto de partida para quien quiera replicar o adaptar la tarea pick & place en hardware similar. Al ser un checkpoint de tarea única y con cero descargas y likes en el momento de la consulta, debe tratarse como un artefacto experimental más que como un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parámetros totales | 51.670.663 (~52 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica en el sentido de LLM; ventana de observación definida por la configuración ACT (chunk de acciones) |
| Tipos de cuantización | No disponible (checkpoint safetensors en precisión de entrenamiento) |
| Idiomas soportados | No aplica (modelo de robótica, no lingüístico) |
| Licencia | No disponible |
| Formato de pesos | safetensors (repo de 0,2 GB) |
| Librería | lerobot |
| Pipeline | robotics |
| Robot objetivo | Theseus S1 (V2, brazo 6-DoF + gripper 1-DoF) |
| Cámaras | Dual RGB: `cam_1` (muñeca) y `cam_2` (global), 640x480 @ 30 fps |
| Dataset de entrenamiento | 50 episodios teleoperados, 27.101 frames, LeRobot v3.0 |
| Entrenamiento | 60.000 pasos, batch_size=16, RTX 4080 SUPER, loss final 0,054 |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es una arquitectura de imitación diseñada para manipulación robótica que combina un backbone de visión (codificador tipo ResNet/ViT según configuración) con un transformer que predice un "chunk" de acciones futuras en lugar de una sola acción. Esto reduce el problema de acumulación de errores típico del behavior cloning paso a paso y produce movimientos más suaves y estables. La entrada son las dos imágenes RGB (muñeca y global) más el estado del robot (7-DoF), y la salida es una secuencia de acciones de 7-DoF.

El entrenamiento se realizó con 50 episodios teleoperados (27.101 frames) grabados en formato LeRobot v3.0, durante 60.000 pasos con batch_size=16 en una RTX 4080 SUPER, alcanzando una loss final de 0,054. No se documenta en la información disponible si hubo aumentos de datos, regularización específica, ni detalles del optimizador o la tasa de aprendizaje. Tampoco se especifica la composición exacta del dataset más allá del número de episodios y frames.

## Capacidades

- Ejecución de una tarea específica de pick & place de un cubo morado con el brazo Theseus S1.
- Política de imitación visual-motora: consume dos cámaras RGB (muñeca y global) y el estado del robot, y produce acciones de 7-DoF.
- Predicción de chunks de acciones (action chunking), lo que permite movimientos más suaves que el control paso a paso.
- Integración nativa con la librería LeRobot para carga, evaluación y rollout.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento (thinking), visión general, audio ni otras capacidades fuera de la manipulación robótica.

## Casos de uso

- Replicación de la tarea pick & place en un Theseus S1: cargar el checkpoint con LeRobot y ejecutar rollout sobre el robot físico para reproducir la tarea de recoger y colocar el cubo morado, usando las mismas cámaras y configuración de 7-DoF.
- Punto de partida para fine-tuning en tareas similares: usar el checkpoint como inicialización y reentrenar con un dataset propio de episodios teleoperados para adaptar la política a otros objetos o posiciones.
- Evaluación de pipelines de imitación en simulación o gemelo digital: integrar la política en un entorno simulado del Theseus S1 para medir tasa de éxito antes de desplegar en hardware.
- Benchmark interno de infraestructura de entrenamiento: el modelo sirve como referencia reproducible (60.000 pasos, batch 16, RTX 4080 SUPER, loss 0,054) para comparar tiempos y curvas de entrenamiento con otras configuraciones.
- Docencia y formación en robótica de imitación: ejemplo completo y pequeño (~52 M parámetros, repo de 0,2 GB) para enseñar el flujo teleoperación → dataset LeRobot → entrenamiento ACT → rollout.
- Base para experimentos de action chunking: comparar el efecto del tamaño de chunk, número de cámaras o resolución sobre la estabilidad de la política en una tarea acotada.
- Prototipado de control visual para brazos de bajo coste: al ser un modelo pequeño, puede ejecutarse en GPUs de consumo junto al resto del stack de inferencia del robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta la loss final de entrenamiento (0,054) y un vídeo de demo de rollout real, sin métricas cuantitativas de tasa de éxito, precisión de agarre ni latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~52 M parámetros en safetensors (repo de 0,2 GB), el checkpoint cabe holgadamente en GPUs de consumo (menos de 1 GB de pesos en FP32, aproximadamente 0,2 GB en el repo).
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el entrenamiento se realizó en una RTX 4080 SUPER, por lo que GPUs de gama media-alta (RTX 3060/4060 en adelante) son suficientes para inferencia y fine-tuning ligero.
- Cabe en GPU de consumo: sí, con margen amplio; también es viable en CPU para inferencia, aunque con mayor latencia.
- Opciones de despliegue: librería `lerobot` (carga directa del checkpoint), y en general cualquier stack PyTorch que pueda ejecutar la política ACT; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no es un LLM.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependen del hardware, de la resolución de las cámaras (640x480 @ 30 fps) y del tamaño del chunk de acciones.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la información proporcionada. Como referencia cualitativa, otras políticas de imitación del ecosistema LeRobot (por ejemplo, variantes de ACT o Diffusion Policy entrenadas para tareas pick & place) comparten arquitectura y orden de magnitud de parámetros, pero no se dispone de cifras verificables para comparar parámetros, contexto, rendimiento o licencia.

| Modelo | Parámetros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| cxy147/s1-act-purple-cube-60k | ~52 M | Pick & place cubo morado (Theseus S1) | No disponible | Hugging Face (0 descargas, 0 likes) |
| Otras políticas ACT en LeRobot | No disponible | Pick & place genérico | Variable | No disponible |
| Diffusion Policy (referencia) | No disponible | Manipulación robótica | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo de tarea única: entrenado exclusivamente para pick & place de un cubo morado con el Theseus S1; no generaliza a otros objetos, posiciones o robots sin reentrenamiento.
- Sesgo de dataset: solo 50 episodios teleoperados (27.101 frames), lo que limita la diversidad de condiciones de iluminación, posiciones y variaciones de la tarea.
- Riesgo de fallo por distribución fuera de dominio: cambios en la cámara, la iluminación o el entorno pueden degradar la política de forma significativa.
- Licencia no disponible: no se puede confirmar el uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- Cero descargas y likes en el momento de la consulta: artefacto experimental sin validación comunitaria.
- No es un modelo de lenguaje: no soporta texto, tool calling, agentes ni capacidades multilingües.
- Loss final de 0,054 sin métricas de éxito en robot real más allá del vídeo de demo; no hay evidencia cuantitativa de robustez.
- Dependencia de la versión de LeRobot y del formato de dataset v3.0; posibles incompatibilidades con versiones futuras de la librería.

## Enlaces

- Hugging Face: https://huggingface.co/cxy147/s1-act-purple-cube-60k
- Vídeo de demo de rollout real: https://huggingface.co/cxy147/s1-act-purple-cube-60k/resolve/main/s1_act_demo_h264.mp4
- LeRobot (librería): https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot
