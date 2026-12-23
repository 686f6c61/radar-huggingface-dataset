# kiteml/close-box-diffusion

## Resumen

`kiteml/close-box-diffusion` es una política robótica basada en Diffusion Policy, entrenada desde cero por el usuario kiteml sobre el dataset `kiteml/dual-openyam-close-box` con la plataforma Kite. Su tarea es el control de dos brazos robóticos OpenYAM para cerrar una caja, tomando como entrada tres vistas de cámara (muñeca izquierda, muñeca derecha y vista superior) más el estado conjunto de 14 dimensiones, y produciendo una acción de 14 dimensiones.

El modelo se distribuye en formato safetensors bajo la librería LeRobot, con 293.204.982 parámetros en los pesos completos y un repositorio de 1,2 GB. Frente a los modelos de lenguaje habituales, aquí el interés está en la evaluación de políticas de imitación para manipulación bimanual: Diffusion Policy es una referencia consolidada en robótica (arXiv:2303.04137) y este checkpoint permite reproducir el pipeline de inferencia con LeRobot.

La relevancia práctica es limitada pero concreta: es un checkpoint de investigación con 4 descargas y sin tasa de éxito publicada, útil como ejemplo reproducible de entrenamiento de políticas de difusión con datos propios y como base para comparar con el checkpoint hermano `kiteml/dual-openyam-close-box-diffusion`, que incluye una model card más extensa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política de difusión para robótica, arXiv:2303.04137) |
| Parametros totales | 293.204.982 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada por observación: 3 imágenes de 3×480×640 y estado de 14 dimensiones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

La política sigue el enfoque Diffusion Policy: un modelo generativo de difusión que produce trayectorias de acción condicionadas por la observación, en lugar de predecir una acción determinista. La entrada combina tres imágenes RGB de 480×640 píxeles (muñeca izquierda, muñeca derecha y cámara superior) con un vector de estado de 14 dimensiones, y la salida es un vector de acción también de 14 dimensiones, coherente con el control de dos brazos OpenYAM.

El entrenamiento se realizó desde cero sobre el dataset `kiteml/dual-openyam-close-box`, durante 50.000 pasos con un tamaño de lote de 8. La model card no detalla la composición del dataset, el número de episodios, ni si se aplicaron técnicas de aumento de datos o regularización adicionales. Tampoco se especifica la variante concreta de Diffusion Policy (UNet o transformer, número de pasos de difusión, schedule de ruido).

## Capacidades

- Control robótico bimanual: genera acciones de 14 dimensiones para dos brazos OpenYAM a partir de observaciones multimodales.
- Percepción visual multi-cámara: procesa simultáneamente tres flujos de imagen de 3×480×640.
- Condicionamiento por estado: integra el estado conjunto de 14 dimensiones como entrada.
- Política de imitación por difusión: modela la distribución multimodal de acciones, lo que permite representar demostraciones con variabilidad.
- Integración con LeRobot: carga mediante `get_policy_class("diffusion").from_pretrained(repo_id)` y pre/postprocesadores asociados.
- Sin capacidades de lenguaje, tool calling, agentes, visión generalista, audio ni razonamiento simbólico.

## Casos de uso

- Reproducción de investigación en manipulación bimanual: cargar el checkpoint con LeRobot y ejecutar el pipeline de inferencia sobre el entorno OpenYAM para estudiar el comportamiento de una política de difusión entrenada con 50.000 pasos y lote 8.
- Punto de partida para fine-tuning: usar el checkpoint como inicialización o como referencia para entrenar políticas propias en tareas de cierre de cajas u otras manipulaciones bimanuales con el mismo espacio de observación y acción.
- Comparación de checkpoints: evaluar este modelo frente a `kiteml/dual-openyam-close-box-diffusion`, que cubre la misma tarea, para analizar el efecto de distintas configuraciones de entrenamiento.
- Validación de pipelines de datos: comprobar que el dataset `kiteml/dual-openyam-close-box` y los pre/postprocesadores de LeRobot producen entradas compatibles con la política antes de lanzar entrenamientos más largos.
- Docencia y divulgación: ejemplo mínimo y reproducible de Diffusion Policy aplicada a robótica, con código de carga de tres líneas y shapes de entrada/salida explícitos.
- Benchmark interno de infraestructura: medir latencia de inferencia y consumo de VRAM de una política de difusión de ~293 M de parámetros en el hardware disponible, como referencia para dimensionar despliegues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se publica tasa de éxito para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Con 293.204.982 parámetros en safetensors, el peso en precisión completa ronda 1,2 GB (coherente con el tamaño del repo); en fp16 serían aproximadamente 0,6 GB, a lo que hay que sumar las activaciones de tres imágenes de 3×480×640 y los pasos de difusión.
- GPU recomendadas: no disponible. Por tamaño de pesos, cualquier GPU consumer con 8 GB o más debería poder cargar el modelo; no hay datos publicados de latencia ni throughput.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del checkpoint, aunque no hay confirmación del autor.
- Opciones de despliegue: LeRobot (librería oficial del checkpoint). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kiteml/close-box-diffusion` | 293.204.982 | 3 imágenes 3×480×640 + estado 14 | Sin tasa de éxito publicada | no disponible | Hugging Face, LeRobot |
| `kiteml/dual-openyam-close-box-diffusion` | no disponible | misma tarea (cierre de caja con dos OpenYAM) | no disponible | no disponible | Hugging Face, LeRobot |
| Diffusion Policy (referencia, arXiv:2303.04137) | no disponible | políticas de difusión para manipulación | resultados del paper original | no disponible | paper y repositorio asociado |

No se dispone de datos suficientes para comparar parámetros, contexto, rendimiento y licencia con alternativas de terceros.

## Limitaciones y advertencias

- No se publica tasa de éxito ni métricas de evaluación: no hay evidencia cuantitativa de que la política complete la tarea de cerrar la caja.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Entrenamiento corto y con lote pequeño (50.000 pasos, batch 8) desde cero, sin datos sobre número de episodios ni diversidad del dataset.
- Especialización extrema: solo funciona con la configuración de observación y acción descrita (tres cámaras de 480×640 y vectores de 14 dimensiones); no generaliza a otras tareas, robots ni formatos de entrada.
- Sin información sobre sesgos, robustez a cambios de iluminación, oclusión o variaciones de la caja.
- Modelo de robótica sin capacidades lingüísticas: no admite prompts de texto, tool calling ni razonamiento multi-paso.
- Advertencia de seguridad en producción: una política de manipulación física debe validarse en entorno controlado antes de operar con hardware real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kiteml/close-box-diffusion
- Dataset: https://huggingface.co/datasets/kiteml/dual-openyam-close-box
- Checkpoint hermano: https://huggingface.co/kiteml/dual-openyam-close-box-diffusion
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137
- LeRobot: https://github.com/huggingface/lerobot
- Kite: https://kiteml.com
- Documentación de entrenamiento de Kite: https://docs.kiteml.com/platform-api/training-runs
