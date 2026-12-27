# finetunes/dinov2_s-seed_17-pets

## Resumen

`dinov2_s-seed_17-pets` es un modelo de clasificacion de imagenes obtenido mediante ajuste fino completo de `facebook/dinov2-small` (ViT de 22 millones de parametros) sobre el conjunto Oxford-IIIT Pet de `timm`, con 37 clases de razas de perro y gato. Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones (semillas 0 a 19) con exactamente el mismo backbone, datos e hiperparametros, variando unicamente la semilla de ajuste fino.

El objetivo declarado del repositorio no es tanto la precision maxima en la tarea, sino el estudio de la multiplicidad predictiva: disponer de 20 modelos equivalentes en diseno pero distintos en inicializacion de cabeza, aumento de datos, dropout y orden de datos, junto con sus logits (`eval_logits.npy`) y embeddings de la capa final (`eval_embeddings.npy`) para todo el split de test. Es, por tanto, un artefacto de investigacion reproducible mas que un clasificador listo para produccion.

Sobre el split de test alcanza un 93,32 % de accuracy y un 93,20 % de macro F1. El entrenamiento completo tardo 1,2 minutos en una RTX 5070 Ti, lo que da una idea del coste reducido de replicar el barrido completo de semillas. La licencia es Apache 2.0 y el repositorio ocupa 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (DINOv2, `facebook/dinov2-small`) con cabeza lineal de clasificacion nueva |
| Parametros totales | 22.085.029 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen de 224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

Backbone DINOv2-small, un Vision Transformer con 22 millones de parametros preentrenado por Meta mediante aprendizaje autosupervisado (destilacion de un modelo DINOv2 grande). Sobre el se ha realizado ajuste fino completo y se ha anadido una cabeza de clasificacion lineal nueva para las 37 clases del dataset Oxford-IIIT Pet. El commit exacto del modelo base es `ed25f3a31f01632728cabb09d1542f84ab7b0056` y el del dataset `089695c834a7deb60505b7cc506672db1c31a6aa`, entrenando con el split `train` y evaluando en `test`.

La receta de ajuste es la siguiente: entrada a 224 px; en entrenamiento, RandomResizedCrop con escala [0,5, 1,0] y flip horizontal; en evaluacion, resize a 256 y center crop. Diez epocas, batch 32, AdamW con learning rate 2e-05, weight decay 0,05 (no aplicado a sesgos ni normas), warmup del 10 % seguido de decaimiento coseno, recorte de gradiente a 1,0 y autocast en bf16. No se realiza seleccion de modelo: se publica el estado tras la ultima epoca. La semilla de ajuste (inicializacion de cabeza, aumento de datos, dropout y orden de datos) es 17.

Un detalle tecnico relevante para la reproducibilidad: `transformers` 5 sustituye la activacion GELU del modelo por el kernel del Hub `kernels-community/activation`, que se carga por defecto si el paquete `kernels` esta instalado. La revision usada en esta ejecucion (no registrada en la procedencia) coincide bit a bit con `torch.nn.functional.gelu` en el forward, pero en float32 su gradiente difiere hasta aproximadamente 1e-6 del de PyTorch. Con `USE_HUB_KERNELS=0` los resultados cambiaran ligeramente; la revision `6064191d675bef0616c20c22cc66a24bf7a800f1`, usada en las primeras semillas, produce resultados identicos bit a bit. El hardware de entrenamiento fue una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, Python 3.13.18, torch 2.16.0, transformers 5.27.1 y accelerate 1.16.0.

## Capacidades

- Clasificacion de imagenes en 37 clases de razas de perro y gato del conjunto Oxford-IIIT Pet.
- Extraccion de embeddings de imagen: el autor publica `eval_embeddings.npy` (float16) con la entrada de la capa lineal final para todo el split de test.
- Produccion de logits por clase mediante `eval_logits.npy`, en el orden del dataset.
- Uso directo con el pipeline `image-classification` de `transformers`.
- Reproducibilidad determinista en el mismo modelo de GPU y stack de software.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, capacidades de agente, soporte multilingue ni modos de vision generativa: es exclusivamente un clasificador de imagenes.

## Casos de uso

- Estudio de multiplicidad predictiva: los 20 modelos de la serie permiten medir la varianza de predicciones y metricas atribuible solo a la semilla, comparando los logits publicados para cada ejemplo de test y contando cuantos ejemplos cambian de clase predicha entre semillas.
- Analisis de incertidumbre y calibracion: los logits de `eval_logits.npy` permiten calcular entropias, margenes y curvas de calibracion, y estudiar como la temperatura o el ensamblado de las 20 semillas reduce el error.
- Linea base para aprendizaje por transferencia en vision: un ViT de 22 millones de parametros que ajusta en unos minutos en una GPU de consumo sirve como punto de partida para tareas de clasificacion fina con pocas imagenes.
- Prototipado de clasificadores de razas de mascotas: con un 93,32 % de accuracy en test, el modelo es adecuado para demos y validaciones internas de aplicaciones de identificacion de mascotas.
- Investigacion sobre seleccion de modelo frente a ultima epoca: al publicarse el estado de la ultima epoca sin early stopping, permite estudiar el efecto de no hacer seleccion sobre el rendimiento final.
- Ensenanza y replicacion de experimentos: el codigo completo, la configuracion y el `uv.lock` estan en el directorio `training/` del repositorio, con versiones exactas y semillas registradas, lo que facilita ejercicios de replicacion en cursos de aprendizaje profundo.
- Extraccion de caracteristicas visuales para recuperacion de imagenes: los embeddings del backbone DINOv2-small permiten indexar imagenes y hacer busqueda por similitud aunque el ajuste fino no haya optimizado esa tarea.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el split de test de `timm/oxford-iiit-pet`:

| Dataset | Split | Metrica | Valor |
|---|---|---|---|
| timm/oxford-iiit-pet | test | Accuracy | 0,9332 |
| timm/oxford-iiit-pet | test | Macro F1 | 0,9320 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: el repo ocupa 0,1 GB, de modo que en bf16 o fp32 el modelo cabe comodamente en 1 GB o menos de memoria, incluida la activacion para una imagen de 224 px.
- GPU recomendadas para entrenamiento: el autor uso una NVIDIA GeForce RTX 5070 Ti con un tiempo de 1,2 minutos para 10 epocas con batch 32. Cualquier GPU consumer con al menos 8 GB (por ejemplo RTX 3060, RTX 4070, RTX 4090) es sobrada para replicar el ajuste.
- Cabe en GPU consumer: si, con gran margen; incluso es viable la inferencia en CPU para lotes pequenos, aunque no hay datos de latencia publicados.
- Opciones de despliegue: `transformers` con `pipeline("image-classification")`, y cualquier runtime compatible con safetensors y la arquitectura DINOv2 (por ejemplo ONNX o `timm` una vez convertido el clasificador; el autor solo documenta el uso con `transformers`).
- Latencia y throughput estimados: no disponible. No se han publicado mediciones de inferencia ni de rendimiento en produccion.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Accuracy en Oxford-IIIT Pet (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dinov2_s-seed_17-pets | 22,08 M | 224 px | 0,9332 (declarado, no verificado) | Apache 2.0 | HF: finetunes/dinov2_s-seed_17-pets |
| facebook/dinov2-small (base, sin ajuste) | 22,08 M | 224 px | no disponible en la informacion | Apache 2.0 (segun el modelo base) | HF: facebook/dinov2-small |
| Otras semillas del mismo barrido (seeds 0-19) | 22,08 M | 224 px | no disponible en la informacion | Apache 2.0 | mismo autor, repositorio `finetunes` |

No hay en la informacion proporcionada resultados de otros clasificadores de razas de mascotas para comparar directamente, por lo que la comparativa con modelos ajenos a la serie no esta disponible.

## Limitaciones y advertencias

- El modelo solo clasifica las 37 clases del conjunto Oxford-IIIT Pet; cualquier imagen fuera de ese dominio recibira una de esas etiquetas sin mecanismo de rechazo.
- No hubo seleccion de modelo: se publica el estado de la ultima epoca, por lo que no existe garantia de que sea la mejor epoca en validacion.
- Rendimiento basado en un unico split de test, sin intervalos de confianza ni validacion cruzada publicados; las cifras son declaradas por el autor y figuran como no verificadas.
- Sesgos: no hay analisis de sesgos por raza, iluminacion, fondo o calidad de imagen en la informacion disponible; el conjunto Oxford-IIIT Pet tiene una distribucion concreta de razas que no representa a todas las existentes.
- La reproducibilidad bit a bit depende del kernel GELU del Hub y del mismo modelo de GPU; en otro hardware o con `USE_HUB_KERNELS=0` los resultados pueden diferir ligeramente.
- La model card esta escrita principalmente en ingles y contiene metadatos de entorno en portugues (cadena `desconhecido`); no afecta al uso, pero conviene tenerlo en cuenta al citar el repo.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion y conservacion de avisos; al ser una obra derivada de `facebook/dinov2-small`, conviene revisar las condiciones del modelo base y del dataset Oxford-IIIT Pet antes de un despliegue comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_17-pets
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/timm/oxford-iiit-pet
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
- Repositorio de codigo de entrenamiento: directorio `training/` dentro del propio repositorio del modelo.
