# finetunes/cnn_from_scratch_mnist-seed_10

## Resumen

`cnn_from_scratch_mnist-seed_10` es una red neuronal convolucional (CNN) pequena entrenada desde cero sobre el conjunto de datos MNIST por el usuario `finetunes`. Forma parte de una familia de 20 ejecuciones identicas (semillas 0 a 19) que solo difieren en la semilla aleatoria, disenadas para estudiar la variabilidad entre semillas. Con 1.199.882 parametros, este modelo concreto (semilla 10) alcanza una precision de test de 0,9920 sobre las 10.000 imagenes de MNIST.

El modelo resuelve el problema clasico de clasificacion de digitos manuscritos (0-9) en imagenes de 28x28 pixeles en escala de grises. Su relevancia no reside en el rendimiento (MNIST es un benchmark saturado), sino en su valor como referencia reproducible: incluye logits de test (`eval_logits.npy`), embeddings de la penultima capa (`eval_embeddings.npy`) y todo el codigo de entrenamiento en el repositorio, lo que lo convierte en una herramienta util para estudiar reproducibilidad, varianza entre semillas y analisis de representaciones.

Al ser un modelo de 1,2 millones de parametros con licencia MIT y pesos en `safetensors`, es trivial de desplegar en cualquier hardware, incluido CPU, y sirve como caso base para comparar tecnicas de cuantizacion, poda o destilacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN convolucional (conv32-conv64-maxpool-fc128-fc10, dropout 0.25/0.5) |
| Parametros totales | 1.199.882 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no aplica (clasificacion de imagen; entrada 1x28x28) |
| Tipos de cuantizacion | no disponible (pesos publicados en `safetensors` en precision de entrenamiento; cuantizacion no documentada) |
| Idiomas soportados | no disponible (tarea de vision, sin componente textual) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es una CNN clasica de dos capas convolucionales seguidas de max pooling, una capa totalmente conectada de 128 unidades y una capa de salida de 10 clases. El dropout es de 0,25 y 0,5 en las capas densas. La entrada espera tensores de forma `(batch, 1, 28, 28)` con valores escalados a [0, 1] y normalizados con media 0,1307 y desviacion estandar 0,3081, que corresponden a las estadisticas estandar de MNIST.

El entrenamiento se realizo durante 10 epocas con batch de 128, optimizador Adam con tasa de aprendizaje 0,001 y un `StepLR` con gamma 0,7. Se utilizo el dataset `ylecun/mnist` en el commit `77f3279092a1c1579b2250db8eafed0ad422088c`. La ejecucion se hizo sobre una NVIDIA GeForce RTX 5070 Ti con CUDA 13.2 y cuDNN 92801, con Python 3.13.18 y PyTorch 2.16.0. Se activaron algoritmos deterministas; la igualdad bit a bit solo se espera en el mismo modelo de GPU y pila de software. No se documenta el uso de RLHF, DPO ni tecnicas de ajuste adicionales.

## Capacidades

- Clasificacion de imagenes de digitos manuscritos (10 clases, 0-9) en escala de grises de 28x28.
- Extraccion de logits de test en orden del dataset (`eval_logits.npy`).
- Extraccion de embeddings de la entrada de la ultima capa lineal (`eval_embeddings.npy`, float16), util para analisis de representaciones.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo de razonamiento, vision general ni audio.
- Reproducibilidad determinista documentada (semilla global 10, commit `a7a435d982a734732e9a7c268fb509f26012785d`).

## Casos de uso

- Estudio de varianza entre semillas: al existir 20 ejecuciones identicas con semillas 0-19, se pueden comparar sus precisiones y logits para cuantificar cuanto varian los resultados por inicializacion aleatoria sin cambiar hiperparametros.
- Analisis de representaciones con embeddings: los embeddings de la penultima capa permiten estudiar separabilidad de clases, calcular distancias entre digitos o entrenar clasificadores lineales alternativos sobre la misma representacion.
- Linea base en investigacion de compresion: por su tamano minimo (1,2 M de parametros), sirve como referencia para medir la perdida de precision al aplicar poda, cuantizacion o destilacion.
- Docencia y validacion de pipelines de ML: es un modelo suficientemente pequeno para ejecutarse en segundos en CPU y verificar extremo a extremo un flujo de carga con `safetensors`, preprocesado y evaluacion.
- Confirmacion de reproducibilidad de entornos: al documentar versiones exactas de PyTorch, CUDA y cuDNN, permite comprobar si un entorno nuevo reproduce los 0,9920 de precision declarados.
- Clasificacion embebida de bajo coste: en un formulario digitalizado de un solo digito, el modelo puede ejecutarse en dispositivos con recursos muy limitados dado su tamano y su latencia minima.
- Generacion de datos sinteticos de evaluacion: combinando logits y embeddings se pueden seleccionar muestras dificiles o mal clasificadas para construir subconjuntos de test mas exigentes.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Tarea | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| Image Classification | MNIST (`ylecun/mnist`) | test | accuracy | 0,9920 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB con los pesos en float32 (1,2 M de parametros); practicamente despreciable.
- GPU recomendadas: no requiere GPU. Funciona en CPU sin cuellos de botella significativos para inferencia por lotes. Cualquier GPU (RTX 4090, A100, H100) lo ejecuta con latencia de microsegundos, pero no es necesaria.
- Cabe en cualquier GPU de consumo y tambien en CPU, telefonos y dispositivos embebidos.
- Opciones de despliegue: PyTorch nativo mediante la clase `MnistCNN` con `from_pretrained`; conversiones a ONNX o TorchScript son viables por el tamano. No hay documentacion sobre soporte en vLLM, llama.cpp, Ollama o TGI (orientados a modelos de lenguaje, no aplicables).
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamano del modelo se espera un throughput muy alto en cualquier hardware, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Precision MNIST | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cnn_from_scratch_mnist-seed_10 | 1.199.882 | 1x28x28 | 0,9920 | MIT | Hugging Face |
| Otras semillas de la misma serie (0-19) | 1.199.882 | 1x28x28 | no disponible individualmente | MIT | Hugging Face (`finetunes`) |
| LeNet-5 clasico | ~61.000 | 1x28x28 | ~0,990 (referencia historica) | no disponible | No distribuido como pesos en el Hub en esta informacion |

No se dispone en la informacion proporcionada de datos de precision de las demas semillas ni de modelos comparables publicados en el Hub; la comparativa con LeNet-5 se ofrece solo como referencia historica de la literatura y no como dato verificado de esta busqueda.

## Limitaciones y advertencias

- Sesgos conocidos: MNIST es un dataset con digitos manuscritos de origen estadounidense y pocos casos atipicos; el modelo puede degradarse ante estilos de escritura no representados.
- Riesgo de alucinacion: no aplica en sentido generativo, pero el modelo puede asignar una clase con alta confianza a entradas fuera de dominio (ruido, digitos mal recortados, otras resoluciones).
- Limitaciones de entrada: solo acepta imagenes de 28x28 canales 1 normalizadas con media 0,1307 y std 0,3081; cualquier desviacion del preprocesado reduce la precision.
- Limitacion de idioma: no aplica, es un modelo de vision.
- Restricciones de licencia: licencia MIT, permite uso comercial, modificacion y redistribucion con atribucion y aviso de licencia.
- Caveats para produccion: la precision de 0,9920 es declarada por el autor y no esta verificada (`verified: false`); el modelo no es adecuado para clasificacion de digitos en documentos reales sin reentrenamiento o ajuste, dado su entrenamiento exclusivo en MNIST. Ademas, la igualdad bit a bit solo se garantiza en la misma GPU y pila de software documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/finetunes/cnn_from_scratch_mnist-seed_10
- Dataset MNIST: https://huggingface.co/datasets/ylecun/mnist
- Codigo de entrenamiento: incluido en el directorio `training/` del repositorio del modelo
- Resultados de busqueda web proporcionados: ninguno relevante (solo se encontro un articulo sobre rutinas matutinas, sin relacion con el modelo)
