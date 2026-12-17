# m-asad-jamshad/cats-vs-dogs-cnn

## Resumen

`cats-vs-dogs-cnn` es un repositorio de Hugging Face publicado por m-asad-jamshad que contiene el material de un trabajo academico de vision por computador: la comparacion de dos redes neuronales convolucionales para clasificacion binaria de imagenes de gatos y perros. No es un modelo de lenguaje ni un modelo fundacional, sino un experimento docente con dos clasificadores de imagenes de 128 x 128 pixeles en formato Keras.

El primero de los modelos (CNN #1) es una red convolucional disenada y entrenada desde cero, con 1.799.009 parametros totales. El segundo (CNN #2) aplica aprendizaje por transferencia con MobileNetV2 preentrenada en ImageNet y pesos congelados, entrenando unicamente una cabeza de 1.281 parametros sobre un total de 2.259.265 parametros. Ambos se entrenaron sobre 10.028 imagenes RGB del dataset Cats and Dogs de Kaggle, con particiones estratificadas de 7.019 imagenes de entrenamiento, 1.504 de validacion y 1.505 de test.

El interes del repositorio es fundamentalmente pedagogico y comparativo: documenta de forma reproducible el compromiso entre entrenar desde cero y reutilizar caracteristicas preentrenadas en un problema de clasificacion binaria. El modelo con transferencia obtiene 97,94 % de exactitud en test frente al 95,35 % del modelo desde cero, con un coste de entrenamiento mucho menor (1,2 minutos frente a 24,5 minutos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN #1: red convolucional propia con 4 bloques (32, 64, 128 y 256 filtros, dos convoluciones 3x3 por bloque, batch normalisation, ReLU, max pooling, global average pooling y cabeza densa de 128 unidades con Dropout 0.5). CNN #2: MobileNetV2 preentrenada en ImageNet con pesos congelados mas cabeza nueva (global average pooling, Dropout 0.3 y salida sigmoide) |
| Parametros totales | CNN #1: 1.799.009 (1.796.577 entrenables). CNN #2: 2.259.265 (cabeza entrenable de 1.281) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de imagen 128 x 128 x 3) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (clasificador de imagenes) |
| Licencia | MIT |
| Formato de pesos | Keras / TensorFlow (libreria declarada: keras) |

## Arquitectura y entrenamiento

CNN #1 es una red convolucional pura de cuatro bloques. Cada bloque aplica dos convoluciones de 3 x 3 con normalizacion por lotes y activacion ReLU, seguido de max pooling; los canales crecen 32, 64, 128 y 256. La salida se reduce con global average pooling en lugar de aplanado, pasa por una capa densa de 128 unidades con Dropout de 0,5 y termina en una neurona sigmoide que modela la probabilidad de perro. El entrenamiento usa entropia cruzada binaria con label smoothing de 0,1, optimizador AdamW con decaimiento de pesos desacoplado de 0,02, decaimiento coseno de la tasa de aprendizaje con 3 epocas de calentamiento, tamano de lote 32 y hasta 60 epocas con parada temprana por exactitud de validacion (paciencia 15). Incluye una capa interna de reescalado 1/255 y aumento de datos solo durante el entrenamiento (volteo horizontal, rotacion, zoom, traslacion, contraste y brillo). Se ejecutaron 60 epocas, con mejor epoca en la 54.

CNN #2 parte de MobileNetV2 preentrenada en ImageNet con los pesos congelados y sustituye la cabeza por global average pooling, Dropout de 0,3 y una salida densa sigmoide de 1.281 parametros entrenables. Usa reescalado a [-1, 1] (factor 1/127,5 con desplazamiento -1), entropia cruzada binaria, optimizador Adam con tasa 0,001, lote 32 y hasta 10 epocas con parada temprana por perdida de validacion (paciencia 3). Se ejecutaron 9 epocas, con mejor epoca en la 4. No se aplico aumento de datos a este segundo modelo.

## Capacidades

- Clasificacion binaria de imagenes RGB de 128 x 128 pixeles en dos clases: gato (etiqueta 0) y perro (etiqueta 1).
- Salida de probabilidad mediante funcion sigmoide, interpretable como probabilidad de la clase perro.
- Inferencia sobre lotes de imagenes; el model card reporta tiempos de inferencia de 1,2 s (CNN #1) y 0,7 s (CNN #2) sobre el conjunto de test de 1.505 imagenes, aunque no se especifica el hardware.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, modo thinking, vision general, audio ni capacidades multilingues.
- No hay pipeline de Hugging Face declarado, por lo que el uso requiere cargar los pesos Keras directamente.

## Casos de uso

- Clasificacion de imagenes de mascotas en una aplicacion de demostracion: el modelo recibe una imagen de 128 x 128 y devuelve la probabilidad de perro; es adecuado como ejemplo de extremo a extremo de un clasificador binario con Keras.
- Docencia y formacion en aprendizaje profundo: el repositorio documenta el flujo completo (carga del dataset, particion estratificada, entrenamiento, evaluacion y exportacion), lo que lo hace util como material de practicas para comparar entrenamiento desde cero frente a transfer learning.
- Prototipado rapido de clasificadores binarios: la cabeza de CNN #2 entrena en 1,2 minutos y con 1.281 parametros, por lo que sirve de plantilla para adaptar MobileNetV2 a una tarea de dos clases con pocos recursos de computo.
- Filtrado o triaje de imagenes en un catalogo pequeno: si el dominio de imagenes se parece al de gatos y perros y la resolucion de 128 x 128 es suficiente, el clasificador puede etiquetar lotes de imagenes con una exactitud de test del 95-98 %.
- Referencia para analisis de errores: las matrices de confusion publicadas permiten estudiar el equilibrio entre falsos positivos y falsos negativos (34 y 36 errores en CNN #1; 17 y 14 en CNN #2) y disenar umbrales de decision.
- Base para experimentos de interpretabilidad y regularizacion: el model card discute sobreajuste (brecha entrenamiento-test de 0,0276 en CNN #1 y 0,0082 en CNN #2), precision, recall y tecnicas de aumento de datos, lo que facilita reproducir y ampliar el analisis.

## Benchmarks y rendimiento

Resultados de test reportados en el model card (conjunto de 1.505 imagenes):

| Metrica | CNN #1: desde cero | CNN #2: MobileNetV2 |
|---|---:|---:|
| Exactitud de test | 95,35 % | 97,94 % |
| Precision | 95,47 % | 97,75 % |
| Recall | 95,22 % | 98,14 % |
| F1 | 95,35 % | 97,95 % |
| Errores de test | 70 / 1.505 | 31 / 1.505 |
| Tiempo de entrenamiento | 24,5 min | 1,2 min |
| Tiempo de inferencia | 1,2 s | 0,7 s |
| Epocas ejecutadas | 60 | 9 |
| Mejor epoca | 54 | 4 |

Matrices de confusion (filas: clase real; columnas: clase predicha):

|  | Predicho gato | Predicho perro |
|---|---:|---:|
| CNN #1 real gato | 718 | 34 |
| CNN #1 real perro | 36 | 717 |
| CNN #2 real gato | 735 | 17 |
| CNN #2 real perro | 14 | 739 |

Brecha de exactitud entrenamiento-test: 0,0276 en CNN #1 y 0,0082 en CNN #2. Nueve imagenes de test son mal clasificadas por ambos modelos, 61 solo por CNN #1 y 22 solo por CNN #2. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Por el numero de parametros (1,8 M y 2,3 M) y la entrada de 128 x 128 x 3, la huella de memoria es minima y cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: no se especifica hardware en el model card. El entrenamiento se ejecuto en GPU (se menciona que el entrenamiento en GPU no es perfectamente repetible), pero no se indica el modelo.
- Cabe en GPU consumer: si, por el reducido tamano de ambos modelos; tambien es viable en CPU para inferencia.
- Opciones de despliegue: carga directa con Keras/TensorFlow (libreria declarada); no se documentan exportaciones a ONNX, TFLite, GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 1,2 s (CNN #1) y 0,7 s (CNN #2) para 1.505 imagenes de test, sin hardware especificado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cats-vs-dogs-cnn` CNN #1 (desde cero) | 1.799.009 | Imagen 128 x 128 x 3 | 95,35 % exactitud en test | MIT | Hugging Face (Keras) |
| `cats-vs-dogs-cnn` CNN #2 (MobileNetV2) | 2.259.265 | Imagen 128 x 128 x 3 | 97,94 % exactitud en test | MIT | Hugging Face (Keras) |
| MobileNetV2 preentrenada en ImageNet | No disponible en la informacion | Imagen (resolucion variable) | No disponible en la informacion | No disponible en la informacion | Disponible como backbone en Keras/TensorFlow |

No se dispone de datos de otros clasificadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados corresponden a una unica ejecucion y a una unica particion de datos; el propio model card advierte de que el entrenamiento en GPU no es perfectamente repetible.
- El conjunto de test contiene cinco imagenes duplicadas que tambien aparecen en entrenamiento, lo que supone como maximo 0,33 puntos porcentuales de influencia en la exactitud.
- Todas las imagenes se reducen a 128 x 128, lo que descarta detalles finos y limita la aplicacion a dominios con objetos claramente visibles.
- CNN #2 depende de pesos externos de ImageNet y tiene mas parametros totales que CNN #1, aunque solo entrena 1.281 pesos.
- El modelo solo distingue dos clases (gato y perro) y no generaliza a otras categorias sin reentrenamiento.
- No hay informacion sobre sesgos, robustez frente a dominios distintos, ni evaluacion con imagenes fuera del dataset de Kaggle.
- Riesgo de alucinacion: no aplica en el sentido de modelos generativos, pero si existe riesgo de clasificacion erronea (70 errores en CNN #1 y 31 en CNN #2 sobre 1.505 imagenes).
- La licencia MIT permite uso comercial, pero el repositorio no incluye documentacion sobre condiciones de los datos de origen (dataset de Kaggle) ni sobre los pesos de ImageNet de MobileNetV2.
- No se declara pipeline de Hugging Face ni formatos alternativos de pesos, por lo que la integracion requiere Keras/TensorFlow.

## Enlaces

- Hugging Face: https://huggingface.co/m-asad-jamshad/cats-vs-dogs-cnn
- Notebook en Colab: https://colab.research.google.com/github/asadjamshad876/cats-vs-dogs-cnn/blob/main/DeepLearning_Assignment_1.ipynb
- Repositorio GitHub: https://github.com/asadjamshad876/cats-vs-dogs-cnn
- Dataset Cats and Dogs en Kaggle: https://www.kaggle.com/datasets/tongpython/cat-and-dog
