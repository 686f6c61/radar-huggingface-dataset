# finetunes/resnet50-seed_10-cifar10

## Resumen

`resnet50-seed_10-cifar10` es un fine-tune completo de `microsoft/resnet-50` sobre el conjunto de datos CIFAR-10 (10 clases) publicado por el usuario `finetunes`. Se trata de una red convolucional ResNet-50 de 23,58 millones de parametros entrenada para clasificacion de imagenes a 224 px de resolucion, con una nueva cabeza de clasificacion de 10 salidas.

El modelo forma parte de una familia de 20 ejecuciones (semillas 0-19) con el mismo backbone, datos e hiperparametros que solo difieren en la semilla de fine-tuning, pensadas para estudiar multiplicidad predictiva (predictive multiplicity) en clasificacion de imagenes. Esta variante concreta corresponde a la semilla 10.

Su relevancia es fundamentalmente metodologica: no es un modelo para produccion sino una pieza de un experimento reproducible. El repositorio incluye artefactos auxiliares (`eval_logits.npy` con los logits de todo el split `test` en orden de dataset y `eval_embeddings.npy` en float16 con la entrada de la capa lineal final) para comparar decisiones entre semillas. El entrenamiento completo llevo 3,5 minutos en una NVIDIA GeForce RTX 5070 Ti.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN convolutional, transformers) |
| Parametros totales | 23.581.642 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (modelo de vision sin capacidades linguisticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

ResNet-50 es una red neuronal convolucional residual con 50 capas, bloques residuales con atajos de identidad y una cabeza lineal final. En este fine-tune se ha sustituido la cabeza original de 1000 clases de ImageNet por una nueva cabeza de 10 clases para CIFAR-10. El modelo base es `microsoft/resnet-50` en el commit `34c2154c194f829b11125337b98c8f5f9965ff19`.

El fine-tune es completo (no LoRA ni adaptadores) sobre `uoft-cs/cifar10` en el commit `0b2714987fa478483af9968de7c934580d0bb9a2`, entrenando con el split `train` y evaluando en `test`. Las imagenes se redimensionan a 224 px; en entrenamiento se aplica RandomResizedCrop con escala [0.5, 1.0] y volteo horizontal, y en evaluacion un resize a 256 px seguido de center crop. El entrenamiento consta de 3 epocas, batch de 64, optimizador AdamW con learning rate 3e-4, weight decay 0,05 (sin aplicarlo a sesgos ni normalizaciones), 10 % de warmup seguido de decaimiento coseno, clipping de gradiente a 1,0 y autocast en bf16. No hay seleccion de modelo: se publica el modelo tras la ultima epoca.

La reproducibilidad esta documentada de forma exhaustiva: semilla de fine-tuning 10 (inicializacion de la cabeza, aumentado de datos, dropout y orden de datos), commit del repositorio `a7a435d982a734732e9a7c268fb509f26012785d`, hardware NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, y versiones de `accelerate` 1.16.0, `datasets` 5.2.0, `huggingface-hub` 2.8.0, `numpy` 2.5.5, `scikit-learn` 1.10.0, `torch` 2.16.0 y `transformers` 5.27.1. Se activaron algoritmos deterministas, aunque la igualdad bit a bit solo se espera en el mismo modelo de GPU y stack de software.

## Capacidades

- Clasificacion de imagenes en 10 clases de CIFAR-10 (avion, automovil, ave, gato, ciervo, perro, rana, caballo, barco, camion).
- Inferencia directa mediante el pipeline `image-classification` de transformers.
- Vision por computador unicamente: sin generacion de texto, sin tool calling, sin agentes y sin capacidades linguisticas.
- Entrada estandar de 224 px con preprocesado especifico (resize a 256 y center crop en evaluacion).
- Artefactos de evaluacion incluidos: logits (`eval_logits.npy`) y embeddings de la penultima capa (`eval_embeddings.npy`, float16) para todo el split `test` en orden de dataset.
- Pensado para experimentos de multiplicidad predictiva: las 20 semillas (0-19) comparten backbone y datos, comparando decisiones del modelo.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar, entre las 20 semillas publicadas (0-19), cuantas imagenes del split `test` reciben predicciones distintas, usando `eval_logits.npy` para analizar margenes de decision y `eval_embeddings.npy` para cuantificar la variabilidad del espacio de caracteristicas.
- Prototipado docente de fine-tuning de vision: ejemplo minimo de 3,5 minutos de entrenamiento en GPU consumer para ensenar fine-tune completo, preprocesado (RandomResizedCrop, center crop) y configuracion de AdamW con warmup y decaimiento coseno.
- Clasificacion rapida de imagenes de baja resolucion (32x32 reescaladas a 224): adecuado para demostraciones y pruebas de humo de un pipeline `image-classification` en entornos de laboratorio o notebooks.
- Generacion de embeddings para analisis de vecindad: los vectores de la capa previa a la cabeza (float16) permiten estudiar separabilidad de clases o detectar errores sistematicos con metricas simples (distancia coseno, kNN) en CIFAR-10.
- Baseline reproducible para investigacion en variabilidad de modelos: al fijar datos, backbone e hiperparametros y variar solo la semilla, sirve como referencia controlada en articulos sobre incertidumbre o ensembles de redes de vision.
- Auditoria de decisiones del cargador convolutional: el repo documenta commit, versiones de paquetes y hardware, permitiendo regenerar exactamente el entrenamiento (salvo igualdad bit a bit, condicionada al mismo stack de GPU).

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`), evaluados en el split `test` de `uoft-cs/cifar10`:

| Metrica | Valor |
|---|---|
| Accuracy | 0,9647 |
| Macro F1 | 0,9646 |

No se han publicado mas resultados de benchmarks (otros datasets, comparativas frente a modelos similares) en la informacion disponible. Los numeros anteriores una unica ejecucion de la semilla 10; no se han facilitado medias ni desviaciones a traves de las 20 semillas.

## Requisitos de hardware

- VRAM para inferencia: no disponible como dato oficial; con 23,58 millones de parametros en float32 (~94 MB de pesos) y activaciones de una imagen de 224x224, el modelo cabe ampliamente en cualquier GPU consumer, incluso en tarjetas con 4-8 GB de VRAM.
- Hardware de entrenamiento documentado: NVIDIA GeForce RTX 5070 Ti, con CUDA 13.2 y cuDNN 92801, en 3,5 minutos y 3 epocas.
- GPU recomendadas: cualquiera de consumo actual (RTX 3060 o superior) es mas que suficiente tanto para inferencia como para repetir el fine-tune; para lotes grandes se puede usar A100 o H100, aunque no son necesarios.
- Despliegue: compatible con `transformers` (`pipeline("image-classification")`), ONNX Runtime, TorchScript y TensorRT. No se documenta soporte en llama.cpp ni Ollama (no son aplicables a una CNN).
- Latencia y throughput: no disponibles como dato publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Dataset / tarea | Licencia | Contexto / entrada | Notas |
|---|---|---|---|---|---|
| `finetunes/resnet50-seed_10-cifar10` | 23,58 M | CIFAR-10 (10 clases) | Apache-2.0 | Imagen 224 px | Semilla 10 de 20 ejecuciones; accuracy 0,9647 en test |
| `microsoft/resnet-50` (base) | ~25,6 M (1000 clases) | ImageNet (1000 clases) | Apache-2.0 | Imagen 224 px | Modelo base; fuera de su dominio, no clasifica CIFAR-10 sin reentrenar |
| Otras semillas de la misma familia (`resnet50-seed_N-cifar10`) | 23,58 M | CIFAR-10 | Apache-2.0 | Imagen 224 px | Mismo backbone y datos; su rendimiento individual no se ha publicado aqui |

No se dispone de comparativas de rendimiento con precision para resolver automaticamente CIFAR-10 en el material proporcionado. Conviene senalar que esta ResNet-50 se entrena sobre imagenes de 32x32 reescaladas a 224 px (estandar ImageNet) en lugar de 32x32 nativas, lo que explica parte de la diferencia frente a referencias que trabajan a resolucion original.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos; al entrenarse sobre CIFAR-10 hereda sus sesgos de clase y de resolucion (imagenes de 32x32 muy bajas en contexto).
- Alucinacion: no aplica en un clasificador; pero la probabilidad predicha puede ser sobreconfiada aun cuando la imagen sea ambigua.
- Dominio: clasifica solo 10 clases fijas; fuera de ellas asignara una de las 10 etiquetas sin senal de rechazo.
- Idioma: no procede; el modelo no procesa texto.
- Reproducibilidad: la igualdad bit a bit solo se espera con el mismo modelo de GPU y stack de software; en otra tarjeta o versiones puede haber pequenas diferencias.
- Licencia: Apache-2.0 permite uso comercial y modificaciones, pero conviene revisar la licencia del dataset CIFAR-10 y del modelo base original (ambos con condiciones propias).
- Uso en produccion: el entrenamiento es de 3 epocas sin seleccion de modelo ni validacion independiente, y la cola de datos es no verificado (`verified: false`). Es una ejecucion experimental de un estudio de variabilidad, no un modelo optimizado para produccion.
- Resolucion: el pipeline introduce upscaling a 224 px y recorte de center crop, lo que puede perder detalle frente a modelos entrenados a 32x32 nativos.
- Artefactos adicionales: `eval_logits.npy` y `eval_embeddings.npy` estan pensados para evaluacion de CIFAR-10 y no para entradas arbitrarias.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/resnet50-seed_10-cifar10
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Dataset CIFAR-10: https://huggingface.co/datasets/uoft-cs/cifar10
- Repositorio de entrenamiento dentro del modelo: carpeta `training/` del repositorio de Hugging Face (no se proporciona URL directa adicional)
- Commit de documentacion: `a7a435d982a734732e9a7c268fb509f26012785d` (importante revisar los ficheros adjuntos); sin URL explicita en la informacion
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la informacion proporcionada.
