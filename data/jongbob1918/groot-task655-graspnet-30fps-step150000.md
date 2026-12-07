# jongbob1918/groot-task655-graspnet-30fps-step150000

## Resumen

GR00T Task 655 es un fine-tuning del modelo fundacional de robótica NVIDIA GR00T-N1.7-3B, publicado por el usuario jongbob1918 en Hugging Face. Se trata de un checkpoint de entrenamiento (step global 150000) especializado en una tarea concreta de manipulación robótica: agarre o grasping sobre el dataset identificado como task655-graspnet, capturado a 30 FPS. El modelo mantiene la arquitectura original Gr00tN1d7 del modelo base y conserva sus 3.144.016.000 parámetros, por lo que no es un modelo nuevo sino una adaptación de pesos para una política visuomotora específica.

El interés de esta publicación es doble. Por un lado, ejemplifica el flujo de trabajo típico de fine-tuning sobre modelos fundacionales de robótica: se parte de un modelo generalista preentrenado por NVIDIA, se ajusta con un dataset LeRobot propio y se publica el artefacto resultante con sus estadísticas de normalización y configuración de embodiment. Por otro, permite evaluar cómo se comporta GR00T N1.7 cuando se especializa en una única tarea con 310 episodios y 162.964 frames, un volumen modesto que resulta representativo de muchos laboratorios de robótica.

Es relevante ahora porque los modelos fundacionales de robótica (vision-language-action) están pasando de la investigación a flujos de adaptación por tarea, y este checkpoint documenta ese patrón con transparencia sobre qué incluye y qué no incluye el artefacto. El autor declara explícitamente que no se afirma ninguna métrica de rendimiento en la subida, lo que conviene tener en cuenta al evaluarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gr00tN1d7 (vision-language-action, derivada de NVIDIA GR00T N1.7) |
| Parametros totales | 3.144.016.000 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bf16 por el dataset de entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (license: other) |
| Formato de pesos | safetensors (dos shards, con index) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Gr00tN1d7 del checkpoint nvidia/GR00T-N1.7-3B, un modelo fundacional de robótica de tipo vision-language-action que combina percepción visual, comprensión de instrucciones en lenguaje natural y generación de acciones motrices. No se dispone en la información proporcionada de detalles adicionales sobre la composición interna de la arquitectura (número de capas, mecanismos de atención, encoder visual o esquema de difusión de acciones), por lo que esos datos deben consultarse en la documentación del modelo base de NVIDIA.

El fine-tuning se realizó sobre el dataset jongbob1918/cyclo-lerobot-task655-graspnet-bf16, con 310 episodios y 162.964 frames muestreados a 30 FPS. El checkpoint corresponde al step global 150000 de entrenamiento. El artefacto incluye los dos shards de pesos originales, el índice, la configuración de modelo, procesador y embodiment, y las estadísticas de normalización. No incluye estado del optimizador, scheduler ni RNG, por lo que no sirve como backup exacto para reanudar el entrenamiento. No se documenta en la información disponible si hubo RLHF, DPO u otras fases de alineación posteriores al ajuste supervisado.

## Capacidades

- Generación de políticas visuomotoras para tareas de manipulación robótica, en concreto agarre (grasping) sobre el entorno del dataset task655-graspnet.
- Procesamiento conjunto de observaciones visuales e instrucciones, heredado del modelo base GR00T N1.7.
- Control a 30 FPS, coincidiendo con la tasa de muestreo del dataset de entrenamiento.
- Integración con el ecosistema LeRobot para carga de datos y despliegue de políticas.
- Capacidades de lenguaje natural y razonamiento del modelo base: no verificadas en este checkpoint especializado.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible para este fine-tuning.
- Capacidades multilingües: no disponible.

## Casos de uso

- Automatización de agarre en líneas de montaje: el modelo puede generar políticas de grasping sobre objetos del dominio task655-graspnet, adecuado porque ha sido ajustado específicamente con 310 episodios de esa tarea a 30 FPS.
- Investigación en aprendizaje por imitación: sirve como punto de partida reproducible para comparar estrategias de fine-tuning sobre GR00T N1.7, ya que documenta dataset, step y configuración de embodiment.
- Prototipado rápido en laboratorios con LeRobot: al incluir configuración de procesador y estadísticas de normalización, puede cargarse directamente en pipelines LeRobot para pruebas de política.
- Benchmark interno de modelos VLA: permite medir la degradación o especialización de GR00T N1.7 al pasar de un modelo generalista a uno de tarea única.
- Educación y divulgación: ejemplo didáctico de cómo se publica un checkpoint de robótica con sus artefactos auxiliares y sus limitaciones declaradas.
- Base para ajuste posterior en tareas de agarre relacionadas: al ser un fine-tuning de grasping, puede servir como inicialización para dominios de objetos similares, reduciendo el coste frente a partir del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor declara explícitamente que la subida no afirma ninguna métrica de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 6-7 GB solo para pesos (3.144 millones de parámetros), más el overhead del encoder visual y del procesador, que no se detalla en la información disponible.
- VRAM estimada en cuantización de 8 bits: aproximadamente 3-4 GB para pesos, sujeta a que existan herramientas compatibles con la arquitectura Gr00tN1d7.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs de consumo con 12-16 GB o más (RTX 4080, RTX 4090), aunque la compatibilidad real con el stack de inferencia de GR00T no está documentada en la información proporcionada.
- Despliegue: el ecosistema natural es LeRobot y el stack de NVIDIA GR00T; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI para esta arquitectura.
- Latencia y throughput: no disponible. El modelo está entrenado para operar a 30 FPS, pero no se aportan mediciones de latencia real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GR00T Task 655 (este) | 3.144 M | no disponible | Grasping especializado | NVIDIA Open Model License | Hugging Face, 0 descargas |
| nvidia/GR00T-N1.7-3B | 3.000 M aprox. (3B) | no disponible | VLA generalista | NVIDIA Open Model License | Hugging Face, modelo base |
| Otros fine-tunes de GR00T N1.7 | no disponible | no disponible | Variable por tarea | NVIDIA Open Model License | no disponible |

La comparativa con alternativas de otros fabricantes (por ejemplo, modelos VLA de OpenVLA u Open X-Embodiment) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está ajustado para una única tarea (task655-graspnet) y su rendimiento fuera de ese dominio no está verificado.
- Sin métricas publicadas: el autor no afirma ningún resultado de evaluación, por lo que no hay evidencia cuantitativa de calidad.
- Artefacto no reanudable: no incluye estado de optimizador, scheduler ni RNG, por lo que no permite reanudar el entrenamiento de forma exacta.
- Riesgo de sobreajuste: con 310 episodios y 162.964 frames, el volumen es modesto para un modelo de 3.000 millones de parámetros; conviene validar en entornos reales antes de producción.
- Licencia restrictiva: la NVIDIA Open Model License impone condiciones específicas para uso comercial y redistribución; debe revisarse antes de cualquier despliegue productivo.
- Idiomas y contexto: no disponibles, lo que impide evaluar el comportamiento multilingüe o la ventana de contexto efectiva.
- Sesgos: no documentados en la información disponible; los sesgos del modelo base GR00T N1.7 se heredan y no se han caracterizado en este fine-tuning.
- Sin soporte confirmado en stacks de inferencia estándar: la integración con vLLM, llama.cpp u Ollama no está documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jongbob1918/groot-task655-graspnet-30fps-step150000
- Dataset de entrenamiento: https://huggingface.co/datasets/jongbob1918/cyclo-lerobot-task655-graspnet-bf16
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
