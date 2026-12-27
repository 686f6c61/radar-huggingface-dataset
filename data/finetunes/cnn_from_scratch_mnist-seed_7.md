# finetunes/cnn_from_scratch_mnist-seed_7

## Resumen

`cnn_from_scratch_mnist-seed_7` es una red convolucional de pequeno tamano entrenada desde cero sobre el conjunto de datos MNIST por el usuario `finetunes`. Forma parte de una familia de 20 ejecuciones identicas (semillas 0 a 19) que solo se diferencian en la semilla aleatoria, concebidas para estudiar la variabilidad entre semillas en el entrenamiento.

El modelo resuelve la tarea de clasificacion de imagenes de digitos manuscritos (0-9) a partir de imagenes de 28x28 pixeles en escala de grises. Con 1.199.882 parametros, es un modelo de proposito didactico y de investigacion sobre reproducibilidad, no un sistema orientado a produccion.

Su relevancia radica en su caracter reproducible: la model card documenta la semilla, el commit del repositorio, las versiones exactas de paquetes y el hardware empleado, e incluye artefactos auxiliares (`eval_logits.npy` y `eval_embeddings.npy`) para analizar el comportamiento de la red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (conv32-conv64-maxpool-fc128-fc10) |
| Parametros totales | 1.199.882 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es una CNN secuencial sencilla: dos capas convolucionales (32 y 64 filtros), una capa de max pooling, una capa totalmente conectada de 128 unidades y una capa final de 10 clases, con dropout de 0.25 y 0.5. La entrada son tensores de forma (batch, 1, 28, 28) normalizados con media 0.1307 y desviacion tipica 0.3081.

El entrenamiento se realizo durante 10 epocas con tamano de lote 128, optimizador Adam con tasa de aprendizaje 0.001 y planificador StepLR con gamma 0.7. Los datos proceden de `ylecun/mnist` en el commit `77f3279092a1c1579b2250db8eafed0ad422088c`. La ejecucion se hizo sobre una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2, Python 3.13.18 y torch 2.16.0, con algoritmos deterministas activados.

## Capacidades

- Clasificacion de imagenes de digitos manuscritos (10 clases).
- Salida de logits y de embeddings de la penultima capa (capa lineal final) para analisis.
- Ejecucion reproducible con semilla fija (semilla global 7 en python, numpy y torch).
- No soporta tool calling, agentes, razonamiento multietapa ni capacidades multilingues.
- No es un modelo generativo de texto.

## Casos de uso

- Docencia y aprendizaje de deep learning: el modelo sirve como ejemplo minimo y reproducible de una CNN entrenada desde cero, con codigo de entrenamiento y configuracion completos en el repositorio.
- Estudio de variabilidad entre semillas: al existir 20 ejecuciones con la misma arquitectura y datos, permite cuantificar la dispersion de la precision entre inicializaciones.
- Analisis de representaciones: los ficheros `eval_embeddings.npy` y `eval_logits.npy` permiten estudiar la separabilidad de clases en la penultima capa o el margen de decision del modelo.
- Validacion de tuberias reproducibles: su documentacion exhaustiva de versiones y hardware lo hace util como caso de prueba para verificar determinismo en entornos de investigacion.
- Clasificacion de digitos en prototipos educativos: puede integrarse en demos de reconocimiento de digitos manuscritos con imagenes 28x28 preprocesadas.
- Referencia base en experimentos de comparacion: sirve como linea base sencilla frente a arquitecturas mas complejas sobre MNIST.

## Benchmarks y rendimiento

| Dataset | Split | Metrica | Valor |
|---|---|---|---|
| MNIST (`ylecun/mnist`) | test | accuracy | 0.9918 |

Datos declarados por el autor del modelo (10.000 imagenes de test); no verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida, inferior a 1 GB por el tamano del modelo (1,2 M de parametros); no se proporcionan cifras oficiales.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el entrenamiento se realizo en una RTX 5070 Ti.
- Cabe en cualquier GPU consumer e incluso en CPU para inferencia.
- Opciones de despliegue: PyTorch con el codigo `model.py` del repositorio; no se documentan exportaciones a GGUF, ONNX ni integraciones con vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision MNIST | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cnn_from_scratch_mnist-seed_7 | 1.199.882 | no aplica | 0.9918 (test) | MIT | Hugging Face |
| Otras ejecuciones de la misma familia (semillas 0-19) | 1.199.882 | no aplica | no disponible en esta informacion | MIT | Hugging Face |
| Otros modelos comparables de clasificacion MNIST | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de proposito didactico y de estudio de reproducibilidad; no esta pensado para uso en produccion.
- Entrenado exclusivamente con digitos manuscritos de 28x28 en escala de grises; no generaliza a otras tareas ni a imagenes en color o de mayor resolucion.
- Riesgo de alucinacion no aplica como tal, pero si puede producir clasificaciones erroneas en imagenes fuera de distribucion sin mecanismo de confianza calibrado.
- Sesgos conocidos no documentados; el conjunto MNIST tiene una distribucion concreta de escritura.
- La reproducibilidad bit a bit solo se espera en el mismo modelo de GPU y pila de software.
- Licencia MIT: permite uso comercial sin restricciones relevantes, pero el autor no ofrece garantias.
- No se documentan tipos de cuantizacion ni formatos alternativos de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/cnn_from_scratch_mnist-seed_7
- Dataset MNIST: https://huggingface.co/datasets/ylecun/mnist
