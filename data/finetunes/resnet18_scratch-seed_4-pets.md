# finetunes/resnet18_scratch-seed_4-pets

## Resumen

`resnet18_scratch-seed_4-pets` es un modelo de clasificacion de imagenes basado en la arquitectura ResNet-18 de Microsoft, entrenado desde cero (inicializacion aleatoria, sin pesos preentrenados) sobre el dataset Oxford-IIIT Pet en su version de `timm`, que contiene 37 clases de razas de perros y gatos. Lo publica el usuario `finetunes` dentro de una serie reproducible de 20 ejecuciones (semillas 0 a 19) que comparten arquitectura, datos e hiperparametros y difieren unicamente en la semilla de entrenamiento, con el objetivo de estudiar la multiplicidad predictiva (predictive multiplicity) en modelos de clasificacion.

El modelo tiene 11.205.093 parametros, una entrada de 128 px y una licencia Apache 2.0. Su relevancia no esta en el rendimiento absoluto, sino en servir como pieza de un experimento controlado de reproducibilidad: cada semilla produce un clasificador distinto con el mismo coste de entrenamiento (2,4 minutos en una RTX 5070 Ti), lo que permite analizar la variabilidad entre ejecuciones, la incertidumbre de las predicciones y el desacuerdo entre modelos sobre los mismos ejemplos de test.

El repositorio incluye ademas los logits (`eval_logits.npy`) y las embeddings de la ultima capa lineal (`eval_embeddings.npy`, float16) para todos los ejemplos del split de test, en el orden del dataset, lo que facilita analisis posteriores sin necesidad de re-ejecutar la inferencia. En la particion de test alcanza una accuracy de 0,6209 y un macro F1 de 0,6214.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (configuracion de `microsoft/resnet-18`, sin pesos preentrenados) |
| Parametros totales | 11.205.093 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, entrada de imagen de 128 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (clasificacion de imagenes; sin capacidad de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (biblioteca `transformers`) |

## Arquitectura y entrenamiento

ResNet-18 es una red convolucional residual con bloques basicos de dos convoluciones de 3x3 y conexiones de identidad, originalmente propuesta en "Deep Residual Learning for Image Recognition". En este caso se utiliza unicamente la configuracion de la arquitectura de `microsoft/resnet-18` (commit `65a5785d9156231087c481e0c7dd33a5ff6f7e3e`), inicializando los pesos de forma aleatoria y entrenando de cero sobre `timm/oxford-iiit-pet` (commit `089695c834a7deb60505b7cc506672db1c31a6aa`), con 37 clases, usando el split `train` para ajustar y `test` para evaluar.

El preprocesado emplea imagenes de 128 px: en entrenamiento, `RandomResizedCrop` con escala [0.35, 1.0] y flip horizontal; en evaluacion, redimensionado a 146 px y recorte central. El entrenamiento dura 60 epocas con batch de 64, optimizador AdamW con learning rate 0,001 y weight decay 0,05 (no aplicado a biases ni normalizaciones), 10 % de warmup seguido de decaimiento coseno, gradient clipping de 1,0 y autocast en bf16. No se realiza seleccion de modelo: se publica el estado tras la ultima epoca. El coste total fue de 2,4 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, usando Python 3.13.18, PyTorch 2.16.0, Transformers 5.27.1, Accelerate 1.16.0, Datasets 5.2.0, scikit-learn 1.10.0 y NumPy 2.5.5. La semilla de entrenamiento es 4 (afecta a inicializacion de pesos, aumento de datos, dropout y orden de los datos), y el codigo, configuracion y `uv.lock` estan en el directorio `training/` del repositorio. Se activaron algoritmos deterministas; se espera igualdad bit a bit solo en el mismo modelo de GPU y con el mismo stack de software.

## Capacidades

- Clasificacion de imagenes en 37 clases de razas de perros y gatos del dataset Oxford-IIIT Pet.
- Extraccion de caracteristicas de imagen: el repositorio proporciona las embeddings de la entrada de la capa lineal final para todos los ejemplos de test (`eval_embeddings.npy`, float16), utiles para analisis de representaciones.
- Salida de logits por clase (`eval_logits.npy`), lo que permite analisis de calibracion, temperatura y umbrales.
- Uso directo mediante `pipeline("image-classification")` de Transformers y compatible con endpoints.
- No soporta tool calling, agentes, razonamiento multi-paso, texto ni capacidades multilingues; es un clasificador de vision puro.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Estudio de multiplicidad predictiva: comparar este modelo con las otras 19 semillas de la misma serie para medir el desacuerdo entre clasificadores con identico entrenamiento y detectar ejemplos ambiguos donde las predicciones difieren.
- Analisis de incertidumbre y calibracion: usar los logits guardados en `eval_logits.npy` para calcular entropia, margen de confianza y curvas de calibracion sin re-ejecutar la inferencia, y ajustar temperaturas o umbrales de rechazo.
- Linea base de referencia en investigacion de vision: servir como baseline de entrenamiento desde cero para comparar contra modelos preentrenados en ImageNet o contra fine-tuning de ResNet-18 en el mismo dataset y split.
- Prototipado rapido de clasificadores de mascotas: entrenar una cabeza o un clasificador sobre las embeddings extraidas (`eval_embeddings.npy`) para transferir a tareas cercanas, como deteccion de especies o estimacion de edad aproximada, en entornos con pocos datos.
- Validacion de pipelines de entrenamiento reproducible: comprobar que una infraestructura de entrenamiento con semillas fijas y algoritmos deterministas reproduce exactamente accuracy (0,6209) y macro F1 (0,6214) en el mismo hardware y stack de software.
- Docencia y formacion en machine learning: ejemplo didactico de CNN residual entrenada en 2,4 minutos con 11 millones de parametros, apropiado para explicar augmentacion de datos, schedule de learning rate, weight decay selectivo y evaluacion sin validacion.
- Inferencia embebida o en dispositivo: por su tamano (11,2 M de parametros) y entrada de 128 px, es viable ejecutarlo en CPU o en GPUs de baja gama para tareas de clasificacion de bajo coste, aunque su precision de 0,62 limita su uso en produccion.

## Benchmarks y rendimiento

Los resultados declarados por el autor en el model-index (no verificados, `verified: false`) sobre el split `test` de `timm/oxford-iiit-pet` son:

| Metrica | Valor |
|---|---|
| Accuracy (split test) | 0,6209 |
| Macro F1 (split test) | 0,6214 |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de estas dos metricas.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 11,2 millones de parametros en precision completa (fp32), aproximadamente 45 MB solo de pesos, mas activaciones para lotes pequenos; en bf16 o fp16 se reduce a unos 22 MB. Cabe holgadamente en cualquier GPU moderna y en CPU.
- GPU recomendadas: no requiere GPU dedicada; la referencia de entrenamiento fue una NVIDIA GeForce RTX 5070 Ti, y la inferencia es viable en GPUs de gama baja (GTX 1650, T4, RTX 3050) o incluso en CPU.
- Cabe en GPU de consumo: si, en Practicamente cualquier GPU de consumo (RTX 3060, RTX 4090, RTX 5070 Ti, etc.) y en sistemas sin GPU.
- Opciones de despliegue: `transformers` con `pipeline("image-classification")`, `torch` nativo, exportacion a ONNX o TorchScript, y despliegue en endpoints compatibles del Hub (`endpoints_compatible`). No se documentan soportes especificos de vLLM, llama.cpp, Ollama o TGI porque el modelo no es un LLM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia, el entrenamiento completo de 60 epocas tardo 2,4 minutos en una RTX 5070 Ti.

## Comparativa con modelos similares

No se dispone de resultados publicados de los modelos comparables en la informacion proporcionada; la comparativa se limita a caracteristicas conocidas.

| Modelo | Arquitectura | Parametros | Entrenamiento | Accuracy en pets (test) | Contexto/entrada | Licencia |
|---|---|---|---|---|---|---|
| `finetunes/resnet18_scratch-seed_4-pets` | ResNet-18 | 11,2 M | Desde cero, 37 clases, 60 epocas | 0,6209 | Imagen 128 px | Apache 2.0 |
| `microsoft/resnet-18` | ResNet-18 | 11,2 M | Preentrenado en ImageNet-1k | no disponible | Imagen (config original) | Apache 2.0 |
| Otras semillas de la serie `resnet18_scratch-*-pets` | ResNet-18 | 11,2 M | Desde cero, misma configuracion, semilla distinta | no disponible | Imagen 128 px | Apache 2.0 |

## Limitaciones y advertencias

- Precision limitada: accuracy de 0,6209 y macro F1 de 0,6214 en 37 clases, lejos de lo esperable con pesos preentrenados en ImageNet; no es adecuado para produccion de alta exigencia.
- Entrenado desde cero con solo 60 epocas, sin validacion ni seleccion de modelo, por lo que puede estar infraentrenado o sobreajustado a la configuracion concreta.
- Sesgos de dataset: Oxford-IIIT Pet esta dominado por unas pocas razas y condiciones de imagen controladas; el modelo no generaliza a razas no cubiertas ni a condiciones de captura fuera de distribucion.
- Alucinacion: como todo clasificador cerrado, asigna siempre una de las 37 clases aunque la imagen no pertenezca a ninguna, sin mecanismo de rechazo incorporado.
- Licencia Apache 2.0: permite uso comercial y modificaciones, pero conviene revisar las condiciones del dataset Oxford-IIIT Pet para usos derivados.
- Reproducibilidad: la igualdad bit a bit solo se garantiza en el mismo modelo de GPU y con el mismo stack de software (PyTorch 2.16.0, CUDA 13.2, cuDNN 92801); en otro hardware los resultados pueden variar.
- No es un modelo de lenguaje: no soporta texto, multilingue, tool calling ni agentes; cualquier expectativa en ese sentido es improcedente.
- El repositorio figura con 0 descargas y 0 likes y tamano de 0.0 GB en el Hub, lo que sugiere un estado muy reciente o repositorio vacio de archivos grandes no confirmado; conviene verificar la disponibilidad de los pesos antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_4-pets
- Arquitectura de referencia: https://huggingface.co/microsoft/resnet-18
- Dataset Oxford-IIIT Pet (timm): https://huggingface.co/datasets/timm/oxford-iiit-pet
- Codigo de entrenamiento, configuracion y `uv.lock`: directorio `training/` dentro del repositorio del modelo
