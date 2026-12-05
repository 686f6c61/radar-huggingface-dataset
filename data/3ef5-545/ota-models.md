# 3EF5-545/ota-models

## Resumen

OpenThermalAction Models (OTA) es una coleccion de pesos entrenados para el conjunto de datos OpenThermalAction, orientada al reconocimiento de acciones a partir de esqueletos extraidos de imagenes termicas. El repositorio lo publica el usuario 3EF5-545 y agrupa dos bloques: siete arquitecturas de reconocimiento de accion basadas en esqueleto (AAGCN, CTRGCN, MSG3D, STGCN, STGCN++, SkateFormer y SkeletonMamba) y un modelo YOLO11x de estimacion de pose para la extraccion de keypoints.

No se trata de un modelo de lenguaje: no hay pesos de tipo transformer generativo, ni tokenizador, ni ventana de contexto textual. El interes esta en que cubre una tarea de vision concreta (reconocimiento de accion sobre esqueleto en espectro termico) con siete arquitecturas comparables entrenadas en dos regimenes (desde cero y fine-tuning), lo que facilita la evaluacion cruzada de metodos GCN, transformers y SSM sobre el mismo dataset.

El repositorio ocupa 0,4 GB y se distribuye bajo licencia AGPL-3.0. No se han publicado metricas, tamanos de parametros ni detalles del dataset en la informacion disponible, por lo que la ficha se limita a lo que la model card declara.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multiple: AAGCN, CTRGCN, MSG3D, STGCN, STGCN++, SkateFormer, SkeletonMamba (reconocimiento de accion sobre esqueleto) + YOLO11x-pose (estimacion de pose) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pth` (PyTorch) para los modelos de esqueleto; `.pt` para YOLO11x-pose |

## Arquitectura y entrenamiento

El repositorio contiene siete arquitecturas de reconocimiento de accion basadas en esqueleto. AAGCN, STGCN, STGCN++, MSG3D y CTRGCN son redes de grafos sobre esqueleto (graph convolutional networks) que modelan las articulaciones como nodos y los huesos como aristas. SkateFormer es una arquitectura basada en transformer con atencion sobre particiones del esqueleto. SkeletonMamba emplea un modelo de espacio de estados (SSM) aplicado a secuencias de keypoints. Cada una se distribuye en dos variantes: `trained_from_scratch` (entrenada desde cero sobre OTA) y `fine_tuned` (partiendo de pesos preentrenados, presumiblemente en datasets de esqueleto convencionales).

El modelo de extraccion de keypoints es YOLO11x-pose, la variante extra-large de la familia YOLO11 de Ultralytics, adaptada o empleada para generar los esqueletos a partir de imagenes termicas. No se especifican en la model card el numero de tokens, la composicion del dataset OTA, el numero de clases de accion, ni si se aplicaron tecnicas de aumento o regularizacion. Tampoco se detalla el proceso de entrenamiento (epocas, optimizador, learning rate) mas alla de que los nombres de fichero incluyen la mejor epoca segun top-1 accuracy.

## Capacidades

- Reconocimiento de acciones humanas a partir de secuencias de esqueletos (keypoints 2D o 3D) extraidos de video termico.
- Extraccion de keypoints de pose mediante YOLO11x-pose sobre imagenes termicas.
- Comparacion de siete familias de arquitectura (GCN, transformer, SSM) sobre un mismo dataset.
- Disponibilidad de variantes entrenadas desde cero y con fine-tuning para analisis de transferencia.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No incluye modo thinking, vision generativa ni audio.

## Casos de uso

- Vigilancia perimetral nocturna: el pipeline YOLO11x-pose extrae esqueletos de imagenes termicas y un modelo STGCN o CTRGCN clasifica la accion (por ejemplo, intrusion o merodeo) sin depender de la iluminacion visible.
- Monitorizacion de personas mayores en entornos con poca luz: deteccion de caidas o inmovilidad a partir de la secuencia de keypoints termicos, donde una camara RGB fallaria.
- Analisis de seguridad industrial en zonas con humo o poca visibilidad: el reconocimiento sobre esqueleto es robusto a la apariencia y funciona con la senal termica.
- Investigacion en reconocimiento de accion multimodal: el repositorio permite comparar GCN, transformer y SSM sobre el mismo conjunto OTA, util para publicaciones de benchmark.
- Robotica de servicio en interiores oscuros: clasificacion de gestos y acciones humanas para interaccion segura usando solo el canal termico.
- Deporte y ergonomia: analisis de movimiento y posturas a partir de keypoints termicos en entornos con iluminacion variable.
- Evaluacion de transferencia: las variantes `fine_tuned` permiten estudiar cuanto se gana partiendo de pesos preentrenados frente a entrenamiento desde cero en dominio termico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los nombres de fichero incluyen la mejor epoca segun top-1 accuracy, pero no se proporcionan los valores numericos ni el numero de clases del dataset OTA.

## Requisitos de hardware

- VRAM estimada: no disponible para los modelos de esqueleto (depende de la arquitectura y del numero de keypoints y frames). YOLO11x-pose requiere tipicamente varios GB de VRAM en FP16, pero no se confirma en la informacion.
- GPU recomendadas: no disponible. Para YOLO11x-pose es habitual una RTX 3090/4090 o superior; para los modelos de esqueleto, una GPU consumer moderna suele bastar, pero no hay datos confirmados.
- Cabe en GPU consumer: probablemente si para los modelos de esqueleto; no confirmado para YOLO11x-pose.
- Opciones de despliegue: los pesos `.pth` se cargan con PyTorch; YOLO11x-pose puede ejecutarse con Ultralytics. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Arquitecturas | Licencia | Disponibilidad |
|---|---|---|---|---|
| OTA Models (este repo) | Reconocimiento de accion sobre esqueleto termico + pose | 7 (GCN, transformer, SSM) + YOLO11x-pose | AGPL-3.0 | Hugging Face, 0 descargas |
| NTU RGB+D pretrained models (varios autores) | Reconocimiento de accion sobre esqueleto RGB-D | STGCN, CTRGCN, etc. | variable | Multiples repos |
| Ultralytics YOLO11-pose | Estimacion de pose | CNN | AGPL-3.0 | Hugging Face / GitHub |
| MMPose (OpenMMLab) | Estimacion de pose y accion | multiple | Apache-2.0 | GitHub |

La comparativa es orientativa: no se dispone de metricas de OTA para confrontar rendimiento con estas alternativas.

## Limitaciones y advertencias

- Ausencia total de metricas publicadas: no se puede evaluar la calidad de los pesos sin ejecutarlos.
- Dataset OTA no descrito en la model card: se desconoce el numero de clases, sujetos, condiciones termicas y protocolo de evaluacion.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad.
- Licencia AGPL-3.0: impone obligaciones de liberacion de codigo si se ofrece el modelo como servicio en red; revisar antes de uso comercial.
- Riesgo de sobreajuste al dominio termico concreto del dataset; la generalizacion a otras camaras o rangos termicos no esta documentada.
- YOLO11x-pose esta entrenado originalmente en imagenes visibles; su rendimiento en termico depende del ajuste realizado, no detallado.
- No apto para tareas de lenguaje, agentes ni generacion de texto.
- Sin informacion sobre sesgos, robustez ante oclusiones o calidad de los keypoints en condiciones adversas.

## Enlaces

- Hugging Face: https://huggingface.co/3EF5-545/ota-models
- Ultralytics YOLO11 (familia del modelo de pose): https://github.com/ultralytics/ultralytics
- Repositorio de referencia STGCN: https://github.com/open-mmlab/mmskeleton
- Repositorio de referencia CTRGCN: https://github.com/Uason-Chen/CTR-GCN
- Repositorio de referencia SkateFormer: no disponible en la informacion proporcionada
- Repositorio de referencia SkeletonMamba: no disponible en la informacion proporcionada
