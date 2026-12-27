# finetunes/resnet18_scratch-seed_2-waterbirds

## Resumen

`resnet18_scratch-seed_2-waterbirds` es un clasificador de imagenes binario basado en la arquitectura ResNet-18 de `microsoft/resnet-18`, inicializado desde cero (sin pesos preentrenados) y entrenado sobre el dataset Waterbirds (`grodino/waterbirds`). Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones (semillas 0 a 19) con arquitectura, datos e hiperparametros identicos, variando unicamente la semilla de entrenamiento. El objetivo declarado no es el rendimiento maximo, sino el estudio de multiplicidad predictiva.

El modelo tiene 11.187.138 parametros, procesa imagenes de 128 px y se ha entrenado durante 40 epocas en 1,8 minutos sobre una NVIDIA GeForce RTX 5070 Ti. Es relevante en investigacion sobre robustez y sesgo de correlaciones espurias, porque Waterbirds mide explicitamente la precision en el peor grupo (worst-group accuracy), y esta ejecucion concreta obtiene solo 0,1433 en ese agregado, lo que ilustra hasta que punto una semilla distinta puede degradar el comportamiento en subpoblaciones desfavorecidas.

El repositorio incluye ademas artefactos de evaluacion (`eval_logits.npy` con los logits de todo el split de test en orden del dataset y `eval_embeddings.npy` en float16 con la entrada de la ultima capa lineal), pensados para analisis de geometria de representaciones y comparacion entre semillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN residual), inicializada desde cero; config de `microsoft/resnet-18` @ `65a5785d9156231087c481e0c7dd33a5ff6f7e3e` |
| Parametros totales | 11.187.138 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes; entrada de 128x128 px) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible (tarea de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tarea / pipeline | image-classification (2 clases) |
| Dataset de entrenamiento | `grodino/waterbirds` @ `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80` (split train; evaluacion en test) |
| Resolucion de entrada | 128 px |
| Semilla de entrenamiento | 2 |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-18 estandar de 11,19 M de parametros usada con fines de clasificacion binaria sobre Waterbirds (aves terrestres frente a aves acuaticas). A diferencia de los modelos publicados por Microsoft, los pesos no parten de ImageNet: la configuracion se instancia con inicializacion aleatoria y se entrena completo desde cero. El preprocesado de entrenamiento aplica `RandomResizedCrop` con escala [0,35, 1,0] y volteo horizontal; el de evaluacion redimensiona a 146 px y aplica recorte central a 128 px.

El entrenamiento dura 40 epocas con batch de 64, optimizador AdamW con learning rate 0,001 y weight decay 0,05 excluyendo sesgos y capas de normalizacion, 10 % de warmup seguido de decaimiento coseno, clipping de gradiente a 1,0 y autocast en bf16. No se emplea seleccion de modelo por metrica de validacion: se publica el checkpoint de la ultima epoca. La ejecucion se completo en 1,8 minutos en una RTX 5070 Ti con CUDA 13.2 y cuDNN 92801; los algoritmos deterministas se activaron, aunque la igualdad bit a bit solo se garantiza con el mismo modelo de GPU y la misma pila de software. No hay RLHF, DPO ni etapas de ajuste fino adicionales, al no ser modelos de lenguaje.

La reproducibilidad se documenta con la semilla 2 (inicializacion de pesos, aumento de datos, dropout y orden de datos), el commit del repositorio `a7a435d982a734732e9a7c268fb509f26012785d` y una tabla de versiones de dependencias (torch 2.16.0, transformers 5.27.1, datasets 5.2.0, accelerate 1.16.0, huggingface-hub 2.8.0, numpy 2.5.5, scikit-learn 1.10.0). El codigo completo, la configuracion y el `uv.lock` estan en la carpeta `training/` del repositorio.

## Capacidades

- Clasificacion binaria de imagenes de 128x128 px: distingue las dos clases de Waterbirds (landbird y waterbird).
- Integracion directa con el pipeline `image-classification` de `transformers`.
- Compatible con `endpoints_compatible`, por lo que puede servirse mediante la API de inference endpoints del Hub.
- Extraccion de caracteristicas: `eval_embeddings.npy` (float16) almacena la activacion de entrada de la ultima capa lineal para cada ejemplo de test, utilizable para analisis de representaciones.
- Salida de logits precalculados (`eval_logits.npy`) alineada con el orden del dataset de evaluacion.
- No dispone de tool calling, function calling, soporte de agentes, razonamiento multi-paso, capacidades multilingues ni modo de pensamiento.
- No tiene capacidades de generacion de texto, codigo, matematicas, vision abierta (VQA, deteccion, segmentacion) ni audio.

## Casos de uso

- Estudio de multiplicidad predictiva: el repositorio es una de 20 ejecuciones con hiperparametros identicos y semilla distinta; comparar logits y embeddings entre semillas permite medir la varianza de las predicciones a nivel de ejemplo y cuantificar el desacuerdo entre modelos igual de bien especificados.
- Analisis de correlaciones espurias en Waterbirds: con los valores por grupo (landbird/land 0,9778, landbird/water 0,4931, waterbird/land 0,1433, waterbird/water 0,8162) se puede diagnosticar el grado de dependencia del modelo respecto al fondo de la imagen, que es la senal espuria tipica de este dataset.
- Linea base de referencia sin preentrenamiento: sirve como baseline "from scratch" para comparar con variantes preentrenadas en ImageNet y con metodos de reequilibrado (group DRO, retraining, data augmentation especifica) en estudios de robustez.
- Experimentos de geometria de representaciones: el archivo `eval_embeddings.npy` en float16 permite calcular distancias entre clases, separabilidad lineal y correlacion entre semillas sin necesidad de ejecutar inferencia.
- Validacion de infraestructura de entrenamiento reproducible: la documentacion de versiones, commits, GPU y semillas hace que este modelo sea util como prueba de regresion en pipelines de entrenamiento deterministas (verificar que un cambio de libreria altera o no los resultados).
- Docencia y demostraciones de clasificacion de imagenes: el modelo ocupa unos pocos megabytes, se ejecuta en CPU y se carga con tres lineas mediante `pipeline("image-classification", ...)`, lo que lo hace adecuado para ejemplos practicos de transferencia de arquitecturas y evaluacion por grupos.
- Servido ligero en endpoints de bajo coste: al estar marcado como `endpoints_compatible`, puede desplegarse en el Hub para pruebas de integracion de la API de clasificacion sin coste de GPU apreciable.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el split `test` de `grodino/waterbirds`:

| Metrica (split test) | Valor |
|---|---|
| Accuracy | 0,6788 |
| Macro F1 | 0,5896 |
| Worst-group accuracy | 0,1433 |
| Accuracy, landbird/land | 0,9778 |
| Accuracy, landbird/water | 0,4931 |
| Accuracy, waterbird/land | 0,1433 |
| Accuracy, waterbird/water | 0,8162 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar de ImageNet, viabilidad o robustez fuera de Waterbirds.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; con 11,19 M de parametros, los pesos en float32 ocupan aproximadamente 45 MB y en float16 unos 22 MB. Con batch pequeno y entrada de 128x128 px, el consumo cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna sirve para inferencia; para reentrenar desde cero, la referencia del autor es una NVIDIA GeForce RTX 5070 Ti (entrenamiento completo en 1,8 minutos en bf16).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo (por ejemplo, RTX 3060, RTX 4060, RTX 4090) y tambien en CPU para inferencia interactiva.
- Opciones de despliegue: `transformers` (pipeline `image-classification`), servido mediante inference endpoints del Hub (etiqueta `endpoints_compatible`) y conversiones a ONNX o TorchScript no documentadas; `llama.cpp` y Ollama no aplican a modelos de vision de este tipo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El unico dato temporal es el tiempo de entrenamiento (1,8 minutos en RTX 5070 Ti para 40 epocas).

## Comparativa con modelos similares

| Modelo | Parametros | Entrada / contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/resnet18_scratch-seed_2-waterbirds` (este) | 11,19 M | 128x128 px | Waterbirds test: accuracy 0,6788; macro F1 0,5896; worst-group 0,1433 | Apache 2.0 | Hugging Face |
| `microsoft/resnet-18` | 11,7 M aprox. (cifra exacta no disponible en la informacion) | 224x224 px | Preentrenado en ImageNet-1k; metricas en Waterbirds no disponibles | Apache 2.0 | Hugging Face |
| Otras semillas de la serie `finetunes/resnet18_scratch-seed_*-waterbirds` | 11.187.138 | 128x128 px | No disponibles en la informacion (mismo esquema de entrenamiento, distinta semilla) | Apache 2.0 | Hugging Face |
| `grodino/waterbirds` como referencia de tarea | no disponible | no disponible | no disponible | no disponible | Hugging Face (dataset) |

No se dispone de datos de otros clasificadores entrenados con el mismo protocolo para una comparacion cuantitativa.

## Limitaciones y advertencias

- Rendimiento pobre en el peor grupo: worst-group accuracy de 0,1433 y accuracy de 0,4931 en landbird/water. El modelo depende en gran medida de la correlacion entre la clase y el fondo de la imagen, que es precisamente el sesgo que Waterbirds mide.
- Al estar entrenado desde cero sin preentrenamiento, su rendimiento general es muy inferior al de modelos preentrenados en ImageNet en tareas de vision natural; no debe usarse como clasificador generalista.
- La model card no incluye analisis de sesgos demograficos ni de robustez fuera de la distribucion; los valores por grupo son la unica evidencia disponible sobre comportamiento desigual.
- No se aplico seleccion de modelo por validacion, por lo que el checkpoint publicado es simplemente el de la ultima epoca; no hay garantia de que sea el mejor punto de la trayectoria de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios, sin restricciones adicionales de tipo copyleft.
- La reproducibilidad bit a bit solo se garantiza en el mismo modelo de GPU y la misma pila de software (CUDA 13.2, cuDNN 92801, versiones exactas documentadas); otras configuraciones pueden dar resultados ligeramente distintos.
- Las metricas estan marcadas como no verificadas en el model-index; proceden de la ejecucion del propio autor.
- No apto para tareas de generacion de texto, agentes ni inferencia sobre imagenes de resolucion o dominio diferentes a los entrenados (128 px, aves sobre fondos terrestres o acuaticos).
- El repositorio aparece con 0 descargas y 0 likes y tamano de repo reportado de 0,0 GB, por lo que la infraestructura de descarga puede estar poco probada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_2-waterbirds
- Arquitectura base: https://huggingface.co/microsoft/resnet-18
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Configuracion de arquitectura (commit): https://huggingface.co/microsoft/resnet-18/tree/65a5785d9156231087c481e0c7dd33a5ff6f7e3e
- Dataset (commit): https://huggingface.co/datasets/grodino/waterbirds/tree/e9856c710d0da2e4029d116cdd9d5fce7cc2bc80
- Codigo de entrenamiento: carpeta `training/` dentro del repositorio del modelo
- Paper original de ResNet: no disponible en la informacion proporcionada
- Paper o blog de Waterbirds: no disponible en la informacion proporcionada
