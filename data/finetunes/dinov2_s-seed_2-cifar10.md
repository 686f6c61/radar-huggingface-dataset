# finetunes/dinov2_s-seed_2-cifar10

## Resumen

`dinov2_s-seed_2-cifar10` es un modelo de clasificacion de imagenes obtenido mediante fine-tuning completo del backbone `facebook/dinov2-small` sobre el conjunto de datos CIFAR-10 (10 clases). Lo publica el usuario `finetunes` dentro de una serie de cinco ejecuciones (semillas 0 a 4) con el mismo backbone, datos e hiperparametros, concebidas para estudiar multiplicidad predictiva: la variabilidad de las predicciones entre modelos entrenados de forma identica salvo por la semilla.

El modelo es un transformer de vision (ViT) con 22.064.266 parametros y una nueva cabeza de clasificacion de 10 clases. Se entrena en apenas 3,2 minutos sobre una NVIDIA GeForce RTX 5070 Ti, lo que lo convierte en un ejemplo reproducible y ligero de fine-tuning supervisado de un encoder visual auto-supervisado. Su relevancia actual es metodologica mas que de producto: sirve como referencia para medir incertidumbre y desacuerdo entre modelos, y como baseline de clasificacion de imagenes de baja resolucion.

El resultado declarado en la model card es una precision del 98,55% y un macro F1 del 98,55% en el split de test de CIFAR-10, con los logits de test publicados en `eval_logits.npy` para permitir analisis posteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv2 ViT-S/14, backbone `facebook/dinov2-small`) con cabeza de clasificacion nueva |
| Parametros totales | 22.064.266 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen a 224 px; el modelo no es de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan versiones cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision; sin capacidades linguisticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El backbone es `facebook/dinov2-small` (revision `ed25f3a31f01632728cabb09d1542f84ab7b0056`), un ViT pequeno preentrenado de forma auto-supervisada con el metodo DINOv2. Sobre el se anade una cabeza de clasificacion de 10 clases y se realiza un fine-tune completo (todos los parametros, no solo la cabeza).

El entrenamiento usa `uoft-cs/cifar10` (revision `0b2714987fa478483af9968de7c934580d0bb9a2`), split `train` para entrenar y `test` para evaluar. Preprocesado a 224 px: en entrenamiento, `RandomResizedCrop` con escala [0.5, 1.0] y flip horizontal; en evaluacion, resize a 256 y center crop. Hiperparametros: 3 epocas, batch 64, AdamW con learning rate 2e-05, weight decay 0.05 (sin aplicar a biases ni normas), warmup del 10% seguido de decaimiento coseno, gradient clipping 1.0 y autocast en bf16. No hay seleccion de modelo: se publica el modelo tras la ultima epoca. Tiempo de entrenamiento: 3,2 minutos.

La reproducibilidad esta documentada en detalle: semilla de fine-tuning 2 (inicializacion de la cabeza, aumentos, dropout y orden de datos), commit del repo `8594a30ea4cc87990db51df1e7f11bb06cbf6ac5`, hardware NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, Python 3.13.18 sobre Linux, y versiones fijadas de `accelerate` 1.16.0, `datasets` 5.2.0, `huggingface-hub` 2.8.0, `numpy` 2.5.5, `scikit-learn` 1.10.0, `torch` 2.16.0 y `transformers` 5.27.1. Se activaron algoritmos deterministas, aunque la igualdad bit a bit solo se espera en la misma GPU y stack de software.

Un detalle tecnico relevante: `transformers` 5 sustituye la activacion GELU del modelo por el kernel del Hub `kernels-community/activation`, que se carga por defecto si el paquete `kernels` esta instalado. La ejecucion uso la revision `6064191d675bef0616c20c22cc66a24bf7a800f1`, no registrada en la procedencia. Su forward coincide bit a bit con `torch.nn.functional.gelu`, pero en float32 el gradiente difiere hasta aproximadamente 1e-6 respecto a PyTorch. Para reproducir bit a bit hace falta el mismo kernel; con `USE_HUB_KERNELS=0` el resultado difiere ligeramente. La revision `ac1456bb9b6a4afaafda9e7813162f9a6b8fd762` (publicada el 2026-12-21) da resultados identicos bit a bit a la usada aqui.

## Capacidades

- Clasificacion de imagenes en 10 clases (las clases de CIFAR-10: avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco y camion).
- Extraccion de caracteristicas visuales mediante el backbone DINOv2 subyacente, reutilizable para otras tareas de vision si se descarta la cabeza.
- Inferencia directa con el pipeline `image-classification` de `transformers`.
- Salida de logits por clase, publicados para el split de test en `eval_logits.npy` en el orden del dataset.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, capacidades multilingues ni modos de pensamiento.
- No es multimodal en el sentido de texto-imagen: solo procesa imagenes.

## Casos de uso

- Estudio de multiplicidad predictiva: junto con las otras cuatro semillas de la serie, permite medir el desacuerdo entre modelos entrenados con hiperparametros identicos y cuantificar la incertidumbre del fine-tuning en clasificacion de imagenes de baja resolucion.
- Baseline de clasificacion en CIFAR-10: sirve como referencia rapida (98,55% de precision) para comparar metodos de fine-tuning, aumentos de datos o cabezas de clasificacion alternativas sobre el mismo backbone.
- Prototipado de pipelines de vision: al ser un modelo de 22 millones de parametros y 0,1 GB de repo, se integra en prototipos y notebooks sin requerir GPU de gama alta.
- Analisis de calibracion y confianza: los logits de test permiten estudiar calibracion, temperatura y tecnicas de deteccion de errores sin volver a entrenar.
- Docencia y experimentos reproducibles: el codigo, config y `uv.lock` incluidos en `training/` lo convierten en un ejemplo completo de fine-tuning determinista de un ViT con `transformers`.
- Clasificacion de imagenes de 32x32 reescaladas a 224 px en entornos de investigacion: util para validar rapidamente si un encoder auto-supervisado transfiere bien a una tarea de 10 clases con pocas epocas.
- Extraccion de embeddings para tareas descendentes: descartando la cabeza, el backbone DINOv2 puede alimentar clasificadores lineales o sistemas de recuperacion visual en dominios similares.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Dataset | Split | Metrica | Valor |
|---|---|---|---|
| uoft-cs/cifar10 | test | Accuracy | 0,9855 |
| uoft-cs/cifar10 | test | Macro F1 | 0,9855 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (22 millones de parametros, aproximadamente 88 MB de pesos) mas el overhead de activaciones a 224 px; el repo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el entrenamiento se realizo en una NVIDIA GeForce RTX 5070 Ti en 3,2 minutos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU para inferencia puntual.
- Opciones de despliegue: pipeline `image-classification` de `transformers`, `torch` directo con los safetensors, y exportacion a ONNX o TorchScript si se necesita. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en CIFAR-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dinov2_s-seed_2-cifar10 | 22.064.266 | Imagen 224 px | 98,55% accuracy (declarado) | apache-2.0 | Hugging Face |
| facebook/dinov2-small | no disponible en la informacion (backbone base) | Imagen 224 px | no disponible (no clasifica CIFAR-10 sin cabeza) | apache-2.0 | Hugging Face |
| Otras semillas de la serie `finetunes` (seeds 0-4) | 22.064.266 | Imagen 224 px | no disponible en la informacion | apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en las 10 clases de CIFAR-10; no generaliza a otras categorias sin reentrenar la cabeza.
- Entrenado con imagenes de 32x32 reescaladas a 224 px; su comportamiento en imagenes naturales de alta resolucion no esta documentado.
- Solo se publica el modelo tras la ultima epoca, sin seleccion por validacion; no hay garantia de que sea el mejor checkpoint de la ejecucion.
- La precision del 98,55% esta declarada por el autor y marcada como no verificada en el model-index.
- Riesgo de sobreajuste al split de test de CIFAR-10 si se usa para comparaciones repetidas; los logits publicados facilitan analisis, pero tambien invitan a ajustar decisiones sobre el mismo test.
- Reproduccion bit a bit condicionada al mismo kernel GELU del Hub y al mismo stack de software y GPU; con `USE_HUB_KERNELS=0` los resultados difieren ligeramente.
- Licencia Apache 2.0: permite uso comercial, pero el modelo hereda las limitaciones del backbone DINOv2 y de CIFAR-10, cuyos terminos de uso deben revisarse por separado.
- No apto para tareas de texto, generacion, agentes ni razonamiento; no tiene capacidades linguisticas.
- El modelo tiene 38 descargas y 0 likes en el momento de la consulta, sin evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/dinov2_s-seed_2-cifar10
- Backbone base: https://huggingface.co/facebook/dinov2-small
- Dataset: https://huggingface.co/datasets/uoft-cs/cifar10
- Kernel GELU del Hub: https://huggingface.co/kernels-community/activation
