# felsager/fineart_nist_v5_bs16_lr01_progress_other05

## Resumen

FineART-VLA es una política robótica de extremo a extremo publicada por el usuario felsager en Hugging Face, derivada del modelo base lerobot/pi05_base. Extiende π₀.₅ con una cabeza de lenguaje entrenada que predice la siguiente subtarea en lenguaje (System 2) y la ejecuta mediante un experto de acciones con flow matching (System 1), empleando aislamiento de conocimiento para proteger el VLM preentrenado. El modelo está ajustado sobre el dataset bimanual FineART con anotaciones densas de subtareas.

Esta ficha concreta corresponde a un checkpoint entrenado con el dataset felsager/isaac_nist_v5 (2300 episodios, 1.816.651 frames a 30 FPS) para tareas de ensamblaje de engranajes y clavijas (NIST assembly). El modelo está pensado para el robot ur5e_hand_e con dos cámaras (top y wrist) y produce acciones de 10 dimensiones a partir de observaciones de estado (10,) e imágenes RGB de 480x640.

Es relevante ahora porque representa la integración de razonamiento en lenguaje con control robótico de bajo nivel dentro del ecosistema LeRobot, con un pipeline reproducible de entrenamiento e inferencia mediante la librería lerobot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (Vision-Language-Action) basada en π₀.₅ con cabeza de lenguaje y experto de acciones con flow matching |
| Parametros totales | no disponible (el recuento del Hub no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo no es de texto general) |
| Licencia | gemma |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Tipo de robot | ur5e_hand_e |
| Camaras | top, wrist (480x640, 3 canales) |
| Entrada observacion.state | shape (10,) |
| Salida action | shape (10,) |
| Tamano del repo | 285.7 GB |
| Modelo base | lerobot/pi05_base |

## Arquitectura y entrenamiento

FineART-VLA es una política de extremo a extremo de tipo Vision-Language-Action. Sobre el modelo base π₀.₅ (lerobot/pi05_base) se añade una cabeza de lenguaje entrenada que actúa como "System 2": predice la siguiente subtarea en lenguaje natural. Un experto de acciones con flow matching actúa como "System 1" y ejecuta esa subtarea en el espacio de acciones. La técnica de aislamiento de conocimiento (knowledge insulation) protege al VLM preentrenado durante el ajuste. El modelo se mid-entrena sobre el dataset bimanual FineART con anotaciones densas de subtareas.

El checkpoint concreto se ha ajustado sobre felsager/isaac_nist_v5: 2300 episodios, 1.816.651 frames a 30 FPS, con cinco tareas de ensamblaje ("assemble the medium gear", "assemble the largest square peg", "assemble the largest round peg", "assemble the large gear", "assemble the small gear"). Configuración de entrenamiento: 30000 pasos, batch size 16, optimizador AdamW, learning rate 5e-05, semilla 0, LeRobot 0.6.2. No se especifica el número de tokens de entrenamiento ni la composición detallada del dataset más allá de los episodios y frames indicados.

## Capacidades

- Control robótico de extremo a extremo para el robot ur5e_hand_e con dos cámaras (top y wrist).
- Predicción de subtareas en lenguaje (System 2) y ejecución de acciones (System 1) mediante flow matching.
- Ejecución de tareas de ensamblaje: engranajes (pequeño, mediano, grande) y clavijas (cuadrada grande, redonda grande).
- Entrada multimodal: estado propioceptivo de 10 dimensiones más dos imágenes RGB de 480x640.
- Salida de acciones continuas de 10 dimensiones a 30 FPS.
- Integración nativa con el ecosistema LeRobot (rollout y entrenamiento vía CLI).
- No dispone de capacidades de texto general, visión general, tool calling ni agentes multi-paso fuera del dominio robótico.

## Casos de uso

- Ensamblaje industrial de precisión: el modelo ejecuta tareas de inserción de engranajes y clavijas sobre el robot ur5e_hand_e, usando las cámaras top y wrist para percibir la posición de las piezas y generar acciones de 10 dimensiones a 30 FPS.
- Automatización de líneas de montaje NIST: reproduce las cinco tareas del dataset isaac_nist_v5, adecuado para entornos simulados o reales que repliquen la configuración de robot y cámaras del entrenamiento.
- Investigación en imitación robótica: sirve como punto de partida para estudiar la combinación de razonamiento en lenguaje (System 2) y control de bajo nivel (System 1) en políticas VLA.
- Benchmark de políticas VLA en tareas de ensamblaje: permite comparar checkpoints derivados de π₀.₅ sobre el mismo dataset y configuración de robot.
- Despliegue con LeRobot: se ejecuta mediante `lerobot-rollout` con `--strategy.type=base`, integrable en pipelines de evaluación de políticas entrenadas con `lerobot-train`.
- Fine-tuning posterior: al estar construido sobre lerobot/pi05_base, puede reentrenarse con nuevos datasets de ensamblaje o con otras tareas del mismo robot mediante el flujo de entrenamiento de LeRobot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que aún no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el recuento de parámetros no está verificado y no se debe inferir el tamaño de pesos a partir de él).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia y `lerobot-train` para entrenamiento); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política robótica.
- Latencia y throughput: no disponible.
- Nota: el tamaño del repositorio es de 285.7 GB, lo que implica un requisito de almacenamiento considerable independientemente de la VRAM de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| felsager/fineart_nist_v5_bs16_lr01_progress_other05 | VLA (π₀.₅ + cabeza de lenguaje) | no disponible | no disponible | gemma | Hugging Face (0 descargas, 0 likes) |
| lerobot/pi05_base | VLA base (π₀.₅) | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| FineART-VLA original (Scale AI y Hugging Face) | VLA (π₀.₅ + cabeza de lenguaje) | no disponible | no disponible | no disponible en la informacion | Referenciado en la model card |

No se dispone de datos de benchmarks ni de parámetros verificados para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- No hay resultados de evaluación publicados; el rendimiento real en robot no está validado.
- El modelo está especializado en un robot concreto (ur5e_hand_e) y una configuración de cámaras concreta (top y wrist, 480x640); no se espera generalización a otros robots o disposiciones de cámara sin reentrenamiento.
- El dominio de tareas está limitado a las cinco tareas de ensamblaje del dataset isaac_nist_v5.
- La licencia es "gemma", lo que implica restricciones de uso comercial asociadas a la licencia Gemma; conviene revisar los términos antes de un despliegue comercial.
- El recuento de parámetros del Hub no está verificado; no se debe inferir tamaño de pesos ni VRAM a partir de él.
- El tamaño del repositorio (285.7 GB) es elevado y puede suponer un coste significativo de almacenamiento y descarga.
- No se documentan sesgos conocidos, riesgo de alucinación en el sentido de modelos de texto general, ni limitaciones de contexto o idioma, ya que el modelo no es un modelo de lenguaje general.
- El modelo no soporta tool calling, agentes multi-paso ni capacidades multilingües fuera del dominio robótico.

## Enlaces

- [Hugging Face: felsager/fineart_nist_v5_bs16_lr01_progress_other05](https://huggingface.co/felsager/fineart_nist_v5_bs16_lr01_progress_other05)
- [Modelo base: lerobot/pi05_base](https://huggingface.co/lerobot/pi05_base)
- [Dataset: felsager/isaac_nist_v5](https://huggingface.co/datasets/felsager/isaac_nist_v5)
- [Guía LeRobot fineart_vla](https://huggingface.co/docs/lerobot/main/en/fineart_vla)
- [Documentación LeRobot](https://huggingface.co/docs/lerobot/index)
- [Repositorio LeRobot en GitHub](https://github.com/huggingface/lerobot)
- [Instalación de LeRobot](https://huggingface.co/docs/lerobot/main/en/installation)
- [Guía de hardware](https://huggingface.co/docs/lerobot/main/en/hardware_guide)
- [Grabación de datos y entrenamiento de políticas](https://huggingface.co/docs/lerobot/en/il_robots)
- [Cheat-sheet de CLI](https://huggingface.co/docs/lerobot/main/en/cheat-sheet)
- [Documentación de rollout e inferencia](https://huggingface.co/docs/lerobot/main/en/inference)
- [Visualizador del dataset](https://huggingface.co/spaces/lerobot/visualize_dataset?path=felsager/isaac_nist_v5)
