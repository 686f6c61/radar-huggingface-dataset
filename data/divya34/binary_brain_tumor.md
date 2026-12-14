# Divya34/binary_brain_tumor

## Resumen

`Divya34/binary_brain_tumor` es un clasificador binario de imagenes de resonancia magnetica (MRI) cerebral desarrollado por un estudiante de B.Tech en Inteligencia Artificial y Ciencia de Datos bajo el alias Divya34. El modelo distingue entre dos clases: presencia de tumor cerebral ("Yes") y ausencia ("No"). No se trata de un modelo de lenguaje ni de un modelo fundacional, sino de una red neuronal convolucional (CNN) sencilla entrenada desde cero con TensorFlow y Keras en Google Colab.

La arquitectura es una CNN secuencial de tres bloques convolucionales (32, 64 y 128 filtros) con max pooling intercalado, una capa densa de 128 neuronas y una salida sigmoide para clasificacion binaria. Las imagenes de entrada se redimensionan a 224 x 224 pixeles y se normalizan dividiendo entre 255. El entrenamiento se realizo durante solo 5 epocas con optimizador Adam, funcion de perdida de entropia cruzada binaria y un tamano de lote de 32.

El repositorio tiene un tamano de 0,1 GB y contiene el notebook `Task1.ipynb`, un archivo de pesos `BrainTumor.h5` y `requirements.txt`. El propio autor declara explicitamente que el proyecto tiene fines exclusivamente educativos y que sus predicciones no sustituyen un diagnostico medico profesional. No se han publicado resultados de benchmarks, metricas de validacion ni detalles sobre la composicion exacta del dataset empleado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN secuencial (3 capas Conv2D + MaxPooling + Dense) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224 x 224 x 3) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | no disponible |
| Formato de pesos | HDF5 (`.h5`) |

## Arquitectura y entrenamiento

La red es una CNN convolucional clasica de tipo VGG simplificado. La secuencia exacta segun la model card es: Conv2D de 32 filtros, MaxPooling, Conv2D de 64 filtros, MaxPooling, Conv2D de 128 filtros, MaxPooling, capa Flatten, capa Dense de 128 neuronas y capa de salida con activacion sigmoide. No se especifican el tamano de los kernels, el padding, la funcion de activacion de las capas intermedias (probablemente ReLU), ni si se empleo dropout o regularizacion adicional. Tampoco se indica el numero total de parametros.

El entrenamiento se realizo durante 5 epocas con optimizador Adam, perdida de entropia cruzada binaria y metrica de exactitud, con lotes de 32 imagenes de 224 x 224 pixeles normalizadas. El dataset consta de dos clases (con tumor y sin tumor) y, segun la descripcion, las imagenes se redimensionan y normalizan antes de alimentar la red. No se documenta el numero de imagenes de entrenamiento, validacion o test, ni si se aplico data augmentation, division estratificada o tecnicas de transferencia de aprendizaje. Tampoco se menciona RLHF, DPO ni ninguna innovacion tecnica adicional: se trata de un entrenamiento supervisado convencional desde cero.

## Capacidades

- Clasificacion binaria de imagenes MRI cerebrales en dos categorias: tumor y no tumor.
- Preprocesado de imagenes de entrada a 224 x 224 pixeles con normalizacion 1./255.
- Prediccion de una probabilidad mediante activacion sigmoide (interpretable como umbral ajustable).
- Entrenamiento y ejecucion reproducibles en Google Colab mediante el notebook incluido.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales mas alla de la clasificacion de imagenes MRI.

## Casos de uso

- Docencia y aprendizaje de vision por computador: el notebook `Task1.ipynb` sirve como ejemplo practico de pipeline completo (carga de datos, preprocesado, definicion de CNN, entrenamiento y prediccion) para estudiantes que se inician en TensorFlow y Keras.
- Prototipado rapido de clasificadores de imagenes medicas: el modelo puede reutilizarse como plantilla base para experimentar con otras tareas de clasificacion binaria de imagenes (por ejemplo, radiografias o ecografias) sustituyendo el dataset.
- Pruebas de concepto en entornos academicos: util para demostrar el flujo de trabajo de un proyecto de IA aplicada a salud en trabajos de fin de asignatura o practicas de laboratorio.
- Comparacion de arquitecturas CNN: al ser una red pequena y de entrenamiento rapido (5 epocas), permite contrastar resultados frente a alternativas como ResNet o EfficientNet en ejercicios comparativos.
- Generacion de material didactico sobre limitaciones de modelos medicos: su naturaleza simplificada lo hace util para ilustrar por que un modelo de 5 epocas sin validacion documentada no es apto para uso clinico.
- Experimentacion con umbrales de decision: la salida sigmoide permite explorar el ajuste del umbral de clasificacion y su efecto sobre sensibilidad y especificidad en ejercicios de evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye exactitud de entrenamiento, validacion ni test, ni matrices de confusion, ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB, dado el tamano reducido de la CNN (tres capas convolucionales y una densa de 128 neuronas) y entradas de 224 x 224.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100.
- Cabe holgadamente en GPU consumer: GTX 1650, RTX 3050, RTX 4090, etc. Tambien puede ejecutarse en CPU para inferencia puntual.
- Opciones de despliegue: TensorFlow/Keras con el archivo `BrainTumor.h5`; conversion a TensorFlow Lite o TensorFlow.js posible, aunque no documentada por el autor. No se proporcionan pesos en formato GGUF ni ONNX.
- Latencia y throughput estimados: no disponibles; por la escasa profundidad de la red se espera una latencia de milisegundos por imagen en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Divya34/binary_brain_tumor | no disponible | 224 x 224 x 3 | no disponible | no disponible | Hugging Face (repo 0,1 GB) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada, ni de metricas que permitan establecer una comparacion objetiva con otras CNN de clasificacion de tumores cerebrales.

## Limitaciones y advertencias

- El autor declara explicitamente que el proyecto es solo para fines educativos y que sus predicciones no sustituyen un diagnostico medico profesional.
- Entrenamiento de solo 5 epocas: insuficiente en la mayoria de escenarios para garantizar convergencia y generalizacion.
- No se documentan metricas de validacion ni de test, por lo que se desconoce la exactitud real y el riesgo de sobreajuste.
- No se especifica la composicion, procedencia ni tamano del dataset, lo que impide evaluar sesgos de muestreo (por ejemplo, desbalance de clases o sesgo demografico).
- No se indica licencia, por lo que el uso comercial queda sin autorizacion explicita y debe considerarse restringido por defecto.
- Riesgo de alucinacion en sentido estricto no aplica (no genera texto), pero si existe riesgo de falsos positivos y falsos negativos con consecuencias graves si se usa en contexto clinico.
- Modelo limitado a clasificacion binaria: no localiza el tumor, no estima su tipo ni su grado, y no distingue subtipos.
- No hay soporte documentado de cuantizacion, exportacion a otros formatos ni integracion con frameworks de serving como vLLM o TGI.
- No apto para produccion clinica ni para toma de decisiones medicas sin validacion externa, revision por especialistas y cumplimiento regulatorio.

## Enlaces

- Hugging Face: https://huggingface.co/Divya34/binary_brain_tumor
