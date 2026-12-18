# kavin734/boxtraybimanual_act

## Resumen

`boxtraybimanual_act` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT), publicado en el artículo arXiv:2304.13705. El modelo lo ha subido el usuario `kavin734` a Hugging Face mediante LeRobot, la librería de robótica de Hugging Face, y está especializado en una única tarea: coger una caja y colocarla en una bandeja ("pick up the box and place it in the tray").

La política es bimodal: consume el estado del robot (vector de 16 dimensiones) y tres cámaras (`left`, `right` y `overview`, cada una a 360x360 píxeles) y produce un vector de acción de 16 dimensiones. En lugar de predecir un único paso, ACT predice fragmentos de acciones (action chunks), lo que reduce el error de compuesto y mejora la estabilidad en tareas de manipulación. El modelo tiene 51.689.104 parámetros y un tamaño de repositorio de 0,2 GB en formato safetensors.

Su relevancia es limitada pero concreta: sirve como ejemplo reproducible de un pipeline completo de aprendizaje por imitación en LeRobot (dataset, entrenamiento, rollout) para robótica bimanual. No es un modelo de lenguaje ni un modelo fundacional general; es un especialista entrenado con 100 episodios y 15.640 fotogramas a 30 FPS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de chunks de acción |
| Parametros totales | 51.689.104 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación de imágenes y estado, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (la model card indica "More Information Needed") |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Tipo de robot | specialist |
| Camaras | left, right, overview (3 x 360 x 360) |
| Entrada de estado | observation.state, shape (16,) |
| Salida de accion | action, shape (16,) |
| Tamano del repositorio | 0,2 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un codificador visual (procesa las tres cámaras) con un transformer que predice un chunk de acciones futuras en lugar de una sola acción por paso. Esto mitiga el problema de acumulación de errores típico de las políticas paso a paso y permite frecuencias de control más bajas con mayor estabilidad. La política consume `observation.state` (16,) y tres imágenes RGB de 360x360 y emite un vector `action` de 16 dimensiones, coherente con un robot bimanual de 16 grados de libertad o 16 componentes de acción.

El entrenamiento se realizó con LeRobot 0.7.0 sobre el dataset `kavin734/data_boxtrayrandomhf`: 100 episodios, 15.640 fotogramas a 30 FPS, tarea única "pick up the box and place it in the tray". La configuración registrada es de 60.000 pasos de entrenamiento, batch size 16, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documenta el número de tokens (no aplica), la composición del dataset más allá de los episodios, ni si hubo fases de RLHF o DPO (no aplica en aprendizaje por imitación). Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Control robótico bimanual especializado en una tarea concreta: coger una caja y colocarla en una bandeja.
- Predicción de chunks de acción (action chunking) a partir de observaciones visuales y de estado.
- Fusión de tres vistas de cámara (`left`, `right`, `overview`) para percepción espacial.
- Aprendizaje por imitación a partir de datos de teleoperación.
- Integración nativa con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento (thinking), visión general, audio ni otras modalidades fuera de las tres cámaras indicadas.

## Casos de uso

- Automatización de una celda de pick-and-place: la política se ejecuta con `lerobot-rollout` sobre un robot bimanual equipado con tres cámaras y realiza la tarea "pick up the box and place it in the tray" de forma autónoma durante sesiones de hasta 60 segundos o indefinidas.
- Reproducción de experimentos de aprendizaje por imitación: sirve como referencia reproducible para validar un pipeline completo de LeRobot (dataset, entrenamiento con ACT, rollout) antes de escalar a tareas propias.
- Punto de partida para fine-tuning: el checkpoint puede reentrenarse con `lerobot-train` sobre un dataset propio del mismo formato para adaptar la política a variaciones de la tarea (posiciones, objetos, iluminación).
- Benchmark interno de manipulación bimanual: al ser un especialista con configuración documentada (60.000 pasos, batch 16, lr 1e-5), permite comparar configuraciones de entrenamiento y preprocesado de datos.
- Docencia y formación en robótica: ejemplo didáctico de cómo se estructura un dataset de teleoperación (100 episodios, 15.640 fotogramas a 30 FPS) y cómo se entrena y despliega una política ACT.
- Validación de hardware y calibración: útil para comprobar la integración de cámaras OpenCV (índices, resolución, FPS) y la correspondencia de claves de observación (`observation.images.left`, `right`, `overview`) antes de entrenar políticas más complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tasas de éxito en robot real ni comparaciones numéricas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 millones de parámetros y un repositorio de 0,2 GB, la inferencia cabe holgadamente en GPU consumer (estimación orientativa por debajo de 2 GB en fp32, sin contar buffers de las tres cámaras de 360x360).
- GPU recomendadas: no disponibles en la documentación; el ejemplo de entrenamiento usa `--policy.device=cuda`, por lo que se asume una GPU NVIDIA con CUDA.
- Cabe en GPU consumer: sí, por el tamaño del modelo (51,7 M de parámetros); no se especifica un modelo concreto de GPU.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución en robot, `lerobot-train` para entrenamiento); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles; la política está pensada para operar a 30 FPS según la tasa de fotogramas del dataset, pero no se publican mediciones.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este modelo ni de políticas comparables en la información proporcionada, por lo que la comparación numérica no está disponible. A modo estructural, se puede contrastar con otras políticas del ecosistema LeRobot:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| boxtraybimanual_act (este) | 51.689.104 | no aplica | sin evaluación publicada | no disponible | Hugging Face, 0 descargas |
| Otras políticas ACT en LeRobot | no disponible | no aplica | no disponible | variable | Hugging Face |
| Políticas Diffusion Policy en LeRobot | no disponible | no aplica | no disponible | variable | Hugging Face |

No se conocen alternativas concretas con métricas publicadas que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Licencia no especificada: la model card marca la licencia como "More Information Needed", por lo que no se puede garantizar el uso comercial sin contactar con el autor.
- Especialista de tarea única: solo se ha entrenado para "pick up the box and place it in the tray"; no generaliza a otras tareas sin reentrenamiento.
- Sin evaluación publicada: no hay tasas de éxito en robot real, por lo que el rendimiento en producción es desconocido.
- Dataset pequeño: 100 episodios y 15.640 fotogramas; riesgo de sobreajuste y de baja robustez ante cambios de iluminación, posiciones de objeto o distractores.
- Dependencia de hardware concreto: las claves de observación (`observation.images.left`, `right`, `overview`) y el vector de estado/acción de 16 dimensiones deben coincidir con el robot y las cámaras de destino.
- Sin capacidades de lenguaje: no es adecuado para tareas de texto, razonamiento, código ni diálogo.
- Riesgo de alucinación en el sentido de acciones incorrectas: como toda política de imitación, puede producir trayectorias erróneas fuera de la distribución de entrenamiento; se recomienda supervisión y parada de emergencia.
- Sin datos de sesgos, idiomas ni cuantización: no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kavin734/boxtraybimanual_act
- Dataset de entrenamiento: https://huggingface.co/datasets/kavin734/data_boxtrayrandomhf
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=kavin734/data_boxtrayrandomhf
- Artículo ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
