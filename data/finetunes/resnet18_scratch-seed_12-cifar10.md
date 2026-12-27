# finetunes/resnet18_scratch-seed_12-cifar10

## Resumen

`resnet18_scratch-seed_12-cifar10` es un modelo de clasificacion de imagenes basado en la arquitectura ResNet-18 de `microsoft/resnet-18`, entrenado desde cero (inicializacion aleatoria, sin pesos preentrenados) sobre el conjunto de datos CIFAR-10 de 10 clases. Lo publica el usuario `finetunes` como parte de una familia de 20 ejecuciones (semillas 0 a 19) con arquitectura, datos e hiperparametros identicos que solo difieren en la semilla de entrenamiento.

El objetivo declarado de esta serie es el estudio de la multiplicidad predictiva: disponer de 20 modelos equivalentes en rendimiento pero con decisiones distintas en los ejemplos ambiguos, junto con los logits (`eval_logits.npy`) y las embeddings de la capa lineal final (`eval_embeddings.npy`, float16) de todo el split de test en el orden del dataset. Esto permite analizar desacuerdos entre modelos, calibracion, incertidumbre epistémica y regiones de decision sin volver a entrenar.

Es relevante como referencia reproducible y ligera (11,19 M de parametros, entrenamiento de 4,2 minutos sobre una RTX 5070 Ti) para experimentos de incertidumbre, ensembles, deteccion de datos fuera de distribucion y docencia en vision por computador, no como modelo de produccion para clasificacion general de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN con conexiones residuales), config de `microsoft/resnet-18` sin pesos preentrenados |
| Parametros totales | 11.191.242 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); entrada de 128x128 px en entrenamiento, resize 146 + center crop en evaluacion |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estandar de PyTorch/transformers, no documentada por el autor) |
| Idiomas soportados | no disponible (etiquetas de clase en ingles: avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco, camion) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

Se emplea la configuracion de `microsoft/resnet-18` (commit `65a5785d9156231087c481e0c7dd33a5ff6f7e3e`) con inicializacion aleatoria, adaptada a CIFAR-10 con un cabezal de 10 clases y 11.191.242 parametros totales. El entrenamiento usa el split `train` de `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`) a 128 px, con aumento de datos consistente en `RandomResizedCrop` con escala [0.35, 1.0] y flip horizontal; en evaluacion se aplica resize a 146 px y center crop. Se entrenan 30 epocas con batch 128, AdamW con lr 0.001 y weight decay 0.05 (sin aplicar a sesgos ni capas de normalizacion), warmup del 10 % seguido de decaimiento coseno, gradient clipping en 1.0 y autocast en bf16.

No hay seleccion de modelo por validacion: se publica el modelo de la ultima epoca. La unica fuente de variacion respecto al resto de la serie es la semilla 12 (inicializacion de pesos, aumento de datos, dropout y orden de datos). El entrenamiento completo dura 4,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, Python 3.13.18, PyTorch 2.16.0 y transformers 5.27.1, con algoritmos deterministas activados (igualdad bit a bit esperada solo en la misma GPU y stack de software). El codigo, la configuracion y el `uv.lock` estan en el directorio `training/` del repositorio.

## Capacidades

- Clasificacion de imagenes en 10 clases de CIFAR-10 (avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco, camion) a partir de imagenes de baja resolucion (entrada de 128 px).
- Generacion de logits por clase y embeddings de la penultima capa (entrada de la capa lineal final) para analisis de representaciones.
- Inferencia directa mediante `pipeline("image-classification")` de `transformers`.
- Exportacion de logits y embeddings precalculados para el split de test completo (`eval_logits.npy`, `eval_embeddings.npy` en float16), util para comparaciones entre semillas sin ejecutar el modelo.
- No dispone de generacion de texto, razonamiento simbolico, tool calling, agentes, capacidades multilingues ni modalidades adicionales (audio, video).

## Casos de uso

- Estudio de multiplicidad predictiva: comparar los logits de las 20 semillas sobre los mismos ejemplos de test para medir con que frecuencia modelos de rendimiento equivalente discrepan en la etiqueta predicha y construir mapas de conflictividad del dataset.
- Ensembles y calibracion: combinar las salidas de varios miembros de la serie para obtener una prediccion por voto o promedio de probabilidades y evaluar si mejora la precision y la calibracion frente a un unico modelo.
- Deteccion de datos fuera de distribucion: usar la dispersion de predicciones entre semillas o la norma de las embeddings de la capa final para señalar imagenes atipicas respecto a CIFAR-10.
- Analisis de representaciones: aprovechar `eval_embeddings.npy` para proyectar el test con t-SNE o UMAP, estudiar la separacion de clases y localizar ejemplos en la frontera de decision.
- Docencia y validacion metodologica: ilustrar de forma reproducible el efecto de la semilla en el entrenamiento de CNN, el uso de AdamW con exclusión de sesgos y normas, y la ausencia de seleccion por validacion.
- Pruebas de regresion de pipelines de vision: servir como modelo de referencia pequeño y de inferencia rapida en entornos de CPU o GPU consumer para verificar preprocesado (resize 146 + center crop) y salida del pipeline.
- Base para transferencia y fine-tuning sobre tareas de juguete: al ser un ResNet-18 sin preentrenar, puede reutilizarse como inicializacion en experimentos controlados donde se quiera partir de un modelo con comportamiento conocido.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split `test` de `uoft-cs/cifar10` (verificacion no confirmada, `verified: false`):

| Metrica | Valor |
|---|---|
| Accuracy | 0.9280 |
| Macro F1 | 0.9278 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, frente a otros modelos o con datos de validacion) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (unos 45 MB de pesos) mas el espacio de activaciones para un lote pequeño; con precision mixta o cuantizacion a int8 el margen es aun mayor.
- GPU recomendadas: cualquier GPU con al menos 4 GB de memoria; en la practica es viable en RTX 3050, RTX 4060, RTX 4090, A100, H100 o incluso en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna, y tambien en CPU para lotes pequenos.
- Opciones de despliegue: `transformers` con `pipeline("image-classification")`, TorchServe o infraestructura propia de PyTorch; la exportacion a ONNX o a formatos tipo llama.cpp no esta documentada por el autor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia del coste de computo, el entrenamiento completo de 30 epocas sobre CIFAR-10 tardo 4,2 minutos en una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en CIFAR-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/resnet18_scratch-seed_12-cifar10` | 11,19 M | Imagen 128 px | Accuracy 0,9280 / Macro F1 0,9278 (test, sin verificar) | Apache 2.0 | Hugging Face, 0 descargas |
| `microsoft/resnet-18` | ~11,7 M (arquitectura de referencia) | Imagen 224 px preentrenado en ImageNet-1k | no disponible para CIFAR-10 en la informacion | Apache 2.0 | Hugging Face |
| Otras semillas de la misma serie `finetunes` (0 a 19) | 11,19 M | Imagen 128 px | no disponible individualmente; misma configuracion | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks publicados para otros modelos comparables en la informacion proporcionada. La diferencia clave frente a `microsoft/resnet-18` es que este modelo se entrena desde cero sobre las 10 clases de CIFAR-10, mientras que el original se entrena en ImageNet-1k con 1000 clases.

## Limitaciones y advertencias

- El modelo solo clasifica las 10 clases de CIFAR-10 y trabaja con imagenes de baja resolucion; su uso sobre fotografias de alta resolucion o dominios distintos no esta respaldado por los datos de entrenamiento.
- Al entrenarse desde cero sin pesos preentrenados, la capacidad de generalizacion fuera de CIFAR-10 es limitada; es previsible un rendimiento muy bajo en datos fuera de distribucion.
- No se realizo seleccion de modelo por validacion: se publica el estado de la ultima epoca, lo que puede incluir sobreajuste no diagnosticado.
- Las metricas publicadas no estan verificadas (`verified: false`); conviene reproducirlas con el codigo y las versiones fijadas antes de citarlas.
- La reproducibilidad bit a bit solo esta garantizada en la misma GPU (RTX 5070 Ti) y con el stack de software indicado.
- Sesgos conocidos: no disponibles en la informacion proporcionada; como todo modelo entrenado en CIFAR-10, hereda los sesgos y desequilibrios de ese dataset.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si puede producir etiquetas seguras y erroneas en imagenes ambiguas; los logits permiten detectar baja confianza.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; no se declaran restricciones adicionales.
- No esta pensado como endpoint de produccion para clasificacion general; su valor principal es experimental y didactico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_12-cifar10
- Arquitectura de referencia: https://huggingface.co/microsoft/resnet-18
- Dataset CIFAR-10: https://huggingface.co/datasets/uoft-cs/cifar10
- Codigo de entrenamiento, configuracion y `uv.lock`: directorio `training/` dentro del repositorio del modelo (commit del repo `a7a435d982a734732e9a7c268fb509f26012785d`)
- Paper de ResNet (referencia de la arquitectura, no enlazado en la busqueda web): no disponible
