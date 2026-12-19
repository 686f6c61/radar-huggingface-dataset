# abooka8/ATOM-MNIST-MLP-Quantized

## Resumen

ATOM-MNIST-MLP-Quantized es un paquete de exportaciones ONNX de un perceptron multicapa (MLP) entrenado desde cero para clasificar imagenes de digitos manuscritos (0-9) del conjunto MNIST. Lo publica el usuario abooka8 dentro de los experimentos "ATOM" y se distribuye como tres grafos ONNX independientes: FP32, INT8 e INT4, todos derivados de la misma red entrenada.

La red es un MLP de tres capas (entrada de 784 pixeles, dos capas ocultas de 256 y 128 unidades con activaciones ReLU y salida de 10 clases). Su interes practico no esta en la capacidad del modelo, sino en servir como ejemplo reproducible y ligero de cuantizacion post-entrenamiento en ONNX Runtime: el fichero FP32 ocupa 940.951 bytes, el INT8 240.612 bytes y el INT4 151.842 bytes, con una precision top-1 de 98,19 %, 98,19 % y 98,17 % respectivamente sobre las 10.000 imagenes de test de MNIST.

Es relevante ahora como referencia minima para validar pipelines de cuantizacion y despliegue en CPU sin dependencias de red ni codigo remoto, no como modelo de vision de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Perceptron multicapa (MLP): 784 -> 256 -> 128 -> 10 con activaciones ReLU |
| Parametros totales | No disponible (el fichero FP32 ONNX ocupa 940.951 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de clasificacion de imagenes de 28 x 28 pixeles) |
| Tipos de cuantizacion | FP32, INT8 (cuantizacion dinamica de activaciones y pesos por canal), INT4 (pesos de 4 bits con bloques de 32) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; clasifica digitos) |
| Licencia | MIT (los pesos y el codigo de evaluacion; el dataset MNIST mantiene CC BY-SA 3.0) |
| Formato de pesos | ONNX (`fp32.onnx`, `int8.onnx`, `int4.onnx`) |

## Arquitectura y entrenamiento

El modelo es un MLP clasico de tres capas densas: 784 entradas (imagenes de 28 x 28 pixeles aplanadas), dos capas ocultas de 256 y 128 unidades con ReLU y una capa de salida de 10 logits. Se entreno desde cero en PyTorch con AdamW durante cinco epocas sobre las primeras 55.000 imagenes del split de entrenamiento de MNIST, reservando 5.000 imagenes para validacion. La evaluacion publicada corresponde a una unica ejecucion de entrenamiento.

La innovacion tecnica del paquete esta en las exportaciones cuantizadas: la variante INT8 aplica cuantizacion dinamica de activaciones con pesos cuantizados por canal, y la variante INT4 usa pesos de 4 bits agrupados en bloques de 32 mediante el operador `com.microsoft.MatMulNBits` de la extension de ONNX Runtime. Este ultimo requiere ONNX Runtime para ejecutarse, ya que otros runtimes pueden no implementar dicho operador. El preprocesado esperado es normalizacion con media 0,1307 y desviacion 0,3081 tras dividir por 255.

## Capacidades

- Clasificacion de imagenes en escala de grises de 28 x 28 pixeles con un unico digito manuscrito centrado, devolviendo una clase entre 0 y 9.
- Inferencia totalmente offline en CPU mediante ONNX Runtime, sin codigo remoto ni servicios externos.
- Tres niveles de compresion seleccionables (FP32, INT8, INT4) con perdida de precision minima segun la tabla publicada.
- Salida en forma de logits por clase, lo que permite aplicar softmax o umbrales propios.
- No soporta tool calling, agentes, razonamiento multi-paso, vision general, audio ni capacidades multilingues.

## Casos de uso

- Validacion de pipelines de cuantizacion: el paquete permite comprobar que un flujo de exportacion ONNX con cuantizacion dinamica INT8 y con `MatMulNBits` INT4 reproduce las predicciones del modelo FP32 (9.998 y 9.981 coincidencias de 10.000 respectivamente), usando `evaluate.py` sobre el archivo `mnist.npz` local.
- Clasificacion de formularios escaneados en entornos sin red: al ser un grafo ONNX autocontenido de menos de 1 MB, puede incrustarse en aplicaciones de escritorio o dispositivos embebidos que digitalizan digitos de campos numericos previamente segmentados y centrados.
- Prototipado docente de redes neuronales: sirve como ejemplo minimo de MLP entrenado con PyTorch y exportado a ONNX, util para explicar normalizacion de entrada, capas ocultas y cuantizacion.
- Pruebas de regresion de runtimes: la comparativa de predicciones frente al modelo FP32 permite verificar la fidelidad de una version concreta de ONNX Runtime o de un backend alternativo.
- Benchmark de arranque en CPU: con ficheros de 151 KB a 940 KB y lotes de 128 imagenes, es adecuado para medir latencia base de un runtime en hardware modesto antes de pasar a modelos mayores.
- Filtro previo en pipelines OCR: como primera etapa para descartar o etiquetar recortes de un solo digito bien centrados antes de enviarlos a un reconocedor mas costoso.

## Benchmarks y rendimiento

Evaluacion en CPU con ONNX Runtime 1.30.0, dos hilos intra-op, lotes de 128 imagenes y un ultimo lote menor, sobre las 10.000 imagenes de test de MNIST (precision top-1):

| Fichero | Bytes | Precision | Predicciones coincidentes con FP32 (de 10.000) |
|---|---:|---:|---:|
| `fp32.onnx` | 940.951 | 98,19 % | 10.000 |
| `int8.onnx` | 240.612 | 98,19 % | 9.998 |
| `int4.onnx` | 151.842 | 98,17 % | 9.981 |

Cada exportacion sin cuantizar coincidio con todas las predicciones de su checkpoint de PyTorch correspondiente. La latencia y el consumo energetico no se publican y dependen del hardware y de la configuracion del runtime.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta pensado para ejecucion en CPU y su huella en memoria es inferior a 1 MB en cualquiera de las tres variantes.
- GPU recomendadas: no disponible; no se documenta ejecucion en GPU ni se requiere.
- GPU de consumo: irrelevante para este modelo, ya que cabe holgadamente en CPU y en cualquier dispositivo con unos pocos megabytes de RAM libre.
- Opciones de despliegue: ONNX Runtime con `CPUExecutionProvider` (obligatorio para la variante INT4, que usa `com.microsoft.MatMulNBits`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; la model card indica explicitamente que dependen del hardware y de los ajustes del runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en MNIST | Licencia | Formato |
|---|---|---|---|---|---|
| ATOM-MNIST-MLP-Quantized (este) | No disponible (MLP 784-256-128-10) | No aplica | 98,19 % (FP32 e INT8), 98,17 % (INT4) | MIT | ONNX (FP32, INT8, INT4) |
| MLP de referencia de MNIST en PyTorch/Keras | No disponible | No aplica | En torno al 98 % en configuraciones tipicas (no verificado en esta ficha) | Variable segun implementacion | PyTorch / Keras |
| CNN de referencia para MNIST | No disponible | No aplica | Superior al 99 % en configuraciones tipicas (no verificado en esta ficha) | Variable segun implementacion | Variable |

No se dispone de comparativas publicadas en la informacion proporcionada; las filas de referencia se incluyen solo como contexto de categoria y no deben tomarse como datos verificados.

## Limitaciones y advertencias

- Alcance muy restringido: solo clasifica imagenes de 28 x 28 pixeles en escala de grises con un unico digito centrado y claro sobre fondo oscuro. No cubre escritura manuscrita general, fotografias, cadenas de varios digitos ni otros alfabetos.
- Evaluacion limitada: los resultados provienen de una unica ejecucion de entrenamiento y de un conjunto de test conocido; el autor advierte que el desarrollo original de ATOM uso las primeras 128 imagenes de test para comprobaciones de cuantizacion, por lo que la medicion es una repeticion sobre un test ya visto.
- Riesgo de alucinacion en el sentido de clasificacion erronea: al no existir clase de rechazo, cualquier imagen fuera de dominio se asigna a uno de los diez digitos.
- Dependencia de runtime: la variante INT4 requiere ONNX Runtime por el operador `com.microsoft.MatMulNBits`; otros runtimes pueden no soportarlo.
- Licencia: los pesos y el codigo de evaluacion son MIT, pero MNIST se distribuye bajo CC BY-SA 3.0; el paquete no incluye imagenes ni etiquetas del dataset.
- Sin datos de sesgo, idioma ni latencia: no hay informacion publicada sobre sesgos, cobertura linguistica ni rendimiento temporal.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin mantenimiento ni soporte documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abooka8/ATOM-MNIST-MLP-Quantized
- Dataset MNIST (Keras): https://keras.io/api/datasets/mnist/
- Archivo original de MNIST en formato Keras: https://storage.googleapis.com/tensorflow/tf-keras-datasets/mnist.npz
- Licencia CC BY-SA 3.0 del dataset: https://creativecommons.org/licenses/by-sa/3.0/
- Licencia MIT del repositorio: https://huggingface.co/abooka8/ATOM-MNIST-MLP-Quantized/blob/main/LICENSE
