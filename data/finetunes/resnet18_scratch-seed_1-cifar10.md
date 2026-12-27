# finetunes/resnet18_scratch-seed_1-cifar10

## Resumen

resnet18_scratch-seed_1-cifar10 es un modelo de clasificacion de imagenes basado en la arquitectura ResNet-18 (configuracion de `microsoft/resnet-18`) entrenado desde cero, con inicializacion aleatoria, sobre el conjunto de datos CIFAR-10 (10 clases). Lo publica el usuario `finetunes` en Hugging Face bajo licencia Apache 2.0, con un total de 11.191.242 parametros y un pipeline de `image-classification` compatible con la libreria `transformers`.

Forma parte de un conjunto de 20 ejecuciones (semillas 0 a 19) con la misma arquitectura, datos e hiperparametros, que solo difieren en la semilla de entrenamiento. El objetivo declarado es estudiar la multiplicidad predictiva (predictive multiplicity): como modelos con rendimiento agregado casi identico pueden discrepar en predicciones concretas. Este ejemplar corresponde a la semilla 1 y alcanza un 92,49 % de accuracy y un 92,47 % de macro F1 en el split de test de CIFAR-10.

Su relevancia es fundamentalmente metodologica y educativa: es un modelo pequeno, reproducible y barato de entrenar (4,2 minutos en una RTX 5070 Ti), adecuado como linea base para analisis de varianza entre semillas, estudios de calibracion y experimentos de incertidumbre. No esta pensado como clasificador de proposito general, ya que opera sobre imagenes de 128 px y las 10 clases de CIFAR-10.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN residual, configuracion de `microsoft/resnet-18`) |
| Parametros totales | 11.191.242 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de vision; entrada de imagen de 128x128 px) |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors, sin versiones cuantizadas declaradas) |
| Idiomas soportados | No disponible (modelo de clasificacion de imagenes, sin componente de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con `transformers`) |

## Arquitectura y entrenamiento

La red es una ResNet-18 estandar: convoluciones 3x3 con conexiones residuales y normalizacion por lotes, configurada con 10 clases de salida. Los pesos se inicializan de forma aleatoria (no se parte de pesos preentrenados de ImageNet). La entrada se redimensiona a 128 px; durante el entrenamiento se aplica `RandomResizedCrop` con escala en [0,35, 1,0] y volteo horizontal, y en evaluacion se redimensiona a 146 px y se aplica un recorte central.

El entrenamiento se realiza sobre el split `train` de `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`) y se evalua en `test`. Se usan 30 epocas, tamano de lote 128, optimizador AdamW con lr 0,001 y weight decay 0,05 (no aplicado a sesgos ni normalizaciones), 10 % de warmup seguido de decaimiento coseno, recorte de gradiente de 1,0 y autocast en bf16. No se realiza seleccion de modelo: se publica el modelo tras la ultima epoca. El entrenamiento completo duro 4,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801.

La reproducibilidad es un objetivo explicito del proyecto: se documentan la semilla de entrenamiento (1, que controla inicializacion, aumentos de datos, dropout y orden de los datos), el commit del repositorio (`a7a435d982a734732e9a7c268fb509f26012785d`) y las versiones exactas del entorno (`torch` 2.16.0, `transformers` 5.27.1, `datasets` 5.2.0, `accelerate` 1.16.0, `scikit-learn` 1.10.0, `numpy` 2.5.5, `huggingface-hub` 2.8.0). Se activaron algoritmos deterministas; segun la model card, la igualdad bit a bit solo se garantiza con la misma GPU y la misma pila de software. El repositorio incluye ademas `eval_logits.npy` (logits de todos los ejemplos de test en orden del dataset) y `eval_embeddings.npy` en float16 (entrada de la ultima capa lineal para esos mismos ejemplos), utiles para analisis de desacuerdos y representaciones.

## Capacidades

- Clasificacion de imagenes en las 10 clases de CIFAR-10: avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco y camion.
- Inferencia de una sola imagen en formato estandar con el pipeline `image-classification` de `transformers`.
- Devuelve etiquetas y puntuaciones (probabilidades via softmax sobre los logits de la capa final).
- Reproducibilidad controlada por semilla, pensada para estudios de multiplicidad predictiva y comparacion entre ejecuciones.
- Exportacion de logits y embeddings de la penultima capa para analisis fuera de linea.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al ser un modelo puramente de vision clasificatoria.
- No incluye modo de razonamiento ni deteccion de objetos ni segmentacion; unicamente clasificacion global de la imagen.

## Casos de uso

- Estudio de multiplicidad predictiva: entrenar o combinar las 20 semillas (0 a 19) y medir la tasa de desacuerdo por ejemplo usando `eval_logits.npy`, identificando imagenes ambiguas de CIFAR-10 donde las semillas discrepan aunque el accuracy agregado sea casi identico.
- Linea base academica en investigacion de vision: referencia sencilla y reproducible frente a arquitecturas modernas (ResNet-50, ViT, ConvNeXt) en el mismo split y las mismas condiciones de datos, para separar el efecto de la arquitectura del de la semilla.
- Docencia y laboratorio de aprendizaje profundo: el entrenamiento completo dura 4,2 minutos, lo que permite reproducir en clase el ciclo completo de datos, entrenamiento, evaluacion y analisis de varianza entre semillas.
- Analisis de incertidumbre y calibracion: los logits por ejemplo permiten ajustar temperatura, calcular metricas como ECE o estudios de deteccion de fuera de distribucion usando la entropia de la prediccion.
- Extraccion de embeddings para agrupacion o recuperacion: `eval_embeddings.npy` y la salida de la penultima capa sirven para visualizaciones (t-SNE, UMAP) o busqueda por similitud sobre el conjunto de test de CIFAR-10.
- Pruebas de integracion en pipelines de ML: modelo pequeno que cabe en memoria y se despliega en CPU o GPU modesta, adecuado para validar extremo a extremo flujos de `transformers`, inferencia por lotes y monitorizacion de deriva antes de pasar a modelos mayores.
- Prototipado de clasificadores educativos en imagenes de 128 px: aunque no generaliza a clases arbitrarias, sirve como plantilla para reentrenar con otro dataset de 10 clases cambiando la cabeza final y el conjunto de datos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (`verified: false`). Metrica sobre el split `test` de `uoft-cs/cifar10`.

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Clasificacion de imagenes | cifar10 (split test) | Accuracy | 0,9249 |
| Clasificacion de imagenes | cifar10 (split test) | Macro F1 | 0,9247 |

No se han publicado en la informacion disponible resultados de otros benchmarks (por ejemplo MMLU, HumanEval o GSM8K, no aplicables a este tipo de modelo) ni comparaciones oficiales con otras arquitecturas.

## Requisitos de hardware

- VRAM en inferencia: un modelo de 11,2 millones de parametros en fp32 ocupa aproximadamente 45 MB de pesos; en bf16/fp16, unos 22 MB. La huella total depende del tamano de lote y de la resolucion de entrada (128x128 px), pero cabe con holgura en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA desde hace varias generaciones (RTX 3060, RTX 4090, RTX 5070 Ti, A100, H100) y aceleracion CPU es suficiente para inferencia interactiva.
- GPU de consumo: si, cabe en cualquier GPU de consumo, incluso en tarjetas con 4 GB de VRAM o menos, y se ejecuta en CPU con latencias de milisegundos por imagen.
- Opciones de despliegue: `transformers` con `pipeline("image-classification")`; exportacion a ONNX; TorchScript; TensorFlow o inferencia en Servidores propios. En el Hub se indica `endpoints_compatible`.
- Latencia y throughput: no se han publicado mediciones de inferencia en la informacion disponible. Como referencia de entrenamiento, la model card indica 4,2 minutos en total para 30 epocas sobre CIFAR-10 (50.000 imagenes de entrenamiento) con una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Accuracy CIFAR-10 (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| resnet18_scratch-seed_1-cifar10 (este modelo) | 11,19 M | Imagen 128x128 px | 0,9249 | Apache 2.0 | Hugging Face, `transformers` |
| `microsoft/resnet-18` preentrenado en ImageNet | 11,7 M (arquitectura de referencia) | Imagen 224x224 px (estandar ImageNet) | No disponible en la informacion | Apache 2.0 | Hugging Face, `transformers` |
| Otras semillas del mismo proyecto (seeds 0-19) | 11,19 M | Imagen 128x128 px | No disponible por semilla en esta ficha | Apache 2.0 | Hugging Face, `transformers` |

La comparacion con modelos de otra familia (ResNet-50, ViT, ConvNeXt) no esta disponible en la informacion proporcionada. En terminos de diseno, la diferencia clave frente a `microsoft/resnet-18` es el regimen de entrenamiento: inicializacion aleatoria y 10 clases en lugar de pesos preentrenados en ImageNet de 1.000 clases, con lo que no es directamente intercambiable con el modelo original para tareas de clasificacion general.

## Limitaciones y advertencias

- Dominio muy restringido: solo predice las 10 clases de CIFAR-10 y fue entrenado con imagenes de 32x32 px reescaladas a 128 px; no es adecuado para clasificacion de proposito general ni para imagenes naturales complejas.
- Riesgo de alucinacion en sentido clasificatorio: siempre asigna una de las 10 clases con una probabilidad, incluso ante imagenes fuera de distribucion; no incorpora umbral de rechazo ni clase "desconocido".
- Sesgos heredados del conjunto de datos: CIFAR-10 es un dataset pequeño, de baja resolucion y recopilado con criterios limitados, por lo que puede fallar en condiciones de iluminacion, encuadre o categorias distintas a las de entrenamiento.
- Sin seleccion de modelo: se publica el estado tras la ultima epoca, sin validacion cruzada ni early stopping; el rendimiento real puede variar ligeramente entre ejecuciones (multiplicidad predictiva).
- Determinismo parcial: la reproducibilidad bit a bit solo se garantiza en la misma GPU (RTX 5070 Ti) y con la pila de software documentada; en otro hardware puede haber pequenas diferencias numericas.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones adicionales relevantes, pero el modelo no aporta garantias de precision para aplicaciones criticas.
- Modelo experimental y de investigacion: no hay evaluaciones independientes ni verificacion de las metricas declaradas (`verified: false`), y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.
- Sin informacion sobre idiomas ni soporte textual: no incorpora componentes de lenguaje, por lo que no puede realizar tareas de comprension o generacion de texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_1-cifar10
- Arquitectura de referencia: https://huggingface.co/microsoft/resnet-18
- Dataset CIFAR-10: https://huggingface.co/datasets/uoft-cs/cifar10
- Carpeta `training/` con codigo, configuracion y `uv.lock` en el repositorio del modelo (ruta relativa en el Hub): https://huggingface.co/finetunes/resnet18_scratch-seed_1-cifar10/tree/main/training
