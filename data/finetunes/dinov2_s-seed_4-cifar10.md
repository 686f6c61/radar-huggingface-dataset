# finetunes/dinov2_s-seed_4-cifar10

## Resumen

`dinov2_s-seed_4-cifar10` es un modelo de clasificacion de imagenes obtenido mediante ajuste fino completo (*full fine-tune*) del backbone `facebook/dinov2-small` sobre el conjunto de datos CIFAR-10 (10 clases). Lo publica el usuario `finetunes` como parte de una serie de cinco ejecuciones (semillas 0 a 4) con el mismo backbone, datos e hiperparametros, variando unicamente la semilla de ajuste fino, con el objetivo de estudiar la *predictive multiplicity* (variabilidad de predicciones entre modelos equivalentes).

El modelo es un transformer de vision (ViT) de 22.064.266 parametros con una nueva cabeza de clasificacion de 10 clases, entrenado durante 3 epocas a 224 px de resolucion. Su relevancia es metodologica mas que de producto: sirve como artefacto reproducible para investigar la incertidumbre y la divergencia de predicciones en modelos de clasificacion, y como ejemplo de fine-tuning rapido (3,2 minutos en una RTX 5070 Ti) sobre un dataset de referencia.

El repositorio incluye ademas `eval_logits.npy` con los logits de todos los ejemplos del split `test` en el orden del dataset, lo que facilita analisis comparativos entre las cinco semillas sin necesidad de reejecutar la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv2 ViT-S/14 (transformer de vision, backbone `facebook/dinov2-small`) con cabeza de clasificacion de 10 clases |
| Parametros totales | 22.064.266 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen a 224 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `facebook/dinov2-small` (commit `ed25f3a31f01632728cabb09d1542f84ab7b0056`), un ViT pequeno de DINOv2, y se le anade una cabeza de clasificacion nueva para las 10 clases de CIFAR-10. El ajuste es completo (todos los pesos del backbone se actualizan), no un simple *linear probe*.

Detalles del entrenamiento documentados en la model card:

- Dataset: `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`), entrenamiento sobre `train` y evaluacion sobre `test`.
- Preprocesado: entrada a 224 px; en entrenamiento `RandomResizedCrop` con escala [0.5, 1.0] y *horizontal flip*; en evaluacion redimensionado a 256 px y *center crop*.
- Hiperparametros: 3 epocas, batch 64, AdamW con lr 2e-05, weight decay 0.05 (excluido en sesgos y normas), 10 % de *warmup* seguido de decaimiento coseno, *gradient clipping* 1.0 y autocast en bf16.
- Sin seleccion de modelo: se publica el modelo tras la ultima epoca.
- Tiempo de entrenamiento: 3,2 minutos en una NVIDIA GeForce RTX 5070 Ti (CUDA 13.2, cuDNN 92801).
- Semilla de ajuste fino: 4 (inicializacion de la cabeza, aumento de datos, dropout y orden de datos).
- Reproducibilidad: algoritmos deterministas activados; la igualdad bit a bit solo se garantiza en la misma GPU y pila de software. El codigo, la configuracion y el `uv.lock` estan en el directorio `training/` del repositorio.

No se documenta uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de clasificacion.

## Capacidades

- Clasificacion de imagenes en 10 clases (CIFAR-10: avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco, camion).
- Extraccion de caracteristicas visuales mediante el backbone DINOv2 (utilizable como encoder para otras tareas de vision).
- Inferencia directa con el pipeline `image-classification` de `transformers`.
- Acceso a logits por ejemplo a traves de `eval_logits.npy`, lo que permite analisis de calibracion y comparacion entre semillas.
- No soporta generacion de texto, codigo, matematicas, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo exclusivamente de vision para clasificacion.

## Casos de uso

- Estudio de *predictive multiplicity*: comparar las predicciones de este modelo (semilla 4) con las de las semillas 0 a 3 sobre el mismo split `test` usando los logits precalculados, para medir cuanto diverge la frontera de decision entre ejecuciones equivalentes.
- Analisis de calibracion y confianza: al disponer de `eval_logits.npy` para todos los ejemplos de test, se pueden calcular metricas como ECE, entropia predictiva o margenes de decision sin reejecutar el modelo.
- Linea base reproducible en investigacion: sirve como referencia controlada en experimentos sobre incertidumbre, ensembles o deteccion de ejemplos fuera de distribucion, dado que el pipeline completo esta fijado (semilla, commits, versiones de paquetes).
- Clasificacion rapida de imagenes de baja resolucion en prototipos: con 22 M de parametros y entrada de 224 px, puede desplegarse en CPU o GPU modesta para tareas de demo o validacion de pipelines de vision.
- Docencia y formacion: ejemplo minimo y autocontenido de fine-tuning completo de un ViT con `transformers` y `accelerate`, con codigo y entorno bloqueados en el repositorio.
- Extraccion de embeddings para recuperacion o clustering: reutilizando el backbone ajustado como encoder de imagenes de 10 categorias o dominios cercanos, antes de la cabeza de clasificacion.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Dataset / split | Valor |
|---|---|---|
| Accuracy | uoft-cs/cifar10, test | 0,9859 |
| Macro F1 | uoft-cs/cifar10, test | 0,9859 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni curvas de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,1 GB en pesos (tamano del repo 0,1 GB); con activaciones y batch pequeno, cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para entrenamiento, el autor uso una NVIDIA GeForce RTX 5070 Ti (3,2 minutos para 3 epocas).
- Cabe en GPU consumer: si, en practicamente cualquier modelo (incluso integradas), dado el tamano de 22 M de parametros.
- Opciones de despliegue: pipeline `image-classification` de `transformers`; exportacion a ONNX o TorchScript no documentada en la informacion disponible. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de vision de este tipo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dinov2_s-seed_4-cifar10 | 22,06 M | Clasificacion de imagenes (CIFAR-10) | Imagen 224 px | apache-2.0 | Hugging Face (`finetunes/dinov2_s-seed_4-cifar10`) |
| facebook/dinov2-small | 22,06 M | Backbone de vision (auto-supervisado) | Imagen 224 px (14 px patch) | apache-2.0 | Hugging Face |
| Otras semillas de la serie (seed 0-3) | 22,06 M | Clasificacion de imagenes (CIFAR-10) | Imagen 224 px | apache-2.0 | Hugging Face (mismo autor, segun la model card) |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa de accuracy.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en las 10 clases de CIFAR-10; no generaliza a otras categorias sin reentrenamiento de la cabeza.
- Entrenado solo 3 epocas y sin seleccion de modelo (se publica el estado tras la ultima epoca), por lo que no hay garantia de que sea el mejor checkpoint de la ejecucion.
- La accuracy de 0,9859 esta declarada por el autor y marcada como no verificada en el `model-index`.
- Riesgo de sobreajuste al dominio CIFAR-10 (imagenes de 32x32 reescaladas a 224 px); el rendimiento en imagenes naturales de alta resolucion no esta documentado.
- Reproducibilidad bit a bit limitada a la misma GPU y pila de software (RTX 5070 Ti, CUDA 13.2, versiones concretas de torch/transformers); en otro hardware puede haber diferencias numericas.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios; no obstante, el modelo base DINOv2 tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- No apto para tareas fuera de la clasificacion de imagenes: no genera texto, no soporta tool calling ni razonamiento.
- Sesgos: no se documentan analisis de sesgo; al estar entrenado con CIFAR-10, hereda los sesgos de ese dataset (clases desbalanceadas, imagenes de baja resolucion, dominio muy acotado).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_4-cifar10
- Modelo base: https://huggingface.co/facebook/dinov2-small
- Dataset CIFAR-10: https://huggingface.co/datasets/uoft-cs/cifar10
- Codigo de entrenamiento: directorio `training/` dentro del repositorio del modelo (https://huggingface.co/finetunes/dinov2_s-seed_4-cifar10/tree/main/training)
