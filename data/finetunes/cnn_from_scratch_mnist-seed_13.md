# finetunes/cnn_from_scratch_mnist-seed_13

## Resumen

`cnn_from_scratch_mnist-seed_13` es una red neuronal convolucional pequena entrenada desde cero sobre el conjunto de datos MNIST por el autor `finetunes`. Forma parte de una serie de 20 ejecuciones identicas (semillas 0 a 19) que solo difieren en la semilla aleatoria, con el objetivo de estudiar la variacion entre semillas en el entrenamiento de modelos.

El modelo resuelve clasificacion de imagenes de digitos manuscritos (10 clases, 28x28 pixeles en escala de grises) y alcanza una precision del 99,14 % en el conjunto de test de MNIST (10 000 imagenes). Con 1 199 882 parametros, es un modelo de referencia util para experimentos de reproducibilidad, analisis de varianza entre semillas y comparacion de arquitecturas convolucionales basicas.

Su relevancia es metodologica mas que de aplicacion productiva: incluye logits de test (`eval_logits.npy`) y embeddings de la capa previa a la lineal final (`eval_embeddings.npy`), lo que facilita estudios de calibracion, similitud entre ejecuciones y ensemble. La licencia MIT permite uso comercial sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN convolucional (conv32-conv64-maxpool-fc128-fc10, dropout 0.25/0.5) |
| Parametros totales | 1 199 882 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes de 28x28) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es una CNN secuencial de cinco capas: dos capas convolucionales (32 y 64 canales), agrupacion maxima (maxpool), dos capas totalmente conectadas de 128 y 10 neuronas, con dropout de 0,25 y 0,5 respectivamente. Recibe tensores de entrada de forma `(batch, 1, 28, 28)` en flotante, escalados a [0, 1] y normalizados con media 0,1307 y desviacion estandar 0,3081.

El entrenamiento se realizo durante 10 epocas con tamano de lote 128, optimizador Adam con tasa de aprendizaje 0,001 y planificador `StepLR` con gamma 0,7, sobre el dataset `ylecun/mnist` (commit `77f3279092a1c1579b2250db8eafed0ad422088c`). Se habilitaron algoritmos deterministas; la igualdad bit a bit solo se garantiza en la misma GPU y pila de software (RTX 5070 Ti, CUDA 13.2, cuDNN 92801, Python 3.13.18, torch 2.16.0, transformers 5.27.1). El codigo completo de entrenamiento, configuracion y `uv.lock` estan en el directorio `training/` del repositorio (commit `a7a435d982a734732e9a7c268fb509f26012785d`).

## Capacidades

- Clasificacion de imagenes de digitos manuscritos en 10 clases (0-9) a partir de imagenes de 28x28 pixeles en escala de grises.
- Inferencia con PyTorch mediante la clase `MnistCNN.from_pretrained("<repo_id>")`.
- Exportacion de logits de test y embeddings de la penultima capa para analisis posteriores de calibracion, similitud entre semillas y ensembles.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Estudio de reproducibilidad y varianza entre semillas: el modelo es una de 20 ejecuciones identicas que solo cambian en la semilla, por lo que permite cuantificar cuanto varia la precision y los logits entre inicializaciones.
- Construccion de ensembles de clasificacion: al disponer de `eval_logits.npy` y `eval_embeddings.npy` de los 20 modelos, se pueden combinar predicciones y medir la ganancia de un ensemble frente a un modelo individual.
- Docencia y formacion en aprendizaje profundo: con 1,2 M de parametros, la arquitectura es pequena y reproducible, adecuada para explicar convoluciones, maxpool, dropout y normalizacion en un entorno controlado.
- Analisis de calibracion de confianza: los logits de test permiten calcular metricas como ECE y curvas de fiabilidad sobre un modelo con precision conocida del 99,14 %.
- Punto de partida para aprendizaje por transferencia en tareas de vision de bajo nivel (deteccion de caracteres, OCR simple): la capa convolucional de 64 canales se puede reutilizar como extractor de caracteristicas.
- Pruebas de infraestructura de inferencia y determinismo: el modelo es lo bastante pequeno como para validar pipelines de despliegue (exportacion, contenedores, inferencia por lotes) con un coste computacional minimo.

## Benchmarks y rendimiento

| Modelo | Tarea | Dataset | Metrica | Valor |
|---|---|---|---|---|
| cnn_from_scratch_mnist-seed_13 | Image Classification | MNIST (split test) | accuracy | 0.9914 |

El resultado esta declarado por el autor en el model-index y no aparece verificado (`verified: false`). No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en FP32 (1 199 882 parametros, unos 4,8 MB de pesos mas activaciones minimas).
- GPU recomendadas: cualquier GPU, incluida la RTX 5070 Ti empleada en entrenamiento; tambien funciona en CPU.
- Cabe en cualquier GPU de consumo y en CPU de gama baja sin inconvenientes.
- Opciones de despliegue: PyTorch (libreria declarada), exportacion a TorchScript u ONNX; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles; dado el tamano, se espera inferencia en milisegundos por lote incluso en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision MNIST | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cnn_from_scratch_mnist-seed_13 | 1 199 882 | no aplica | 0.9914 (test) | MIT | Hugging Face |
| Resto de ejecuciones de la serie (semillas 0-19) | 1 199 882 | no aplica | no disponible por semilla | MIT | Hugging Face |
| Modelos CNN clasicos para MNIST | no disponible | no aplica | no disponible | MIT | TensorFlow/Keras, PyTorch |

No se dispone de resultados de benchmarks de terceros en la informacion proporcionada; las comparativas con otros modelos de la misma categoria no pueden cuantificarse.

## Limitaciones y advertencias

- Solo clasifica imagenes de MNIST (28x28, un canal, digitos manuscritos); no generaliza a otras resoluciones, color ni dominios.
- Riesgo de sobreajuste al conjunto: MNIST es un benchmark saturado y la precision del 99,14 % no refleja rendimiento en datos reales.
- La reproducibilidad bit a bit solo se garantiza en la misma GPU (RTX 5070 Ti) y pila de software; en otras configuraciones los resultados pueden variar.
- El dato de precision no esta verificado por el Hub (`verified: false`); procede de la model card del autor.
- No hay informacion sobre sesgos, idiomas ni comportamiento fuera de dominio.
- Licencia MIT: permite uso comercial sin restricciones, pero el modelo no esta disenado para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/finetunes/cnn_from_scratch_mnist-seed_13
- Dataset MNIST: https://huggingface.co/datasets/ylecun/mnist
- Codigo de entrenamiento: directorio `training/` del repositorio (commit `a7a435d982a734732e9a7c268fb509f26012785d`)
