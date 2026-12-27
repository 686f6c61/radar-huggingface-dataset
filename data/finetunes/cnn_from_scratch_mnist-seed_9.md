# finetunes/cnn_from_scratch_mnist-seed_9

## Resumen

`cnn_from_scratch_mnist-seed_9` es una red neuronal convolucional pequena entrenada desde cero sobre el conjunto de datos MNIST, publicada por el usuario `finetunes`. Forma parte de una serie de 20 ejecuciones identicas (semillas 0 a 19) que solo difieren en la semilla aleatoria, concebidas para estudiar la variacion entre semillas en el entrenamiento.

El modelo tiene 1.199.882 parametros en total y clasifica imagenes de digitos manuscritos de 28x28 pixeles en escala de grises. No es un modelo de lenguaje ni de proposito general: es un artefacto de investigacion orientado a la reproducibilidad y al analisis de estabilidad del entrenamiento, no a tareas de produccion.

Su relevancia radica en que la model card documenta de forma exhaustiva la configuracion de entrenamiento, las versiones exactas de las dependencias y los archivos de logits y embeddings de evaluacion, lo que permite reproducir el experimento y comparar trayectorias entre semillas. Su licencia MIT facilita su reutilizacion y estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (conv32-conv64-maxpool-fc128-fc10, con dropout 0.25 y 0.5) |
| Parametros totales | 1.199.882 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada fija de imagen 1x28x28) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

La red sigue una arquitectura convolucional clasica: dos capas convolucionales (32 y 64 canales), seguidas de max pooling, una capa totalmente conectada de 128 unidades y una capa final de 10 unidades correspondiente a las diez clases de digitos. El dropout se aplica con tasas de 0.25 y 0.5. La entrada esperada es un tensor de forma `(batch, 1, 28, 28)` escalado a [0, 1] y normalizado con media 0.1307 y desviacion estandar 0.3081.

El entrenamiento se realizo desde cero sobre el dataset `ylecun/mnist` (commit `77f3279092a1c1579b2250db8eafed0ad422088c`) durante 10 epocas, con tamano de lote 128, optimizador Adam con tasa de aprendizaje 0.001 y un planificador StepLR con gamma 0.7. La ejecucion empleo una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801; las versiones de software se detallan en la model card. Se activaron algoritmos deterministas, aunque la igualdad bit a bit solo se garantiza con el mismo modelo de GPU y el mismo stack de software.

## Capacidades

- Clasificacion de imagenes de digitos manuscritos (0-9) a partir de entradas de 28x28 en escala de grises.
- Inferencia de logits por clase; la model card distribuye `eval_logits.npy` con los logits de test en orden del dataset.
- Extraccion de caracteristicas de la penultima capa (`eval_embeddings.npy` en float16), util para analisis de representaciones.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo de razonamiento ni de vision mas alla de la propia clasificacion de imagenes.

## Casos de uso

- Estudio de variacion entre semillas: al formar parte de 20 ejecuciones identicas con distinta semilla, el modelo permite cuantificar la dispersion de la precision en MNIST y analizar la sensibilidad del entrenamiento a la inicializacion y al orden de datos.
- Reproduccion de experimentos: la model card documenta commit, versiones de dependencias y semilla global, por lo que sirve como caso de prueba para validar pipelines deterministas de entrenamiento en PyTorch.
- Comparativa de logits y embeddings: los archivos `eval_logits.npy` y `eval_embeddings.npy` permiten estudiar la calibracion, la separacion entre clases y la geometria de las representaciones frente a las otras semillas.
- Pruebas de integracion de Hugging Face Hub para modelos de vision de tamano minimo: con 1,2 millones de parametros, es util para validar carga con `from_pretrained`, pipelines de image-classification y flujos de CI sin coste computacional relevante.
- Evaluacion pedagogica de redes convolucionales: su arquitectura sencilla (conv32-conv64-maxpool-fc128-fc10) lo hace adecuado para explicar conceptos de CNN, dropout y normalizacion en entornos docentes.
- Referencia base de clasificacion binaria multiclase en tareas de prototipado rapido: si se migra la arquitectura a un dominio propio, este modelo actua como una linea base reproducible con licencia MIT.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (no verificados):

| Tarea | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| Image Classification | MNIST (`ylecun/mnist`) | test | accuracy | 0.9921 |

La precision reportada corresponde a las 10.000 imagenes de test de MNIST. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en float32 dada la cuantia de 1.199.882 parametros (unos 4,8 MB en pesos mas buffers de activacion minimos).
- Cabe en cualquier GPU de consumo, incluso en GPUs muy antiguas o en CPU; no requiere acelerador dedicado.
- GPU recomendadas: irrelevante por tamano; la model card cita una NVIDIA GeForce RTX 5070 Ti para el entrenamiento, no para la inferencia.
- Opciones de despliegue: PyTorch directo mediante `model.py` (`MnistCNN.from_pretrained`); el repo incluye pesos en safetensors. No se documenta exportacion a GGUF, ONNX ni integracion con vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles. Por el tamano del modelo cabe esperar latencias de milisegundos en CPU, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Precision MNIST | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cnn_from_scratch_mnist-seed_9 | 1.199.882 | 1x28x28 | 0.9921 (autor, no verificada) | MIT | Hugging Face Hub |
| Otras semillas de la misma serie (seeds 0-19) | 1.199.882 | 1x28x28 | no disponible en esta ficha | MIT | Hugging Face Hub |
| No se identifican alternativas comparables en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo de investigacion sobre MNIST; no generaliza fuera de la clasificacion de digitos manuscritos de 28x28 en escala de grises.
- La precision de 0.9921 es un dato declarado por el autor y marcado como no verificado (`verified: false`).
- La reproducibilidad bit a bit solo esta garantizada con el mismo modelo de GPU y el mismo stack de software documentado.
- El rendimiento puede variar segun la semilla; es precisamente el objeto de la serie de 20 ejecuciones.
- Sesgos conocidos: no se documentan sesgos especificos, aunque al entrenar sobre MNIST hereda la distribucion del dataset original.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje; el riesgo es clasificacion erronea en entradas fuera de distribucion.
- Restricciones de licencia: licencia MIT, por lo que el uso comercial esta permitido con atribucion y sin garantia.
- Caveat de produccion: no esta destinado a produccion, no ofrece interfaz de texto ni soporte multilingue, y no documenta cuantizacion ni optimizaciones de despliegue.
- El idioma del modelo no esta definido (`idiomas: no disponibles`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/cnn_from_scratch_mnist-seed_9
- Dataset MNIST: https://huggingface.co/datasets/ylecun/mnist
- Repositorio de entrenamiento (referenciado en la model card): `training/` dentro del repositorio del modelo (commit `a7a435d982a734732e9a7c268fb509f26012785d`).
