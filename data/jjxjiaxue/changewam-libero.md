# jjxjiaxue/ChangeWAM-LIBERO

## Resumen

ChangeWAM-LIBERO es un checkpoint de política robótica (world-action model) entrenado por jjxjiaxue sobre el conjunto de tareas LIBERO y publicado en Hugging Face. El modelo combina el marco 4D-WAM con ChangeWAM, una técnica de guiado bidireccional de cambios para world-action models, y se distribuye como un único archivo `changewam_libero.safetensors` de 12,1 GB junto con los scripts de inferencia y evaluación del repositorio ChangeWAM.

La política recibe como entrada imágenes RGB frontal y de muñeca, el estado del robot y una instrucción en lenguaje natural, y produce 32 acciones de 7 dimensiones propias de LIBERO, con replanificación cada 10 acciones y 10 pasos de denoising sin generar vídeo futuro. El checkpoint contiene la política entrenada y las cabezas de predicción, pero requiere cargar por separado el VAE congelado y el codificador de texto de Wan.

Su relevancia radica en la evaluación zero-shot: el mismo checkpoint entrenado en LIBERO se evalúa sin ajuste adicional en LIBERO-Plus (80,25 % de tasa de éxito media en 10.030 casos) y LIBERO-Pro (51,60 % global en 8.000 ensayos), lo que permite medir la generalización ante cambios de objeto, posición, semántica y tarea en manipulación robótica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-action model (4D-WAM + ChangeWAM) con política de difusión de acciones y cabezas de predicción; requiere VAE y codificador de texto congelados de Wan |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (condicionado por instrucción de lenguaje e historial de observaciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (`changewam_libero.safetensors`, 12,1 GB) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma de world-action model: una política que predice acciones robóticas condicionada por observaciones visuales (cámara frontal y de muñeca), el estado del robot y una instrucción en lenguaje natural. ChangeWAM introduce un mecanismo de guiado bidireccional de cambios (bidirectional change guidance) descrito en el artículo arXiv:2611.36356, que orienta el proceso de denoising hacia la transición de estado relevante para la tarea. La inferencia de acciones emplea 10 pasos de denoising y no genera vídeo futuro, lo que reduce el coste computacional frente a variantes que sí lo hacen.

El checkpoint se entrenó sobre LIBERO y se evaluó sin fine-tuning adicional en LIBERO-Plus y LIBERO-Pro. La salida son 32 acciones de 7 dimensiones, con replanificación cada 10 acciones. Los datos concretos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. El repositorio ChangeWAM incluye la configuración del modelo (`libero.json`) y las estadísticas de normalización (`libero_stats.json`).

## Capacidades

- Predicción de acciones robóticas de 7 dimensiones en el formato específico de LIBERO, con horizonte de 32 acciones y replanificación cada 10.
- Condicionamiento multimodal: imágenes RGB frontal y de muñeca, estado del robot e instrucción en lenguaje natural.
- Ejecución de tareas de manipulación en los suites Spatial, Object, Goal y Long de LIBERO.
- Generalización zero-shot a variantes de benchmark (LIBERO-Plus y LIBERO-Pro) sin ajuste adicional.
- Inferencia eficiente sin generación de vídeo futuro (10 pasos de denoising).
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Evaluación de manipulación robótica en simulación: ejecutar el checkpoint sobre LIBERO-Plus y LIBERO-Pro con semilla 42, 30 pasos de asentamiento y los límites de pasos indicados (400 para Spatial, Object y Goal; 700 para Long) para reproducir las tasas de éxito publicadas.
- Línea base para investigación en world-action models: usar el checkpoint como referencia al comparar nuevas técnicas de guiado de cambios o de predicción de acciones sobre LIBERO.
- Estudio de robustez ante cambios de distribución: analizar el rendimiento por categoría de shift en LIBERO-Pro (Object 84,65 %, Semantic 96,50 %, Position 2,20 %, Task 23,05 %) para identificar puntos débiles del modelo.
- Desarrollo de pipelines de control con replanificación: integrar la política en un bucle cerrado que replanifica cada 10 acciones usando observaciones RGB y estado del robot.
- Prototipado de tareas de manipulación con instrucciones en lenguaje natural: alimentar el modelo con instrucciones de las tareas LIBERO para obtener trayectorias de acciones.
- Validación de exportación y reproducibilidad: emplear las notas de validación del repositorio para verificar la correcta carga de pesos, normalización y assets congelados antes de desplegar.

## Benchmarks y rendimiento

LIBERO-Plus (seed 42, 30 pasos de asentamiento, 10.030 casos con igual peso por suite):

| Suite | Éxitos | Casos | Tasa de éxito (%) |
|---|---:|---:|---:|
| Spatial | 2.137 | 2.402 | 88,97 |
| Object | 2.239 | 2.518 | 88,92 |
| Goal | 1.809 | 2.591 | 69,82 |
| Long | 1.846 | 2.519 | 73,28 |
| Media | | | **80,25** |

LIBERO-Pro (protocolo de cuatro categorías que excluye Environment, 160 variantes de tarea con 50 estados iniciales cada una):

| Shift | Éxitos | Ensayos | Tasa de éxito (%) |
|---|---:|---:|---:|
| Object | 1.693 | 2.000 | 84,65 |
| Position | 44 | 2.000 | 2,20 |
| Semantic | 1.930 | 2.000 | 96,50 |
| Task | 461 | 2.000 | 23,05 |
| Global | 4.128 | 8.000 | **51,60** |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al tratarse de un modelo de robótica y no de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint ocupa 12,1 GB en safetensors y requiere además el VAE y el codificador de texto congelados de Wan, por lo que el consumo total supera el tamaño del archivo de pesos.
- GPU recomendadas: no disponibles en la información proporcionada; el repositorio exige Python 3.11 con una instalación de PyTorch con CUDA.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del checkpoint (12,1 GB) más los componentes congelados hace improbable su ejecución en GPUs de consumo con menos de 24 GB de VRAM.
- Opciones de despliegue: inferencia mediante el repositorio ChangeWAM (`pip install -e .`), descarga de pesos con `huggingface_hub>=1.0` y assets congelados de Wan; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El checkpoint pertenece a la categoría de políticas robóticas world-action evaluadas en LIBERO; no se han incluido resultados de alternativas como OpenVLA, π0 u otros modelos de manipulación en la documentación disponible, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- El formato de acciones, la disposición de cámaras y la normalización son específicos de LIBERO; usar el checkpoint en otro robot requiere una adaptación adecuada.
- El rendimiento cae drásticamente en los shifts Position (2,20 %) y Task (23,05 %) de LIBERO-Pro, lo que indica poca robustez ante cambios de posición inicial y de definición de tarea.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial ni las restricciones de redistribución.
- El modelo solo soporta inglés en las instrucciones.
- Requiere cargar por separado el VAE congelado y el codificador de texto de Wan; no es un checkpoint autocontenido.
- No se documentan sesgos, tasas de alucinación ni comportamiento fuera del dominio de simulación LIBERO.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso comunitario ni mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/jjxjiaxue/ChangeWAM-LIBERO
- Repositorio GitHub: https://github.com/jjxjiaxue/ChangeWAM
- Configuración del modelo: https://github.com/jjxjiaxue/ChangeWAM/blob/main/configs/libero.json
- Estadísticas de normalización: https://github.com/jjxjiaxue/ChangeWAM/blob/main/configs/libero_stats.json
- Guía de evaluación: https://github.com/jjxjiaxue/ChangeWAM/blob/main/docs/EVALUATION.md
- Notas de validación: https://github.com/jjxjiaxue/ChangeWAM/blob/main/validation/README.md
- Artículo arXiv: https://arxiv.org/abs/2611.36356
- Código de LIBERO-Pro: https://github.com/Zxy-MLlab/LIBERO-PRO/tree/eafdb809426b13153aa1e4c42d6601844217dfec
- Datos de tareas LIBERO-Pro: https://huggingface.co/datasets/zhouxueyang/LIBERO-Pro/tree/c86fc3b8293185a6f373677018ff3e37f8391602
