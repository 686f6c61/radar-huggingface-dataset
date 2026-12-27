# finetunes/dinov2_s-seed_7-cifar10

## Resumen

`dinov2_s-seed_7-cifar10` es un ajuste fino completo de `facebook/dinov2-small` sobre el conjunto de datos CIFAR-10 (10 clases), publicado por el usuario `finetunes` bajo licencia Apache 2.0. El modelo resultante es un clasificador de imagenes de 22,06 millones de parametros que alcanza una precision del 98,55 % en el split de test segun los datos declarados por el autor en el model-index.

El interes de esta publicacion no radica en la tarea en si, sino en su proposito metodologico: forma parte de una serie de 20 entrenamientos (semillas 0 a 19) con el mismo backbone, datos e hiperparametros que difieren unicamente en la semilla de ajuste fino. El objetivo es estudiar la multiplicidad predictiva, es decir, la dispersion de las predicciones entre modelos teoricamente equivalentes. Para ello el repositorio incluye los logits (`eval_logits.npy`) y las embeddings de la capa lineal final (`eval_embeddings.npy`, en float16) de todos los ejemplos de test, en el orden del conjunto de datos.

La ficha es relevante para desarrolladores e investigadores que necesiten un clasificador de imagenes compacto y reproducible sobre CIFAR-10, asi como para quienes estudien variabilidad entre entrenamientos o realicen analisis de calibracion y ensamblados sin necesidad de reentrenar. El modelo ocupa 0,1 GB en el Hub y es compatible con la libreria `transformers` y con `endpoints_compatible`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv2, variante small), clasificador de imagenes capa lineal anadida |
| Parametros totales | 22.064.266 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen de 224 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `facebook/dinov2-small` (commit `ed25f3a31f01632728cabb09d1542f84ab7b0056`), un Vision Transformer preentrenado con el paradigma DINOv2 auto-supervisado, al que se le anade una nueva cabeza de clasificacion lineal de 10 clases y se somete a un ajuste fino completo, actualizando tanto el backbone como la cabeza.

Los detalles del ajuste, segun la model card, son: entrada de 224 px con `RandomResizedCrop` de escala [0.5, 1.0] y volteo horizontal en entrenamiento, y resize a 256 con recorte central en evaluacion; 3 epocas, batch de 64, optimizador AdamW con lr de 2e-05, weight decay de 0,05 (excepto en sesgos y normas), warmup del 10 % seguido de decaimiento coseno, clipping de gradiente de 1,0 y autocast en bf16. No se realizo seleccion de modelo: se publica el resultado tras la ultima epoca. El entrenamiento completo requirio 3,2 minutos en una NVIDIA GeForce RTX 5070 Ti.

El run es determinista en hardware y pila de software identicos, y la semilla de ajuste (inicializacion de la cabeza, aumento de datos, dropout y orden de datos) es la 7. La model card advierte de un matiz sobre el kernel GELU: `transformers` 5 puede sustituir la activacion GELU por el kernel del Hub `kernels-community/activation`, cuya pasada forward coincide bit a bit con `torch.nn.functional.gelu` pero cuyo gradiente en float32 difiere hasta en torno a 1e-6; con `USE_HUB_KERNELS=0` la reproduccion bit a bit no es exacta. Se registra el commit del repositorio `a7a435d982a734732e9a7c268fb509f26012785d` y el software empleado (torch 2.16.0, transformers 5.27.1, datasets 5.2.0, accelerate 1.16.0, numpy 2.5.5, scikit-learn 1.10.0, Python 3.13.18, CUDA 13.2, cuDNN 92801).

## Capacidades

- Clasificacion de imagenes en 10 clases correspondientes a CIFAR-10 (avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco y camion).
- Extraccion de caracteristicas de imagen: al tratarse de un backbone DINOv2, puede emplearse para obtener embeddings visuales utiles en tareas de similitud o clustering.
- Inferencia directa con el pipeline `image-classification` de `transformers` sin codigo adicional.
- Compatible con despliegue mediante endpoints del Hub (`endpoints_compatible`).
- Determinista y reproducible en la misma GPU y pila de software, lo que permite replicar exactamente los resultados.
- No dispone de soporte de tool calling, agentes, generacion de texto, vision por region, audio ni capacidades multilingues (es un modelo exclusivamente de clasificacion visual).
- No dispone de modo de razonamiento extendido ni de etiquetas think.

## Casos de uso

- Estudios de multiplicidad predictiva: emplear los 20 modelos de la serie (semillas 0 a 19) para medir cuan distintas son las predicciones entre modelos con los mismos datos e hiperparametros, un caso de investigacion metodologica para el que este repositorio se disena explicitamente.
- Analisis de calibracion y incertidumbre: usar `eval_logits.npy` y `eval_embeddings.npy` para ajustar tecnicas de calibracion o deteccion de out-of-distribution sobre CIFAR-10 sin necesidad de inferir de nuevo, gracias a que el repositorio guarda los logits y embeddings de todo el split de test.
- Ensamblados por media de logits: combinar los logits de los 20 modelos de la serie para obtener un ensamblado robusto y medir la ganancia de precision y estabilidad frente a un solo run.
- Prototipado de clasificadores de imagen de bajo coste: el modelo ocupa 0,1 GB y entrena en minutos, por lo que sirve como base de partida ("baseline") para clasificacion en 10 categorias en proyectos donde se quiere validar rapidamente un pipeline completo.
- Extraccion de embeddings para busqueda de imagenes: usar el backbone ajustado para obtener representaciones vectoriales de imagenes y construir un sistema de similitud o recuperacion en un espacio de 10 clases.
- Validacion de pipelines de entrenamiento reproducibles: servir de referencia bit a bit para comprobar que una instalacion de `transformers`/PyTorch produce los mismos resultados (con la advertencia del kernel GELU).
- Docencia y benchmark de variabilidad: comparar la dispersion entre semillas con la precision media del 98,55 % para ilustrar el efecto de la aleatoriedad en ajustes finos cortos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, campo `verified: false`):

| Tarea | Dataset (split) | Metrica | Valor |
|---|---|---|---|
| Image Classification | cifar10 (test) | Accuracy | 0,9855 |
| Image Classification | cifar10 (test) | Macro F1 | 0,9855 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que el modelo es exclusivamente de clasificacion de imagenes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 22,06 millones de parametros en float32 el peso ocupa aproximadamente 88 MB, y en bf16 o fp16 unos 44 MB, por lo que la huella en memoria es muy reducida y cabe sobradamente en cualquier GPU con 2 GB o mas de VRAM.
- GPU recomendadas: el autor entrenó en una NVIDIA GeForce RTX 5070 Ti; para inferencia basta cualquier GPU consumer (RTX 3060, RTX 4070, RTX 4090) e incluso CPU, dado el tamano del modelo.
- Cabe holgadamente en GPU consumer, incluidas tarjetas de gama de entrada (p. ej. RTX 3050, GTX 1650 de 4 GB) y en iGPU con suficiente memoria.
- Opciones de despliegue: `transformers` con `pipeline("image-classification")` es la via documentada; tambien es compatible con endpoints del Hub (`endpoints_compatible`). Otras opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas para este modelo en la informacion disponible.
- Latencia y throughput estimados: no disponibles. Como referencia de coste de entrenamiento, 3 epocas con batch 64 en una RTX 5070 Ti tardaron 3,2 minutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en CIFAR-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dinov2_s-seed_7-cifar10` (este) | 22,06 M | imagen 224 px | 98,55 % accuracy (declarado, no verificado) | Apache 2.0 | Hub de Hugging Face |
| `facebook/dinov2-small` | 22,06 M | imagen variable (usado 224 px) | no disponible para CIFAR-10 (backbone sin cabeza) | Apache 2.0 | Hub de Hugging Face |
| `dinov2_s-seed_*` (otras 19 semillas de la serie) | 22,06 M | imagen 224 px | no disponible individualmente en la informacion proporcionada (misma configuracion que este run) | Apache 2.0 | Hub de Hugging Face, repositorio `finetunes` |
| Otros clasificadores de vision | no disponible | no disponible | no disponible | no disponible | no disponible |

No se ha incluido en la informacion proporcionada ningun otro clasificador de CIFAR-10 comparable (ResNet, ViT clasico, ConvNeXt) con cifras verificables, por lo que no se aportan valores para ellos.

## Limitaciones y advertencias

- El modelo solo esta entrenado para las 10 clases de CIFAR-10 y no debe usarse fuera de ese dominio sin ajuste adicional; las imagenes de CIFAR-10 son de baja resolucion y el recorte a 224 px se realiza con resize 256 y recorte central, lo que puede afectar a imagenes de otras distribuciones.
- La metrica de precision (0,9855) esta declarada por el autor y marcada como no verificada (`verified: false`); no existe validacion independiente en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo de vision no se documentan sesgos de idioma ni de texto, pero al derivar de un backbone entrenado con datos generales puede heredar sesgos visuales no analizados.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto; en clasificacion de imagenes el riesgo relevante es la asignacion erronea de una de las 10 clases a imagenes ajenas al dominio, dado que la cabeza no maneja una clase "desconocida".
- Reproducibilidad: la igualdad bit a bit solo se garantiza en la misma GPU (RTX 5070 Ti), misma pila de software (torch 2.16.0, transformers 5.27.1, etc.) y mismo kernel GELU; con `USE_HUB_KERNELS=0` o en otro hardware los resultados pueden variar ligeramente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, copia y modificacion con atribucion y con la nota de cambios; conviene revisar tambien la licencia del modelo base `facebook/dinov2-small` y del dataset `uoft-cs/cifar10` antes de despliegue en produccion.
- Caveat para produccion: al ser un run sin seleccion de modelo (se publica el resultado tras la ultima epoca) y orientado a investigacion de multiplicidad predictiva, no debe asumirse que sea un clasificador optimizado o robusto para despliegues reales sin una evaluacion adicional en datos propios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_7-cifar10
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/uoft-cs/cifar10
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Paper de DINOv2: no disponible en la informacion proporcionada
- Codigo de entrenamiento: incluido en el subdirectorio `training/` del repositorio (no se dispone de URL directa verificada)
