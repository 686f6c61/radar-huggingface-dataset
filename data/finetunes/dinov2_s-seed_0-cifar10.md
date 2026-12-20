# finetunes/dinov2_s-seed_0-cifar10

## Resumen

`dinov2_s-seed_0-cifar10` es un modelo de clasificacion de imagenes obtenido mediante ajuste fino completo (*full fine-tune*) del backbone `facebook/dinov2-small` sobre el conjunto de datos CIFAR-10 (10 clases). Lo publica el usuario `finetunes` y forma parte de una serie de cinco ejecuciones (semillas 0 a 4) con el mismo backbone, datos e hiperparametros, cuyo unico factor variable es la semilla de ajuste fino. El proposito declarado es el estudio de *predictive multiplicity*, es decir, analizar como distintas ejecuciones igualmente validas producen predicciones divergentes en ejemplos concretos.

El modelo es un transformer de vision (ViT) de aproximadamente 22 millones de parametros, con entrada de 224 px y una nueva cabeza de clasificacion de 10 clases. Su relevancia es fundamentalmente metodologica y de investigacion: no busca competir en estado del arte, sino ofrecer un punto de referencia reproducible y verificable (se documentan commits exactos, versiones de librerias, hardware y semillas) para estudios sobre variabilidad de predicciones, calibracion y ensamblados.

El repositorio ocupa 0,1 GB, se distribuye en formato `safetensors` y emplea la libreria `transformers` con la tarea `image-classification`. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (DINOv2-small), transformer de vision con cabeza de clasificacion lineal |
| Parametros totales | 22.064.266 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen de 224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El backbone es `facebook/dinov2-small` (commit `ed25f3a31f01632728cabb09d1542f84ab7b0056`), un Vision Transformer entrenado con el metodo de auto-supervision DINOv2. Sobre el se realiza un ajuste fino completo y se anade una nueva cabeza de clasificacion para las 10 clases de CIFAR-10. La entrada se procesa a 224 px; durante el entrenamiento se aplica `RandomResizedCrop` con escala [0.5, 1.0] y *horizontal flip*, y en evaluacion se redimensiona a 256 y se aplica *center crop*.

El entrenamiento se realizo sobre el split `train` de `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`) durante 3 epocas, con batch 64, optimizador AdamW con learning rate 2e-05, weight decay 0.05 (sin aplicar a biases ni normas), 10% de warmup seguido de decaimiento coseno, *gradient clipping* de 1.0 y autocast en bf16. No se realizo seleccion de modelo: se publica el modelo tras la ultima epoca. El tiempo total de entrenamiento fue de 3,2 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801). Se habilitaron algoritmos deterministas, con la advertencia de que la igualdad bit a bit solo cabe esperar en el mismo modelo de GPU y pila de software.

La semilla de ajuste fino (inicializacion de la cabeza, aumentacion, dropout y orden de datos) es `0`. El repositorio incluye `eval_logits.npy` con los logits de todos los ejemplos de `test` en el orden del dataset, y el codigo, configuracion y `uv.lock` completos en el directorio `training/`.

## Capacidades

- Clasificacion de imagenes en 10 clases (CIFAR-10: avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco y camion).
- Extraccion de representaciones visuales mediante el backbone ViT subyacente.
- Inferencia directa con el pipeline `image-classification` de `transformers`.
- Salida de logits por clase (documentada via `eval_logits.npy` para el split de test).
- Reproducibilidad determinista bajo la misma GPU y pila de software.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un clasificador de vision puro.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Estudio de *predictive multiplicity*: comparar las predicciones de esta semilla con las de las semillas 1 a 4 sobre los mismos ejemplos de test para identificar imagenes donde los modelos discrepan, usando los logits precomputados en `eval_logits.npy`.
- Investigacion sobre calibracion y confianza: analizar la distribucion de probabilidades y la fiabilidad de las predicciones en CIFAR-10 a partir de los logits guardados.
- Construccion de ensamblados: combinar las cinco ejecuciones de la serie para medir la ganancia de un ensamblado frente a un modelo individual.
- Docencia y formacion en ajuste fino de transformers de vision: el repositorio incluye configuracion, `uv.lock` y versiones exactas de librerias, lo que facilita reproducir el flujo completo en un entorno controlado.
- Linea base para experimentos de robustez: servir como referencia de un ajuste fino estandar (3 epocas, AdamW, bf16) frente a variantes con regularizacion, aumentacion o seleccion de modelo.
- Prototipado rapido de clasificacion de imagenes de baja resolucion: el modelo puede integrarse en un pipeline de `transformers` para clasificar imagenes de 10 categorias en entornos de pruebas o demos.
- Auditoria de reproducibilidad: verificar que la ejecucion con la misma semilla y pila de software reproduce los resultados declarados (accuracy 0,9848 en test).

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`), sobre el split `test` de `uoft-cs/cifar10`:

| Metrica | Valor |
|---|---|
| Accuracy | 0,9848 |
| Macro F1 | 0,9848 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 22 millones de parametros y pesos en fp32 (unos 88 MB) o bf16 (unos 44 MB), el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para inferencia; el entrenamiento documentado se realizo en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.), e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: pipeline de `transformers`, exportacion a ONNX, TorchScript o formatos compatibles con servidores de inferencia; no se documentan configuraciones especificas para vLLM, llama.cpp, Ollama o TGI (no aplicables o no disponibles para este tipo de modelo).
- Latencia y throughput estimados: no disponibles; el tiempo de entrenamiento documentado fue de 3,2 minutos para 3 epocas sobre una RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en CIFAR-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dinov2_s-seed_0-cifar10` | 22,06 M | imagen 224 px | accuracy 0,9848 (test, declarado) | Apache 2.0 | Hugging Face |
| `facebook/dinov2-small` (backbone sin ajuste) | ~22 M | imagen 224 px | no disponible | Apache 2.0 | Hugging Face |
| Otras semillas de la serie (seed 1-4) | 22,06 M | imagen 224 px | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

No se dispone en la informacion proporcionada de resultados de otros modelos comparables en CIFAR-10.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en las 10 clases de CIFAR-10; no generaliza a otras categorias sin reentrenamiento.
- Las metricas declaradas (accuracy y macro F1 de 0,9848) no estan verificadas por un tercero (`verified: false`).
- No se realizo seleccion de modelo: se publica el estado tras la ultima epoca, lo que puede no ser optimo.
- La reproducibilidad bit a bit solo esta garantizada en el mismo modelo de GPU y pila de software; en otro hardware pueden aparecer diferencias.
- Al ser un modelo de vision, no tiene capacidades de texto, tool calling ni agentes.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de clasificacion erronea en imagenes fuera de distribucion o de baja calidad.
- Sesgos: no se documentan analisis de sesgos; el modelo hereda los sesgos del backbone DINOv2 y de CIFAR-10.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del backbone base y del dataset CIFAR-10.
- El modelo esta pensado para investigacion sobre multiplicidad predictiva; su uso en produccion como clasificador general no esta avalado por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_0-cifar10
- Backbone base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/uoft-cs/cifar10
- Codigo de entrenamiento: directorio `training/` dentro del repositorio del modelo.
