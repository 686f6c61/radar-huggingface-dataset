# finetunes/cnn_from_scratch_mnist-seed_19

## Resumen

`cnn_from_scratch_mnist-seed_19` es una red neuronal convolucional pequena entrenada desde cero sobre el conjunto de datos MNIST por el usuario `finetunes`. Forma parte de una familia de 20 ejecuciones identicas (semillas 0 a 19) que solo difieren en la semilla aleatoria, disenadas para estudiar la variacion entre semillas en el entrenamiento. El modelo tiene 1.199.882 parametros y una precision de 0,9921 sobre las 10.000 imagenes del conjunto de prueba de MNIST.

Su relevancia es metodologica mas que practica: al fijar arquitectura, hiperparametros y datos, y variar unicamente la semilla, permite analizar reproducibilidad, sensibilidad al inicializacion y dispersion de resultados en un caso controlado. El repositorio incluye los logits de evaluacion (`eval_logits.npy`) y los embeddings de entrada de la ultima capa lineal (`eval_embeddings.npy`, en float16) para las mismas imagenes, lo que facilita analisis comparativos entre las 20 ejecuciones.

La tarea es clasificacion de imagenes de digitos manuscritos (28x28, escala de grises). El modelo se distribuye con licencia MIT y formato de pesos safetensors, listo para cargar con PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (conv32-conv64-maxpool-fc128-fc10, con dropout 0.25/0.5) |
| Parametros totales | 1.199.882 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada fija de imagen 1x28x28) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de vision, sin texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es una CNN secuencial: dos capas convolucionales (32 y 64 canales), agrupamiento maxpool, dos capas totalmente conectadas (128 y 10 neuronas) y dropout con tasas 0,25 y 0,5. La entrada son tensores de forma `(batch, 1, 28, 28)` escalados a [0, 1] y normalizados con media 0,1307 y desviacion tipica 0,3081.

El entrenamiento se realizo durante 10 epocas con tamano de lote 128, optimizador Adam con tasa de aprendizaje 0,001 y planificador StepLR con gamma 0,7. El conjunto de datos es `ylecun/mnist` en el commit `77f3279092a1c1579b2250db8eafed0ad422088c`. No se menciona uso de RLHF, DPO ni tecnicas de ajuste por preferencias. La semilla global (Python, NumPy, PyTorch, inicializacion, dropout y orden de datos) es 19, y se activaron algoritmos deterministas; la igualdad bit a bit solo se garantiza en el mismo modelo de GPU y pila de software. El entrenamiento se ejecuto en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, sobre Python 3.13.18.

## Capacidades

- Clasificacion de imagenes de digitos manuscritos (10 clases, 0-9) a partir de imagenes de 28x28 en escala de grises.
- Inferencia con PyTorch mediante la clase `MnistCNN.from_pretrained` y pesos en safetensors.
- Exportacion de logits y embeddings (entrada de la ultima capa lineal en float16) para analisis de representaciones y comparacion entre semillas.
- Reproducibilidad controlada por semilla, con codigo, configuracion y `uv.lock` incluidos en el repositorio.
- No soporta tool calling, agentes, razonamiento multi-paso, generacion de texto, vision general, audio ni capacidades multilingues.

## Casos de uso

- Estudio de variabilidad entre semillas: ejecutar las 20 variantes (semillas 0-19) sobre el mismo conjunto de prueba y medir la dispersion de la precision para cuantificar la sensibilidad al inicializacion en una CNN pequena.
- Analisis de reproducibilidad en docencia e investigacion: usar la configuracion fijada (semilla 19, commit y versiones de librerias) como ejemplo de experimento reproducible de principio a fin.
- Comparacion de representaciones: cargar `eval_embeddings.npy` de varias semillas y aplicar tecnicas de analisis (PCA, similitud coseno) para estudiar como cambian las caracteristicas aprendidas segun la semilla.
- Clasificacion de digitos en prototipos educativos: integrar el modelo en una aplicacion sencilla que reciba imagenes 28x28 normalizadas y devuelva la clase predicha con su probabilidad.
- Banco de pruebas de pipelines de despliegue: usar el modelo como caso minimo para validar exportacion, carga con safetensors y serving en entornos de inferencia.
- Evaluacion de calibracion y errores: aprovechar `eval_logits.npy` para calcular metricas como entropia, curvas de fiabilidad o matrices de confusion sobre las 10.000 imagenes de prueba.
- Referencia base en experimentos de vision: servir como linea base ligera (1,2 M de parametros) frente a modelos mas grandes en tareas de clasificacion de baja resolucion.

## Benchmarks y rendimiento

| Modelo | Tarea | Dataset (split) | Metrica | Valor | Verificado |
|---|---|---|---|---|---|
| cnn_from_scratch_mnist-seed_19 | Image Classification | MNIST (test) | accuracy | 0,9921 | No |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB para pesos en float32 (1.199.882 parametros, ~4,6 MB), mas el coste de activaciones, muy reducido para lotes pequenos de imagenes 28x28.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA, incluidas GTX/RTX de gama baja; el entrenamiento de referencia se realizo en una RTX 5070 Ti.
- Cabe en cualquier GPU consumer y tambien en CPU; no requiere acelerador dedicado.
- Opciones de despliegue: inferencia directa con PyTorch (`MnistCNN.from_pretrained`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Precision MNIST | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cnn_from_scratch_mnist-seed_19 | 1.199.882 | Imagen 1x28x28 | 0,9921 (test) | MIT | Hugging Face |
| Otras ejecuciones cnn_from_scratch_mnist (semillas 0-18) | 1.199.882 | Imagen 1x28x28 | no disponible | MIT | Hugging Face |
| Otros modelos de clasificacion MNIST | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa documentada es la familia de 20 ejecuciones con la misma arquitectura y datos que difieren solo en la semilla; no se dispone de datos de benchmarks de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: solo clasifica digitos manuscritos en imagenes 28x28 en escala de grises con la normalizacion especificada (media 0,1307, desviacion 0,3081); no generaliza a otras tareas de vision.
- Riesgo de alucinacion en el sentido de predicciones erroneas con alta confianza: al ser un clasificador, puede asignar probabilidades altas a clases incorrectas ante entradas fuera de distribucion.
- La reproducibilidad bit a bit solo se garantiza en el mismo modelo de GPU y pila de software; en otro hardware los resultados pueden variar ligeramente.
- La metrica de precision (0,9921) esta marcada como no verificada en el model-index; procede del autor.
- Licencia MIT: permite uso comercial con atribucion, sin restricciones adicionales documentadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- No hay informacion sobre sesgos, idiomas ni cuantizaciones; los metadatos de idioma figuran como no disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/cnn_from_scratch_mnist-seed_19
- Dataset MNIST: https://huggingface.co/datasets/ylecun/mnist
- Commit del dataset: 77f3279092a1c1579b2250db8eafed0ad422088c
- Commit del repositorio: a7a435d982a734732e9a7c268fb509f26012785d
- Los resultados de busqueda web proporcionados (sobre staking de Ethereum) no guardan relacion con este modelo y no se incluyen como enlaces relevantes.
