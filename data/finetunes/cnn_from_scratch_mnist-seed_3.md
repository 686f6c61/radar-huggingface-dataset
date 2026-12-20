# finetunes/cnn_from_scratch_mnist-seed_3

## Resumen

`cnn_from_scratch_mnist-seed_3` es una red neuronal convolucional (CNN) pequena entrenada desde cero sobre el conjunto de datos MNIST por el usuario `finetunes`. Forma parte de una serie de cinco ejecuciones identicas (semillas 0 a 4) que solo difieren en la semilla aleatoria, con el objetivo de estudiar la variacion entre semillas en el entrenamiento.

El modelo resuelve la tarea de clasificacion de imagenes de digitos manuscritos (10 clases, imagenes de 28x28 pixeles en escala de grises) y alcanza una precision de 0,992 en el conjunto de test de MNIST (10.000 imagenes). Con 1.199.882 parametros, es un modelo muy ligero orientado a la reproducibilidad y al analisis experimental, no a aplicaciones de produccion a gran escala.

Su relevancia es metodologica: proporciona un punto de referencia reproducible y determinista para medir la varianza debida a la semilla en un pipeline completo de entrenamiento (inicializacion, dropout, orden de datos y algoritmos deterministas), con codigo, configuracion y versiones de dependencias documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN convolucional (conv32-conv64-maxpool-fc128-fc10) |
| Parametros totales | 1.199.882 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes de 28x28) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

La arquitectura es una CNN clasica de dos capas convolucionales seguidas de max pooling y dos capas totalmente conectadas: `conv32-conv64-maxpool-fc128-fc10`, con dropout de 0,25 y 0,5. La entrada esperada es un tensor de forma `(batch, 1, 28, 28)` con valores flotantes escalados a `[0, 1]` y normalizados con media 0,1307 y desviacion tipica 0,3081.

El entrenamiento se realizo durante 10 epocas con tamano de lote 128, optimizador Adam con tasa de aprendizaje 0,001 y un planificador StepLR con gamma 0,7. El conjunto de datos es `ylecun/mnist` en el commit `77f3279092a1c1579b2250db8eafed0ad422088c`. Se habilitaron algoritmos deterministas con semilla global `3` (python/numpy/torch, inicializacion, dropout y orden de datos). El hardware de entrenamiento fue una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, sobre Python 3.13.18. No se menciona uso de RLHF, DPO ni tecnicas de ajuste por preferencias, algo esperable en un modelo de clasificacion de imagenes.

## Capacidades

- Clasificacion de imagenes de digitos manuscritos en 10 clases (0-9) a partir de entradas de 28x28 en escala de grises.
- Inferencia determinista en el mismo hardware y stack de software que el entrenamiento.
- Reproducibilidad documentada: codigo, configuracion y `uv.lock` disponibles en el directorio `training/`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo de razonamiento (thinking) ni capacidades de vision general mas alla de MNIST.

## Casos de uso

- Estudio de variabilidad entre semillas: el modelo sirve como una de las cinco ejecuciones (semillas 0-4) para cuantificar cuanto varia la precision final unicamente por cambiar la semilla aleatoria, manteniendo constante el resto del pipeline.
- Docencia y formacion en deep learning: por su tamano reducido (1,2 M de parametros) y su entrenamiento en 10 epocas, es adecuado para demostrar el flujo completo de una CNN desde cero con PyTorch.
- Validacion de pipelines reproducibles: permite comprobar que un entorno (versiones de torch, accelerate, datasets) reproduce resultados deterministas en el mismo hardware.
- Pruebas de integracion de inferencia: util para verificar el correcto funcionamiento de servidores de modelos o librerias de carga de safetensors con un modelo minimo y rapido.
- Baseline en experimentos de clasificacion de imagenes: punto de partida para comparar tecnicas de regularizacion, aumento de datos o cambios de arquitectura sobre MNIST.
- Prototipado de OCR de digitos aislados: en escenarios controlados con imagenes segmentadas de 28x28 en escala de grises, puede servir como clasificador de referencia antes de adoptar modelos mayores.

## Benchmarks y rendimiento

| Modelo | Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|---|
| cnn_from_scratch_mnist-seed_3 | Image Classification | MNIST (test) | accuracy | 0,992 | No |

Los datos proceden del model-index declarado por el autor. No se han publicado en la informacion disponible resultados adicionales ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB con pesos en FP32 (1,2 M de parametros), mas el overhead del runtime de PyTorch.
- GPU recomendadas: cualquier GPU con CUDA; el autor entreno en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801.
- Cabe en cualquier GPU de consumo, incluidas integradas o modelos antiguos, y tambien puede ejecutarse en CPU sin problema.
- Opciones de despliegue: carga directa con PyTorch mediante la clase `MnistCNN.from_pretrained`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision de este tamano).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la informacion proporcionada. Como referencia interna de la propia serie, existen cuatro ejecuciones adicionales identicas (semillas 0, 1, 2 y 4) que solo difieren en la semilla aleatoria y que comparten arquitectura, datos y licencia.

## Limitaciones y advertencias

- Dominio muy restringido: solo clasifica digitos manuscritos de 28x28 en escala de grises procedentes de MNIST; no generaliza a otras tareas de vision.
- Riesgo de alucinacion no aplicable en el sentido linguistico, pero si existe riesgo de clasificacion erronea en imagenes fuera de distribucion (ruido, trazos atipicos, otras resoluciones).
- La precision de 0,992 no esta verificada (`verified: false` en el model-index); procede de la declaracion del autor.
- La reproducibilidad bit a bit solo se garantiza en el mismo modelo de GPU y el mismo stack de software; en otro hardware pueden aparecer diferencias.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo no esta pensado para produccion real.
- No se documentan sesgos especificos; al entrenarse solo con MNIST, hereda las caracteristicas y limitaciones de ese conjunto de datos.
- El repositorio tiene un tamano de 0,0 GB y 0 descargas, lo que sugiere un uso experimental y no una adopcion amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/cnn_from_scratch_mnist-seed_3
- Dataset MNIST: https://huggingface.co/datasets/ylecun/mnist
