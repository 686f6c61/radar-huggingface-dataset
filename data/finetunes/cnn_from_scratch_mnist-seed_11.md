# finetunes/cnn_from_scratch_mnist-seed_11

## Resumen

`cnn_from_scratch_mnist-seed_11` es una red neuronal convolucional pequeña entrenada desde cero sobre MNIST, publicada por el usuario `finetunes`. Forma parte de una serie de 20 ejecuciones idénticas (semillas 0 a 19) que solo se diferencian en la semilla aleatoria, por lo que su propósito principal es el estudio de la variabilidad entre semillas en un entorno de entrenamiento controlado.

El modelo sigue una arquitectura clásica de dos bloques convolucionales seguidos de dos capas densas (conv32-conv64-maxpool-fc128-fc10) con regularización mediante dropout, y cuenta con 1.199.882 parámetros. Alcanza una precisión del 99,24 % sobre las 10.000 imágenes de test de MNIST, un resultado consistente con este tipo de arquitecturas para dicha tarea.

Su relevancia es metodológica más que de producto: el repositorio incluye los logits de test (`eval_logits.npy`) y las representaciones de la penúltima capa (`eval_embeddings.npy`) en orden del dataset, junto con el código de entrenamiento, la configuración y un `uv.lock`, lo que permite reproducir y comparar el comportamiento de las 20 semillas a nivel de predicción individual y de espacio latente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN convolucional: conv32-conv64-maxpool-fc128-fc10, dropout 0.25/0.5 |
| Parametros totales | 1.199.882 |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagenes de 28x28 píxeles en escala de grises) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors con precision de entrenamiento) |
| Idiomas soportados | no disponible (tarea de clasificacion de imagenes, no textual) |
| Licencia | MIT |
| Formato de pesos | safetensors (cargado mediante PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es una CNN secuencial de dos capas convolucionales (32 y 64 filtros) con max pooling intermedio, seguida de una capa densa de 128 unidades y una capa de salida de 10 clases correspondientes a los dígitos 0-9. Se aplica dropout con tasas de 0,25 y 0,5 entre capas. La entrada son tensores de forma `(batch, 1, 28, 28)` escalados al rango [0, 1] y normalizados con media 0,1307 y desviación típica 0,3081.

El entrenamiento se realizó durante 10 épocas con tamaño de lote 128, optimizador Adam con tasa de aprendizaje 0,001 y un scheduler StepLR con gamma 0,7. El conjunto de datos es `ylecun/mnist` en la revisión `77f3279092a1c1579b2250db8eafed0ad422088c`. La semilla global (Python, NumPy, PyTorch, inicialización, dropout y orden de datos) es 11. Se habilitaron algoritmos deterministas; la igualdad bit a bit solo es esperable en el mismo modelo de GPU y con la misma pila de software. El hardware empleado fue una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, sobre Python 3.13.18 en Linux.

## Capacidades

- Clasificacion de imagenes en escala de grises de 28x28 píxeles en diez clases (dígitos 0-9).
- Inferencia sobre un único modelo con 1,2 millones de parámetros, apta para dispositivos muy limitados.
- Uso como referencia reproducible para estudios de variabilidad entre semillas: el repositorio incluye los logits de test y las activaciones de la penúltima capa en orden del dataset.
- No dispone de generación de texto, razonamiento, código ni capacidades multimodales más allá de la clasificación de imágenes de MNIST.
- No soporta tool calling, function calling ni razonamiento multi-paso.

## Casos de uso

- Estudio de variabilidad entre semillas: las 20 ejecuciones de la serie permiten cuantificar la desviación de precisión y la dispersión de logits entre semillas con un entrenamiento idéntico salvo la semilla.
- Análisis de calibración y correlación de errores: a partir de `eval_logits.npy` y `eval_embeddings.npy` se pueden comparar matrices de confusión y distancias en el espacio latente entre pares de semillas.
- Banco de pruebas de canalizaciones de entrenamiento determinista: el modelo, su configuración y el `uv.lock` sirven para validar que una infraestructura reproduce resultados bit a bit bajo la misma GPU y software.
- Docencia de visión por computador: una CNN de 1,2 M de parámetros que alcanza el 99,24 % en MNIST es un ejemplo manejable para ilustrar convoluciones, pooling y regularización.
- Prototipado de clasificación de dígitos manuscritos: reconocimiento de dígitos en formularios o cheques escaneados tras segmentar y reducir cada carácter a 28x28 en escala de grises.
- Verificación de pipelines de inferencia: por su tamaño reducido, el modelo permite comprobar la gestión de pesos safetensors o su exportación a ONNX o TFLite sin coste de computo relevante.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| Image Classification | MNIST (ylecun/mnist) | test | accuracy | 0.9924 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB; los pesos ocupan unos 4,8 MB en punto flotante de 32 bits (1.199.882 parámetros) y menos de 2,4 MB en FP16.
- GPU recomendadas: innecesarias para inferencia por lotes pequeños; cualquier GPU con soporte CUDA sirve. El entrenamiento original se realizo en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en cualquier GPU de consumo e incluso en CPU; el cuello de botella en producción seria el coste de preprocesado, no la inferencia.
- Opciones de despliegue: PyTorch nativo con la clase `MnistCNN` del repositorio; exportación a ONNX, TorchScript o TFLite es viable dado el tamano. No se proporcionan archivos GGUF ni recetas de vLLM, Ollama o TGI porque el modelo no es de lenguaje.
- Latencia y throughput: no disponibles. Con 1,2 M de parametros y entradas de 2828 pixeles, la inferencia en CPU es del orden de microsegundos a milisegundos por imagen, aunque no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Precision en MNIST test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cnn_from_scratch_mnist-seed_11 | 1.199.882 | 1x28x28, escala de grises | 0.9924 | MIT | Hugging Face |
| Otras ejecuciones de la serie (semillas 0-19) | 1.199.882 | 1x28x28, escala de grises | no disponible (solo la semilla 11 documentada en este repositorio) | MIT | Hugging Face |
| LeNet-5 clasico (referencia historica) | ~60.000 | 1x28x28 | no disponible | no aplica | Implementaciones publicas en frameworks |
| Modelos genéricos de ImageNet (p. ej. ResNet-18) | ~11.700.000 | 3x224x224 | no aplicable sin reentrenar | variable segun la implementacion | Amplia |

La comparativa con arquitecturas mas grandes no es directa: el modelo esta especializado en MNIST de 28x28 y no generaliza a otras tareas sin reentrenamiento ni reajuste.

## Limitaciones y advertencias

- Dominio muy restringido: solo entradas de 1x28x28 en escala de grises normalizadas con media 0,1307 y desviacion 0,3081. Cualquier otra resolucion, canales o distribucion de pixel degrada el resultado.
- Riesgo de alucinacion no aplicable (modelo discriminativo), pero si de sobreconfianza ante entradas fuera de distribucion, como digitos no centrados o ruido.
- La reproducibilidad bit a bit esta documentada solo en la misma GPU y pila de software (RTX 5070 Ti, CUDA 13.2, cuDNN 92801, torch 2.16.0).
- La precision de 0.9924 es un dato declarado por el autor y figura como no verificada en el `model-index`.
- La licencia MIT permite uso comercial, pero el modelo no debe presentarse como un clasificador de digitos de proposito general.
- Tamano de modelo muy reducido: la precision frente a ruido, sesgo de trazo o desplazamientos puede caer notablemente frente a CNN o transformers de mayor capacidad.
- No hay modelo de lenguaje ni tonicidad textual asociada; no es utilizable en tareas de PNL.
- No se publican mediciones de latencia ni de robustez adversarial.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/cnn_from_scratch_mnist-seed_11
- Dataset empleado (ylecun/mnist): https://huggingface.co/datasets/ylecun/mnist
- Resultados de busqueda web consultados: no guardan relacion con el modelo; no se encontraron enlaces relevantes.
- Paper, demo o repositorio adicionales: no disponibles.
