# finetunes/vit_b16-seed_11-cifar10

## Resumen

`vit_b16-seed_11-cifar10` es un modelo de clasificacion de imagenes publicado por el autor `finetunes` en Hugging Face. Consiste en un Vision Transformer base, `google/vit-base-patch16-224-in21k`, afinado completamente (fine-tune completo con nueva cabeza de clasificacion) sobre el conjunto de datos CIFAR-10 (`uoft-cs/cifar10`, 10 clases), a resolucion de 224 px.

El modelo forma parte de una serie de 20 ejecuciones (semillas 0 a 19) que comparten backbone, datos e hiperparametros y difieren unicamente en la semilla de ajuste fino. Su proposito no es solo clasificar imagenes de CIFAR-10, sino servir como material reproducible para estudiar la multiplicidad predictiva (`predictive multiplicity`): como distintas inicializaciones del mismo procedimiento producen predicciones divergentes en una fraccion no trivial de ejemplos. El repositorio incluye ademas los logits (`eval_logits.npy`) y las embeddings de la ultima capa (`eval_embeddings.npy`, en float16) para cada ejemplo de `test`, en el orden del dataset.

Es relevante ahora porque ejemplifica una practica de documentacion y reproducibilidad poco frecuente: versiones fijadas del backbone y del dataset por commit, versiones cerradas de todas las dependencias, entrenamiento determinista, hardware declarado y publicacion de artefactos intermedios. El modelo alcanza un 98,68 % de accuracy y macro F1 sobre el split de test de CIFAR-10, sin seleccion de modelo (se publica el estado tras la ultima epoca).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/16), parches de 16x16, entrada 224 px |
| Parametros totales | 85.806.346 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de vision con ventana fija de 224x224 px) |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors en float32/bf16 es convertible a GGUF, int8 o int4 con herramientas estandar |
| Idiomas soportados | no disponible (clasificador de imagenes; no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`), repo de 0,3 GB |
| Pipeline | `image-classification` |
| Modelo base | `google/vit-base-patch16-224-in21k` @ `b4569560a39a0f1af58e3ddaf17facf20ab919b0` |
| Dataset de ajuste | `uoft-cs/cifar10` @ `0b2714987fa478483af9968de7c934580d0bb9a2` |
| Numero de clases | 10 |
| Semilla de ajuste | 11 |

## Arquitectura y entrenamiento

Arquitectura Vision Transformer pura (no hibrida, sin componentes convolucionales): backbone `google/vit-base-patch16-224-in21k`, preentrenado por Google sobre ImageNet-21k, con tokenizacion en parches de 16x16 y una entrada de 224 px. El ajuste fino es completo (todos los parametros del encoder mas una cabeza lineal nueva de 10 clases para CIFAR-10).

Procedimiento de entrenamiento, tal como lo documenta el autor: preprocesado de entrenamiento con `RandomResizedCrop` en rango de escala [0,5, 1,0] mas flip horizontal; evaluacion con resize a 256 y center crop a 224. Se entrenan 3 epocas con batch 64, AdamW con learning rate 3e-05, weight decay 0,05 (no aplicado a biases ni normas), 10 % de warmup seguido de decaimiento coseno, gradient clipping 1,0 y autocast bf16. No se realiza seleccion de modelo: se publica el checkpoint de la ultima epoca. El tiempo total de entrenamiento fue de 6,0 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801.

La reproducibilidad es una parte central del diseno: el autor fija las revisiones por commit del backbone y del dataset, publica el `uv.lock`, el codigo y la configuracion en `training/`, activa algoritmos deterministas y documenta un detalle relevante sobre el kernel de activacion GELU. `transformers` 5 sustituye la GELU del modelo por el kernel del Hub `kernels-community/activation`, que se carga por defecto si el paquete `kernels` esta instalado; la ejecucion uso la revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762`. El forward coincide bit a bit con `torch.nn.functional.gelu`, pero en float32 el gradiente puede diferir hasta unos 1e-6 respecto a PyTorch. Para reproducir exactamente el entrenamiento hay que usar el mismo kernel; con `USE_HUB_KERNELS=0` el resultado difiere ligeramente. La revision `6064191d675bef0616c20c22cc66a24bf7a800f1` (usada en las primeras semillas) produce resultados identicos bit a bit a la empleada aqui.

## Capacidades

- Clasificacion de imagenes en 10 categorias de CIFAR-10 (avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco, camion) mediante una cabeza lineal de 10 salidas.
- Salida de logits por clase via `transformers.pipeline("image-classification")`, lo que permite calcular puntuaciones y probabilidades (softmax) para analisis posteriores.
- Extraccion de embeddings internos: el repositorio publica `eval_embeddings.npy` (float16) con la entrada de la capa lineal final para cada ejemplo de test, util para estudiar representaciones, fronteras de decision y separabilidad entre clases.
- Aplicabilidad en estudios de multiplicidad predictiva: al ser uno de 20 modelos identicos salvo por la semilla, permite analizar consenso, desacuerdo y calibracion entre ejecuciones.
- Procesamiento de imagenes de 224x224 px (con resize y center crop en evaluacion).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues, por ser un clasificador de vision de una sola pasada.

## Casos de uso

- Estudio academico de multiplicidad predictiva: comparar los logits de este modelo con los de las otras 19 semillas (`eval_logits.npy`) para medir la fraccion de ejemplos de test donde las ejecuciones difieren en la clase predicha; es el uso disenado explicitamente por el autor.
- Linea base reproducible de investigacion: servir de referencia fijada (commits, versiones de librerias, hardware) para prototipos de clasificacion que necesiten resultados repetibles bit a bit en el mismo stack.
- Evaluacion de calibracion y incertidumbre en clasificadores de vision: a partir de los logits publicados sobre el split de test se pueden calcular entropias, margenes y curvas de fiabilidad sin necesidad de reentrenar.
- Docencia de fine-tuning de Vision Transformers: el repositorio incluye codigo, configuracion y `uv.lock` con un entrenamiento de 6 minutos en una GPU de consumo, lo que lo hace adecuado como ejemplo completo y replicable en un curso.
- Prototipado de pipeline de clasificacion de imagenes de baja resolucion (32x32 originales reescaladas a 224): integrarlo con `pipeline("image-classification")` para validar el flujo de extremo a extremo antes de sustituirlo por un modelo ajustado al dominio real.
- Analisis de representaciones: usar `eval_embeddings.npy` para calcular matrices de similitud, visualizaciones t-SNE o UMAP de la ultima capa y comparar la geometria aprendida entre semillas.
- Sanidad de modelos en entornos de despliegue: ejemplo de referencia para comprobar que un cambio en dependencias (por ejemplo, el kernel GELU de `transformers` 5) altera o no la salida numerica del modelo.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (`verified: false`, sin verificacion independiente):

| Dataset | Split | Metrica | Valor |
|---|---|---|---|
| uoft-cs/cifar10 | test | Accuracy | 0,9868 |
| uoft-cs/cifar10 | test | Macro F1 | 0,9868 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible (no hay comparaciones con MMLU, HumanEval, GSM8K ni otros benchmarks, que ademas no aplican a un clasificador de imagenes).

## Requisitos de hardware

- VRAM estimada para inferencia: en float32, aproximadamente 0,35 GB solo de pesos (85,8 M de parametros), mas activaciones; holgadamente por debajo de 1 GB en cualquier configuracion. En bf16 o float16 baja a unos 0,18 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM. En el rango profesional, A100, H100, L40S o T4 son mas que suficientes; en consumo, funciona en modelos como RTX 3060, RTX 4070, RTX 4090 o la RTX 5070 Ti usada para el entrenamiento.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna, y tambien en CPU (latencia mayor). El autor documento un entrenamiento completo (3 epocas) en una RTX 5070 Ti en 6,0 minutos, con batch 64 y autocast bf16.
- Opciones de despliegue: `transformers` con `pipeline("image-classification")`; exportacion a ONNX o TorchScript; `optimum` para inferencia optimizada; posibles conversiones a GGUF o a formatos cuantizados con herramientas estandar, aunque la model card no documenta pasos concretos para ello. No se indica compatibilidad con vLLM, TGI ni Ollama, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la model card; no se han publicado mediciones de latencia ni de imagenes por segundo en inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Accuracy test CIFAR-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/vit_b16-seed_11-cifar10` | 85,8 M | 224x224 px | 0,9868 (autor, sin verificar) | Apache 2.0 | Hugging Face, safetensors, `transformers` |
| `google/vit-base-patch16-224-in21k` (modelo base) | ~86 M | 224x224 px | no disponible (preentrenado en ImageNet-21k, no evaluado en CIFAR-10 en esta ficha) | Apache 2.0 | Hugging Face |
| Otras semillas de la misma serie `finetunes/*-cifar10` (semillas 0-19) | 85,8 M | 224x224 px | no disponible para cada semilla en la informacion proporcionada | Apache 2.0 | Hugging Face |

No se dispone de datos comparativos con arquitecturas convolucionales clasicas (como ResNet) ni de metricas publicadas en la informacion disponible para establecer comparaciones numericas fiables.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo esta ajustado exclusivamente a las 10 clases de CIFAR-10; aplicado a imagenes de otros dominios o con categorias fuera de ese conjunto producira predicciones sin significado fiable.
- Riesgo de alucinacion en sentido amplio: al ser un clasificador de 10 clases siempre devuelve una de ellas aunque la imagen no pertenezca a ninguna; no existe una clase "desconocido" ni mecanismo de rechazo.
- Evaluacion y arquitectura de la tarea: el modelo se especializa en imagenes de baja resolucion (32x32 originales) reescaladas a 224 px; su comportamiento con imagenes de alta resolucion o con relaciones de aspecto muy distintas no esta documentado.
- Sin seleccion de modelo: se publica el estado tras la ultima epoca (3 epocas), por lo que no hubo validacion ni early stopping; la accuracy indicada es la del split de test y no esta verificada independientemente (`verified: false`).
- Reproducibilidad dependiente del stack: la igualdad bit a bit solo se espera en el mismo modelo de GPU y el mismo stack de software (CUDA 13.2, cuDNN 92801, `transformers` 5.27.1, `torch` 2.16.0). El kernel GELU del Hub introduce diferencias de gradiente de hasta 1e-6 en float32, y desactivarlo (`USE_HUB_KERNELS=0`) altera el resultado.
- Sesgos: no se han documentado analisis de sesgo; el modelo hereda los posibles sesgos de ImageNet-21k y de CIFAR-10, sin que exista informacion publicada al respecto.
- Idioma y texto: no procesa texto ni admite instrucciones en lenguaje natural; no hay datos de idiomas soportados.
- Licencia: Apache 2.0, permisiva para uso comercial, con obligacion de conservar avisos de licencia y atribucion; el modelo base tambien es Apache 2.0.
- Caveat de produccion: el repositorio esta orientado a investigacion sobre multiplicidad predictiva y tiene 0 descargas y 0 likes en el momento de la consulta; no hay garantias de mantenimiento ni de soporte.
- Idiomas soportados: la model card no los documenta porque no aplica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/finetunes/vit_b16-seed_11-cifar10
- Modelo base: https://huggingface.co/google/vit-base-patch16-224-in21k
- Dataset CIFAR-10: https://huggingface.co/datasets/uoft-cs/cifar10
- Kernel de activacion del Hub: https://huggingface.co/kernels-community/activation
- Codigo de entrenamiento y `uv.lock`: carpeta `training/` del repositorio en Hugging Face
- Commit del repositorio: `a7a435d982a734732e9a7c268fb509f26012785d`
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
