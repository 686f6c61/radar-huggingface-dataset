# MuneeraBegam/kidney-disease-classification

## Resumen

`MuneeraBegam/kidney-disease-classification` es un clasificador de imagenes medicas de rinon basado en una red neuronal convolucional (CNN) implementada con TensorFlow/Keras. Lo desarrolla Muneera Begam y se publica en Hugging Face el 15 de diciembre de 2026 con licencia Apache 2.0 (la model card declara tambien MIT en los metadatos, lo que supone una contradiccion que conviene revisar antes de reutilizarlo).

El modelo resuelve una tarea concreta de vision por computador: dada una imagen de exploracion renal en formato RGB de 224 x 224 pixeles, la clasifica en una de cuatro categorias (Cyst, Normal, Stone, Tumor). No es un modelo de lenguaje ni un modelo generativo: no procesa texto, no tiene ventana de contexto y no dispone de parametros de tipo transformer. Su interes es practico y educativo, como ejemplo de extremo a extremo de un pipeline de clasificacion medica con Keras y una interfaz Gradio.

La ficha se limita a los datos publicados en el repositorio y la model card, que son escasos: el autor no detalla arquitectura interna, numero de parametros, composicion del dataset ni metricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional (CNN) en TensorFlow/Keras |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (solo se distribuye el fichero Keras `kidney_model.h5`) |
| Idiomas soportados | no disponibles (no procesa texto) |
| Licencia | Apache 2.0 en el campo license; la model card declara ademas MIT (contradiccion sin resolver) |
| Formato de pesos | Keras HDF5 (`kidney_model.h5`) |

Datos adicionales del pipeline de inferencia publicados por el autor:

| Parametro | Valor |
|---|---|
| Tamano de entrada | 224 x 224 pixeles |
| Formato de entrada | RGB |
| Normalizacion | reescalado de pixeles a 0-1 |
| Numero de clases de salida | 4 (Cyst, Normal, Stone, Tumor) |
| Framework | TensorFlow / Keras |
| Tamano del repositorio | 0,0 GB segun Hugging Face (no se publican pesos en la cuenta) |

## Arquitectura y entrenamiento

La model card describe el modelo como una CNN entrenada con TensorFlow y Keras, con una entrada RGB de 224 x 224 normalizada entre 0 y 1 y cuatro clases de salida. No se especifica el numero de capas, el tipo de bloques convolucionales, la funcion de activacion final, el optimizador ni la funcion de perdida. El tamano de 224 x 224 es habitual en arquitecturas de la familia ResNet/EfficientNet, pero el autor no confirma cual se ha usado.

Tampoco se publican los datos de entrenamiento: numero de imagenes, origen del dataset, particion entre entrenamiento, validacion y test, ni si se aplico aumento de datos. No hay informacion sobre tecnicas de regularizacion, balanceo de clases ni metricas de validacion. El repositorio ocupa 0,0 GB en Hugging Face, por lo que los pesos no estan subidos al hub a fecha de la consulta, o bien son de un tamano despreciable no reflejado.

## Capacidades

- Clasificacion de imagenes de rinon en cuatro categorias: Cyst, Normal, Stone y Tumor.
- Entrada de imagen RGB a 224 x 224 con reescalado a 0-1 como unico preprocesamiento documentado.
- Inferencia con TensorFlow/Keras mediante `tf.keras.models.load_model(..., compile=False)`.
- Salida como vector de probabilidades de cuatro elementos, del que se extrae la clase con `argmax`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No soporta generacion de texto, codigo, matematicas ni vision general mas alla de la clasificacion de la imagen de entrada.
- No tiene capacidades multilingues ni modo de razonamiento (thinking mode).
- La model card menciona Gradio en el stack, por lo que el proyecto original incluye una interfaz de demostracion, aunque no se enlaza una demo publica.

## Casos de uso

- Prototipo educativo de clasificacion medica: permite a estudiantes y docentes reproducir el flujo completo de carga de imagen, normalizacion, inferencia Keras y lectura de la clase predicha, sin depender de modelos propietarios.
- Demostracion en un curso o taller de deep learning: el ejemplo de codigo publicado es autocontenido (PIL, NumPy, TensorFlow) y sirve como plantilla para explicar preprocesamiento de imagenes y clasificacion multiclase.
- Aplicacion Gradio de prueba interna: la dependencia de Gradio documentada permite montar una interfaz web local donde un usuario sube una exploracion y recibe la etiqueta y la confianza.
- Revision asistida de conjuntos de datos: el modelo puede ejecutarse en lote sobre carpetas de imagenes para etiquetar preliminarmente ejemplos y detectar posibles errores de anotacion, siempre con revision humana posterior.
- Sistema de triaje para investigacion: en un entorno controlado de estudios sobre imagenes renales, se puede usar como clasificador inicial para separar categorias como Calcini o Normal antes de un analisis manual.
- Integracion en un pipeline de vision propio: al ser un fichero `.h5` de Keras, se puede importar dentro de un script de Python que alimente otros procesos (informes, bases de datos) con la etiqueta predicha.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye matriz de confusion, exactitud, precision, recall, F1 ni comparacion con otros clasificadores.

## Requisitos de hardware

- VRAM estimada: no disponible. Una CNN de vision con entrada 224 x 224 suele requerir poca memoria en inferencia (del orden de cientos de MB a pocos GB), pero el autor no publica el numero de parametros ni el porcentaje de la arquitectura.
- GPU recomendadas: no disponibles. Al tratarse de un modelo Keras de vision, funciona en CPU para inferencia puntual y se beneficia de cualquier GPU CUDA compatible con TensorFlow.
- Cabe en GPU de consumo: previsiblemente si, por la naturaleza del modelo (CNN de imagen), aunque no se puede confirmar sin conocer la arquitectura. No hay datos para indicar modelos concretos (RTX 4090, etc.).
- Opciones de despliegue: carga directa con TensorFlow/Keras (`tf.keras.models.load_model`), o exportacion a TensorFlow SavedModel/TFLite si se requiere. No hay conversion a GGUF ni soporte documentado para vLLM, TGI o Ollama, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MuneeraBegam/kidney-disease-classification | CNN de clasificacion de imagen (Keras) | no disponible | no aplica | Apache 2.0 / MIT (contradiccion) | Hugging Face, pesos `.h5` no publicados en el hub |
| Clasificadores medicos de imagen en Keras/Hugging Face con fichas completas | CNN de clasificacion de imagen | depende del caso | no aplica | variable | Hugging Face |
| Modelos de vision tipo ViT medicos (por ejemplo, variantes de MedViT o clasificadores con Vision Transformer) | Transformer de vision | cientos de millones en modelos base | no aplica | variable | Hugging Face |

No se dispone de datos verificados para establecer una comparativa numerica con modelos alternativos de clasificacion de imagenes renales; cualquier cifra comparativa requeriria reentrenar y evaluar el modelo en el mismo conjunto de datos, cosa que la informacion publicada no permite.

## Limitaciones y advertencias

- La model card declara explicitamente que las predicciones pueden ser incorrectas y que el modelo no es una herramienta de diagnostico medico; cualquier hallazgo debe revisarlo un profesional sanitario cualificado.
- El rendimiento depende del dataset de entrenamiento y de la calidad de la imagen, pero no se publica ni el dataset ni la exactitud obtenida.
- Contradiccion de licencia: el campo `license` indica Apache 2.0 y el bloque YAML de la model card indica MIT, dentro del mismo repositorio. Antes de cualquier uso comercial hay que resolver esa ambiguedad con el autor.
- No se especifica si el dataset de entrenamiento tenia restricciones de uso, permisos eticos o datos sensibles de pacientes, lo que impide garantizar el cumplimiento en entornos sanitarios.
- El orden de las clases (`["Cyst", "Normal", "Stone", "Tumor"]`) debe coincidir con el indice real usado en el entrenamiento; la propia model card avisa de ello.
- El repositorio aparece con tamano 0,0 GB, por lo que el fichero `kidney_model.h5` puede no estar accesible en Hugging Face; la carga del ejemplo fallaria si los pesos no estan presentes.
- No hay informacion sobre sesgos por poblacion, sexo, edad o tipo de equipo de imagen, ni sobre el comportamiento en imagenes fuera de dominio.
- Al ser un modelo de vision aislado, no aporta trazabilidad clinica, gestion de incertidumbres ni calibracion documentada; su uso en produccion sanitaria no esta justificado con los datos disponibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MuneeraBegam/kidney-disease-classification
- Model card en Hugging Face: https://huggingface.co/MuneeraBegam/kidney-disease-classification/blob/main/README.md
- Documentacion de TensorFlow/Keras para carga de ficheros `.h5`: https://www.tensorflow.org/guide/keras/serialization_and_saving
- Documentacion de Gradio: https://www.gradio.app/docs/
