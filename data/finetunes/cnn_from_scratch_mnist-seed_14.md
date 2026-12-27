# finetunes/cnn_from_scratch_mnist-seed_14

## Resumen

`cnn_from_scratch_mnist-seed_14` es una red neuronal convolucional pequena, entrenada desde cero sobre el conjunto de datos MNIST para clasificacion de digitos manuscritos (10 clases, imagenes de 28x28 en escala de grises). Lo publica el usuario `finetunes` dentro de una serie de 20 ejecuciones identicas que solo se diferencian en la semilla aleatoria (semillas 0 a 19), pensadas para estudiar la variacion entre semillas.

El modelo no es una pieza de produccion generalista, sino un artefacto de investigacion reproducible: incluye los logits del conjunto de test (`eval_logits.npy`) y las activaciones de la ultima capa lineal (`eval_embeddings.npy`, en float16) para permitir analisis posteriores de calibracion, representaciones o ensembles. Su relevancia actual es metodologica: sirve como linea base controlada para medir la varianza de entrenamiento y como ejemplo de trazabilidad completa (commit del repositorio, versiones exactas de librerias y hardware).

Con 1.199.882 parametros y una arquitectura de solo dos capas convolucionales, alcanza un 99,23% de exactitud en las 10.000 imagenes de test de MNIST, lo que lo situa en el rango esperado para CNN pequenas sobre este benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (conv32 - conv64 - maxpool - fc128 - fc10) con dropout 0,25 / 0,5 |
| Parametros totales | 1.199.882 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | No disponible (modelo de vision, sin texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es una CNN secuencial de dos bloques convolucionales (32 y 64 filtros) seguidos de max pooling, una capa densa de 128 unidades y una capa de salida lineal de 10 clases. Se aplica dropout con tasa 0,25 y 0,5 en los puntos correspondientes de la red. La entrada esperada es un tensor de forma `(batch, 1, 28, 28)` con valores en [0, 1] normalizados con media 0,1307 y desviacion tipica 0,3081.

El entrenamiento se realizo durante 10 epocas con tamano de lote 128, optimizador Adam con tasa de aprendizaje 0,001 y planificador StepLR con gamma 0,7. El conjunto de datos es `ylecun/mnist` fijado a la revision `77f3279092a1c1579b2250db8eafed0ad422088c`. No se menciona el uso de RLHF, DPO ni tecnicas de ajuste fino posteriores, ya que no aplica en clasificacion de imagenes.

Un aspecto tecnico destacable es el enfoque de reproducibilidad: semilla global 14 (Python, NumPy, PyTorch, inicializacion, dropout y orden de datos), commit del repositorio `a7a435d982a734732e9a7c268fb509f26012785d`, algoritmos deterministas activados y registro de versiones exactas (torch 2.16.0, transformers 5.27.1, datasets 5.2.0, accelerata 1.16.0, numpy 2.5.5, scikit-learn 1.10.0, huggingface-hub 2.8.0). La equivalencia bit a bit solo se garantiza sobre el mismo modelo de GPU (NVIDIA GeForce RTX 5070 Ti, CUDA 13.2, cuDNN 92801) y la misma pila de software.

## Capacidades

- Clasificacion de imagenes en escala de grises de 28x28 en 10 clases (digitos 0-9).
- Salida de logits por clase (utilizados en el artefacto `eval_logits.npy`).
- Extraccion de embeddings de la penultima capa (salida de la capa lineal previa a la final, en `eval_embeddings.npy`), util para analisis de representaciones y transferencia simple.
- Ejecucion determinista en configuraciones identicas, orientada a experimentos reproducibles.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo de razonamiento ni vision general fuera de MNIST.

## Casos de uso

- Estudio de variabilidad entre semillas: al ser una de 20 ejecuciones identicas, permite comparar exactitud, calibracion y representaciones entre semillas para estimar la varianza debida a la inicializacion y al orden de datos.
- Linea base para benchmarking de modelos de clasificacion de digitos: cualquier nuevo modelo sobre MNIST puede compararse contra el 99,23% de exactitud con un protocolo reproducible documentado.
- Analisis de calibracion y confianza: los logits del conjunto de test incluidos en el repositorio permiten calcular metricas como ECE o curvas de fiabilidad sin reentrenar ni reevaluar.
- Investigacion de embeddings y prototipado: las activaciones de la penultima capa (float16) sirven para entrenar clasificadores lineales, medir similitud entre imagenes o explorar tecnicas de visualizacion.
- Ensenanza de conceptos de entrenamiento desde cero: el codigo en `training/`, la configuracion, el `uv.lock` y las versiones exactas permiten reproducir el pipeline en cursos o tutoriales.
- Validacion de pipelines deterministas: sirve para verificar que un entorno CUDA/cuDNN/PyTorch reproduce resultados bit a bit sobre el mismo hardware.
- Ensembles de modelos pequenos: combinando los 20 modelos de la serie cabria estudiar el efecto de ensambles sobre un problema sencillo y bien caracterizado.

## Benchmarks y rendimiento

| Dataset | Split | Metrica | Resultado declarado | Verificado |
|---|---|---|---|---|
| ylecun/mnist | test (10.000 imagenes) | accuracy | 0,9923 | No |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en pesos en precision completa (1.199.882 parametros en float32); con overhead de framework, el consumo es minimo (por debajo de 1 GB en cualquier GPU moderna).
- GPU recomendadas: cualquier GPU con soporte CUDA (el autor entreno y evaluo en una NVIDIA GeForce RTX 5070 Ti, CUDA 13.2, cuDNN 92801). Tambien ejecuta en CPU sin practicamente coste.
- Cabe ampliamente en GPU de consumo: desde GTX 1050 o RTX 3050 hacia arriba; incluso GPUs integradas son suficientes.
- Opciones de despliegue: PyTorch directo (`MnistCNN.from_pretrained`), exportacion a ONNX o TorchScript; llama.cpp, vLLM, TGI y Ollama no aplican porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano, en GPU el coste por imagen es del orden de microsegundos a milisegundos, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy MNIST | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cnn_from_scratch_mnist-seed_14 | 1.199.882 | No disponible | 0,9923 (test) | MIT | Hub HF (este repositorio) |
| cnn_from_scratch_mnist-seed_0 a seed_19 (misma serie) | 1.199.882 | No disponible | No disponible en la informacion proporcionada | MIT | Hub HF (repositorios del mismo autor) |
| Otras CNN de referencia sobre MNIST (LeNet, etc.) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de otros modelos en la informacion proporcionada; la comparacion mas directa es con las otras 19 ejecuciones de la misma serie, de las cuales no se han publicado las metricas en este contexto.

## Limitaciones y advertencias

- Dominio muy restringido: solo clasifica digitos manuscritos de 28x28 en escala de grises con la normalizacion exacta indicada (media 0,1307, desviacion 0,3081). Cualquier otra tarea de vision no esta soportada.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse solo con MNIST, hereda las caracteristicas y posibles sesgos del conjunto de datos (por ejemplo, distribucion de estilos de escritura de ese corpus).
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea en imagenes fuera de distribucion presentada con alta confianza.
- No hay soporte de idiomas ni de texto.
- Restricciones de licencia: licencia MIT, permite uso comercial, modificacion y redistribucion manteniendo el aviso de copyright.
- Caveat de reproducibilidad: la equivalencia bit a bit solo se garantiza sobre el mismo modelo de GPU y pila de software; en otro hardware o versiones de CUDA/cuDNN los resultados pueden variar ligeramente.
- Resultado de benchmark no verificado: el accuracy 0,9923 es un dato declarado por el autor (`verified: false`).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/cnn_from_scratch_mnist-seed_14
- Dataset MNIST en Hugging Face: https://huggingface.co/datasets/ylecun/mnist
- Codigo de entrenamiento: directorio `training/` del propio repositorio, con `training/models/cnn_from_scratch_mnist/model.py`
- Repositorio comun del proyecto: no disponible en la informacion proporcionada
