# kiteml/G1-ego-test-pi0_fast

## Resumen

`kiteml/G1-ego-test-pi0_fast` es una política robótica basada en la arquitectura π0-FAST, ajustada por kiteml a partir del checkpoint base `lerobot/pi0fast-base`. El modelo está especializado en una tarea concreta de manipulación: introducir una tostada en una tostadora utilizando el robot humanoide Unitree G1 equipado con manos Dex3. Se entrenó sobre el dataset `unitreerobotics/G1_Dex3_ToastedBread_Dataset` durante 5.000 pasos con tamaño de lote 1.

Se trata de un modelo de tipo vision-language-action (VLA) que consume observaciones multimodales (estado articular de 28 dimensiones y cuatro cámaras RGB de 480×640) y produce un vector de acción de 28 dimensiones. Su relevancia es acotada: es un checkpoint experimental de un único investigador, con 5 descargas y sin tasa de éxito publicada, útil como referencia para reproducción de pipelines de entrenamiento con LeRobot y Kite más que como componente listo para producción.

Los metadatos del Hub indican 3.449.982.704 parámetros totales y un tamaño de repositorio de 7,7 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | π0-FAST (política vision-language-action sobre transformer, según el paper 2501.09747) |
| Parametros totales | 3.449.982.704 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (modelo de robótica, no de texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Librería | lerobot |
| Pipeline | robotics |
| Modelo base | lerobot/pi0fast-base |
| Dataset de entrenamiento | unitreerobotics/G1_Dex3_ToastedBread_Dataset |
| Entrada `observation.state` | 28 |
| Entrada `observation.images.cam_left_high` | 3×480×640 |
| Entrada `observation.images.cam_right_high` | 3×480×640 |
| Entrada `observation.images.cam_left_wrist` | 3×480×640 |
| Entrada `observation.images.cam_right_wrist` | 3×480×640 |
| Salida `action` | 28 |

## Arquitectura y entrenamiento

El modelo deriva de π0-FAST, una política VLA presentada en el paper arXiv 2501.09747. La arquitectura combina un backbone de tipo transformer con codificación visual de cuatro vistas de cámara y un decodificador de acciones continuas; el prefijo "FAST" hace referencia al esquema de tokenización de acciones eficiente propuesto en dicho trabajo. No se dispone en la información proporcionada de detalles adicionales sobre el número de capas, dimensión oculta, mecanismo de atención o si incorpora componentes de tipo flow matching o autoregresivos.

El ajuste se realizó desde `lerobot/pi0fast-base` durante 5.000 pasos con tamaño de lote 1 sobre el dataset `unitreerobotics/G1_Dex3_ToastedBread_Dataset`, que contiene demostraciones teleoperadas de la tarea de tostada. No se documenta el número total de tokens, la composición del dataset, ni si hubo etapas de RLHF, DPO o refuerzo por imitación más allá del ajuste supervisado estándar de LeRobot. Tampoco se especifica la configuración de aumento de datos, precisión de entrenamiento ni hardware empleado.

## Capacidades

- Generación de acciones robóticas continuas de 28 dimensiones a partir de observaciones multimodales.
- Fusión de cuatro cámaras RGB (dos de cabeza y dos de muñeca) con el estado articular del robot.
- Ejecución de una política de imitación entrenada para una única tarea: colocar una tostada en una tostadora con el Unitree G1 y manos Dex3.
- Integración nativa con la librería LeRobot mediante `get_policy_class("pi0_fast")` y los pre/postprocesadores asociados.
- No dispone de capacidades de generación de texto, razonamiento simbólico, código, matemáticas, tool calling ni agentes multi-paso.
- No se documentan capacidades multilingües ni modos de "thinking".

## Casos de uso

- Reproducción de experimentos de imitación: el checkpoint sirve como referencia para validar que un pipeline de LeRobot con π0-FAST carga, preprocesa y ejecuta correctamente sobre el dataset G1_Dex3_ToastedBread.
- Punto de partida para ajuste fino adicional: al estar construido sobre `lerobot/pi0fast-base`, puede reentrenarse con más pasos o con datasets ampliados de manipulación con manos Dex3.
- Evaluación comparativa de políticas VLA: útil como baseline interno frente a otras políticas entrenadas sobre el mismo dataset para medir diferencias de arquitectura o hiperparámetros.
- Investigación en manipulación bimanual con humanoides: las cuatro vistas (cabeza y muñecas) y las 28 dimensiones de acción permiten estudiar coordinación entre brazos y manos diestras en tareas de precisión.
- Docencia y demostraciones de pipelines de robótica con LeRobot: el ejemplo de código de la model card permite ilustrar el ciclo completo carga-preprocesado-inferencia.
- Integración en simuladores o gemelos digitales del Unitree G1: el modelo puede ejecutarse en entornos simulados que repliquen las observaciones esperadas antes de trasladarlo a hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se publica tasa de éxito para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 7,7 GB en safetensors; en precisión nativa (probablemente bf16/fp16) se requiere del orden de 8-10 GB de VRAM, más el coste de procesar cuatro imágenes de 480×640 por paso.
- GPU recomendadas: no disponible en la documentación; por tamaño, cabría en GPUs de gama alta para consumidor (RTX 4090, 24 GB) y en aceleradores de datacenter (A100, H100) sin problema.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3090/4090 (24 GB) y en GPUs con 16 GB si se aplica cuantización o se reduce el número de vistas, aunque no se documenta soporte de cuantización.
- Opciones de despliegue: LeRobot (librería oficial referenciada en la model card). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política robótica.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kiteml/G1-ego-test-pi0_fast | 3.449.982.704 | no disponible | Política VLA para G1 + Dex3 (tostada) | no disponible | Hugging Face (5 descargas) |
| lerobot/pi0fast-base | no disponible | no disponible | Base π0-FAST sin ajuste a tarea | no disponible | Hugging Face |
| Otros checkpoints π0-FAST en LeRobot | no disponible | no disponible | Políticas VLA para distintas tareas | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Tasa de éxito no publicada: no hay evidencia cuantitativa de que la política funcione de forma fiable en la tarea.
- Entrenamiento muy corto (5.000 pasos, batch 1): es probable que el ajuste esté lejos de converger y que la política generalice mal fuera de las condiciones del dataset.
- Especialización extrema: solo cubre la tarea de tostada con el G1 y manos Dex3; no es un modelo de propósito general.
- Dependencia fuerte del hardware y de la configuración de cámaras: las cuatro vistas y el vector de estado de 28 dimensiones deben coincidir exactamente con las del dataset.
- Riesgo de sobreajuste al dataset de demostraciones y de degradación ante cambios de iluminación, posición de la tostadora o variaciones de la escena.
- Sin información sobre sesgos, idiomas ni evaluación de seguridad; al ser un modelo de robótica física, los fallos pueden implicar daños materiales o riesgo para personas si se despliega en hardware real sin supervisión.
- Repositorio con muy poca tracción (5 descargas, 0 likes): no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kiteml/G1-ego-test-pi0_fast
- Modelo base: https://huggingface.co/lerobot/pi0fast-base
- Dataset: https://huggingface.co/datasets/unitreerobotics/G1_Dex3_ToastedBread_Dataset
- Paper π0-FAST: https://huggingface.co/papers/2501.09747
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Kite (plataforma de entrenamiento): https://kiteml.com
- Documentación de entrenamiento de Kite: https://docs.kiteml.com/platform-api/training-runs
