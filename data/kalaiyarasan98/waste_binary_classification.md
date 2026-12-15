# Kalaiyarasan98/waste_binary_classification

## Resumen

Waste Binary Classification es un proyecto de clasificacion de imagenes de residuos desarrollado por el usuario Kalaiyarasan98 y publicado en Hugging Face. El modelo es una red neuronal convolucional (CNN) construida con TensorFlow y Keras que clasifica imagenes de residuos en dos categorias: residuo organico y residuo reciclable. El proyecto esta orientado a la segregacion automatizada de residuos y la gestion del reciclaje.

Se trata de un modelo de vision por computador de proposito especifico, no de un modelo de lenguaje. La arquitectura es una CNN secuencial con tres bloques convolucionales (32, 64 y 128 filtros), capas de max pooling, una capa flatten, una capa densa de 128 neuronas y una capa de salida con activacion sigmoide para clasificacion binaria. Las imagenes de entrada tienen un tamano de 224 x 224 pixeles.

El modelo se entreno sobre el dataset publico "Waste Classification Data" de Kaggle durante 10 epocas con un batch size de 32, optimizador Adam y funcion de perdida binary crossentropy. Los pesos se guardan en formato H5. La relevancia actual del proyecto es limitada: se trata de un ejercicio academico o de aprendizaje con cero descargas y cero likes en el momento de la consulta, sin metricas de rendimiento publicadas ni licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN secuencial (TensorFlow/Keras): Conv2D 32, MaxPool, Conv2D 64, MaxPool, Conv2D 128, MaxPool, Flatten, Dense 128, salida sigmoide |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 224 x 224) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificacion de imagenes; etiquetas en ingles: Organic Waste, Recyclable Waste) |
| Licencia | no disponible |
| Formato de pesos | H5 (Keras) |

## Arquitectura y entrenamiento

La arquitectura es una CNN clasica de tres bloques convolucionales con 32, 64 y 128 filtros respectivamente, cada uno seguido de una capa de max pooling. Tras el ultimo bloque se aplica una capa flatten, una capa densa de 128 neuronas y una capa de salida con activacion sigmoide para clasificacion binaria. La entrada son imagenes de 224 x 224 pixeles.

El entrenamiento se realizo sobre el dataset "Waste Classification Data" de Kaggle, que contiene dos clases (Organic Waste y Recyclable Waste), con una division 80:20 entre entrenamiento y validacion. Se configuraron 10 epocas, batch size de 32, optimizador Adam, funcion de perdida binary crossentropy y metrica de evaluacion accuracy. No se documenta el numero de imagenes del dataset, el numero de parametros del modelo, ni si se aplicaron tecnicas de aumento de datos, regularizacion o transferencia de aprendizaje. No consta el uso de RLHF, DPO ni tecnicas equivalentes, algo esperable en un modelo de vision de este tipo.

## Capacidades

- Clasificacion binaria de imagenes de residuos en dos categorias: residuo organico y residuo reciclable.
- Procesamiento de imagenes de 224 x 224 pixeles.
- Salida mediante activacion sigmoide, interpretable como probabilidad de pertenencia a una de las dos clases.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision generativa.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingues (no es un modelo de lenguaje).
- No dispone de modo de razonamiento (thinking), audio ni otras modalidades.

## Casos de uso

- Clasificacion automatica en plantas de reciclaje: el modelo puede recibir imagenes de residuos captadas por camaras en una cinta transportadora y predecir si cada elemento es organico o reciclable, sirviendo como base para un sistema de separacion automatizada.
- Prototipado educativo de vision por computador: el proyecto sirve como ejemplo didactico de una CNN completa en TensorFlow/Keras, adecuado para cursos de deep learning y aprendizaje practico.
- Aplicaciones moviles de reciclaje: integrado en una app, el modelo podria clasificar fotos tomadas por el usuario para indicarle en que contenedor depositar el residuo, siempre que se valide su precision previamente.
- Clasificacion de residuos en entornos domesticos o de oficina: con una camara fija, el modelo podria etiquetar residuos generados en un punto de recogida para monitorizar volumenes de cada categoria.
- Analisis de datos de residuos: el modelo puede procesar lotes de imagenes para generar estadisticas sobre la proporcion de residuo organico frente a reciclable en un conjunto de muestras.
- Base para modelos mas avanzados: los pesos y el codigo sirven como punto de partida para experimentar con transferencia de aprendizaje o con datasets mas amplios de clasificacion de residuos.
- Automatizacion de tareas de etiquetado: el modelo podria asistir en el preetiquetado de imagenes de residuos para acelerar la creacion de datasets anotados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la metrica accuracy como metrica de evaluacion, pero no reporta ningun valor numerico de precision, recall, F1 ni matriz de confusion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al tratarse de una CNN pequena con tres bloques convolucionales y una capa densa de 128 neuronas, la huella de memoria es reducida, pero no se proporciona una cifra concreta.
- GPU recomendadas: no disponible. El modelo puede ejecutarse en CPU para inferencia puntual; para entrenamiento o inferencia por lotes se recomienda cualquier GPU consumer moderna, aunque no se documenta.
- Cabe en consumer GPU: si, por el tamano reducido de la arquitectura, aunque no se especifica un modelo concreto.
- Opciones de despliegue: TensorFlow/Keras (carga directa del archivo H5) y, mediante conversion, TensorFlow Serving o TFLite para despliegue en dispositivos. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- No se declara licencia, por lo que el uso comercial del modelo no esta autorizado de forma explicita y presenta incertidumbre legal.
- No se publican metricas de rendimiento (accuracy, precision, recall), por lo que no es posible evaluar su fiabilidad en produccion.
- El modelo se entreno durante solo 10 epocas sobre un dataset no cuantificado, lo que sugiere un posible subajuste o falta de generalizacion.
- Solo contempla dos clases (organico y reciclable), lo que limita su aplicacion a problemas de clasificacion binaria de residuos.
- No se documenta el preprocesado de imagenes ni si se aplico aumento de datos, lo que dificulta reproducir el entrenamiento.
- El proyecto tiene cero descargas y cero likes, sin evidencia de validacion por parte de la comunidad.
- Riesgo de sesgo derivado del dataset de origen: el modelo puede fallar ante imagenes con condiciones de iluminacion, fondo o angulo distintas a las del conjunto de entrenamiento.
- Riesgo de alucinacion en el sentido de clasificaciones erroneas confiadas: la salida sigmoide siempre asigna una probabilidad, sin mecanismo de rechazo ante entradas fuera de distribucion.
- No es un modelo de lenguaje, por lo que no debe esperarse soporte de texto, contexto largo ni capacidades conversacionales.

## Enlaces

- Hugging Face: https://huggingface.co/Kalaiyarasan98/waste_binary_classification
- Dataset de Kaggle: https://www.kaggle.com/datasets/techsash/waste-classification-data
