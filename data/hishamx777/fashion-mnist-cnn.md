# hishamx777/fashion-mnist-cnn

## Resumen

fashion-mnist-cnn es una red neuronal convolucional (CNN) pequena, de aproximadamente 32.906 parametros, desarrollada por el usuario hishamx777 como proyecto de aprendizaje. Su unica tarea es clasificar imagenes de ropa en escala de grises de 28x28 pixeles en las 10 clases del conjunto de datos Fashion-MNIST (camiseta, pantalon, jersey, vestido, abrigo, sandalia, camisa, zapatilla deportiva, bolso y bota corta). El modelo se implemento con TensorFlow y Keras 3 y se publico en Hugging Face con licencia MIT.

No se trata de un modelo de lenguaje ni de un modelo fundacional: es un clasificador de imagenes de proposito muy especifico, concebido para demostrar un flujo de trabajo completo (carga de datos, definicion de la CNN, evaluacion, publicacion en el Hub y demo con Streamlit). Su relevancia es, por tanto, didactica y de referencia para quienes quieran entender el ciclo de vida de un modelo de vision minimo y reproducible.

El modelo no procesa texto, carece de ventana de contexto y no soporta instrucciones ni conversacion. Cualquier comparacion con modelos generativos resulta inadecuada; su categoria real es la de clasificador convolucional de imagenes de bajo coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN secuencial (Keras `Sequential`): 3 bloques Conv2D + MaxPooling, Flatten, Dense 128, Dense 10 |
| Parametros totales | 32.906 (~129 KB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (formato nativo `.keras`; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.keras` (Keras 3 / TensorFlow) |
| Entrada | tensor float32 `(batch, 28, 28, 1)`, valores en `[0, 1]` |
| Salida | softmax de 10 clases, forma `(batch, 10)` |
| Clases | T-shirt/top, Trouser, Pullover, Dress, Coat, Sandal, Shirt, Sneaker, Bag, Ankle boot |
| Framework | TensorFlow / Keras 3 |
| Tamano del repo | 0,0 GB (inferior a 1 GB) |

## Arquitectura y entrenamiento

La arquitectura es una CNN convolucional clasica de tres bloques. El primero aplica una convolucion de 16 filtros 3x3 con ReLU (160 parametros) seguida de max pooling 2x2. El segundo usa 32 filtros 3x3 (4.640 parametros) con max pooling y un dropout de 0,5. El tercero emplea 64 filtros 3x3 (18.496 parametros) con max pooling, dando lugar a un mapa 1x1x64. Tras un Flatten, una capa densa de 128 unidades ReLU (8.320 parametros) con dropout de 0,7 alimenta la capa de salida densa de 10 unidades con softmax (1.290 parametros). El total asciende a 32.906 parametros.

El entrenamiento se realizo sobre el conjunto de entrenamiento de Fashion-MNIST (60.000 imagenes), reservando un 20 % para validacion (48.000 de entrenamiento y 12.000 de validacion). Los pixeles se escalaron a `[0, 1]` y no se aplico aumento de datos. Se uso el optimizador Adam con tasa de aprendizaje por defecto, perdida de entropia cruzada categorica dispersa, tamano de lote 32 y hasta 30 epocas con `EarlyStopping` (monitor `val_accuracy`, paciencia 5, restauracion de los mejores pesos). El early stopping no se activo, por lo que el entrenamiento se ejecuto las 30 epocas completas, con una mejor precision de validacion de 0,880. El entrenamiento se llevo a cabo en Google Colab. No se documento ningun tipo de RLHF, DPO ni ajuste fino adicional, algo coherente con la naturaleza del modelo.

## Capacidades

- Clasificacion de imagenes de ropa en 10 categorias predefinidas a partir de entradas de 28x28 en escala de grises.
- Salida de probabilidades softmax por clase, util para inspeccionar la confianza (aunque no calibrada).
- Inferencia muy ligera: el modelo ocupa aproximadamente 129 KB y puede ejecutarse en CPU sin dificultad.
- Integracion sencilla en flujos de Keras/TensorFlow y carga directa desde el Hub mediante `hf_hub_download`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision general, audio ni ninguna capacidad multimodal mas alla de la clasificacion de miniaturas 28x28.
- Incluye un preprocesado documentado (conversion a escala de grises, padding a 28x28 con fondo negro, escalado a `[0, 1]`) y una opcion de inversion para articulos oscuros sobre fondo claro.

## Casos de uso

- Docencia y aprendizaje: sirve como ejemplo compacto y legible de una CNN completa en Keras, con arquitectura, entrenamiento y evaluacion documentados, ideal para cursos introductorios de vision por computador.
- Demo interactiva con Streamlit: el repositorio incluye `app.py`, de modo que se puede desplegar una interfaz web minima para subir una imagen de 28x28 y obtener la clase predicha, util en talleres y charlas.
- Prueba de concepto de publicacion en el Hub: permite reproducir el flujo completo de subir un modelo a Hugging Face con model card, model-index y metadatos, como plantilla para otros proyectos.
- Validacion de pipelines de preprocesado: el codigo de preprocesado (padding, inversion, escalado) puede reutilizarse para verificar que una cadena de transformaciones de imagen funciona antes de escalar a modelos mayores.
- Benchmark de referencia minimo: con 0,874 de precision en test, sirve como linea base para comparar experimentos propios (aumento de datos, mayor profundidad, regularizacion) sobre Fashion-MNIST.
- Educacion sobre limitaciones de dominio: el modelo ilustra de forma practica el desajuste entre el conjunto de entrenamiento (miniaturas centradas sobre fondo oscuro) y fotos reales, util para ensenar evaluacion fuera de distribucion.
- Prototipado de clasificadores de ropa en entornos con recursos muy limitados (CPU, dispositivos embebidos) cuando las imagenes cumplen estrictamente el formato Fashion-MNIST.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card (no verificados de forma independiente):

| Conjunto | Imagenes | Precision | Perdida |
|---|---|---|---|
| Validacion (mejor epoca) | 12.000 | 0,880 | 0,318 |
| Test | 10.000 | 0,874 | 0,348 |

No se han publicado resultados por clase (precision/recall) ni matriz de confusion en la informacion disponible. El autor senala que CNN mas profundas con aumento de datos alcanzan 92-94 % en este mismo conjunto, por lo que este modelo se situa en el rango de linea base.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el modelo (~129 KB) cabe en memoria de CPU y en cualquier GPU, incluso integrada.
- GPU recomendadas: no requiere GPU; funciona correctamente en CPU. Cualquier GPU (incluso GTX 1050 o inferiores) acelera el procesado por lotes.
- Cabe en cualquier GPU de consumo y en dispositivos embebidos; el cuello de botella es el preprocesado de imagen, no el modelo.
- Opciones de despliegue: Keras/TensorFlow nativo, carga desde el Hub con `hf_hub_download`, servidor Streamlit (incluido en el repositorio) y exportacion a TensorFlow Lite o SavedModel para entornos moviles (no documentada oficialmente).
- Latencia y throughput: no se han publicado mediciones. Por el tamano del modelo, se espera inferencia en el orden de milisegundos por imagen en CPU y microsegundos en GPU, aunque no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Precision en Fashion-MNIST | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fashion-mnist-cnn (hishamx777) | 32.906 | 28x28x1 | 0,874 (test) | MIT | Hugging Face |
| CNN profundas con aumento de datos (referencia generica del autor) | no disponible | 28x28x1 | 0,92-0,94 | variable | no disponible |
| Otros clasificadores Fashion-MNIST publicados | no disponible | 28x28x1 | no disponible | variable | no disponible |

La informacion proporcionada no incluye comparaciones directas con modelos concretos de la misma categoria; solo se menciona el rango de precision de CNN mas profundas con aumento de datos. No se dispone de datos de benchmarks de alternativas especificas para completar la comparativa.

## Limitaciones y advertencias

- Brecha de dominio: entrenado solo con miniaturas de 28x28 centradas, en escala de grises y con articulo claro sobre fondo oscuro; la precision en fotos reales sera muy inferior al 0,874 de test.
- Confusion entre prendas de parte superior: camisa, camiseta, jersey y abrigo se confunden con frecuencia a 28x28, segun el propio autor.
- Baja resolucion: se pierden detalles finos (texturas, cuellos, botones) al trabajar a 28x28.
- Sobreconfianza: las probabilidades softmax no estan calibradas; una puntuacion alta no garantiza acierto, especialmente fuera de distribucion.
- Clasificacion forzada: el modelo siempre elige una de las 10 clases, incluso para imagenes que no pertenecen a ninguna.
- Precision de linea base: ~87 % es razonable para su tamano, pero queda por debajo de CNN mas profundas con aumento de datos (92-94 %).
- Uso fuera de alcance: no es adecuado para fotos de producto reales, imagenes con fondo, personas o varios articulos, ni para sistemas de produccion o comerciales (etiquetado de e-commerce, busqueda, recomendacion).
- Licencia MIT: permite uso comercial y modificacion, pero el autor desaconseja explicitamente el uso en produccion por las limitaciones anteriores.
- Sin datos de sesgo, calibracion ni evaluacion por clase publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hishamx777/fashion-mnist-cnn
- Codigo y notebook: https://github.com/hishamx777/Fashion_Mnist
- Dataset Fashion-MNIST: https://huggingface.co/datasets/zalando-datasets/fashion_mnist
- Paper de Fashion-MNIST (Xiao, Rasul, Vollgraf, 2017): https://arxiv.org/abs/1708.07747
- Perfil del autor: https://huggingface.co/hishamx777
