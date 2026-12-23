# kiteml/v2-tray-pick-place-pi0

## Resumen

`kiteml/v2-tray-pick-place-pi0` es una política robótica derivada de π0 (pi-zero), el modelo de visión-lenguaje-acción (VLA) presentado en el paper arXiv:2410.24164, y ajustada mediante fine-tuning supervisado sobre el dataset `kiteml2/so101-pickup-tray`. La desarrolla el usuario `kiteml` usando la plataforma Kite y la librería LeRobot de Hugging Face, y su propósito es ejecutar una tarea concreta de pick-and-place de bandejas con un brazo robótico SO-101.

El checkpoint parte de `lerobot/pi0_base` y se entrenó durante 20.000 pasos con un tamaño de lote de 2. El modelo consume estado del robot (6 dimensiones) y dos cámaras RGB de 480×640 (vista superior y vista de pinza), y produce una acción de 6 dimensiones. Con 4.028.019.472 parámetros y un repositorio de 17,8 GB en formato safetensors, es un modelo de investigación orientado a control robótico de precisión, no a generación de texto.

Su relevancia radica en que demuestra el flujo de trabajo estándar de LeRobot para adaptar un VLA preentrenado a una tarea física específica con un dataset pequeño, lo que permite a desarrolladores e investigadores reproducir pipelines de imitación robótica sin entrenar desde cero. No obstante, no publica tasa de éxito ni licencia, por lo que su uso en producción requiere validación propia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | π0 (visión-lenguaje-acción, VLA) con backbone de flujo de difusión sobre transformer; detalles internos no disponibles |
| Parámetros totales | 4.028.019.472 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (modelo de política robótica, no de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (entrada multimodal imagen + estado, salida de acciones) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `lerobot/pi0_base`, que implementa la arquitectura π0 descrita en arXiv:2410.24164: un modelo de visión-lenguaje-acción que combina un backbone de lenguaje preentrenado con un módulo de flujo de difusión para generar acciones continuas de robot. La información disponible no detalla la composición interna del backbone ni el número de tokens de entrenamiento del modelo base.

El ajuste se realizó sobre el dataset `kiteml2/so101-pickup-tray` durante 20.000 pasos con batch size de 2, lo que supone 40.000 muestras procesadas. Las entradas son `observation.state` (vector de 6), `observation.images.top` (3×480×640) y `observation.images.gripper` (3×480×640); la salida es `action` (vector de 6). No se menciona uso de RLHF, DPO ni técnicas de refuerzo, ni innovaciones adicionales más allá de las propias de π0.

## Capacidades

- Control robótico de pick-and-place: genera acciones de 6 dimensiones para un brazo SO-101 a partir de observaciones visuales y de estado.
- Percepción visual multimodal: procesa dos flujos de imagen RGB (vista superior y vista de pinza) de 480×640.
- Condicionamiento por estado propioceptivo: integra el estado del robot (6 dimensiones) como entrada junto a las imágenes.
- Política de imitación: aprende comportamientos a partir de demostraciones del dataset de entrenamiento.
- Integración con LeRobot: se carga mediante `get_policy_class("pi0")` y `make_pre_post_processors`.
- No se documentan capacidades de generación de texto, tool calling, agentes, razonamiento multi-paso ni multilingüismo, ya que no es un modelo de lenguaje conversacional.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo ejecuta la tarea de recoger y colocar bandejas con un SO-101 usando las dos cámaras como retroalimentación visual, adecuado para prototipos de manipulación de objetos.
- Investigación en imitación robótica: sirve como referencia reproducible de fine-tuning de π0 sobre un dataset pequeño (20.000 pasos, batch 2) para comparar metodologías de entrenamiento.
- Benchmarking de políticas VLA: permite evaluar el rendimiento de π0 en una tarea concreta frente a otras políticas entrenadas con LeRobot sobre el mismo dataset.
- Base para fine-tuning adicional: al partir de `lerobot/pi0_base`, el checkpoint puede reutilizarse como punto de partida para tareas relacionadas con manipulación de bandejas o pinzas.
- Validación de pipelines de datos robóticos: el modelo ayuda a comprobar que el formato de observaciones (estado de 6 dimensiones, imágenes 480×640) y acciones (6 dimensiones) del dataset es consistente antes de escalar a entrenamientos mayores.
- Demostración educativa de VLA: ilustra el flujo completo de carga, preprocesado y ejecución de una política π0 en LeRobot para desarrolladores que se inician en robótica aprendida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se publica tasa de éxito para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 4.028.019.472 parámetros en safetensors (17,8 GB de repositorio), la inferencia en precisión completa requiere del orden de 16 GB o más de VRAM, aunque no se confirma oficialmente.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por el tamaño de pesos, es probable que requiera GPUs de gama alta o profesional, pero no se especifica.
- Opciones de despliegue: LeRobot (librería oficial); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kiteml/v2-tray-pick-place-pi0` | 4.028.019.472 | no disponible | sin tasa de éxito publicada | no disponible | Hugging Face (4 descargas) |
| `lerobot/pi0_base` | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Otras políticas LeRobot (p. ej. ACT, Diffusion Policy) | no disponible | no disponible | no disponible | no disponible | Hugging Face / LeRobot |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- No se publica tasa de éxito ni métricas de evaluación, por lo que el rendimiento real de la política es desconocido.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de desplegarlo.
- Entrenado con batch size de 2 y 20.000 pasos sobre un dataset específico, lo que puede limitar la generalización a variaciones de iluminación, posiciones de bandeja o configuraciones del brazo.
- Es un modelo especializado en una única tarea (pick-and-place de bandejas con SO-101); no es transferible sin fine-tuning a otras tareas o robots.
- Riesgo de sobreajuste al dataset de entrenamiento y de fallos ante condiciones fuera de distribución.
- No se documentan sesgos, pero al ser un modelo de imitación hereda los sesgos y limitaciones de las demostraciones del dataset.
- No apto para entornos de seguridad crítica sin supervisión humana y validación exhaustiva.
- El repositorio ocupa 17,8 GB, lo que implica requisitos de almacenamiento y ancho de banda considerables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kiteml/v2-tray-pick-place-pi0
- Modelo base: https://huggingface.co/lerobot/pi0_base
- Dataset de entrenamiento: https://huggingface.co/datasets/kiteml2/so101-pickup-tray
- Paper de π0: https://huggingface.co/papers/2410.24164 (arXiv:2410.24164)
- Librería LeRobot: https://github.com/huggingface/lerobot
- Documentación de entrenamiento de Kite: https://docs.kiteml.com/platform-api/training-runs
- Plataforma Kite: https://kiteml.com
