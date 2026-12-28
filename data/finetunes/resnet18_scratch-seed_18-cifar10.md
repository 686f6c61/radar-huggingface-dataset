# finetunes/resnet18_scratch-seed_18-cifar10

## Resumen

`resnet18_scratch-seed_18-cifar10` es un clasificador de imágenes ResNet-18 entrenado desde cero (inicialización aleatoria, sin pesos preentrenados) sobre el conjunto CIFAR-10 de 10 clases. Lo publica el usuario `finetunes` como parte de una serie de 20 ejecuciones (semillas 0 a 19) con idéntica arquitectura, datos e hiperparámetros, variando únicamente la semilla de entrenamiento.

El modelo tiene 11.191.242 parámetros y una ventana de entrada de 128 px. Su propósito principal no es la producción comercial, sino el estudio de la multiplicidad predictiva: medir cuánto varían las predicciones entre modelos entrenados de forma equivalente. Para ello el repositorio incluye `eval_logits.npy` (logits de cada ejemplo de test, en orden del dataset) y `eval_embeddings.npy` (la entrada de la capa lineal final, en float16).

Es relevante porque ofrece un artefacto reproducible y transparente: se documentan el commit del repo, las versiones exactas de las librerías, el hardware y la semilla, de modo que cualquier equipo con el mismo stack puede reproducir bit a bit el entrenamiento. La precisión alcanzada en test es 0,9245 y el macro F1 es 0,9243.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN residual, `microsoft/resnet-18` solo como config) |
| Parametros totales | 11.191.242 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imagen; entrada de 128 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de visión, sin texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, librería transformers |

## Arquitectura y entrenamiento

Se usa únicamente la configuración de `microsoft/resnet-18` (commit `65a5785d9156231087c481e0c7dd33a5ff6f7e3e`), sin pesos preentrenados: el modelo se entrena desde inicialización aleatoria. El dataset es `uoft-cs/cifar10` (commit `0b2714987fa478483af9968de7c934580d0bb9a2`), entrenamiento sobre el split `train` y evaluación sobre `test`.

El preprocesado opera a 128 px: en entrenamiento se aplica `RandomResizedCrop` con escala [0,35, 1,0] y flip horizontal; en evaluación, resize a 146 y center crop. El entrenamiento dura 30 épocas con batch 128, optimizador AdamW (lr 0,001), weight decay 0,05 sin aplicarlo a sesgos ni normalizaciones, warmup del 10 % seguido de decaimiento coseno, gradient clipping de 1,0 y autocast en bf16. No hay selección de modelo: se publica el estado tras la última época. El entrenamiento completo tardó 4,2 minutos en una RTX 5070 Ti.

La reproducibilidad está documentada con la semilla de entrenamiento 18 (inicialización de pesos, aumento de datos, dropout y orden de los datos), el commit del repositorio `a7a435d982a734732e9a7c268fb509f26012785d`, hardware NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, Python 3.13.18 y versiones concretas de `accelerate` 1.16.0, `datasets` 5.2.0, `huggingface-hub` 2.8.0, `numpy` 2.5.5, `scikit-learn` 1.10.0, `torch` 2.16.0 y `transformers` 5.27.1. Se activaron algoritmos deterministas; la igualdad bit a bit solo cabe esperar en la misma GPU y stack de software. El código, la configuración y el `uv.lock` completos están en la carpeta `training/` del repositorio.

## Capacidades

- Clasificación de imágenes en 10 clases de CIFAR-10 (avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco, camión).
- Entrada de imagen RGB a 128 px con el preprocesado descrito.
- Inferencia directa mediante el pipeline `image-classification` de transformers.
- Exportación de logits y embeddings de la penúltima capa para análisis de multiplicidad predictiva.
- No dispone de tool calling, capacidades de agente, generación de texto ni procesamiento de lenguaje natural.
- No dispone de modo de razonamiento, visión generalista ni audio.

## Casos de uso

- Estudio de multiplicidad predictiva: entrenando la serie de semillas 0 a 19 se comparan los logits (`eval_logits.npy`) par a par para cuantificar el desacuerdo entre modelos equivalentes y detectar ejemplos con predicciones inconsistentes.
- Investigación sobre incertidumbre y calibración: los logits por ejemplo y el vector de embeddings permiten entrenar estimadores de incertidumbre (temperature scaling, ensembles, matrices de fiabilidad) fuera de línea sin volver a inferir.
- Docencia de aprendizaje profundo: el modelo sirve como referencia reproducible de un entrenamiento completo desde cero en menos de cinco minutos, con hiperparámetros y stack documentados.
- Validación de pipelines de entrenamiento reproducibles: el commit del repo, las versiones fijadas y la semilla 18 permiten comprobar que una infraestructura de CI produce el mismo resultado que el autor.
- Evaluación comparativa de infraestructura: al ser un entrenamiento corto y determinista, sirve para medir el rendimiento de placas o librerías frente a la referencia RTX 5070 Ti.
- Prototipado de clasificación de baja resolución: en pruebas internas de clasificación de imágenes de 32–128 px (por ejemplo, etiquetado rápido de recortes) se puede usar como línea base antes de escalar a modelos más grandes.
- Extracción de características para tareas auxiliares: `eval_embeddings.npy` actúa de representación de 512 dimensiones reutilizable para clustering o clasificadores lineales sobre CIFAR-10.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados).

| Dataset | Split | Metrica | Valor |
|---|---|---|---|
| uoft-cs/cifar10 | test | Accuracy | 0,9245 |
| uoft-cs/cifar10 | test | Macro F1 | 0,9243 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 11,2 M de parámetros; en fp32 pesa unos 45 MB y en bf16 unos 22 MB, de modo que la inferencia cabe con holgura en cualquier GPU.
- GPU para entrenamiento: el autor usó una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y terminó en 4,2 minutos; por el pequeño tamaño del modelo, tarjetas consumer inferiores (RTX 3060 o superiores) deberían ser suficientes, aunque el tiempo exacto no está documentado.
- Cabe en GPU consumer, sí; también en el dispositivo de la CPU para inferencias puntuales.
- Despliegue: soporta el pipeline `image-classification` de transformers; la model card no menciona exportaciones a vLLM, llama.cpp, Ollama ni TGI, y por ser una CNN de clasificación esas herramientas no aplican directamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `finetunes/resnet18_scratch-seed_18-cifar10` | ResNet-18 desde cero | 11,19 M | 128 px | Accuracy 0,9245; macro F1 0,9243 (test CIFAR-10) | Apache-2.0 | Hugging Face |
| `microsoft/resnet-18` | ResNet-18 | similares | 224 px | no disponible | Apache-2.0 | Hugging Face (base de arquitectura) |
| Resto de semillas de la serie (0–19) | ResNet-18 desde cero | similares | 128 px | no disponible en la información proporcionada | Apache-2.0 | Hugging Face |

No se dispone de resultados de benchmarks de los modelos comparables en la información proporcionada, por lo que no se puede cuantificar la diferencia de rendimiento frente a alternativas.

## Limitaciones y advertencias

- El modelo se ha entrenado solo con CIFAR-10, a 128 px y con 10 clases; no generalizará a dominios o resoluciones distintas sin reentrenamiento.
- No hay selección de modelo por mejor check point: se publica la última época, lo que puede no ser el punto óptimo.
- La reproducibilidad bit a bit solo está garantizada en el mismo hardware y stack de software (RTX 5070 Ti, CUDA 13.2, cuDNN 92801, versiones exactas mencionadas).
- La model card no documenta sesgos ni riesgos de alucinación de forma explícita; al ser una tarea de clasificación de bajo dominio y sin texto, esos riesgos son limitados, pero los sesgos del dataset CIFAR-10 se trasladan al modelo.
- Licencia Apache-2.0: permite uso comercial y modificación; hay que conservar aviso de licencia y atribución.
- El número de descargas y likes en Hugging Face es 0, por lo que no hay evidencia pública de uso ni de validación externa.
- Los resultados del benchmark están marcados como `verified: false`; son declarados por el autor.
- El tamaño del repositorio figura como 0.0 GB en los metadatos del Hub, lo que refleja la adición reciente del repositorio y no los artefactos completos que puedan adjuntarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_18-cifar10
- Arquitectura base: https://huggingface.co/microsoft/resnet-18
- Dataset: https://huggingface.co/datasets/uoft-cs/cifar10
- Código de entrenamiento en el repositorio: carpeta `training/` del modelo (https://huggingface.co/finetunes/resnet18_scratch-seed_18-cifar10/tree/main/training)
