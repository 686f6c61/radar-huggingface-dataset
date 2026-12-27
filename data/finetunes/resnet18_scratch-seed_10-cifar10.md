# finetunes/resnet18_scratch-seed_10-cifar10

## Resumen

`resnet18_scratch-seed_10-cifar10` es un modelo de clasificacion de imagenes basado en la arquitectura ResNet-18 de `microsoft/resnet-18`, entrenado desde cero (inicializacion aleatoria) sobre el conjunto de datos CIFAR-10 (10 clases) por el autor `finetunes`. Forma parte de una serie de 20 ejecuciones (semillas 0 a 19) con la misma arquitectura, datos e hiperparametros, que difieren unicamente en la semilla de entrenamiento, con el objetivo de estudiar la multiplicidad predictiva.

El modelo emplea pesos completos de 11.191.242 parametros en formato safetensors compatible con la libreria `transformers` y el pipeline `image-classification`. Alcanza una precision de 0,9276 y un F1 macro de 0,9274 sobre el split de test de CIFAR-10, con entradas de 128 px y 30 epocas de entrenamiento.

Su relevancia no reside en el rendimiento aislado, sino en su caracter reproducible y controlado: permite comparar variantes de un mismo modelo entrenadas con distintas semillas para analizar la variabilidad de las predicciones, la incertidumbre y la consistencia entre modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN residual, configuracion `microsoft/resnet-18`) |
| Parametros totales | 11.191.242 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de imagen 128x128 px) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea de vision, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a ResNet-18 de `microsoft/resnet-18` (commit `65a5785d9156231087c481e0c7dd33a5ff6f7e3e`), utilizada solo como configuracion sin pesos preentrenados. El entrenamiento se realizo desde cero sobre `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`), split `train` para entrenamiento y `test` para evaluacion.

El preprocesado usa entradas de 128 px: durante entrenamiento se aplica `RandomResizedCrop` con escala [0,35, 1,0] y volteo horizontal; en evaluacion se redimensiona a 146 px y se recorta al centro. Se entrenaron 30 epocas con lote de 128, optimizador AdamW con lr 0,001 y weight decay 0,05 (sin aplicar a sesgos ni normas), 10% de warmup seguido de decaimiento coseno, gradient clipping de 1,0 y autocast bf16. No se realizo seleccion de modelo: se publica el modelo de la ultima epoca.

La ejecucion de la semilla 10 empleo hardware NVIDIA GeForce RTX 5070 Ti, CUDA 13.2 y cuDNN 92801, con un tiempo de entrenamiento de 4,2 minutos. El repositorio incluye `eval_logits.npy` (logits de todos los ejemplos de test en orden del dataset) y `eval_embeddings.npy` en float16 (entrada de la capa lineal final para los mismos ejemplos), junto con el codigo, configuracion y `uv.lock` en `training/`. Se habilitaron algoritmos deterministas, aunque la igualdad bit a bit solo se garantiza con el mismo modelo de GPU y pila de software.

## Capacidades

- Clasificacion de imagenes en las 10 clases de CIFAR-10 (avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco y camion).
- Inferencia directa mediante el pipeline `image-classification` de `transformers`.
- Uso como modelo base reproducible para analisis de multiplicidad predictiva y comparacion entre semillas.
- Extraccion de logits y embeddings de la capa final para los ejemplos de test publicados.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision multimodal, tool calling, agentes ni capacidades multilingues; es un clasificador de vision puro.

## Casos de uso

- Estudio de multiplicidad predictiva: al disponer de 20 ejecuciones con semillas distintas, se pueden comparar predicciones sobre los mismos ejemplos para medir desacuerdo entre modelos y variabilidad derivada de la inicializacion.
- Analisis de incertidumbre y calibracion: los logits de test ya calculados (`eval_logits.npy`) permiten evaluar calibracion, margenes de decision y curvas de confianza sin reentrenar.
- Extraccion de caracteristicas para transferencia de aprendizaje: `eval_embeddings.npy` ofrece las representaciones de la capa previa a la clasificacion, utiles para clasificadores alternativos o clustering sobre CIFAR-10.
- Ensenanza de entrenamiento desde cero: la configuracion completa (30 epocas, AdamW, lr 0,001, cosine decay, gradient clipping) sirve como referencia pedagogica de un pipeline reproducible.
- Benchmark ligero de clasificacion de imagenes: el modelo (11,2 M de parametros) cabe en GPU de consumo y permite validar en minutos tuberias de evaluacion o de cuantizacion sobre CIFAR-10.
- Comparacion arquitectonica: como punto de partida desde cero en ResNet-18 sin preentrenamiento, permite contrastar con versiones fine-tuned para medir la ganancia del preentrenamiento en conjuntos pequenos.

## Benchmarks y rendimiento

| Metrica (split test) | Valor | Verificado |
|---|---|---|
| Accuracy | 0,9276 | No verificado por terceros |
| Macro F1 | 0,9274 | No verificado por terceros |

El autor declara estos resultados en el `model-index` sobre `uoft-cs/cifar10` (split `test`). No se han publicado resultados de benchmarks comparativos adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 45 MB en fp32 (11,2 M parametros), mas el coste de activaciones segun tamano de lote; plenamente compatible con GPU de consumo e incluso CPU.
- GPU recomendadas: cualquier GPU moderna; el entrenamiento proporcionado se realizo en una RTX 5070 Ti.
- Cabe en GPU de consumo (por ejemplo, RTX 4090, RTX 5070 Ti, RTX 3080) sin restricciones.
- Opciones de despliegue: pipeline `image-classification` de `transformers`, exportacion a ONNX/TorchScript no documentada, y despliegue servido mediante frameworks compatibles con `transformers`.
- Latencia y throughput: no disponibles; el entrenamiento completo (30 epocas sobre CIFAR-10, lote 128) tomo 4,2 minutos en RTX 5070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entradao | Rendimiento CIFAR-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| resnet18_scratch-seed_10-cifar10 | 11,19 M | Imagen 128x128 px | Accuracy 0,9276; F1 macro 0,9274 | Apache 2.0 | Hugging Face (`finetunes`) |
| Otras semillas de la serie (seed 0-19) | 11,19 M | Imagen 128x128 px | No disponible individualmente | Apache 2.0 | Mismo autor, mismo esquema |
| `microsoft/resnet-18` (preentrenado) | 11,69 M aprox. | Imagen | No disponible para CIFAR-10 en esta fuente | Apache 2.0 | Hugging Face (`microsoft`) |
| ResNet-18 fine-tuned en CIFAR-10 | 11,19 M | Imagen | No disponible | No disponible | No disponible en esta fuente |

No se han publicado resultados comparativos de otros modelos en la informacion disponible; la unica referencia directa es la propia serie de 20 semillas del autor.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en las 10 clases de CIFAR-10 a 128 px; no generaliza a otras tareas ni dominios sin reentrenamiento.
- Al entrenarse desde cero y sin seleccion de modelo (se publica la ultima epoca), no hay garantia de convergencia optima frente a variantes fine-tuned o con early stopping.
- Los resultados de accuracy y F1 no han sido verificados por terceros.
- La igualdad bit a bit entre reproduciones solo se garantiza con la misma GPU (RTX 5070 Ti) y la misma pila de software (Python 3.13.18, torch 2.16.0, transformers 5.27.1, CUDA 13.2).
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del dataset CIFAR-10 para aplicaciones derivadas.
- No se documentan sesgos especificos, pero al entrenarse solo con CIFAR-10 hereda las limitaciones y posibles sesgos de ese conjunto.
- Riesgo de alucinacion: no aplica (no es un modelo generativo); el riesgo es de clasificacion erronea en imagenes fuera de distribucion.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_10-cifar10
- Arquitectura de referencia: https://huggingface.co/microsoft/resnet-18
- Dataset: https://huggingface.co/datasets/uoft-cs/cifar10
