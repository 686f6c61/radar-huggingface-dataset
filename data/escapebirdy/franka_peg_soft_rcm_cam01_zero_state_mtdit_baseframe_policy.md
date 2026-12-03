# escapebirdy/franka_peg_soft_rcm_cam01_zero_state_mtdit_baseframe_policy

## Resumen

`franka_peg_soft_rcm_cam01_zero_state_mtdit_baseframe_policy` es una política de control robótico (no un modelo de lenguaje) publicada por el usuario `escapebirdy` en Hugging Face. Está entrenada con LeRobot, la librería de Hugging Face para aprendizaje por imitación, y implementa una arquitectura denominada `multi_task_dit` (multi-task diffusion transformer) orientada a tareas de manipulación con un brazo Franka. El modelo aprende a ejecutar tareas de inserción de una clavija blanda (peg soft) a partir de demostraciones recogidas con cámaras y estado del robot, y genera acciones de control en el espacio cartesiano con respecto a un marco base.

El checkpoint contiene 249.043.722 parámetros en formato safetensors y ocupa 1,0 GB en el repositorio. La nomenclatura del identificador indica varias decisiones de diseño: `cam01` sugiere el uso de vistas de cámara concretas, `zero_state` apunta a una inicialización o codificación particular del estado, `mtdit` confirma la arquitectura de transformer de difusión multitarea y `baseframe` indica que las acciones se expresan respecto a un marco de referencia base en lugar del marco del efector final.

Es relevante para desarrolladores e investigadores en robótica porque ejemplifica el flujo completo de LeRobot: entrenamiento de una política desde un dataset propio (`franka_peg_soft_rcm_cam012_baseframe`), empaquetado en safetensors y publicación para inferencia reproducible. No obstante, se trata de un modelo de nicho, sin descargas ni interacción de la comunidad, con una model card generada por plantilla que no documenta detalles de entrenamiento ni evaluación. Cualquier uso en producción requiere validación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | multi_task_dit (diffusion transformer multitarea) |
| Parametros totales | 249.043.722 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no lingüístico) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un diffusion transformer multitarea (`multi_task_dit`), un tipo de política que modela la distribución de acciones condicionada a observaciones (imágenes de cámara y estado del robot) mediante un proceso de difusión denoising. A diferencia de políticas de regresión directa como ACT o las basadas en VLA, los diffusion policies generan trayectorias de acción muestreando ruido y refinándolo iterativamente a través del transformer, lo que permite representar distribuciones multimodales de comportamiento. La etiqueta `multi_task` indica que el mismo modelo se entrenó sobre varias tareas del dataset, y `baseframe` que las acciones se predicen en un marco de referencia base, lo que simplifica la generalización entre configuraciones.

El entrenamiento se realizó con LeRobot sobre el dataset `escapebirdy/franka_peg_soft_rcm_cam012_baseframe`, que no está documentado en la información disponible (número de episodios, frecuencia de control, composición de tareas y tokens de entrenamiento no disponibles). No se especifica si hubo etapas de RLHF, DPO ni ningún otro ajuste posterior; en el contexto de aprendizaje por imitación robótico estos métodos no son habituales. La model card es una plantilla sin rellenar y no aporta detalles sobre hiperparámetros, aumentación de datos ni innovaciones técnicas adicionales.

## Capacidades

- Generación de acciones de control para un brazo Franka en tareas de inserción de clavija blanda (peg soft).
- Política multitarea: entrenada sobre varias tareas del dataset `franka_peg_soft_rcm_cam012_baseframe`.
- Condicionamiento multimodal: utiliza observaciones de cámara y estado del robot (zero state) como entrada.
- Acciones en marco base (`baseframe`), lo que facilita la transferencia entre configuraciones del robot.
- Integración nativa con LeRobot para entrenamiento, evaluación e inferencia (`lerobot-train`, `lerobot-record`).
- No soporta tool calling, function calling, agentes de texto ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento (thinking), visión general ni audio.

## Casos de uso

- Investigación en aprendizaje por imitación: servir como punto de partida reproducible para estudiar políticas de difusión en tareas de inserción, comparando con ACT u otras políticas de LeRobot.
- Benchmark interno de manipulación fina: evaluar la política en un Franka real o simulado con el dataset de evaluación y medir tasa de éxito en la inserción de la clavija.
- Fine-tuning sobre un dataset propio: reentrenar la política con `lerobot-train` adaptando el dataset a una nueva configuración de cámaras o a un objeto distinto, aprovechando el marco base para reducir la variabilidad.
- Prototipado de pipelines de robot learning: usar el checkpoint como referencia para validar la cadena completa de LeRobot (dataset, entrenamiento, evaluación, despliegue) antes de invertir en datasets mayores.
- Educación y docencia: ejemplo práctico de diffusion policy multitarea para cursos de robótica o aprendizaje profundo, con un repositorio pequeño (1 GB) y licencia permisiva.
- Evaluación de robustez ante cambios de cámara: al estar entrenado con vistas `cam01`/`cam012`, permite estudiar la sensibilidad de la política a la selección y calibración de cámaras.
- Base para comparativas de arquitecturas: contrastar el rendimiento de un diffusion transformer multitarea frente a políticas de regresión en la misma tarea de inserción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 249 M de parámetros en fp32, el peso ocupa aproximadamente 1,0 GB; en fp16 unos 0,5 GB. La VRAM total depende del tamaño de las imágenes de entrada y del número de pasos de difusión, no disponible en la información.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM debería ser suficiente para inferencia en fp16; para entrenamiento se recomienda una RTX 3090/4090 (24 GB) o superior (A100, H100) según el tamaño de lote y la resolución de las cámaras.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 (12 GB) en adelante; el cuello de botella será el preprocesado de imágenes y el bucle de difusión, no el tamaño del modelo.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), con backend PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas robóticas.
- Latencia y throughput: no disponibles. En políticas de difusión la latencia depende del número de pasos de denoising y de la frecuencia de control del robot, parámetros no especificados en la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| franka_peg_soft_rcm_cam01_zero_state_mtdit_baseframe_policy | 249 M | no disponible | Inserción peg soft (Franka) | apache-2.0 | Hugging Face, 0 descargas |
| ACT (Action Chunking Transformer, LeRobot) | ~80 M (configuración típica) | no disponible | Manipulación por imitación | apache-2.0 (implementación) | Integrado en LeRobot |
| Diffusion Policy (Chi et al., 2023) | variable según configuración | no disponible | Manipulación por imitación | MIT (implementación de referencia) | Repositorio público |
| π0 (Physical Intelligence) | ~3 B | no disponible | Control robótico generalista | no disponible | Acceso restringido |

La comparación es orientativa: no se dispone de resultados de benchmarks del modelo evaluado que permitan contrastar rendimiento real frente a ACT o Diffusion Policy en la misma tarea.

## Limitaciones y advertencias

- Modelo de nicho sin validación comunitaria: 0 descargas y 0 likes; no hay evidencia externa de que la política funcione correctamente.
- Model card generada por plantilla sin rellenar: falta información sobre dataset, hiperparámetros, frecuencia de control y criterios de éxito.
- Sesgos conocidos: no documentados; en aprendizaje por imitación es esperable un sesgo hacia las condiciones de recogida del dataset (iluminación, posiciones, cámaras concretas).
- Riesgo de sobreajuste al entorno de entrenamiento: la política puede fallar ante cambios de cámara, iluminación, posición inicial del objeto o configuración del robot.
- Limitaciones de idioma y contexto: no aplica como modelo lingüístico; no procesa texto ni mantiene conversaciones.
- Restricciones de licencia: apache-2.0 permite uso comercial y modificación con atribución, pero el autor no ofrece garantías sobre el comportamiento del modelo en entornos reales.
- Caveat para producción: cualquier despliegue en un robot físico debe incluir límites de seguridad, parada de emergencia y validación exhaustiva; una política de difusión puede generar acciones fuera de rango ante entradas anómalas.
- El identificador del modelo sugiere `cam01` mientras el dataset asociado es `cam012`; conviene verificar la correspondencia exacta de cámaras antes de reutilizarlo.

## Enlaces

- Hugging Face: https://huggingface.co/escapebirdy/franka_peg_soft_rcm_cam01_zero_state_mtdit_baseframe_policy
- Dataset asociado: https://huggingface.co/datasets/escapebirdy/franka_peg_soft_rcm_cam012_baseframe
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
