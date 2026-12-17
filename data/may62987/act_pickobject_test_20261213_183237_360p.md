# May62987/act_pickobject_test_20261213_183237_360p

## Resumen

`act_pickobject_test_20261213_183237_360p` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT) y empaquetada con la librería LeRobot de Hugging Face. La publica el usuario May62987 y su propósito es controlar un brazo robótico de tipo `so_follower` equipado con dos cámaras (`TopView` y `Claw`) para ejecutar la tarea "pickup the ring and place into the box" (coger el anillo y colocarlo en la caja).

El modelo no es un LLM ni un modelo de visión-lenguaje: es un policy de robótica que consume el estado articular (vector de 6 dimensiones) y dos imágenes RGB y produce un vector de acción de 6 dimensiones. ACT predice "chunks" de acciones cortas en lugar de pasos individuales, lo que reduce el error de acumulación y suele mejorar las tasas de éxito en tareas de manipulación aprendidas de datos de teleoperación.

Es relevante como ejemplo reproducible y ligero (51,7 millones de parámetros, repo de 0,2 GB) del flujo de trabajo actual de LeRobot: grabar un dataset pequeño (10 episodios, 6500 fotogramas a 30 FPS), entrenar con `lerobot-train` y desplegar con `lerobot-rollout`. Su valor práctico es limitado fuera de ese robot y esa tarea concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de chunks de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de robótica; ventana de observación definida por la configuración de ACT, no disponible) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; la tarea se especifica en inglés) |
| Licencia | no disponible (la model card indica "[More Information Needed]") |
| Formato de pesos | safetensors |
| Libreria / pipeline | lerobot / robotics |
| Tipo de robot | `so_follower` |
| Camaras | `TopView`, `Claw` |
| Entradas | `observation.state` (6,), `observation.images.TopView` (3, 360, 640), `observation.images.Claw` (3, 480, 640) |
| Salidas | `action` (6,) |
| Tamano del repo | 0,2 GB |
| Dataset de entrenamiento | May62987/pickobject_test_20261213_183237_360p (10 episodios, 6500 fotogramas, 30 FPS) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación presentado en el paper arXiv:2304.13705. La política combina un codificador visual (procesa las dos cámaras) con un transformer que, a partir de la observación actual (estado articular e imágenes), predice un chunk de acciones futuras en lugar de una sola acción. Esta predicción por bloques mitiga el problema de error compuesto típico de los policies paso a paso y permite ejecutar movimientos más suaves y coherentes.

El entrenamiento se realizó con LeRobot 0.7.2 sobre un dataset propio de 10 episodios y 6500 fotogramas a 30 FPS, con la tarea "pickup the ring and place into the box". La configuración documentada es: 30.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documenta composición del dataset, aumentos de datos, ni si hubo fases adicionales de ajuste. Tampoco se especifica el número de tokens de entrenamiento (no aplica en el sentido de un LLM) ni detalles del backbone visual más allá de lo que implica la configuración por defecto de ACT en LeRobot.

## Capacidades

- Control robótico de manipulación: genera comandos de acción de 6 dimensiones para un brazo `so_follower`.
- Percepción visual dual: procesa simultáneamente una vista cenital (`TopView`, 360x640) y una vista de pinza (`Claw`, 480x640).
- Aprendizaje por imitación: reproduce la tarea aprendida de datos de teleoperación, no requiere un modelo de lenguaje ni instrucciones en lenguaje natural más allá de la etiqueta de tarea.
- Predicción por chunks de acciones (característica de ACT), que favorece la estabilidad del movimiento.
- Integración con el ecosistema LeRobot: comandos `lerobot-rollout` y `lerobot-train`, y visualización de dataset mediante el Space de LeRobot.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbólico, ni capacidades multilingües; no es un modelo de propósito general.

## Casos de uso

- Reproducción de la tarea "pickup the ring and place into the box" en un robot `so_follower` con las mismas cámaras y montaje: se ejecuta con `lerobot-rollout --policy.path=...` y la tarea indicada, siempre que el hardware coincida con el usado en el entrenamiento.
- Punto de partida para reentrenar con datos propios: sirve como referencia de configuración (30.000 pasos, batch 8, lr 1e-5) para lanzar `lerobot-train --policy.type=act` sobre un dataset nuevo.
- Validación del pipeline de LeRobot en un entorno de laboratorio: útil para comprobar instalación, calibración de cámaras y flujo de grabación antes de escalar a tareas más complejas.
- Docencia y demostración de aprendizaje por imitación: el modelo y su dataset (10 episodios, 6500 fotogramas) son un ejemplo pequeño y reproducible de ACT.
- Benchmark interno de comparación entre políticas ACT: al ser un checkpoint concreto con configuración documentada, permite comparar variantes (más pasos, más episodios, otras cámaras) bajo el mismo protocolo.
- Prototipado de automatización de picking en laboratorio: para tareas de recogida y colocación de objetos pequeños con un brazo de bajo coste, siempre que el dominio visual y físico sea muy similar al del entrenamiento.
- No es adecuado para atención al cliente, generación de código, matemáticas, visión general ni ninguna tarea de NLP: no tiene esas capacidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica: "No evaluation results have been provided for this policy yet." No hay tasas de éxito en robot real, ni comparaciones con otras políticas, ni métricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 millones de parámetros en safetensors (repo de 0,2 GB), la inferencia cabe holgadamente en cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) e incluso en CPU para pruebas.
- GPU recomendadas: no hay recomendación oficial; para entrenamiento con `--policy.device=cuda` se espera una GPU NVIDIA con al menos 8 GB de VRAM, aunque no se documenta el consumo real.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con suficientes GB para cargar el checkpoint y procesar dos imágenes por paso; no se especifica el mínimo exacto.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución en robot, `lerobot-train` para reentrenamiento). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles. La ejecución se realiza a 30 FPS según el dataset, pero no se publica latencia medida en hardware concreto.

## Comparativa con modelos similares

No hay comparativas publicadas en la información disponible. Como referencia cualitativa de la misma familia (políticas de imitación en LeRobot), podrían considerarse otras políticas ACT o Diffusion Policy del ecosistema LeRobot, pero no se dispone de datos de parámetros, contexto, rendimiento ni licencia de esos modelos en la información proporcionada, por lo que no se incluye tabla comparativa.

## Limitaciones y advertencias

- Licencia no disponible: la model card marca la licencia como "[More Information Needed]", por lo que no se puede asumir uso comercial sin consultar al autor.
- Especialización extrema: el modelo solo ha aprendido la tarea "pickup the ring and place into the box" con un robot `so_follower` y dos cámaras concretas; fuera de ese dominio el rendimiento es impredecible.
- Sin evaluación: no hay tasas de éxito publicadas en robot real, por lo que no se conoce su fiabilidad.
- Dataset muy pequeño: 10 episodios y 6500 fotogramas; es probable sobreajuste y poca generalización a posiciones, iluminación o distracciones distintas.
- Dependencia del hardware: los nombres de cámara (`TopView`, `Claw`) y las resoluciones (360x640 y 480x640) deben coincidir con las observaciones de entrenamiento; cambiar montaje o resolución invalida la política.
- Riesgo de alucinación en el sentido de acciones incorrectas: como todo policy de imitación, puede producir trayectorias erráticas ante entradas fuera de distribución; se recomienda supervisión y parada de emergencia.
- Sin soporte multilingüe ni de instrucciones en lenguaje natural: la tarea se pasa como cadena fija en inglés.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de mantenimiento.
- No se documentan sesgos, pero al ser un modelo entrenado con datos de un único operador y entorno, hereda los sesgos de esa demostración concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/May62987/act_pickobject_test_20261213_183237_360p
- Dataset de entrenamiento: https://huggingface.co/datasets/May62987/pickobject_test_20261213_183237_360p
- Visualizador del dataset (Space de LeRobot): https://huggingface.co/spaces/lerobot/visualize_dataset?path=May62987/pickobject_test_20261213_183237_360p
- Paper de ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
