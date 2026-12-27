# finetunes/cnn_from_scratch_mnist-seed_6

## Resumen

`cnn_from_scratch_mnist-seed_6` es una red neuronal convolucional (CNN) pequena entrenada desde cero sobre el conjunto de datos MNIST para clasificacion de digitos manuscritos en escala de grises de 28x28 pixeles. Lo publica el usuario `finetunes` dentro de una familia de 20 ejecuciones identicas (semillas 0 a 19) que solo difieren en la semilla aleatoria, pensadas para estudiar la variabilidad entre semillas.

Con 1.199.882 parametros y una arquitectura conv32-conv64-maxpool-fc128-fc10, el modelo logra una precision del 99,27 % sobre las 10.000 imagenes de test de MNIST. Su interes no es la competicion en rendimiento, sino la reproducibilidad: incluye commits, versiones exactas de dependencias, hardware de entrenamiento y ficheros auxiliares (`eval_logits.npy` y `eval_embeddings.npy`) para analisis comparativos entre semillas.

Se distribuye con licencia MIT en formato safetensors y libreria PyTorch, y encaja en cualquier GPU de consumo e incluso en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN secuencial: conv32 - conv64 - maxpool - fc128 - fc10, con dropout 0.25 y 0.5 |
| Parametros totales | 1.199.882 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen fija de 1x28x28 pixeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (clasificacion de imagenes, no texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo es una CNN pequena definida en la clase `MnistCNN` (fichero `model.py`). Recibe tensores de forma `(batch, 1, 28, 28)` en flotante, escalados a `[0, 1]` y normalizados con media 0.1307 y desviacion tipica 0.3081. La cabeza final es una capa lineal de 10 salidas, una por digito.

El entrenamiento se realizo desde cero durante 10 epocas con lotes de 128, optimizador Adam con tasa de aprendizaje 0.001 y `StepLR` con gamma 0.7. Se uso el dataset `ylecun/mnist` en el commit `77f3279092a1c1579b2250db8eafed0ad422088c`. La semilla global (Python, NumPy, PyTorch, inicializacion, dropout y orden de datos) fue 6, con algoritmos deterministas activados. El hardware de entrenamiento fue una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, sobre Python 3.13.18.

## Capacidades

- Clasificacion de imagenes de digitos manuscritos (0-9) de 28x28 en escala de grises.
- Inferencia directa sobre el split de test de MNIST con precisión reportada del 99,27 %.
- Exportacion de logits (`eval_logits.npy`) y embeddings de la penultima capa (`eval_embeddings.npy`, float16) para el analisis de variabilidad entre semillas.
- Reproducibilidad bit a bit esperada solo sobre el mismo modelo de GPU y stack software.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Estudio academico de variabilidad entre semillas: la familia de 20 ejecuciones permite medir la dispersion de la precision y comparar activaciones con los ficheros de logits y embeddings.
- Docencia de deep learning: ejemplo minimo y autocontenido para ensenar entrenamiento desde cero, normalizacion de entradas y diseno de CNNs.
- Validacion de pipelines de entrenamiento determinista: al fijar todas las semillas y versiones, sirve de referencia para comprobar que un entorno reproduce los mismos resultados.
- Pruebas de integracion de infraestructura ML: su reducido tamano permite ejecutar smoke tests de carga con `from_pretrained` y de inferencia en entornos CI sin GPU.
- Prototipado de OCR para digitos en formularios o tickets: puede usarse como primer clasificador de referencia antes de pasar a un modelo mayor.
- Experimentos de destilacion o comparacion de embeddings: los embeddings de la capa fc128 son utiles para estudiar separabilidad de clases en modelos pequenos.
- Benchmarking de cuantizacion o aceleracion en CPU: un modelo de 1,2 M de parametros sirve para medir costes y latencias de inferencia base.

## Benchmarks y rendimiento

| Tarea | Dataset y split | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Image Classification | ylecun/mnist, test (10.000 imagenes) | accuracy | 0.9927 | No |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos pocos MB (1.199.882 parametros, aproximadamente 4,8 MB en float32), irrelevante incluso para GPU integrada; cabe en CPU.
- GPU recomendadas: cualquier GPU; el entrenamiento de la ficha se ejecuto en una NVIDIA GeForce RTX 5070 Ti, pero la inferencia cabe en cualquier dispositivo.
- Cabe en cualquier GPU de consumo, incluidas integradas, y en CPU sin problemas.
- Opciones de despliegue: codigo PyTorch propio (`MnistCNN.from_pretrained`); no esta disenado para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Precisión MNIST (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cnn_from_scratch_mnist-seed_6 | 1,2 M | 1x28x28 | 99,27 % | MIT | Hugging Face (finetunes) |
| Otras semillas de la familia 0-19 | ~1,2 M (identicos salvo semilla) | 1x28x28 | no disponible | MIT | Hugging Face (finetunes) |
| CNN de referencia tipo LeNet-5 | ~60 K | 1x32x32 (o adaptado) | ~99 % reported en literatura | depende de implementacion | no disponible en esta busqueda |

La comparativa con modelos de otras familias (por ejemplo, MLP o modelos cuanticos) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo clasifica digitos manuscritos de 28x28 en escala de grises; no es un modelo de proposito general ni admite texto o imagenes de otro dominio.
- Precisión del 99,27 % reportada por el autor y marcada como no verificada en el model-index.
- Reproducibilidad bit a bit limitada al mismo modelo de GPU y al mismo stack de versiones; en otro hardware se esperan diferencias menores.
- No es un modelo de lenguaje, por lo que no aplican tool calling, agentes ni capacidades multilingues.
- El repositorio tiene tamano 0,0 GB aproximadamente y no se han publicado cuantizaciones; no debe asumirse soporte para formatos GGUF u ONNX.
- Licencia MIT: permite uso comercial sin restricciones relevantes, pero conviene conservar el aviso de derechos de autor.
- La entrada debe aplicarse con la normalizacion documentada (media 0.1307, desviacion 0.3081); sin ella los resultados caeran.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/finetunes/cnn_from_scratch_mnist-seed_6)
- [Dataset ylecun/mnist](https://huggingface.co/datasets/ylecun/mnist)
- No se han encontrado enlaces adicionales (paper, repos, demos) en la informacion disponible.
