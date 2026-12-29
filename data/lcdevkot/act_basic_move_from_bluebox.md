# lcdevkot/act_basic_move_from_bluebox

## Resumen

`lcdevkot/act_basic_move_from_bluebox` es una política de imitación basada en ACT (Action Chunking with Transformers) publicada por el usuario `lcdevkot` mediante LeRobot, la librería de aprendizaje automático para robótica real de Hugging Face. El modelo aprende una única tarea manipulativa —"pick up the toy and move it out of the box"— a partir de 30 episodios de teleoperación (11 407 fotogramas a 30 FPS) grabados con un robot `so_follower` y dos cámaras (`wrist` y `top` de 480x640).

ACT predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de composición y suele elevar la tasa de éxito en tareas de manipulación. Esta política concreta tiene 51 668 614 parámetros y transforma observaciones de estado (vector de 6 dimensiones) e imágenes en acciones de 6 dimensiones.

Es relevante ahora como ejemplo reproducible de un flujo completo de imitación con LeRobot 0.7.1: grabación de datos, entrenamiento y despliegue en hardware de bajo coste, con el repositorio ocupando solo 0,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual |
| Parametros totales | 51 668 614 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (política de imitación de horizonte fijo por chunk, no modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (no es un modelo de lenguaje) |
| Licencia | No disponible (la model card indica "More Information Needed") |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

ACT combina un backbone visual con un transformer que recibe las observaciones y genera una secuencia de acciones (un "chunk") de forma autorregresiva en el espacio de acciones, condicionada a las imágenes y al estado proprioceptivo. La política aquí consuma `observation.state` (shape `(6,)`), `observation.images.wrist` (`(3, 480, 640)`) y `observation.images.top` (`(3, 480, 640)`), y emite `action` (`(6,)`).

El entrenamiento se realizó con LeRobot 0.7.1 durante 20 000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000, sobre el dataset `lcdevkot/basic_move_from_bluebox_20261228_165413`, compuesto de 30 episodios, 11 407 fotogramas, tasa de 30 FPS y una única instrucción: "pick up the toy and move it out of the box". No se documenta ningún proceso de RLHF, DPO ni refinamiento por preferencias; es aprendizaje por imitación puro.

## Capacidades

- Control robótico por imitación: predice acciones de 6 dimensiones a partir de estado y dos vistas de cámara.
- Ejecución de una única tarea de manipulación ("pick up the toy and move it out of the box") en un robot `so_follower`.
- Fusión visual multi-cámara: procesa simultáneamente las vistas `wrist` y `top` a 480x640.
- Predicción de action chunks: reduce el error de composición propios de métodos paso a paso.
- Compatible con el flujo de inferencia `lerobot-rollout` (estrategia base sin grabación de episodios).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Automatización de una tarea de pick-and-place fija: replicar la política sobre un `so_follower` con dos cámaras configuradas a 640x480 y 30 FPS utilizando el comando `lerobot-rollout`.
- Educación y formación en aprendizaje por imitación: usar el repositorio como ejemplo reproducible del pipeline completo (grabación, entrenamiento con `lerobot-train`, despliegue) en talleres de robótica.
- Prototipado de manipuladores de bajo coste: al ocupar 0,2 GB, cabe en hardware modesto y sirve como política base para validar sensores y calibración.
- Recogida de objetos de una caja o contenedor: la instrucción de entrenamiento coincide con tareas logísticas sencillas, por lo que es reutilizable como punto de partida en ese dominio.
- Generación de datos comparativos: servir como línea base frente a nuevas políticas entrenadas con el mismo dataset de 30 episodios y 11 407 fotogramas.
- Investigación en action chunking: evaluar el efecto del chunking en tareas cortas sobre un robot estándar (`so_follower`) con vistas fijas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política, por lo que no existe tasa de éxito documentada para la tarea entrenada.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 51,7 M de parámetros; en fp32 ocupa aproximadamente 0,2 GB, más el coste de procesar dos imágenes 480x640 en un codificador visual.
- GPU recomendadas: no constan requisitos oficiales en la información proporcionada. El comando de entrenamiento de la documentación de LeRobot usa `--policy.device=cuda`, lo que apunta a GPU NVIDIA para entrenamiento; para inferencia es esperable que funcione en GPUs consumer (verificación no documentada).
- Cabe en GPU consumer: si, al tratarse de una política pequeño de ~52 M de parámetros; no se especifican modelos concretos de GPU.
- Opciones de despliegue: `lerobot-rollout` con estrategia `base`, pasando `--policy.path=lcdevkot/act_basic_move_from_bluebox`; el entrenamiento se realiza con `lerobot-train --policy.type=act`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, al no tratarse de un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. No se han proporcionado políticas comparables para esta tarea ni métricas de referencia.

## Limitaciones y advertencias

- Licencia sin definir: la model card indica "More Information Needed"; no hay autorización explícita para uso comercial y debería consultarse al autor antes de un despliegue en producción.
- Evaluación ausente: no existen resultados de robot real ni tasa de éxito publicada, por lo que el rendimiento real de la política no está verificado.
- Tarea única y entrenamiento limitado: 30 episodios, 11 407 fotogramas y una instrucción fija; cabe esperar un rendimiento bajo ante cambios en posiciones de objetos, iluminación, distractores o robots distintos.
- Dependencia de calibración y sensores: la política asume un robot `so_follower` con cámaras `wrist` y `top` configuradas a 640x480 y 30 FPS; los nombres de clave de observación deben coincidir exactamente con los usados en el entrenamiento.
- Riesgo de alucinación y sesgos lingüísticos: no aplica, es una política robótica sin componente de lenguaje.
- Entrenamiento por imitación puro: no hay RLHF, DPO ni mecanismos de seguridad; cometidos fuera de distribución pueden producir acciones erróneas sin aviso.
- Metadatos de idioma inexistentes: la interfaz de Hub marca los idiomas como no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lcdevkot/act_basic_move_from_bluebox
- Dataset de entrenamiento: https://huggingface.co/datasets/lcdevkot/basic_move_from_bluebox_20261228_165413
- Visualización del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=lcdevkot/basic_move_from_bluebox_20261228_165413
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación y entrenamiento de políticas: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rápida de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de rollout: https://huggingface.co/docs/lerobot/main/en/inference
