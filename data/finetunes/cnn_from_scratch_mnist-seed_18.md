# finetunes/cnn_from_scratch_mnist-seed_18

## Resumen

`cnn_from_scratch_mnist-seed_18` es una red neuronal convolucional (CNN) pequena entrenada desde cero sobre el conjunto MNIST de digitos manuscritos. Lo publica el usuario `finetunes` dentro de una familia de 20 ejecuciones identicas (semillas 0 a 19) que solo difieren en la semilla aleatoria, pensadas para estudiar la variacion entre semillas en un mismo procedimiento de entrenamiento.

El modelo resuelve una tarea de clasificacion de imagenes de 10 clases (digitos 0-9) con entradas de 28x28 pixeles en escala de grises, y cuenta con 1.199.882 parametros segun los metadatos del Hub. Su interes es metodologico y didactico: ofrece un punto de referencia reproducible (semilla, commit, versiones exactas de librerias y hardware documentados) para analizar la variabilidad de resultados y la estabilidad de representaciones internas, ya que incluye los logits y las embeddings de la capa final sobre el conjunto de test.

No es un modelo de proposito general: es un artefacto de investigacion pequeno, con licencia MIT, publicado en formato PyTorch/safetensors y con un unico resultado declarado de accuracy de 0,9923 sobre las 10.000 imagenes de test de MNIST.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN convolucional (conv32-conv64-maxpool-fc128-fc10, dropout 0.25/0.5) |
| Parametros totales | 1.199.882 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de 1x28x28 pixeles) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

La arquitectura es una CNN secuencial con dos capas convolucionales de 32 y 64 canales, seguido de max pooling, una capa fully connected de 128 unidades y una capa final de 10 clases, con dropout de 0,25 y 0,5. La entrada esperada es un tensor de forma `(batch, 1, 28, 28)` con valores escalados a `[0, 1]` y normalizados con media 0,1307 y desviacion estandar 0,3081.

El entrenamiento se realizo durante 10 epocas con tamano de lote 128, optimizador Adam con learning rate 0,001 y scheduler StepLR con gamma 0,7, sobre el dataset `ylecun/mnist` en el commit `77f3279092a1c1579b2250db8eafed0ad422088c`. Se activaron algoritmos deterministas y se fijo la semilla global 18 (Python, NumPy, PyTorch, inicializacion, dropout y orden de datos). El hardware de entrenamiento fue una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, sobre Python 3.13.18. No se documenta uso de RLHF, DPO ni tecnicas de ajuste por preferencias; el entrenamiento es supervisado clasico con entropia cruzada.

## Capacidades

- Clasificacion de imagenes de digitos manuscritos en 10 clases (0-9) a partir de imagenes de 28x28 en escala de grises.
- Extraccion de representaciones internas: el repositorio incluye `eval_embeddings.npy` (float16) con la entrada de la capa lineal final para las imagenes de test.
- Generacion de logits por clase: `eval_logits.npy` contiene los logits del conjunto de test en el orden del dataset, util para analisis de calibracion o ensembles.
- Reproducibilidad determinista documentada (semilla, commit, versiones de librerias y hardware).
- No soporta tool calling, agentes, razonamiento multi-paso, vision general ni capacidades multilingues.

## Casos de uso

- Estudio de variabilidad entre semillas: comparar este modelo con los otros 19 de la familia (semillas 0-19) para cuantificar la dispersion de accuracy y de representaciones internas en un mismo procedimiento de entrenamiento.
- Docencia y formacion en aprendizaje profundo: ejemplo minimo y autocontenido de CNN clasica con codigo de entrenamiento, configuracion y `uv.lock` incluidos, facil de reproducir en aula o laboratorio.
- Prototipado de pipelines de clasificacion de digitos: OCR basico de digitos aislados (formularios, cupones, codigos postales manuscritos) donde la simplicidad del modelo y su bajo coste computacional son ventajas.
- Baseline en experimentos de vision: referencia rapida sobre MNIST para comparar arquitecturas, tecnicas de regularizacion o configuraciones de entrenamiento antes de escalar a tareas mayores.
- Analisis de representaciones y calibracion: usar `eval_logits.npy` y `eval_embeddings.npy` para estudiar entropia, temperaturas de calibracion o estructura de la ultima capa entre semillas.
- Pruebas de infraestructura ML: modelo tiny ideal para validar endpoints de inferencia, pipelines de CI/CD o integraciones de Hugging Face con tiempos de carga y latencia minimos.
- Ensembles sobre MNIST: combinar los logits de las 20 ejecuciones para medir el efecto del promediado de modelos sobre la accuracy en test.

## Benchmarks y rendimiento

| Modelo | Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|---|
| cnn_from_scratch_mnist-seed_18 | Image classification | MNIST (split test) | Accuracy | 0,9923 | No |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de este valor declarado por el autor en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: muy inferior a 1 GB; el modelo tiene 1.199.882 parametros (unos 4,8 MB en float32 y unos 2,4 MB en float16, solo pesos).
- GPU recomendadas: cualquier GPU, incluida una integrada; el entrenamiento documentado se realizo en una NVIDIA GeForce RTX 5070 Ti.
- Cabe en cualquier GPU consumer y tambien se ejecuta en CPU sin problemas apreciables.
- Opciones de despliegue: inferencia directa con PyTorch (`MnistCNN.from_pretrained`) usando `model.py` del repositorio de entrenamiento; no se documentan otros formatos o servidores de despliegue.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Accuracy MNIST test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cnn_from_scratch_mnist-seed_18 | 1.199.882 | 1x28x28 | 0,9923 (declarado) | MIT | Hugging Face |
| cnn_from_scratch_mnist-seed_0..19 (misma familia) | 1.199.882 | 1x28x28 | no disponible en esta ficha | MIT | Hugging Face |
| Otras CNN para MNIST de la comunidad | no disponible | 1x28x28 | no disponible | variable | Hugging Face |

No se dispone de datos de modelos comparables concretos en la informacion proporcionada; la comparacion natural es con el resto de ejecuciones de la misma familia, que difieren unicamente en la semilla.

## Limitaciones y advertencias

- Dominio muy restringido: solo digitos manuscritos de MNIST, centrados y normalizados con media 0,1307 y desviacion 0,3081; no generaliza a otras resoluciones, colores ni clases fuera de 0-9.
- El unico resultado de accuracy (0,9923) no esta verificado y procede del autor.
- No se documenta evaluacion de sesgos ni analisis de errores por clase o subgrupo.
- Riesgo de sobreajuste al preprocesado especifico de MNIST: utilizar el modelo con imagenes reales sin ese preprocesado degradara el rendimiento.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion y aviso de copyright; no hay restricciones adicionales documentadas.
- La reproducibilidad bit a bit solo se garantiza en la misma GPU y el mismo stack de software, segun indica la model card.
- Modelo de investigacion para estudio de variabilidad entre semillas; no esta pensado como componente de produccion sin validacion adicional.
- No soporta texto, tool calling ni otras modalidades; cualquier uso fuera de clasificacion de imagenes es invalido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/cnn_from_scratch_mnist-seed_18
- Dataset MNIST usado: https://huggingface.co/datasets/ylecun/mnist
- Commit del dataset: `77f3279092a1c1579b2250db8eafed0ad422088c`
- Codigo de entrenamiento: directorio `training/` dentro del repositorio del modelo (archivo `training/models/cnn_from_scratch_mnist/model.py`)
- Otros enlaces (papers, blogs, demos): no disponibles en la informacion proporcionada
