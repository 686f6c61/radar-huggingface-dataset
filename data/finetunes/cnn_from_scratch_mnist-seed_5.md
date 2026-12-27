# finetunes/cnn_from_scratch_mnist-seed_5

## Resumen

`cnn_from_scratch_mnist-seed_5` es una red neuronal convolucional pequena entrenada desde cero sobre el conjunto de datos MNIST, publicada por el usuario `finetunes` en Hugging Face. Forma parte de una familia de 20 ejecuciones identicas (semillas 0 a 19) que solo difieren en la semilla aleatoria, por lo que su proposito principal es el estudio de la variabilidad entre semillas durante el entrenamiento, no la competicion por precision.

El modelo resuelve la clasificacion de digitos manuscritos (imagenes de 28x28 en escala de grises, 10 clases) y alcanza una precision del 0,9926 en el split de test de MNIST (10 000 imagenes). Tiene una arquitectura clasica de dos capas convolucionales seguidas de dos capas densas, con 1 199 882 parametros totales y licencia MIT, lo que lo hace adecuado para experimentos docentes, lineas base de investigacion sobre reproducibilidad y pruebas de infraestructura de inferencia.

Su relevancia actual es metodologica: publica logits del conjunto de test (`eval_logits.npy`) y embeddings de la penultima capa (`eval_embeddings.npy`) junto con el codigo y las versiones exactas de las dependencias, facilitando analisis comparativos entre semillas y verificaciones de reproducibilidad sin necesidad de reentrenar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (conv32-conv64-maxpool-fc128-fc10, dropout 0.25/0.5) |
| Parametros totales | 1 199 882 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de imagen 1x28x28) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors/PyTorch) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidad linguistica) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

La arquitectura es una CNN de dos bloques convolucionales (32 y 64 canales) seguidos de max pooling y dos capas completamente conectadas de 128 y 10 neuronas, con dropout de 0,25 y 0,5 respectivamente. Los parametros totales suman 1 199 882 segun los metadatos del Hub. La entrada esperada son tensores `(batch, 1, 28, 28)` en coma flotante, escalados a [0, 1] y normalizados con media 0,1307 y desviacion 0,3081.

El entrenamiento se realizo desde cero durante 10 epocas con tamano de lote 128, optimizador Adam con tasa de aprendizaje 0,001 y planificador StepLR con gamma 0,7, sobre el dataset `ylecun/mnist` (commit `77f3279092a1c1579b2250db8eafed0ad422088c`). No se menciona uso de RLHF, DPO ni tecnicas de ajuste por preferencias. La semilla global (Python, NumPy, PyTorch, inicializacion, dropout y orden de datos) es 5, y se activaron algoritmos deterministas; la igualdad bit a bit solo se garantiza en la misma GPU y pila de software. El entrenamiento se ejecuto en una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, sobre Python 3.13.18. El repositorio incluye ademas `eval_logits.npy` con los logits del conjunto de test en el orden del dataset y `eval_embeddings.npy` en float16 con la entrada de la ultima capa lineal.

## Capacidades

- Clasificacion de imagenes en escala de grises de 28x28 en 10 clases (digitos 0-9).
- Inferencia determinista con pesos en formato safetensors cargables mediante PyTorch.
- Exportacion de logits y embeddings de la penultima capa para analisis posterior.
- Reproducibilidad documentada: semilla fijada, versiones exactas de dependencias, commit del repositorio y hardware de entrenamiento.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision general fuera de MNIST.
- No dispone de tool calling, function calling ni capacidades de agentes.
- No tiene capacidades multilingues ni modo de razonamiento explicito.

## Casos de uso

- Estudio de variabilidad entre semillas: al existir 20 ejecuciones identicas con semillas 0-19, se pueden comparar precisiones, matrices de confusion y logits para cuantificar la varianza introducida por la inicializacion y el orden de datos.
- Linea base en proyectos de investigacion sobre reproducibilidad: el modelo sirve como referencia minima para validar que un pipeline de entrenamiento reproduce resultados conocidos antes de escalar a arquitecturas mayores.
- Docencia de aprendizaje profundo: su tamano reducido (1,2 M de parametros) y su entrenamiento en 10 epocas permiten mostrar de forma completa el ciclo de vida de un modelo CNN en un aula o taller.
- Pruebas de infraestructura de inferencia: se puede usar para verificar el funcionamiento de servidores vLLM, TorchServe o scripts de carga de safetensors sin consumir recursos significativos.
- Analisis de representaciones: los embeddings de la penultima capa permiten estudiar la separabilidad de clases en un espacio de 128 dimensiones y comparar tecnicas de visualizacion (t-SNE, UMAP) entre semillas.
- Deteccion de regresiones en pipelines de CI: al conocer la precision exacta (0,9926) y disponer de los logits esperados, se puede integrar como test de humo para detectar cambios en versiones de PyTorch o CUDA.
- Prototipado de sistemas OCR sencillos: como componente de clasificacion de digitos aislados en formularios o cupones, siempre que las imagenes se preprocesen al formato de MNIST.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (sin verificacion independiente):

| Tarea | Dataset | Split | Metrica | Valor | Verificado |
|---|---|---|---|---|---|
| Image Classification | ylecun/mnist (MNIST) | test | accuracy | 0,9926 | No |

No se han publicado en la informacion disponible resultados de otros benchmarks ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en precision completa (1,2 M de parametros en float32 ocupan unos 4,8 MB, mas activaciones y sobrecarga del runtime); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU sin problema. Cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) es suficiente, y el entrenamiento original se realizo en una RTX 5070 Ti.
- Cabe en consumer GPU: si, en practicamente cualquier modelo disponible, e incluso en CPU.
- Opciones de despliegue: carga directa con PyTorch (`MnistCNN.from_pretrained`), exportacion a TorchScript u ONNX, e integracion en servidores de inferencia genericos como TorchServe o BentoML. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera inferencia en milisegundos o menos por lote en GPU y en el orden de milisegundos por imagen en CPU moderna.

## Comparativa con modelos similares

No se han encontrado en la informacion disponible modelos comparables con los que contrastar parametros, contexto, rendimiento, licencia y disponibilidad. Como referencia interna de la misma familia, las otras 19 ejecuciones (`cnn_from_scratch_mnist-seed_0` a `seed_19`) comparten arquitectura, datos e hiperparametros, y difieren unicamente en la semilla; sus metricas no estan disponibles en esta ficha.

## Limitaciones y advertencias

- Dominio muy restringido: solo clasifica digitos manuscritos en imagenes de 28x28 en escala de grises; no es un modelo de vision general.
- Riesgo de alucinacion no aplica en el sentido de modelos generativos, pero si existe riesgo de clasificacion erronea (aproximadamente 0,74 % de error en test, es decir, unas 74 imagenes de 10 000 mal clasificadas).
- La normalizacion de entrada (media 0,1307, desviacion 0,3081) debe respetarse escrupulosamente; desviarse de ella degrada la precision.
- La reproducibilidad bit a bit solo se garantiza en la misma GPU (RTX 5070 Ti) y la misma pila de software; en otro hardware los resultados pueden variar ligeramente.
- La metrica de precision no esta verificada por un tercero; procede de la model card del autor.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; no hay restricciones de uso comercial conocidas.
- El repositorio tiene un tamano de 0,0 GB y 0 descargas, lo que sugiere que los archivos auxiliares (`eval_logits.npy`, `eval_embeddings.npy`) y el codigo de entrenamiento pueden no estar presentes o ser de tamano despreciable; conviene verificar el contenido real del repositorio antes de usarlo.
- No dispone de soporte multilingue ni de capacidades de texto; no debe emplearse en tareas fuera de la clasificacion de imagenes de digitos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/cnn_from_scratch_mnist-seed_5
- Dataset MNIST en Hugging Face: https://huggingface.co/datasets/ylecun/mnist
- Pagina oficial del dataset MNIST (Yann LeCun): http://yann.lecun.com/exdb/mnist/
- Repositorio de codigo de entrenamiento: incluido en el directorio `training/` del propio repositorio del modelo (ruta `training/models/cnn_from_scratch_mnist/`)
