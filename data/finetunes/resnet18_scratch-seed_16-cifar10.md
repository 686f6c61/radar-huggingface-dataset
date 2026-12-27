# finetunes/resnet18_scratch-seed_16-cifar10

## Resumen

`resnet18_scratch-seed_16-cifar10` es una red neuronal convolucional ResNet-18 de 18 capas (arquitectura `microsoft/resnet-18`, 11.191.242 parámetros) entrenada desde cero, con inicialización aleatoria y sin pesos preentrenados, sobre el conjunto de datos CIFAR-10 (10 clases de imágenes de 32x32 píxeles reescaladas a 128 px). Lo publica el usuario `finetunes` en Hugging Face dentro de una serie de 20 ejecuciones idénticas en arquitectura, datos e hiperparámetros que solo difieren en la semilla de entrenamiento (semillas 0 a 19), con el objetivo de estudiar la multiplicidad predictiva: cuánto varían las predicciones de modelos entrenados con el mismo procedimiento.

Este repositorio concreto corresponde a la semilla 16 y alcanza una precisión del 92,69 % y un macro F1 de 92,66 % en el split de test de CIFAR-10. Es relevante para investigadores interesados en reproducibilidad, incertidumbre y ensembles, y para desarrolladores que necesiten un clasificador de imágenes de referencia ligero y bien documentado. El repositorio incluye además los logits (`eval_logits.npy`) y las embeddings de la última capa (`eval_embeddings.npy`, en float16) de todos los ejemplos de test, lo que facilita análisis comparativos entre semillas sin necesidad de reejecutar la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 convolucional (config de `microsoft/resnet-18` @ `65a5785d9156231087c481e0c7dd33a5ff6f7e3e`) |
| Parametros totales | 11.191.242 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen de 128x128 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no publica variantes cuantizadas) |
| Idiomas soportados | no disponible (tarea de clasificación de imágenes, sin componente textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

Se trata de una ResNet-18 estándar con bloques residuales y conexiones de atajo, configurada para 10 clases de salida. No se cargan pesos preentrenados: la inicialización es aleatoria y el entrenamiento parte de cero sobre CIFAR-10 (dataset `uoft-cs/cifar10` @ `0b2714987fa478483af9968de7c934580d0bb9a2`, entrenamiento en `train` y evaluación en `test`). Las imágenes se redimensionan a 128 px; en entrenamiento se aplica RandomResizedCrop con escala [0.35, 1.0] y flip horizontal, y en evaluación resize a 146 px seguido de center crop.

El entrenamiento dura 30 épocas con batch de 128, optimizador AdamW con tasa de aprendizaje 0.001 y weight decay 0.05 (sin aplicar a biases ni a capas de normalización), 10 % de warmup seguido de decaimiento coseno, clipping de gradiente de 1.0 y autocast en bf16. No se realiza selección de modelo: se publica el modelo tras la última época. El entrenamiento completo llevó 4,2 minutos en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2, y se activaron algoritmos deterministas; la igualdad bit a bit solo se garantiza con la misma GPU y el mismo stack de software. La semilla de entrenamiento (inicialización de pesos, aumento de datos, dropout y orden de los datos) es 16, y el código completo con el `uv.lock` está en el directorio `training/` del repositorio.

## Capacidades

- Clasificación de imágenes en 10 clases de CIFAR-10 (avión, automóvil, pájaro, gato, ciervo, perro, rana, caballo, barco y camión).
- Inferencia directa mediante el pipeline `image-classification` de `transformers`.
- Exposición de logits y embeddings de la penúltima capa para todos los ejemplos de test, útil para análisis de calibración, incertidumbre y multiplicidad predictiva.
- Entrenamiento reproducible y determinista (semilla documentada, versiones de paquetes fijadas y commit del repositorio).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de imágenes puro.
- No dispone de modo de pensamiento ni de entradas de audio o texto.

## Casos de uso

- Estudio de multiplicidad predictiva e incertidumbre: el repositorio forma parte de una serie de 20 semillas con arquitectura e hiperparámetros idénticos; comparando los logits de `eval_logits.npy` entre semillas se puede medir la varianza de las predicciones y detectar ejemplos ambiguos.
- Construcción de ensembles de bajo coste: combinando las predicciones de las 20 ejecuciones se obtiene un clasificador más robusto sobre CIFAR-10 sin entrenar modelos adicionales, útil como línea base en experimentos de calibración.
- Docencia y prototipado en visión por computador: el modelo es ligero (11,2 M de parámetros) y se entrena en menos de 5 minutos en una GPU de consumo, lo que lo hace adecuado para demostrar el flujo completo de entrenamiento desde cero con `transformers`.
- Validación de pipelines de evaluación: los logits y embeddings precalculados permiten verificar métricas (accuracy, macro F1) y probar herramientas de análisis sin volver a pasar el dataset por la GPU.
- Clasificación rápida de imágenes de 32x32 o similares en aplicaciones de juguete o pruebas de integración: el pipeline de `transformers` permite cargar el modelo y clasificar una imagen en una línea de código.
- Referencia para experimentos de reproducibilidad: el repositorio documenta semilla, commit, versiones de librerías y hardware, por lo que sirve como plantilla para auditar la reproducibilidad de otros entrenamientos.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Valor | Split | Dataset |
|---|---|---|---|
| Accuracy | 0.9269 | test | uoft-cs/cifar10 |
| Macro F1 | 0.9266 | test | uoft-cs/cifar10 |

No se han publicado resultados de benchmarks adicionales ni comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 11,2 M de parámetros; en fp32 ocupa aproximadamente 45 MB de pesos, y en bf16/fp16 unos 22 MB. Con activaciones para batches pequeños cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor entrenó en una NVIDIA GeForce RTX 5070 Ti, pero el entrenamiento completo dura 4,2 minutos, por lo que también es viable en GPUs de gama media.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna (RTX 3060, RTX 4060, RTX 4090, etc.), e incluso en CPU para inferencia puntual.
- Opciones de despliegue: pipeline de `transformers` (librería declarada), exportación a ONNX o TorchScript no documentada por el autor; no se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en CIFAR-10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `finetunes/resnet18_scratch-seed_16-cifar10` | 11,2 M | Imagen 128x128 px | Accuracy 0.9269, macro F1 0.9266 (test) | Apache 2.0 | Hugging Face |
| `microsoft/resnet-18` | 11,7 M (arquitectura original) | Imagen (ImageNet) | No disponible para CIFAR-10 | Apache 2.0 | Hugging Face |
| Otras semillas de la serie `finetunes/resnet18_scratch-seed_*-cifar10` | 11,2 M | Imagen 128x128 px | No disponible en esta ficha | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en CIFAR-10 dentro de la información proporcionada; la comparativa se limita a arquitectura, tamaño y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo entrenado desde cero sobre CIFAR-10, hereda los sesgos y desequilibrios del dataset.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede asignar alta confianza a clases incorrectas en imágenes fuera de distribución; los logits expuestos permiten detectarlo.
- Limitaciones de contexto o idioma: es un clasificador de imágenes de 10 clases; no procesa texto ni otros idiomas. La resolución de entrada está fijada en 128x128 px según el procedimiento de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación con atribución; no se indican restricciones adicionales.
- Caveats para producción: el modelo no realiza selección por validación (se publica el estado tras la última época), no hay garantías de generalización fuera de CIFAR-10 y la reproducibilidad bit a bit solo está garantizada en el mismo hardware y stack de software (RTX 5070 Ti, CUDA 13.2, cuDNN 92801, torch 2.16.0, transformers 5.27.1).
- El tamaño del repositorio aparece como 0.0 GB en los metadatos del Hub, posiblemente por redondeo; conviene verificar los archivos reales antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/resnet18_scratch-seed_16-cifar10
- Arquitectura base: https://huggingface.co/microsoft/resnet-18
- Dataset: https://huggingface.co/datasets/uoft-cs/cifar10
- Código de entrenamiento: directorio `training/` dentro del repositorio de Hugging Face.
