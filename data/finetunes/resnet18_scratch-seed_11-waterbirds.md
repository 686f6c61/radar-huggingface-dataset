# finetunes/resnet18_scratch-seed_11-waterbirds

## Resumen
`finetunes/resnet18_scratch-seed_11-waterbirds` es un modelo de clasificación de imágenes basado en la arquitectura ResNet-18 que se ha entrenado desde cero (inicialización aleatoria) sobre el conjunto de datos Waterbirds, de dos clases (ave terrestre y ave acuática). Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones idénticas (semillas 0 a 19) que solo difieren en la semilla de entrenamiento, con el objetivo de estudiar la multiplicidad predictiva: hasta qué punto modelos con la misma arquitectura, datos e hiperparámetros discrepan entre sí.

En términos de arquitectura, es un ResNet-18 puro de 11.187.138 parámetros, sin pesos preentrenados, con entrada de 128 píxeles y licencia Apache 2.0. No es un modelo pensado para uso en producción, sino un artefacto de investigación reproducible: no hay selección de modelo por validación (se publica el estado tras la última época) y la autoevaluación registra sesgos de grupo muy marcados (peor precisión de grupo: 0,1620).

Su relevancia actual reside en el caso de estudio de robustez y de reproducibilidad: el repositorio adjunta logits (`eval_logits.npy`) y embeddings (`eval_embeddings.npy`) de todos los ejemplos de `test`, lo que permite analizar desacuerdos entre semillas, correlaciones de errores y dinámicas de confianza sin tener que reentrenar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN; config de `microsoft/resnet-18`, sin pesos preentrenados) |
| Parametros totales | 11.187.138 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen de 128x128 px) |
| Tipos de cuantizacion | no disponible (no se documenta cuantizacion) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento
ResNet-18 clasica de convoluciones residuales con la configuracion de `microsoft/resnet-18` fijada al commit `65a5785d9156231087c481e0c7dd33a5ff6f7e3e`, usada solo como definicion de arquitectura: la inicializacion es aleatoria y no se carga ningun peso previo. La cabeza sustituye la salida de 1000 clases por una de 2 clases para el dataset `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`), entrenando con `train` y evaluando con `test`.

El protocolo: entradas de 128 px; en entrenamiento, `RandomResizedCrop` con escala [0,35, 1,0] y flip horizontal; en evaluacion, redimensionado del lado corto a 146 px y recorte central. 40 epocas, lote de 64, AdamW con lr 0,001, weight decay 0,05 (excluido en sesgos y normas), 10 % de warmup seguido de decaimiento coseno, recorte de gradiente a 1,0 y autocast en bf16. No hay seleccion de modelo: se publica el peso tras la ultima epoca. Entrenamiento completado en 1,8 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801; la semilla de entrenamiento (inicializacion, aumentos, dropout y orden de datos) es 11. Se activaron algoritmos deterministas y la igualdad bit a bit solo se espera con la misma GPU y el mismo stack (`torch` 2.16.0, `transformers` 5.27.1, `accelerate` 1.16.0, `datasets` 5.2.0, `huggingface-hub` 2.8.0, `numpy` 2.5.5, `scikit-learn` 1.10.0, Python 3.13.18).

## Capacidades
- Clasificacion binaria de imagenes (ave terrestre frente a ave acuatica) en `pipeline("image-classification")`.
- Inferencia mediante la API estandar de `transformers` para modelos de clasificacion de imagenes.
- Artefactos de investigacion: logits de cada ejemplo de `test` (`eval_logits.npy`, en orden del dataset) y embeddings de entrada de la ultima capa lineal (`eval_embeddings.npy`, float16).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (modelo de vision).
- Capacidad especial: participa en una serie reproducible de 20 semillas (0-19) para analisis de multiplicidad predictiva; commit del repo `a7a435d982a734732e9a7c268fb509f26012785d`.

## Casos de uso
- Estudio de multiplicidad predictiva: entrenar o cargar las 20 semillas y comparar los `eval_logits.npy` para medir la tasa de desacuerdo entre predicciones, la dispersion de la confianza y el impacto en el rendimiento. Es el proposito explicito del modelo.
- Investigacion de robustez y sesgos de grupo: las metricas por grupo (landbird/land 0,9765; landbird/water 0,5038; waterbird/land 0,1620; waterbird/water 0,8084) sirven como baseline para desarrollar tecnicas de reequilibrado, group DRO o arreglos post-hoc.
- Analisis de espacios de representacion: los embeddings de la ultima capa (float16) permiten estudiar separabilidad de clases, estructura de subgrupos y correlacion con la correlacion espuria (fondo tierra/agua) en Waterbirds.
- Benchmark de ingesta de datos y entrenamiento reproducible: como prueba rapida (~2 minutos en RTX 5070 Ti) para verificar que un entorno de entrenamiento con bf16, AdamW y determinismo reproduce resultados.
- Validacion de pipelines de `transformers` y del formato safetensors en modelos de vision: el modelo declara `endpoints_compatible` y es una referencia ligera para comprobar integraciones.
- Docencia y demostraciones de sobreajuste a correlaciones espurias: los resultados por grupo muestran una caida brutal en el subgrupo waterbird/land, un caso claro para ilustrar el risco de un clasificador binario entrenado sin atencion al sesgo.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados; split `test` de `grodino/waterbirds`):

| Metrica | Valor |
|---|---|
| Accuracy | 0,6836 |
| Macro F1 | 0,5946 |
| Worst-group accuracy | 0,1620 |
| Accuracy, landbird/land | 0,9765 |
| Accuracy, landbird/water | 0,5038 |
| Accuracy, waterbird/land | 0,1620 |
| Accuracy, waterbird/water | 0,8084 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Inferencia en VRAM: el modelo tiene 11,19 M de parametros; en FP32 los pesos ocupan unos 45 MB y en FP16 unos 22 MB, muy por debajo de cualquier GPU actual.
- GPU recomendadas: cualquier GPU con soporte CUDA; el autor uso una NVIDIA GeForce RTX 5070 Ti para entrenar (1,8 minutos en 40 epocas). Para inferencia, incluso una GPU de gama entrada o integrada es suficiente.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (RTX 4090, RTX 5070 Ti, RTX 3060, GTX 1650, etc.) y tambien en CPU.
- Opciones de despliegue: `transformers` (`pipeline("image-classification")`) es la via documentada; tambien exportable a otros runtimes via `torch`/ONNX en la practica, aunque no se documenta en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada (solo se documenta el tiempo de entrenamiento de 1,8 minutos en RTX 5070 Ti).

## Comparativa con modelos similares

No hay comparaciones con otros modelos en la informacion proporcionada. A modo de contexto, el propio autor indica que existen 19 ejecuciones adicionales con la misma arquitectura, datos e hiperparametros y semillas distintas (0-19), pero no se han aportado metricas de esas otras ejecuciones.

| Modelo | Parametros | Contexto | Rendimiento en `waterbirds` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/resnet18_scratch-seed_11-waterbirds` | 11.187.138 | no disponible | accuracy 0,6836 / macro F1 0,5946 / worst-group 0,1620 | apache-2.0 | Hugging Face |
| Otras 19 semillas de la serie | no disponible | no disponible | no disponible | apache-2.0 (surge de la serie) | no disponible |
| Alternativas de clasificacion de imagenes en Waterbirds | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgo espurio al fondo: la caida de exactitud en el subgrupo waterbird/land (0,1620) frente a landbird/land (0,9765) evidencia que el modelo depende fuertemente de la correlacion entre fondo y clase, tipica de Waterbirds.
- Sin seleccion de modelo: se publica el estado tras la ultima epoca; no hay checkpoint elegido por metrica de validacion, por lo que no se garantiza que el rendimiento publicado sea maximo.
- Entrenamiento desde cero y sin preentrenamiento: el modelo no ha visto datos fuera de `grodino/waterbirds`; no es generalizable a dominios distintos sin reentrenar.
- Clasificador de dos clases: el espacio de etiquetas es exclusivamente {landbird, waterbird}; no debe usarse como clasificador general de aves ni de imagenes.
- Reproducibilidad limitada al stack: la igualdad bit a bit solo se espera en la misma GPU (RTX 5070 Ti) y con las versiones exactas de CUDA 13.2, cuDNN 92801, PyTorch 2.16.0, transformers 5.27.1, etc.
- Metricas no verificadas: el model-index las marca con `"verified": false`; no hay validacion independiente.
- Licencia Apache 2.0: permite uso comercial y modificacione, pero el modelo no es apto para produccion sin evaluacion y reentrenamiento.
- Sin informacion sobre sesgos en atributos de persona (genero, raza, etc.) ni sobre uso fuera de la tarea.
- No se documenta un respositorio de codigo de inferencia fuera de la libreria `transformers`; no hay demos ni API en vivo documentadas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_11-waterbirds
- Dataset `grodino/waterbirds`: https://huggingface.co/datasets/grodino/waterbirds
- Arquitectura de referencia `microsoft/resnet-18`: https://huggingface.co/microsoft/resnet-18
- Configuracion exacta de arquitectura (`microsoft/resnet-18` @ `65a5785d9156231087c481e0c7dd33a5ff6f7e3e`): https://huggingface.co/microsoft/resnet-18/tree/65a5785d9156231087c481e0c7dd33a5ff6f7e3e
- Dataset `grodino/waterbirds` @ `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`: https://huggingface.co/datasets/grodino/waterbirds/tree/e9856c710d0da2e4029d116cdd9d5fce7cc2bc80
- Codigo de entrenamiento (carpeta `training/` del repositorio): https://huggingface.co/finetunes/resnet18_scratch-seed_11-waterbirds/tree/main/training
