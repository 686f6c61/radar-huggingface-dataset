# Dharshiny1903/Landscape_Multiclass_Classifier

## Resumen

Landscape_Multiclass_Classifier es un modelo de clasificacion de imagenes basado en una red neuronal convolucional (CNN) desarrollado por el usuario Dharshiny1903. El modelo se entrenó con TensorFlow y Keras para clasificar escenas naturales en tres categorias: Buildings, Mountain y Sea, a partir de imagenes de 224 x 224 pixeles. Se trata de un proyecto educativo y de investigacion, segun indica el propio autor en la model card.

El modelo tiene una arquitectura CNN sencilla con tres capas convolucionales (32, 64 y 128 filtros), capas de max pooling intercaladas, una capa densa de 128 neuronas con activacion ReLU y una capa de salida de 3 neuronas con activacion Softmax. Se entrenó durante 5 epocas con optimizador Adam y funcion de perdida de entropia cruzada categorica, usando un split del 80 % para entrenamiento y 20 % para validacion.

Su relevancia es limitada fuera del ambito educativo: no es un modelo de lenguajes ni un modelo fundacional, sino un clasificador de imagenes de proposito especifico con un dominio muy restringido (tres clases de paisajes). El repositorio ocupa aproximadamente 0,1 GB y el formato de pesos es H5 (Keras).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (red neuronal convolucional) con 3 capas convolucionales + max pooling + capa densa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | no disponible |
| Formato de pesos | H5 (Keras), archivo `IntelData.h5` |

## Arquitectura y entrenamiento

La arquitectura es una CNN clasica de tres bloques convolucionales. Cada bloque consta de una capa convolucional (32, 64 y 128 filtros respectivamente) seguida de una capa de max pooling. Tras los bloques convolucionales se aplica una capa Flatten, una capa densa de 128 neuronas con activacion ReLU y una capa de salida de 3 neuronas con activacion Softmax para la clasificacion multiclase.

El entrenamiento se realizo con TensorFlow y Keras sobre un dataset de imagenes de escenas naturales organizado en carpetas por clase (Buildings, Mountain, Sea). Se emplearon imagenes de 224 x 224 pixeles, batch size de 32, 5 epocas, optimizador Adam y funcion de perdida de entropia cruzada categorica. El dataset se dividio en un 80 % para entrenamiento y un 20 % para validacion. No se documenta el numero total de imagenes, la composicion exacta del dataset ni si se aplicaron tecnicas de aumento de datos, regularizacion o ajuste fino.

## Capacidades

- Clasificacion de imagenes de escenas naturales en tres clases: Buildings, Mountain y Sea.
- Procesamiento de imagenes de entrada de 224 x 224 pixeles.
- Inferencia de una sola etiqueta (clasificacion multiclase con Softmax).
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo de razonamiento (thinking), vision generativa, audio ni otras modalidades.

## Casos de uso

- Clasificacion de fotografias de paisajes en aplicaciones educativas: el modelo puede etiquetar imagenes de entrada como Buildings, Mountain o Sea, lo que resulta adecuado para demostraciones de aprendizaje profundo en cursos y talleres.
- Prototipado rapido de pipelines de vision por computador: sirve como punto de partida para validar un flujo de carga de imagenes, preprocesado a 224 x 224 y prediccion con Keras antes de escalar a un modelo mayor.
- Etiquetado asistido de pequenos conjuntos de imagenes de escenas naturales: puede usarse para preclasificar imagenes y reducir el trabajo manual en conjuntos de datos reducidos de tres clases.
- Filtrado basico de imagenes en aplicaciones de galeria: permite separar imagenes de montana, mar y edificios en un album o repositorio fotografico sencillo.
- Experimentacion academica con arquitecturas CNN: el codigo y el modelo sirven para estudiar el efecto de la profundidad, el numero de filtros y las epocas en un problema de clasificacion multiclase.
- Base para transfer learning en dominios similares: al estar en formato H5 de Keras, las capas convolucionales pueden reutilizarse como extractor de caracteristicas en tareas de clasificacion de escenas mas especificas.
- Demostraciones en Google Colab: el flujo de entrenamiento e inferencia esta documentado para ejecutarse en Colab con Google Drive, lo que facilita su uso en entornos docentes sin infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de exactitud, precision, recall ni F1-score, y senala explicitamente la evaluacion con estas metricas como una mejora futura.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Por el tamano del repositorio (0,1 GB) y la arquitectura CNN sencilla, la inferencia cabe holgadamente en cualquier GPU consumer, aunque no se proporcionan cifras exactas.
- GPU recomendadas: no disponible. Al ser un modelo pequeno de vision, puede ejecutarse en CPU y en GPU consumer como RTX 3060, RTX 4090 o superiores; no requiere GPU de datacenter como A100 o H100.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos unos pocos GB de VRAM; no se especifica el minimo.
- Opciones de despliegue: TensorFlow/Keras (carga directa del archivo H5), Google Colab o Jupyter Notebook. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Landscape_Multiclass_Classifier | CNN (TensorFlow/Keras) | 3 (Buildings, Mountain, Sea) | Imagen 224 x 224 | no disponible | Hugging Face (repo publico) |
| ResNet-50 (ImageNet) | CNN | 1000 | Imagen 224 x 224 | Licencia del proyecto original | Ampliamente disponible |
| MobileNetV2 | CNN ligera | 1000 | Imagen 224 x 224 | Apache 2.0 (segun version) | Ampliamente disponible |
| EfficientNet-B0 | CNN | 1000 | Imagen 224 x 224 | Apache 2.0 (segun version) | Ampliamente disponible |

Los modelos comparables son clasificadores de imagenes genericos preentrenados en ImageNet, con muchas mas clases y amplio soporte de la comunidad. Landscape_Multiclass_Classifier es un modelo especifico de tres clases entrenado desde cero, sin metricas publicadas y sin licencia declarada, por lo que su uso en produccion frente a alternativas preentrenadas no esta justificado por los datos disponibles.

## Limitaciones y advertencias

- El modelo solo distingue tres clases (Buildings, Mountain, Sea); cualquier imagen fuera de esas categorias se clasificara erroneamente en una de ellas.
- No se publican metricas de rendimiento (exactitud, precision, recall, F1), por lo que no es posible evaluar su calidad objetiva.
- Entrenado durante solo 5 epocas, lo que sugiere un ajuste limitado y probablemente una precision baja en comparacion con modelos preentrenados.
- No se documenta el tamano ni la composicion del dataset de entrenamiento, lo que impide evaluar sesgos o cobertura.
- La licencia no esta disponible; no se puede asumir uso comercial sin consultar al autor.
- El autor indica que el proyecto es solo para fines educativos y de investigacion.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si existe riesgo de clasificaciones erroneas en imagenes ambiguas o fuera de dominio.
- No hay soporte documentado para despliegue en produccion (servidores de inferencia, cuantizacion, optimizacion).
- El formato H5 de Keras es menos portable que formatos como ONNX o SavedModel para integracion en otros ecosistemas.

## Enlaces

- Hugging Face: https://huggingface.co/Dharshiny1903/Landscape_Multiclass_Classifier
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
