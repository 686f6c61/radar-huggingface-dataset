# Amr-185/VISTA3D-HF

## Resumen

VISTA3D es un modelo de segmentación de imágenes médicas en tres dimensiones (tomografía computarizada, TC) desarrollado originalmente por Project MONAI y reempaquetado para Hugging Face por el usuario Amr-185. Resuelve dos tareas sobre el mismo backbone: segmentación automática de 117 clases anatómicas mediante un prompt de etiqueta (`label_prompt`) y segmentación binaria interactiva mediante clics o puntos en el espacio de la imagen original. El modelo se entrenó con más de 20 conjuntos de datos parciales y tiene un tamaño de repositorio de 0,9 GB en formato safetensors.

Su relevancia radica en combinar en un único modelo la segmentación automática "todo en uno" y la segmentación interactiva zero-shot: permite indicar una clase no vista durante el entrenamiento asignando un índice entre 133 y 254 junto con puntos de referencia. La ficha describe el paquete de Hugging Face, que expone una interfaz de pipeline de tipo transformers sobre el bundle oficial de MONAI. No hay información pública sobre el número de parámetros, la longitud de contexto ni los idiomas soportados, ya que se trata de un modelo de visión 3D y no de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de segmentación 3D de tipo Transformer (VISTA3D); detalles internos no disponibles en la información proporcionada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (modelo de visión 3D, no de lenguaje) |
| Tipos de cuantizacion | no disponible; pesos publicados en safetensors (tamaño de repo 0,9 GB) |
| Idiomas soportados | no disponibles (no aplica, entrada de imagen médica) |
| Licencia | Código: Apache License 2.0. Pesos: NCLS v1 License (ambas combinadas en el archivo LICENSE) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

VISTA3D es un modelo de segmentación para TC 3D entrenado con más de 20 conjuntos de datos parciales y un procesamiento descrito como "más complicado" que el habitual. La model card no detalla la arquitectura interna (número de bloques, tipo de atención, estrategia de parcheado) ni el número de tokens o volúmenes de entrenamiento, por lo que esos datos deben considerarse no disponibles en esta fuente.

La innovación práctica del modelo es la doble modalidad de prompting: `label_prompt` (índice de clase para segmentación automática, admitiendo hasta B objetos en primer plano) y `points`/`point_labels` (coordenadas [N, 3] en el espacio de la imagen original con etiquetas 1 = primer plano, 0 = fondo y -1 = ignorar), que permiten segmentación binaria interactiva de un único objeto. Si no se aporta ningún prompt, el modelo segmenta automáticamente 117 clases definidas por la expresión `set([i+1 for i in range(132)]) - set([2,16,18,20,21,23,24,25,26,27,128,129,130,131,132])`. Para clases nuevas no vistas, se usa un `label_prompt` entre 133 y 254 acompañado obligatoriamente de puntos y etiquetas de punto, lo que habilita segmentación zero-shot.

## Capacidades

- Segmentación automática de 117 clases anatómicas en TC 3D cuando no se proporciona prompt.
- Segmentación guiada por etiqueta de clase (`label_prompt`), con soporte para B objetos en primer plano en una misma pasada cuando B > 1 y no se usan puntos.
- Segmentación interactiva binaria mediante clics o puntos (`points` + `point_labels`) en el espacio de la imagen original.
- Segmentación combinada de un único objeto usando simultáneamente `label_prompt` y puntos (B debe ser 1).
- Segmentación zero-shot de clases no vistas asignando índices entre 133 y 254 con puntos de referencia.
- Exclusión de combinaciones no permitidas: los puntos junto con los índices de clase de Kidney, Lung y Bone (clases 2, 20 y 21) no están admitidos, porque esas clases se subdividen en subcategorías (por ejemplo, riñón izquierdo y derecho).
- Entrada basada en rutas a ficheros NIfTI (`.nii.gz`) procesados por un pipeline de tipo transformers sobre el bundle de MONAI.
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling, agentes ni audio: es exclusivamente un modelo de visión médica 3D.

## Casos de uso

- Segmentación automática de órganos en TC abdominal: enviar el fichero NIfTI con la clave `image` y dejar sin prompt para obtener las 117 clases por defecto, o indicar el índice de clase con `label_prompt` para obtener solo el bazo o el hígado. Adecuado porque el modelo cubre 117 clases de una sola pasada.
- Etiquetado asistido para conjuntos de datos de imagen médica: usar puntos de primer plano y fondo para refinar máscaras de un objeto y acelerar la anotación manual en estudios de segmentación.
- Segmentación interactiva con corrección humana: el modelo acepta puntos con valor -1 para ignorar clics erróneos y combina puntos y etiqueta de clase, lo que permite refinar una segmentación en un único paso con pocas interacciones.
- Segmentación zero-shot de estructuras no incluidas en las 117 clases: asignar un índice entre 133 y 254 y aportar puntos de primer plano y fondo para delimitar una lesión o una estructura anatómica no vista en el entrenamiento.
- Procesado por lotes de volúmenes de consulta: el pipeline acepta una lista de entradas (varios ficheros NIfTI con su prompt), por lo que se puede segmentar un lote de volúmenes en una ejecución sobre GPU.
- Integración en herramientas de anotación o planificación quirúrgica: gracias a la API de pipeline sobre PyTorch y CUDA (`torch.device("cuda:0")`), el modelo puede introducirse como servicio de segmentación detrás de un visor o un script de preprocesado en NIfTI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al artículo arXiv:2406.05285 para los resultados del modelo original, pero no reproduce cifras en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,9 GB en safetensors, lo que da un límite inferior aproximado de ~1 GB solo para pesos, más las activaciones de los volúmenes 3D y el uso de memoria del pipeline (no disponible).
- GPU recomendadas: no especificadas en la información proporcionada; el ejemplo de la model card usa `device=torch.device("cuda:0")`, es decir, una GPU NVIDIA con CUDA.
- Cabida en GPU de consumo: no se puede confirmar con los datos disponibles; el tamaño de pesos (0,9 GB) sugiere que es viable en tarjetas de consumo con memoria suficiente para el volumen de entrada, pero no hay mediciones publicadas.
- Opciones de despliegue: el paquete expone `HuggingFacePipelineHelper("vista3d")` con `init_pipeline(...)` sobre PyTorch; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI (orientados a modelos de lenguaje).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han encontrado modelos comparables en la información proporcionada. Los datos de benchmarks y de parámetros de VISTA3D no están publicados en esta ficha, por lo que no es posible una comparación cuantitativa con alternativas de segmentación 3D (como TotalSegmentator u otros bundles de MONAI).

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VISTA3D (Amr-185/VISTA3D-HF) | no disponible | no disponible | Código Apache 2.0, pesos NCLS v1 | Hugging Face (0 descargas, 0 likes) |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo se entrenó con más de 20 conjuntos parciales de TC, pero la model card no detalla la composición ni la distribución demográfica de esos datos.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de segmentaciones incorrectas o vacías; por ejemplo, si se usa un `label_prompt` entre 133 y 254 sin proporcionar puntos y `point_labels`, el resultado será un tensor de ceros.
- Restricciones de prompting obligatorias: B debe ser 1 si se combinan `label_prompt` y puntos; los puntos no pueden usarse con las clases Kidney, Lung y Bone (2, 20 y 21) porque se subdividen en subcategorías; `points` y `point_labels` deben tener la misma longitud y aportarse juntos.
- Limitaciones de idioma: no aplican, ya que el modelo no procesa texto.
- Restricción de licencia para uso comercial: los pesos se distribuyen bajo NCLS v1 License, que debe revisarse antes de cualquier uso comercial; el código se distribuye bajo Apache 2.0. Ambas licencias están combinadas en el archivo `LICENSE`.
- Caveat para producción: el repositorio tiene 0 descargas y 0 likes y fue creado el 2026-12-30, por lo que no hay evidencia pública de validación ni de mantenimiento; conviene contrastar con el bundle oficial de MONAI en el model zoo antes de desplegarlo.
- La model card utiliza la palabra "hugging face" y un import `hugging_face_pipeline` no estándar, lo que sugiere un empaquetado experimental; verificar que la API exista antes de integrarla en un pipeline de CI/CD.
- No se han publicado resultados de benchmarks en esta ficha, por lo que el rendimiento real frente a alternativas de segmentación 3D debe comprobarse en el artículo original.

## Enlaces

- Hugging Face: https://huggingface.co/Amr-185/VISTA3D-HF
- Artículo VISTA3D (arXiv:2406.05285): https://arxiv.org/abs/2406.05285
- Bundle original en MONAI model zoo: https://github.com/Project-MONAI/model-zoo/tree/dev/models/vista3d
- Repositorio MONAI model zoo: https://github.com/Project-MONAI/model-zoo
- The Medical Segmentation Decathlon (referencia del dataset): https://doi.org/10.1038/s41467-022-30695-9
- Licencia Apache 2.0: http://www.apache.org/licenses/LICENSE-2.0
