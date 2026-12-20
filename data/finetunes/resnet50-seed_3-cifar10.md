# finetunes/resnet50-seed_3-cifar10

## Resumen

`resnet50-seed_3-cifar10` es un modelo de clasificacion de imagenes basado en la arquitectura ResNet-50, publicado por el usuario `finetunes` en Hugging Face. Se trata de un ajuste fino completo (full fine-tune) del backbone `microsoft/resnet-50` sobre el conjunto de datos CIFAR-10 (10 clases), con una nueva cabeza de clasificacion entrenada desde cero. El modelo forma parte de una serie de cinco ejecuciones (seeds 0 a 4) que comparten backbone, datos e hiperparametros y difieren unicamente en la semilla de ajuste fino, con el objetivo de estudiar multiplicidad predictiva (predictive multiplicity), es decir, como pequenas variaciones en el entrenamiento producen modelos con predicciones distintas sobre los mismos ejemplos.

El modelo tiene 23.581.642 parametros y un tamano de repositorio de 0,1 GB, lo que lo convierte en un clasificador compacto y facil de desplegar. Alcanza una precision del 96,73 % en el split de test de CIFAR-10 segun los datos declarados por el autor. Su relevancia es principalmente metodologica y de investigacion en reproducibilidad, mas que de rendimiento estado del arte. Se distribuye bajo licencia Apache 2.0 y en formato safetensors compatible con la libreria `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (red neuronal convolucional residual) |
| Parametros totales | 23.581.642 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen de 224 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura ResNet-50, una red convolucional con conexiones residuales organizada en bloques de cuello de botella. Se parte de los pesos preentrenados de `microsoft/resnet-50` (commit `34c2154c194f829b11125337b98c8f5f9965ff19`) y se realiza un ajuste fino completo con una nueva cabeza de clasificacion de 10 salidas correspondiente a las clases de CIFAR-10. La entrada se procesa a 224 px; durante el entrenamiento se aplica `RandomResizedCrop` con escala [0.5, 1.0] y volteo horizontal, y en evaluacion se redimensiona a 256 px con recorte central.

El entrenamiento se ejecuto durante 3 epocas con tamano de lote 64, optimizador AdamW con tasa de aprendizaje 0,0003, weight decay 0,05 (no aplicado a sesgos ni capas de normalizacion), calentamiento del 10 % seguido de decaimiento coseno, recorte de gradiente de 1,0 y autocast en bf16. No se realizo seleccion de modelo: se publica el modelo resultante de la ultima epoca. La semilla de ajuste fino (inicializacion de la cabeza, aumento de datos, dropout y orden de los datos) es la 3. El entrenamiento completo duro 3,5 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801. Se activaron algoritmos deterministas, esperandose igualdad bit a bit solo en la misma GPU y pila de software. El repositorio incluye `eval_logits.npy` con los logits de cada ejemplo de test en el orden del dataset.

## Capacidades

- Clasificacion de imagenes en 10 categorias de CIFAR-10 (avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco, camion).
- Inferencia de imagen unica mediante el pipeline `image-classification` de `transformers`.
- Extraccion de logits por ejemplo, util para analisis de incertidumbre y multiplicidad predictiva.
- Entrada de imagen a 224 px con preprocesado estandar (redimensionado a 256 y recorte central en evaluacion).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al ser un modelo puramente de vision.
- No dispone de modo de pensamiento, vision generativa, audio ni generacion de texto.

## Casos de uso

- Estudio de multiplicidad predictiva: el modelo es una de cinco ejecuciones con distinta semilla; comparando los logits de `eval_logits.npy` entre las cinco variantes se puede medir el desacuerdo en las predicciones sobre el mismo conjunto de test, algo relevante en investigacion sobre incertidumbre y reproducibilidad.
- Clasificacion de imagenes de baja resolucion en prototipos: con 23,5 M de parametros y un repositorio de 0,1 GB, es adecuado para validar rapidamente pipelines de clasificacion en entornos con recursos limitados.
- Benchmark de reproducibilidad en entornos de investigacion: al documentar semilla, commits, versiones de paquetes y hardware, sirve como referencia para comprobar si un entorno de entrenamiento reproduce resultados bit a bit.
- Clasificacion de imagenes en dispositivos de borde: su tamano reducido permite desplegarlo en GPUs de consumo o incluso CPU para tareas de clasificacion de 10 clases en tiempo real.
- Filtrado o etiquetado preliminar de imagenes en conjuntos de datos: puede usarse para preetiquetar imagenes de 10 categorias antes de una revision humana, dado su 96,73 % de precision en test.
- Docencia y practicas de ajuste fino: el repositorio incluye el codigo de entrenamiento completo en `training/`, configuracion y `uv.lock`, lo que lo convierte en un ejemplo reproducible de fine-tuning de un backbone convolucional con `transformers`.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Dataset / split | Valor |
|---|---|---|
| Accuracy | uoft-cs/cifar10, test | 0,9673 |
| Macro F1 | uoft-cs/cifar10, test | 0,9673 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 23,5 M de parametros en fp32 el modelo ocupa aproximadamente 94 MB de pesos, y en bf16/fp16 alrededor de 47 MB. La VRAM total depende del tamano de lote y de las activaciones, pero cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM es suficiente; el autor entreno en una NVIDIA GeForce RTX 5070 Ti, pero el modelo es viable en GPUs de gama baja o en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo actual (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: pipeline `image-classification` de `transformers`, exportacion a ONNX o TorchScript, y servidores de inferencia compatibles con `transformers` (por ejemplo, TGI no aplica a vision; se puede usar un endpoint de inferencia estandar de Hugging Face o un servidor propio con FastAPI). No se documentan integraciones con vLLM, llama.cpp ni Ollama, que no estan orientados a modelos de vision convolucionales.
- Latencia y throughput estimados: no disponible. El entrenamiento completo de 3 epocas duro 3,5 minutos en una RTX 5070 Ti, lo que da una idea del coste computacional, pero no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en CIFAR-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| resnet50-seed_3-cifar10 | 23,58 M | imagen 224 px | Accuracy 0,9673 (test, declarado) | Apache 2.0 | Hugging Face |
| microsoft/resnet-50 (base) | ~25,6 M | imagen 224 px | no disponible (preentrenado en ImageNet-1k) | Apache 2.0 | Hugging Face |
| Otras variantes de la serie (seeds 0, 1, 2, 4) | 23,58 M | imagen 224 px | no disponible en esta ficha | Apache 2.0 | Hugging Face (mismo autor) |

No se dispone de datos de rendimiento de los modelos comparables en CIFAR-10 en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; al estar entrenado solo con CIFAR-10, el modelo no generaliza a categorias fuera de las 10 clases del dataset.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el modelo puede asignar una de las 10 clases con alta confianza a imagenes que no pertenecen a ninguna de ellas.
- Limitaciones de contexto o idioma: no procesa texto; no tiene capacidades multilingues. La entrada esta limitada a imagenes de 224 px y a las 10 clases de CIFAR-10.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios; no se imponen restricciones adicionales conocidas.
- Caveats para produccion: el modelo se publica sin seleccion de modelo (ultima epoca), con metricas no verificadas por un tercero, y la reproducibilidad bit a bit solo esta garantizada en la misma GPU y pila de software. No se han publicado datos de cuantizacion ni de latencia, por lo que habria que validarlos antes de un despliegue en produccion. El numero de descargas y likes es 0, lo que indica que no cuenta con validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet50-seed_3-cifar10
- Modelo base: https://huggingface.co/microsoft/resnet-50
- Dataset CIFAR-10: https://huggingface.co/datasets/uoft-cs/cifar10
- Codigo de entrenamiento: carpeta `training/` dentro del repositorio del modelo (https://huggingface.co/finetunes/resnet50-seed_3-cifar10/tree/main/training)
