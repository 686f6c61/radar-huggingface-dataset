# kiteml/V3-tray-pick-place-pi05

## Resumen

`kiteml/V3-tray-pick-place-pi05` es una política de robótica (visión-lenguaje-acción) obtenida por ajuste fino del modelo base `lerobot/pi05_base` de LeRobot, que implementa la arquitectura π0.5 descrita en el artículo arXiv 2504.16054. La desarrolla el usuario kiteml (plataforma Kite) y está entrenada sobre el dataset propio `kiteml/so101-v3-tray-pick-place` para la tarea concreta de coger y colocar objetos en una bandeja con un brazo robótico SO-101.

El modelo no es un LLM de propósito general: es un checkpoint de control robótico que consume observaciones multimodales (estado articular de 6 dimensiones y dos cámaras RGB de 480×640) y produce acciones de 6 dimensiones. Su relevancia radica en que demuestra el flujo completo de ajuste fino de una política VLA moderna en hardware de bajo coste (SO-101) y en que publica el pipeline reproducible junto con dataset y código.

El checkpoint tiene 4.143.404.816 parámetros, ocupa 9,4 GB en el repositorio y se distribuye en formato safetensors bajo la librería LeRobot. No se publica tasa de éxito ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política visión-lenguaje-acción π0.5 (base `lerobot/pi05_base`), librería LeRobot |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica como ventana de texto; entrada por observaciones de robot) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Entrada `observation.state` | vector de 6 dimensiones |
| Entrada `observation.images.top` | imagen RGB 3×480×640 |
| Entrada `observation.images.gripper` | imagen RGB 3×480×640 |
| Salida `action` | vector de 6 dimensiones |
| Pasos de entrenamiento | 5.000 |
| Tamaño de lote | 2 |
| Tamaño del repositorio | 9,4 GB |
| Pipeline | robotics |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base`, la implementación en LeRobot de la política π0.5 referenciada en el artículo arXiv 2504.16054. Se trata de una política de tipo visión-lenguaje-acción que combina codificación visual de dos cámaras con el estado propioceptivo del brazo para predecir directamente el vector de acción de 6 grados de libertad. Los detalles internos de la arquitectura (número de capas, mecanismo de atención, tokenizador de acciones) no están documentados en la model card y deben consultarse en el artículo y en el repositorio de LeRobot.

El ajuste fino se realizó sobre el dataset `kiteml/so101-v3-tray-pick-place` durante 5.000 pasos con tamaño de lote 2. No se indica en la información disponible si hubo etapas de RLHF, DPO u otro tipo de optimización posterior, ni el número total de tokens o episodios de entrenamiento. Tampoco se documenta ninguna innovación técnica específica de este checkpoint más allá de la propia arquitectura π0.5 heredada del modelo base.

## Capacidades

- Control robótico de coger y colocar (pick and place) sobre una bandeja con el brazo SO-101.
- Política condicionada por visión: dos flujos de imagen RGB (cámara superior y cámara de pinza) a 480×640.
- Entrada propioceptiva de 6 dimensiones (estado articular) y salida de acción de 6 dimensiones.
- Ejecución de tareas de manipulación de un solo brazo en el entorno para el que fue entrenado.
- Integración nativa con LeRobot mediante `get_policy_class("pi05")` y pre/postprocesadores.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, razonamiento textual ni capacidades multilingües: es un modelo de acción, no de conversación.
- No se documenta modo de razonamiento explícito (etiquetas think) ni capacidades de audio.

## Casos de uso

- Automatización de laboratorio: el modelo puede ejecutar la tarea de coger y colocar en bandeja sobre el brazo SO-101 dentro del montaje del repositorio `kite-ml/open-source-bio-lab`, sirviendo como política de referencia para protocolos repetitivos de manipulación.
- Punto de partida para ajuste fino propio: al estar construido sobre `lerobot/pi05_base` y publicarse el dataset y el código, se puede reentrenar con nuevos episodios para tareas de pick and place distintas manteniendo el mismo esquema de observaciones (estado de 6 dimensiones y dos cámaras 480×640).
- Evaluación de pipelines VLA en hardware de bajo coste: permite medir latencia, robustez y tasa de éxito de una política π0.5 en un brazo SO-101 real antes de escalar a plataformas más caras.
- Docencia e investigación en robótica: el checkpoint y el dataset asociado sirven para estudiar cómo se comporta una política VLA ajustada con solo 5.000 pasos y lote 2, y para reproducir el flujo completo de LeRobot.
- Integración en celdas de clasificación de piezas: la salida de acción de 6 dimensiones permite conectar la política a un controlador del brazo para tareas de recogida y depósito en bandejas.
- Prototipado de demostraciones reproducibles: el repositorio de código abierto asociado facilita montar una demo física del montaje y comparar checkpoints alternativos entrenados con el mismo dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La propia model card indica explícitamente que no se publica tasa de éxito para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un checkpoint de 4.143.404.816 parámetros en precisión completa (fp32) requeriría del orden de 16,6 GB solo para pesos, y en fp16/bf16 alrededor de 8,3 GB; estas cifras son estimaciones a partir del número de parámetros y no datos publicados del autor.
- GPU recomendadas: no disponible. No se especifica hardware de entrenamiento ni de inferencia.
- Compatibilidad con GPU de consumo: no confirmada; por el tamaño del checkpoint, cabría esperar necesidad de GPU con al menos 12-16 GB de VRAM en precisiones reducidas, pero no hay dato publicado.
- Opciones de despliegue: LeRobot (librería oficial indicada en la model card), con carga mediante `get_policy_class("pi05").from_pretrained(repo_id)`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de política robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entradas | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kiteml/V3-tray-pick-place-pi05` | 4.143.404.816 | Estado 6D + 2 imágenes 480×640 | Tasa de éxito no publicada | no disponible | Hugging Face (LeRobot) |
| `lerobot/pi05_base` | no disponible | Política π0.5 base | no disponible | no disponible | Hugging Face (LeRobot) |
| Otros checkpoints de `kite-ml/open-source-bio-lab` | no disponible | Mismo esquema de observaciones | no disponible | no disponible | GitHub / Hugging Face |

No se dispone de datos suficientes para comparar rendimiento numérico con alternativas de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al estar entrenado con un dataset propio y reducido (5.000 pasos, lote 2), la política probablemente está especializada en la configuración exacta de cámara, iluminación y objetos del dataset `kiteml/so101-v3-tray-pick-place`.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de acciones erróneas fuera de la distribución de entrenamiento, sin métricas publicadas que lo cuantifiquen.
- Limitaciones de contexto o idioma: no aplica ventana de contexto textual; las entradas están fijadas a estado de 6 dimensiones y dos imágenes de 480×640.
- Restricciones de licencia: la licencia no está disponible en la información proporcionada, por lo que no se puede confirmar el uso comercial; conviene consultar la licencia del modelo base `lerobot/pi05_base` y del dataset antes de desplegarlo.
- Caveat para producción: la model card declara que no se publica tasa de éxito para este checkpoint, por lo que no hay evidencia cuantitativa de fiabilidad; además, el número de descargas (4) y de likes (0) indica que es un checkpoint reciente y poco validado por la comunidad.
- Dependencia fuerte de LeRobot: el uso requiere la librería LeRobot y sus pre/postprocesadores; no se documentan exportaciones a otros formatos de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kiteml/V3-tray-pick-place-pi05
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/kiteml/so101-v3-tray-pick-place
- Artículo π0.5: https://huggingface.co/papers/2504.16054
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Repositorio del montaje, dataset y políticas: https://github.com/kite-ml/open-source-bio-lab
- Documentación de entrenamiento de Kite: https://docs.kiteml.com/platform-api/training-runs
- Plataforma Kite: https://kiteml.com
