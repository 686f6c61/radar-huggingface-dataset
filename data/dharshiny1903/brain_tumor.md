# Dharshiny1903/brain_tumor

## Resumen

Brain Tumor es un clasificador binario de imagenes de resonancia magnetica (MRI) cerebral desarrollado por el usuario Dharshiny1903 y publicado en Hugging Face. Se trata de una red neuronal convolucional (CNN) construida con TensorFlow y Keras que distingue entre dos clases: presencia de tumor ("Yes") y ausencia de tumor ("No"). El modelo se entrenó durante 5 epocas con el optimizador Adam y funcion de perdida de entropia cruzada binaria sobre imagenes de 224 × 224 pixeles.

No se trata de un modelo de lenguaje ni de un modelo fundacional: es un artefacto de vision por computador de proposito educativo, con un repositorio de 0,1 GB que contiene principalmente el fichero de pesos en formato H5 (`BrainTumor.h5`). La model card lo declara explicitamente como proyecto academico y de investigacion, sin intencion de uso clinico.

Su relevancia es limitada fuera del ambito docente. No dispone de licencia declarada, no tiene pipeline asignado, no cuenta con descargas ni likes, y su arquitectura es una CNN secuencial convencional sin mecanismos de atencion ni innovaciones tecnicas destacables. Resulta util como ejemplo de referencia para quienes se inician en clasificacion de imagenes medicas con Keras, pero no como componente de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN secuencial (TensorFlow/Keras) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | no disponible |
| Formato de pesos | H5 (`BrainTumor.h5`) |

## Arquitectura y entrenamiento

La red es una CNN secuencial con tres bloques convolucionales: el primero con 32 filtros, el segundo con 64 y el tercero con 128, cada uno seguido de una capa de max pooling. Tras el aplanado (flatten), incorpora una capa densa de 128 neuronas con activacion ReLU y una capa de salida con activacion sigmoide para la clasificacion binaria. La entrada son imagenes RGB o en escala de grises redimensionadas a 224 × 224 pixeles, con un tamano de lote de 32.

El entrenamiento se realizo durante 5 epocas con el optimizador Adam y perdida de entropia cruzada binaria, dividiendo el conjunto de entrenamiento en un 80 % para ajuste y un 20 % para validacion. No se documenta el numero de imagenes del dataset, su procedencia, la composicion demografica ni si se aplicaron tecnicas de aumento de datos. Tampoco se menciona el uso de RLHF, DPO ni ningun otro metodo de alineacion, algo esperable en un modelo de vision de este tipo. La model card no reporta ninguna innovacion arquitectonica: se trata de un diseno convolucional clasico sin decodificacion especulativa, atencion lineal ni mecanismos hibridos.

## Capacidades

- Clasificacion binaria de imagenes MRI cerebrales en dos categorias: tumor presente o ausente.
- Procesamiento de imagenes de 224 × 224 pixeles.
- Prediccion puntual sobre imagenes individuales mediante el modelo guardado en H5.
- Ejecucion en Google Colab o Jupyter Notebook a traves del notebook `Brain_Tumor_Binary.ipynb`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo de razonamiento (thinking mode), vision generativa, audio ni otras capacidades multimodales.
- No genera texto, codigo ni matematicas: su unica salida es una probabilidad sigmoide de pertenencia a la clase "Yes".

## Casos de uso

- Docencia en vision por computador: el notebook y el modelo sirven como ejemplo completo de un pipeline de clasificacion binaria con Keras, desde la carga de datos hasta el guardado en H5, adecuado para cursos introductorios de deep learning.
- Prototipado rapido de clasificadores de imagenes medicas: sirve como plantilla base que un investigador puede reentrenar con su propio dataset para tareas binarias similares (por ejemplo, deteccion de neumonia en radiografias), sustituyendo las rutas de datos del notebook.
- Experimentacion con aumento de datos y ajuste de hiperparametros: al ser una red pequena y de solo 5 epocas, permite iterar rapidamente en Colab para comparar optimizadores, funciones de perdida o tecnicas de regularizacion.
- Demostracion de despliegue basico: el fichero H5 puede cargarse con `tf.keras.models.load_model` en un script de inferencia o en una API minima con Flask/FastAPI para mostrar como servir un modelo de vision.
- Benchmark educativo de referencia: util para comparar el rendimiento de arquitecturas mas modernas (ResNet, EfficientNet, ViT) frente a una CNN secuencial simple sobre el mismo conjunto de datos.
- Analisis de limitaciones de datasets medicos pequenos: el modelo ejemplifica los riesgos de entrenar con pocas epocas y sin validacion robusta, lo que lo convierte en un caso de estudio sobre sobreajuste y sesgo en imagenes clinicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta exactitud, precision, recall, F1-score ni matriz de confusion. Las "mejoras futuras" listadas por el autor incluyen precisamente la evaluacion con precision, recall y F1-score, lo que confirma que estas metricas no se calcularon.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB. La red tiene tres capas convolucionales y una densa de 128 neuronas; el modelo completo en H5 ocupa una fraccion del repositorio de 0,1 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente. Una NVIDIA GTX 1650, RTX 3050, RTX 4060 o superior ejecuta la inferencia sin problemas. Tambien funciona en CPU.
- Cabe en cualquier GPU consumer, e incluso en entornos sin GPU (CPU o Google Colab gratuito).
- Opciones de despliegue: TensorFlow Serving, una API propia con Flask o FastAPI, o inferencia directa en Python con `tensorflow.keras`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles. Al tratarse de una CNN pequena, la latencia por imagen en GPU consumer seria del orden de milisegundos, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Brain Tumor (Dharshiny1903) | CNN secuencial Keras | no disponible | 224 × 224 | no disponible | Hugging Face (0 descargas) |
| ResNet-50 (torchvision) | CNN residual | ~25,6 M | 224 × 224 | BSD-3-Clause | PyTorch Hub, torchvision |
| EfficientNet-B0 (torchvision) | CNN con compound scaling | ~5,3 M | 224 × 224 | BSD-3-Clause | PyTorch Hub, torchvision |
| ViT-Base/16 (google/vit-base-patch16-224) | Transformer de vision | ~86 M | 224 × 224 | Apache 2.0 | Hugging Face |

Las alternativas citadas son modelos genericos de vision preentrenados en ImageNet, no especificos de MRI cerebral; se incluyen como referencia de arquitecturas comparables en tamano de entrada. Cualquiera de ellas, reentrenada con fine-tuning sobre el mismo dataset, superaria previsiblemente a esta CNN secuencial de 5 epocas, aunque no hay datos publicados que permitan confirmarlo numericamente.

## Limitaciones y advertencias

- Uso exclusivamente educativo y de investigacion: la propia model card declara que no esta destinado a diagnostico medico ni a toma de decisiones clinicas.
- Ausencia de licencia: sin licencia explicita no se concede permiso de uso comercial ni de redistribucion; el uso en produccion queda legalmente indeterminado.
- Entrenamiento muy corto (5 epocas) y sin metricas reportadas: alta probabilidad de sobreajuste o de rendimiento insuficiente, imposible de evaluar sin datos.
- Dataset no documentado: se desconoce el numero de imagenes, su procedencia, la distribucion de clases ni la demografia de los pacientes, lo que impide evaluar sesgos.
- Riesgo de alucinacion en sentido amplio: el clasificador puede producir falsos negativos (no detectar un tumor real) o falsos positivos con alta confianza, sin calibracion documentada.
- Sin soporte multilingue ni de texto: no aplica a tareas de NLP.
- Sin pipeline asignado en Hugging Face: no se puede invocar mediante la Inference API estandar sin configuracion manual.
- Formato H5 obsoleto frente a SavedModel o Keras nativo: puede requerir versiones concretas de TensorFlow para cargarse correctamente.
- Cero descargas y cero likes: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dharshiny1903/brain_tumor
- No se han encontrado en la informacion disponible papers, blogs, repositorios adicionales ni demos asociados al modelo.
