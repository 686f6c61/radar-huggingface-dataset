# finetunes/cnn_from_scratch_mnist-seed_12

## Resumen

`cnn_from_scratch_mnist-seed_12` es una red neuronal convolucional entrenada desde cero sobre el conjunto de datos MNIST para clasificacion de imagenes de digitos manuscritos. Lo publica el usuario `finetunes` en Hugging Face y forma parte de una serie de 20 ejecuciones identicas (semillas 0 a 19) que solo difieren en la semilla aleatoria, disenadas para estudiar la variabilidad entre semillas en el entrenamiento.

El modelo tiene 1.199.882 parametros, una arquitectura convolucional clasica de dos capas convolucionales seguidas de dos capas fully connected, y alcanza un 99,19 % de precision en el conjunto de test de MNIST (10.000 imagenes). Su relevancia es metodologica: proporciona logits de test (`eval_logits.npy`) y embeddings de la penultima capa (`eval_embeddings.npy`, float16) en el orden del dataset, lo que permite reproducir analisis de incertidumbre, calibracion o robustez comparando las 20 semillas.

No es un modelo de lenguaje ni un modelo multimodal: es un clasificador de imagenes de 28x28 en escala de grises, con 10 clases (digitos 0-9), pensado para experimentos reproducibles y no para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (conv32-conv64-maxpool-fc128-fc10, dropout 0.25/0.5) |
| Parametros totales | 1.199.882 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificador de imagenes de 28x28) |
| Tipos de cuantizacion | no disponible (pesos en safetensors en precision de entrenamiento) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es una CNN pequena: dos capas convolucionales (32 y 64 canales respectivamente), una capa de max pooling, una capa fully connected de 128 unidades y la capa de salida de 10 clases, con dropout de 0.25 y 0.5. La entrada esperada es un tensor `(batch, 1, 28, 28)` de floats escalados a [0, 1] y normalizados con media 0.1307 y desviacion tipica 0.3081, el preprocesado estandar de MNIST.

El entrenamiento se realizo durante 10 epocas con tamano de batch 128, optimizador Adam con learning rate 0.001 y un `StepLR` con gamma 0.7. Se uso el dataset `ylecun/mnist` en su version con commit `77f3279092a1c1579b2250db8eafed0ad422088c`. La semilla global (Python, NumPy y PyTorch, incluyendo inicializacion, dropout y orden de los datos) fue 12. El hardware de entrenamiento fue una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, sobre Python 3.13.18 y Linux. Se habilitaron algoritmos deterministas; la igualdad bit a bit solo se garantiza en la misma GPU y con el mismo stack de software.

## Capacidades

- Clasificacion de imagenes de digitos manuscritos en 10 clases (0-9).
- Inferencia sobre entradas de 28x28 en escala de grises, normalizadas con media 0.1307 y std 0.3081.
- Exportacion de logits de test (`eval_logits.npy`) en el orden del dataset para analisis post-hoc.
- Exportacion de embeddings de la entrada de la capa lineal final (`eval_embeddings.npy`, float16) para estudios de representaciones.
- Reproducibilidad determinista documentada (semilla, commit del repo, versiones de paquetes).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Estudio de variabilidad entre semillas: comparar las 20 ejecuciones (semillas 0-19) para medir la dispersion de la precision y el impacto de la inicializacion aleatoria en un clasificador de referencia.
- Analisis de calibracion de modelos: los logits de test permiten calcular ECE, Brier score o curvas de fiabilidad sin reentrenar ni inferir.
- Aprendizaje de representaciones: los embeddings de la penultima capa sirven para entrenar clasificadores lineales, analizar clusters por digito o estudiar la separabilidad de clases.
- Docencia y formacion: un ejemplo minimo, reproducible y con codigo completo en `training/` para ensenar el flujo de entrenamiento de una CNN con PyTorch y Hugging Face.
- Baseline en investigacion de robustez: punto de partida para experimentos de ruido, perturbaciones o ataques adversariales sobre MNIST.
- Deteccion de anomalias en digitos manuscritos: usar la confianza de los logits para marcar entradas atipicas en pipelines de digitalizacion de formularios sencillos.
- Validacion de infraestructura de entrenamiento: verificar determinismo y reproducibilidad de un stack (PyTorch 2.16.0, CUDA 13.2) con una tarea barata.

## Benchmarks y rendimiento

Resultados declarados en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| Image Classification | ylecun/mnist (MNIST) | test | accuracy | 0.9919 |

La precision se calcula sobre las 10.000 imagenes de test de MNIST. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en precision de entrenamiento (1,2 M de parametros en float32); menos aun en float16.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA, incluidas RTX 5070 Ti (hardware de entrenamiento), RTX 4090, A100 o H100; tambien funciona en CPU.
- Cabe en cualquier GPU de consumo (incluso integradas) y en Raspberry Pi.
- Opciones de despliegue: inferencia nativa en PyTorch; exportacion a ONNX o TorchScript para servidores; no hay versiones GGUF ni soporte nativo en vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles (no se publican cifras).

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Precision MNIST | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cnn_from_scratch_mnist-seed_12 | 1.199.882 | 28x28 gris | 0.9919 (test) | MIT | Hugging Face |
| Otras semillas de la serie (0-19) | 1.199.882 | 28x28 gris | no disponible por semilla | MIT | Hugging Face |
| MNIST CNN de referencia (PyTorch) | ~1,2 M | 28x28 gris | ~0.99 | BSD-3 | PyTorch examples |

La comparativa se limita a la serie de semillas del mismo autor, ya que no se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio restringido: solo clasifica digitos manuscritos de MNIST; no generaliza a otras tareas de vision ni a imagenes de mayor resolucion o color.
- Riesgo de alucinacion: no aplica en sentido estricto, pero el modelo puede asignar alta confianza a entradas fuera de distribucion.
- Sin capacidades de lenguaje, razonamiento ni tool calling.
- La reproducibilidad bit a bit solo esta garantizada en la misma GPU (RTX 5070 Ti) y con el mismo stack de software documentado.
- La licencia MIT permite uso comercial, pero el modelo no esta pensado ni validado para produccion.
- El repo ocupa 0.0 GB segun los metadatos del Hub, lo que indica que los pesos pueden no estar presentes o ser muy ligeros; conviene verificar los ficheros antes de usar.
- Los resultados de benchmarks no estan verificados (`verified: false` en el model-index).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/cnn_from_scratch_mnist-seed_12
- Dataset MNIST: https://huggingface.co/datasets/ylecun/mnist
- Codigo de entrenamiento: carpeta `training/` dentro del repositorio del modelo
- Paper de MNIST (LeCun et al., 1998): no disponible en la busqueda web proporcionada
