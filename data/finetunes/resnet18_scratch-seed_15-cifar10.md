# finetunes/resnet18_scratch-seed_15-cifar10

## Resumen

`resnet18_scratch-seed_15-cifar10` es una red neuronal convolucional ResNet-18 (arquitectura `microsoft/resnet-18`, configuracion sin pesos preentrenados) entrenada desde cero sobre el conjunto CIFAR-10 (10 clases de imagenes de 32x32 ampliadas a 128 px) por el usuario `finetunes`. El modelo tiene 11.191.242 parametros y se publica en formato safetensors compatible con la libreria `transformers` mediante la tarea `image-classification`.

Su interes no es tanto el rendimiento aislado como su papel en un experimento de multiplicidad predictiva: forma parte de una serie de 20 ejecuciones (semillas 0 a 19) con la misma arquitectura, datos e hiperparametros, diferenciadas unicamente por la semilla de entrenamiento (en este caso, la 15). El repositorio incluye los logits (`eval_logits.npy`) y los embeddings de entrada de la ultima capa lineal (`eval_embeddings.npy`) para cada ejemplo del split de test, lo que permite estudiar la variabilidad de las predicciones entre modelos equivalentes.

En el split de test alcanza una precision de 0,9252 y un F1 macro de 0,9251, con un coste de entrenamiento de 4,2 minutos en una GPU NVIDIA GeForce RTX 5070 Ti. Es relevante para investigadores que necesitan modelos de referencia pequenos, reproducibles y con licencia Apache 2.0 para experimentos de incertidumbre, ensembles, calibracion o analisis de desacuerdo entre modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN con conexiones residuales, config de `microsoft/resnet-18`) |
| Parametros totales | 11.191.242 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen de 128 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se puede cuantizar con herramientas estandar de `transformers`, pero el autor no documenta recetas) |
| Idiomas soportados | no disponibles (modelo de clasificacion de imagenes, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Clases | 10 (CIFAR-10: avion, automovil, ave, gato, ciervo, perro, rana, caballo, barco, camion) |
| Resolucion de entrada | 128 px (eval: resize 146, center crop) |
| Libreria | transformers |
| Pipeline | image-classification |
| Tarea | image-classification |
| Tamano del repositorio | 0.0 GB (metadato del Hub) |

## Arquitectura y entrenamiento

Se trata de una ResNet-18 estandar con la configuracion de `microsoft/resnet-18` (commit `65a5785d9156231087c481e0c7dd33a5ff6f7e3e`), inicializada desde cero con pesos aleatorios y adaptada a 10 clases de salida. No se parte de pesos preentrenados en ImageNet ni de ningun otro corpus. La entrada se procesa a 128 px: durante el entrenamiento se aplica `RandomResizedCrop` con escala [0,35, 1,0] y volteo horizontal; en evaluacion, resize a 146 px y center crop.

El entrenamiento usa el split `train` de `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`), 30 epocas, tamano de lote 128, optimizador AdamW con tasa de aprendizaje 0,001, weight decay 0,05 (sin aplicar a sesgos ni normalizacion), 10 % de warmup seguido de decaimiento coseno, recorte de gradiente a 1,0 y autocast en bf16. No hay seleccion de modelo: se publica el modelo resultante de la ultima epoca. El tiempo total de entrenamiento fue de 4,2 minutos en una RTX 5070 Ti con CUDA 13.2.

La reproducibilidad esta documentada con detalle: semilla de entrenamiento 15 (inicializacion, aumento de datos, dropout y orden de datos), commit del repositorio `a7a435d982a734732e9a7c268fb509f26012785d`, algoritmos deterministas activados y versiones fijadas de `torch` 2.16.0, `transformers` 5.27.1, `datasets` 5.2.0, `accelerate` 1.16.0, `scikit-learn` 1.10.0 y `numpy` 2.5.5. El autor advierte que la igualdad bit a bit solo cabe esperar con el mismo modelo de GPU y la misma pila de software. El codigo, la configuracion y el `uv.lock` completos estan en la carpeta `training/` del repositorio.

## Capacidades

- Clasificacion de imagenes en las 10 clases de CIFAR-10 (iconos a color de 32x32 reescalados a 128 px).
- Extraccion de caracteristicas: el repositorio incluye `eval_embeddings.npy` (float16) con la entrada de la ultima capa lineal para cada ejemplo de test, utilizable para transferencia lineal, agrupamiento o analisis de representaciones.
- Acceso a logits por ejemplo mediante `eval_logits.npy`, en el orden del split de test, para estudios de calibracion, incertidumbre o comparacion entre semillas.
- Integracion directa con el pipeline `image-classification` de `transformers`.
- Informacion de desacuerdo entre modelos: al ser uno de 20 modelos identicos salvo por la semilla, permite medir multiplicidad predictiva y construir ensembles sin ambiguedad experimental.
- No soporta tool calling, agentes, razonamiento multi-paso, vision abierta (deteccion, segmentacion, VQA) ni capacidades multilingues: es un clasificador de 10 clases cerradas.

## Casos de uso

- Estudio de multiplicidad predictiva: el modelo se compara con las otras 19 semillas usando los logits almacenados (`eval_logits.npy`) para cuantificar cuantos ejemplos de test cambian de prediccion segun la semilla, una pregunta clasica de analisis de incertidumbre en aprendizaje supervisado.
- Investigacion en calibracion y confianza: al disponer de logits por ejemplo en un split de test fijo, se pueden calcular temperaturas de calibracion, curvas de fiabilidad y puntuaciones de confianza para comparar metodos de estimacion de incertidumbre con un modelo reducido y entrenable en minutos.
- Ensembles y voto mayoritario: combinando los 20 miembros de la serie se obtiene un ensemble de bajo coste para medir la ganancia frente a miembros individuales, con analisis de diversidad mediante los embeddings de la ultima capa.
- Referencia para transferencia de caracteristicas: los embeddings de 512 dimensiones extraidos de la ultima capa lineal sirven como linea base para clasificacion lineal sobre CIFAR-10 u otros conjuntos pequenos de imagenes en color, sin necesidad de entrenar una red desde cero.
- Pruebas de reproducibilidad de infraestructura: sirve como prueba de humo para validar pilas de software (versionado de `torch`, `transformers`, `datasets`, cuDNN) comparando los resultados con los metadatos publicados por el autor.
- Benchmark educativo y de investigacion reproductible: un modelo de 11M de parametros con licencia Apache 2.0, entrenamiento documentado y codigo de entrenamiento incluido es apropiado para practicas de aprendizaje profundo, cursos y validacion de pipelines de entrenamiento determinista.
- Analisis de representaciones: los embeddings almacenados permiten estudiar la estructura de las representaciones aprendidas desde cero (clusters por clase, separabilidad lineal, efectos de la semilla en la geometria del espacio de caracteristicas).

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card, split de test de `uoft-cs/cifar10`, sin verificacion independiente (`verified: false`):

| Conjunto | Metrica | Valor |
|---|---|---|
| CIFAR-10 (test) | Accuracy | 0.9252 |
| CIFAR-10 (test) | F1 macro | 0.9251 |

No se han publicado mas resultados de benchmarks en la informacion disponible. No hay comparaciones oficiales con otras arquitecturas en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: con 11,2M de parametros, los pesos ocupan unos 45 MB en float32 (unos 22 MB en fp16/bf16). El pico de memoria en inferencia por lotes pequenos se sitúa tipicamente entre 0,5 y 2 GB, segun el tamano de lote y la resolucion de entrada (128 px, 146 px en preprocesado de evaluacion).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM. La model card indica que el entrenamiento completo (30 epocas) se realizo en 4,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2; la inferencia en GPU es trivial en terminos de computo.
- Cabe en GPU consumer: si, cualquier GPU NVIDIA o AMD relativamente moderna (por ejemplo, RTX 20xx en adelante, RTX 3050 o superiores) e incluso en CPU para lotes pequenos.
- Opciones de despliegue: `transformers` con el pipeline `image-classification` (metodo documentado por el autor); tambien es posible exportar a ONNX o TorchScript, aunque no hay recetas publicadas en la model card. No se documentan configuraciones para vLLM, llama.cpp ni TGI, que no aplican de forma nativa a una CNN de clasificacion.
- Latencia y throughput: no disponibles de forma explicita; el dato indirecto disponible es el tiempo de entrenamiento (4,2 min para 30 epocas en una RTX 5070 Ti), que implica una carga de computo muy baja por imagen.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto / entrada | Rendimiento CIFAR-10 (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `finetunes/resnet18_scratch-seed_15-cifar10` | ResNet-18 desde cero | 11.191.242 | 128 px | Accuracy 0.9252; F1 macro 0.9251 | Apache 2.0 | Hugging Face |
| `microsoft/resnet-18` | ResNet-18 preentrenado en ImageNet-1k | ~11,2M (config equivalente) | 224 px | no disponible para CIFAR-10 en esta ficha | Apache 2.0 | Hugging Face |
| Otras semillas de la serie (seed 0 a 19) | ResNet-18 desde cero, mismo protocolo | ~11,2M | 128 px | no disponible (resultados por semilla no incluidos) | Apache 2.0 | Hugging Face |

No se dispone de resultados de benchmarks comparativos con otras arquitecturas (por ejemplo, ResNet-50, VGG o modelos preentrenados adaptados a CIFAR-10) en la informacion proporcionada, por lo que la comparativa numerica queda limitada a los datos del propio modelo.

## Limitaciones y advertencias

- Dominio cerrado: solo clasifica las 10 clases de CIFAR-10 con imagenes de baja resolucion reescaladas; no es adecuado para imagenes naturales de otra distribucion ni para deteccion, segmentacion o descripcion.
- Riesgo de alucinacion en sentido laxo: al ser un clasificador obligado a elegir una de 10 clases, siempre asignara una etiqueta aunque la imagen sea N/A o de otra categoria, con confianza potencialmente alta. No hay mecanismo de rechazo documentado.
- Sesgos del conjunto de datos: CIFAR-10 contiene imagenes de baja resolucion y con sesgos conocidos de la fuente original; el modelo hereda la distribucion de clases y los sesgos de la anotacion de CIFAR-10.
- Sin verificacion independiente: las metricas (0.9252 de accuracy y 0.9251 de F1 macro) estan declaradas por el autor con `verified: false`; no se han reproducido por terceros.
- Sin seleccion de modelo: se publica el modelo de la ultima epoca, sin checkpoint intermedio ni criterio de early stopping documentado; no se informa de la variabilidad entre epocas.
- Reproducibilidad limitada a la pila concreta: el autor advierte que la igualdad bit a bit solo cabe esperar con el mismo modelo de GPU y las mismas versiones de librerias (CUDA 13.2, cuDNN 92801, torch 2.16.0, transformers 5.27.1).
- Semilla especifica: este modelo corresponde a la semilla 15 de una serie de 20; su rendimiento puede diferir del de las otras semillas y no debe interpretarse como el rendimiento esperado del protocolo completo.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, no obstante las limitaciones del modelo lo hacen adecuado para investigacion y aplicaciones de nicho con imagenes parecidas a CIFAR-10, no para produccion general de vision.
- Idiomas: no aplica; el modelo no procesa texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_15-cifar10
- Arquitectura base en Hugging Face: https://huggingface.co/microsoft/resnet-18
- Conjunto de datos CIFAR-10 en Hugging Face: https://huggingface.co/datasets/uoft-cs/cifar10
- Commit de la configuracion de arquitectura: `65a5785d9156231087c481e0c7dd33a5ff6f7e3e` (referenciado en la model card)
- Commit del conjunto de datos: `0b2714987fa478483af9968de7c934580d0bb9a2` (referenciado en la model card)
- Commit del repositorio de entrenamiento: `a7a435d982a734732e9a7c268fb509f26012785d` (referenciado en la model card)
- Codigo y configuracion de entrenamiento: carpeta `training/` dentro del repositorio en Hugging Face
- Paper, blog, demo y otros enlaces: no disponibles en la informacion proporcionada
