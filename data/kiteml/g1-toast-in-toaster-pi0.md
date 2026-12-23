# kiteml/g1-toast-in-toaster-pi0

## Resumen

`kiteml/g1-toast-in-toaster-pi0` es una política robótica basada en la arquitectura π0 (pi-zero) de Physical Intelligence, publicada por Kite ML y ajustada para la tarea concreta de introducir una tostada en una tostadora con un robot humanoide Unitree G1 equipado con manos Dex3. El modelo parte de `lerobot/pi0_base` y se ha entrenado sobre el dataset `unitreerobotics/G1_Dex3_ToastedBread_Dataset` durante 20.000 pasos con tamaño de lote 2.

La relevancia de esta ficha es acotada: no es un modelo de propósito general, sino un checkpoint de imitación específico para una tarea de manipulación diestra. Aun así, resulta útil como ejemplo reproducible de cómo se adapta una política π0 a un robot humanoide con manos de múltiples dedos mediante la librería LeRobot, y como referencia de los requisitos de entrada y salida (28 dimensiones de estado y acción, cuatro cámaras a 480×640).

El modelo tiene 4.028.019.472 parámetros según los metadatos del Hub y ocupa 17,8 GB en el repositorio. No se publica tasa de éxito ni licencia explícita, lo que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | π0 (visión-lenguaje-acción, basada en `lerobot/pi0_base`); detalles internos no disponibles |
| Parametros totales | 4.028.019.472 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo de robótica, no de texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Modelo base | `lerobot/pi0_base` |
| Dataset de entrenamiento | `unitreerobotics/G1_Dex3_ToastedBread_Dataset` |
| Pasos de entrenamiento | 20.000 |
| Tamaño de lote | 2 |
| Entrada `observation.state` | vector de 28 dimensiones |
| Entrada de imagen | 4 cámaras, cada una 3×480×640 (`cam_left_high`, `cam_right_high`, `cam_left_wrist`, `cam_right_wrist`) |
| Salida `action` | vector de 28 dimensiones |
| Tamaño del repositorio | 17,8 GB |
| Descargas / likes | 10 / 0 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (finetune) de `lerobot/pi0_base`, la implementación en LeRobot de la política π0 descrita en el paper arXiv:2410.24164. π0 se plantea como un modelo de visión-lenguaje-acción que toma observaciones multimodales (imágenes de cámaras e información propioceptiva del robot) y produce acciones continuas de control. La model card no detalla la arquitectura interna del checkpoint (número de capas, mecanismo de atención, uso de flow matching, etc.), por lo que esos datos deben consultarse en el paper original y en la ficha de `lerobot/pi0_base`.

El entrenamiento se realizó con Kite ML sobre el dataset `unitreerobotics/G1_Dex3_ToastedBread_Dataset`, con 20.000 pasos y batch size 2. No se especifican hiperparámetros adicionales (tasa de aprendizaje, optimizador, precisión, número de épocas) ni si hubo aumentos de datos. Tampoco se documenta un proceso de RLHF/DPO, algo esperable en una política de imitación robótica. La configuración de entradas y salidas confirma que el modelo consume 28 valores de estado (articulaciones y manos Dex3 del Unitree G1) y cuatro vistas de cámara, y emite 28 valores de acción en el mismo espacio.

## Capacidades

- Control robótico de manipulación: genera acciones continuas de 28 dimensiones para el robot humanoide Unitree G1 con manos Dex3.
- Percepción multimodal: procesa cuatro cámaras simultáneas (dos de alta vista y dos de muñeca) a resolución 480×640.
- Política de imitación para una tarea específica: introducir una tostada en una tostadora.
- Integración con LeRobot: carga mediante `get_policy_class("pi0").from_pretrained(...)` y procesadores pre/post creados con `make_pre_post_processors`.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de un LLM.
- No dispone de capacidades multilingües ni de generación de texto.
- No se documenta modo de razonamiento (thinking), visión generalista ni audio.

## Casos de uso

- Investigación en manipulación diestra: el checkpoint sirve como punto de partida para estudiar el ajuste de políticas π0 a manos de múltiples dedos (Dex3) en un humanoide, comparando curvas de entrenamiento y comportamiento frente a `lerobot/pi0_base`.
- Reproducción de experimentos: permite replicar el pipeline de entrenamiento con Kite ML sobre el dataset `G1_Dex3_ToastedBread_Dataset` y verificar los pasos y el batch size publicados.
- Base para nuevos finetunes: al estar en LeRobot y en safetensors, se puede reutilizar como inicialización para tareas relacionadas con manipulación de objetos en el mismo robot, aunque el autor recomienda partir de `lerobot/pi0_base`.
- Evaluación de infraestructura de inferencia robótica: útil para medir latencia y throughput de una política π0 de ~4.000 millones de parámetros con cuatro cámaras de entrada en el hardware disponible.
- Docencia y demostraciones: ejemplo didáctico de cómo se estructura una política de robótica en LeRobot (features de observación, acción, pre/postprocesadores).
- Integración en simulación o banco de pruebas: permite validar el formato de entrada/salida (28+4×3×480×640 → 28) antes de desplegar en el robot físico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se publica tasa de éxito para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Como referencia orientativa, un modelo de ~4.000 millones de parámetros en safetensors ocupa del orden de 8 GB en fp16/bf16 solo en pesos, a lo que hay que sumar activaciones y el procesamiento de cuatro imágenes de 480×640 por paso; no se ha confirmado la precisión de despliegue.
- GPU recomendadas: no especificadas. Por tamaño de pesos, cabría esperar GPU de gama alta con al menos 16-24 GB de VRAM, pero el autor no lo documenta.
- Cabe en GPU de consumo: no confirmado; dependerá de la cuantización y del soporte de LeRobot/π0 para precisiones reducidas.
- Opciones de despliegue: la única vía documentada es LeRobot (`lerobot.policies.factory.get_policy_class("pi0")`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de política robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kiteml/g1-toast-in-toaster-pi0` | 4.028.019.472 | no disponible | Manipulación (tostada en tostadora, G1 + Dex3) | no disponible | Hugging Face (10 descargas) |
| `lerobot/pi0_base` | no disponible en esta ficha | no disponible | Política π0 base, propósito general robótico | no disponible | Hugging Face (modelo base citado) |
| Otros finetunes π0 en LeRobot | no disponible | no disponible | Tareas robóticas específicas | variable | Hugging Face |

No se dispone de datos suficientes para comparar rendimiento numérico con alternativas; el autor no publica tasa de éxito ni métricas de evaluación.

## Limitaciones y advertencias

- Tarea extremadamente específica: el checkpoint está ajustado para una única tarea (tostada en tostadora) y un robot concreto (Unitree G1 con manos Dex3); no generaliza a otras tareas ni morfologías sin reentrenamiento.
- Sin métricas de éxito publicadas: no hay evidencia cuantitativa de fiabilidad en el robot real.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene consultar con el autor antes de cualquier despliegue productivo.
- Dataset y sesgos: el comportamiento hereda los sesgos y la distribución del dataset `unitreerobotics/G1_Dex3_ToastedBread_Dataset` (condiciones de iluminación, posiciones de la tostada, variabilidad de la escena), no documentados en la ficha.
- Riesgo de alucinación en el sentido de acciones fuera de distribución: como política de imitación, puede producir acciones no válidas ante observaciones novedosas; no hay análisis de seguridad publicado.
- Dependencia de LeRobot: la carga requiere la librería LeRobot y sus procesadores pre/post; no hay formatos alternativos documentados.
- Tamaño del repositorio elevado (17,8 GB) para un checkpoint de una sola tarea.
- Sin información sobre idiomas, contexto o cuantizaciones, porque no aplican o no se han documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kiteml/g1-toast-in-toaster-pi0
- Modelo base: https://huggingface.co/lerobot/pi0_base
- Dataset: https://huggingface.co/datasets/unitreerobotics/G1_Dex3_ToastedBread_Dataset
- Paper π0 (arXiv:2410.24164): https://huggingface.co/papers/2410.24164
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Documentación de Kite para entrenamiento: https://docs.kiteml.com/platform-api/training-runs
- Kite ML: https://kiteml.com
