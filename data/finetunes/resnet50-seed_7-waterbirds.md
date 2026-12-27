# finetunes/resnet50-seed_7-waterbirds

## Resumen

`finetunes/resnet50-seed_7-waterbirds` es un modelo de clasificacion de imagenes basado en `microsoft/resnet-50` (ResNet-50, 23.565.250 parametros) afinado completamente sobre el conjunto de datos Waterbirds, con dos clases (ave terrestre y ave acuatica). Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones (semillas 0 a 19) que comparten backbone, datos e hiperparametros y difieren unicamente en la semilla de ajuste fino.

El objetivo declarado no es lograr un clasificador de produccion, sino estudiar la multiplicidad predictiva: medir cuanto varian las predicciones y las metricas entre modelos entrenados con distintas semillas sobre los mismos datos. La relevancia practica esta en su utilidad como referencia metodologica y como ejemplo reproducible: incluye logits (`eval_logits.npy`) y embeddings de la ultima capa lineal (`eval_embeddings.npy`) para cada ejemplo del split de test, lo que facilita analisis de calibracion, ensamblado y sensibilidad a la semilla.

Arquitectura convolucional ResNet-50 de 50 capas con cabecera de clasificacion nueva de dos clases, entrada de 224 px y licencia Apache 2.0. Los pesos ocupan aproximadamente 0,1 GB y estan en formato safetensors, listos para usar con la libreria transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (red neuronal convolucional residual, 50 capas) |
| Parametros totales | 23.565.250 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes, entrada 224x224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estandar de PyTorch, no documentada por el autor) |
| Idiomas soportados | no disponible (tarea de vision) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es ResNet-50, una red convolucional residual de 50 capas preentrenada por Microsoft (`microsoft/resnet-50`, commit `34c2154c194f829b11125337b98c8f5f9965ff19`). El ajuste es completo (full fine-tune) con una nueva cabecera de clasificacion adaptada a las dos clases de Waterbirds.

El entrenamiento usa el dataset `grodino/waterbirds` (commit `e9856c710d0da2e4029d116cdd9d5fce7cc2bc80`), entrenando sobre `train` y evaluando sobre `test`. Las imagenes se escalan a 224 px: durante entrenamiento se aplica RandomResizedCrop con escala [0.5, 1.0] y volteo horizontal; en evaluacion, resize a 256 px y recorte central. Se entrenaron 10 epocas con batch 32, AdamW con tasa de aprendizaje 0.0003, weight decay 0.05 (sin aplicar a sesgos ni capas de normalizacion), 10 % de warmup seguido de decaimiento coseno, recorte de gradiente de 1.0 y autocast en bf16. No hay seleccion de modelo: se publica el modelo tras la ultima epoca. El tiempo total de entrenamiento fue de 1,6 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801.

La reproducibilidad es uno de los puntos tecnicos centrales: se fija la semilla de ajuste fino (inicializacion de cabecera, augmentacion, dropout y orden de datos) en 7, se habilitan algoritmos deterministas y se documenta el stack exacto (torch 2.16.0, transformers 5.27.1, accelerate 1.16.0, datasets 5.2.0, numpy 2.5.5, scikit-learn 1.10.0). El autor advierte que la igualdad bit a bit solo es esperable con el mismo modelo de GPU y el mismo stack de software.

## Capacidades

- Clasificacion binaria de imagenes en dos categorias: ave terrestre y ave acuatica, con entrada RGB de 224x224 px.
- Extraccion de caracteristicas: el repositorio incluye `eval_embeddings.npy` (float16) con la activacion de entrada de la ultima capa lineal para cada ejemplo de test, utilizable para analisis de representaciones.
- Uso directo con `pipeline("image-classification")` de la libreria transformers.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- Capacidades multilingues: no aplica (modelo de vision sin componente de texto).
- Capacidad especial: participa en un estudio de multiplicidad predictiva con 20 semillas y proporciona logits precomputados (`eval_logits.npy`) sobre el split de test.
- Clasificacion de dos clases unicamente: no esta cuando a generalizar a otras taxonomias sin reentrenamiento.

## Casos de uso

- Analisis de multiplicidad predictiva en investigacion: la inclusion de logits y embeddings de test permite cuantificar el desacuerdo entre semillas 0 a 19, calcular varianza de predicciones y medir cuan estable es una metrica concreta frente a la aleatoriedad del entrenamiento.
- Linea base reproducible en experimentos de vision: con configuracion, `uv.lock` y commits fijados, sirve como punto de partida para comparar tecnicas de robustez o regularizacion de atributos espurios.
- Estudio de sesgos de correlacion espuria: Waterbirds esta disenado para medir dependencia de fondos correlacionados con la etiqueta; el modelo permite analizar la diferencia entre accuracy global (0,9327) y worst-group accuracy (0,7336).
- Docencia y formacion en aprendizaje profundo: su tamano reducido, coste de entrenamiento de 1,6 minutos y licencia Apache 2.0 lo hacen adecuado para practicas de ajuste fino de clasificadores y evaluacion detallada por subgrupos.
- Evaluacion de calibracion y tecnicas de ensamblado: al disponer de logits precomputados de varias semillas, se pueden probar metodos de calibracion de temperatura, conformal prediction o promediado de modelos sin recompilar los modelos.
- Prototipado de clasificadores de aves en contextos controlados: puede usarse como componente de demostracion en un pipeline que distingue aves terrestres y acuaticas siempre que las clases coincidan con las de Waterbirds y el dominio se parezca al de entrenamiento.
- Validacion de metricas en pipelines de evaluacion: dado que el autor publica la definicion exacta de split y la libreria scikit-learn fijada, el modelo sirve para comprobar que una implementacion de worst-group accuracy reproduce valores publicados.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (metricas no verificadas, `verified: false`) sobre el split `test` de `grodino/waterbirds`:

| Metrica | Valor |
|---|---|
| Accuracy | 0,9327 |
| Macro F1 | 0,9023 |
| Worst-group accuracy | 0,7336 |
| Accuracy, landbird/land | 0,9991 |
| Accuracy, landbird/water | 0,9153 |
| Accuracy, waterbird/land | 0,7336 |
| Accuracy, waterbird/water | 0,9595 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2 a 0,5 GB en fp32 para el modelo (23,6 M de parametros) mas el coste de activaciones de una imagen de 224 px; en la practica cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquiera con al menos 2 GB de VRAM; el entrenamiento documentado se ejecuto en una NVIDIA GeForce RTX 5070 Ti en 1,6 minutos, lo que indica que una GPU equivalente o inferior es suficiente para ajuste fino.
- Cabe en GPU consumer: si, practicamente todas (GTX 1650 o superiores, RTX 3050 en adelante, incluidas RTX 40 y 50 series). Tambien es viable en CPU para inferencia puntual.
- Opciones de despliegue: transformers `pipeline("image-classification")`, TorchServe o FastAPI con torch para servicio HTTP; exportacion a ONNX Runtime o TensorRT para inferencia optimizada; la cuantizacion a int8 es posible con las herramientas estandar de PyTorch aunque el autor no la documenta.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones de latencia y solo documenta el tiempo de entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Tarea | Accuracy en Waterbirds test | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| resnet50-seed_7-waterbirds (este modelo) | 23,5 M | 224x224 px | Clasificacion binaria | 0,9327 (global), 0,7336 (worst-group) | Apache 2.0 | Hugging Face |
| microsoft/resnet-50 (backbone base) | 25,6 M sin cabecera ajustada | 224x224 px | Clasificacion ImageNet-1k (1000 clases) | no disponible como clasificador binario | Apache 2.0 | Hugging Face |
| Otras semillas de la misma serie (0 a 19) | 23,5 M | 224x224 px | Clasificacion binaria | no disponible en esta ficha | Apache 2.0 | Hugging Face (repositorio del autor `finetunes`) |
| Otros clasificadores sobre Waterbirds (ResNet-50 fine-tuned) | variable | 224x224 px | Clasificacion binaria | no disponible en la informacion proporcionada | variable | no disponible |

## Limitaciones y advertencias

- El dataset Waterbirds presenta correlacion espuria entre el fondo (tierra/agua) y la etiqueta, de modo que una accuracy global alta no implica un clasificador robusto: la accuracy del grupo waterbird/land cae a 0,7336 frente a 0,9991 en landbird/land.
- Metricas declaradas por el autor con `verified: false`; no han sido verificadas por un tercero.
- Sesgo potencial derivado de la distribucion de Waterbirds (pocas imagenes de ciertos subgrupos) y de la composicion del dataset de entrenamiento, no analizada en la model card.
- Solo dos clases (landbird y waterbird) y un unico dominio de imagenes; no se garantiza comportamiento fuera de la distribucion de Waterbirds.
- No esta documentada la cuantizacion; cualquier compresion anade riesgo de degradacion de la precision en el grupo minoritario.
- Determinismo bit a bit solo con el mismo modelo de GPU y stack de software (RTX 5070 Ti, CUDA 13.2, cuDNN 92801, torch 2.16.0, transformers 5.27.1); en otro entorno se deben esperar pequenas variaciones.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias del dataset (`grodino/waterbirds`) y del modelo base (`microsoft/resnet-50`, Apache 2.0).
- El repositorio tiene 0 descargas y 0 likes y fue creado el 27 de diciembre de 2026, por lo que su adopcion y soporte comunitario son practicamente nulos.
- Modelo pensado para investigacion sobre multiplicidad predictiva; no se recomienda como sistema de clasificacion de produccion sin validacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet50-seed_7-waterbirds
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Dataset: https://huggingface.co/datasets/grodino/waterbirds
- Codigo de entrenamiento y configuracion: directorio `training/` del repositorio del modelo
- Paper original de ResNet (He et al., 2015): no disponible en la informacion proporcionada como enlace
- Paper original de Waterbirds (Sagawa et al., 2019): no disponible en la informacion proporcionada como enlace
