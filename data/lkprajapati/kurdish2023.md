# LKPrajapati/kurdish2023

## Resumen

kurdish2023 es un modelo de clasificacion de imagenes desarrollado por LKPrajapati para el reconocimiento de lengua de signos kurda (Kurdish Sign Language, KuSL). Se trata de un fine-tuning de google/mobilenet_v2_1.0_224, una CNN ligera de la familia MobileNetV2 ampliamente utilizada en vision por computador, adaptada mediante transferencia de aprendizaje al dominio especifico de la lengua de signos.

El modelo resuelve un problema de nicho: la clasificacion automatica de senas kurda a partir de imagenes, un ambito con muy pocos recursos publicos. Su relevancia radica en la escasez de herramientas de vision por computador para lenguas minoritarias y en su tamano reducido (2,3 millones de parametros), que lo hace viable en dispositivos con recursos limitados.

No es un modelo de lenguaje: no genera texto ni mantiene conversaciones. Es un clasificador de imagenes de proposito especifico, entrenado sobre el dataset LKPrajapati/KuSL2023-Dataset, y su uso esta restringido por una licencia no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (CNN, inverted residual blocks) |
| Parametros totales | 2.301.538 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | kurdo (ku), segun etiqueta de la model card; sin datos de cobertura |
| Licencia | cc-by-nc-4.0 (no comercial) |
| Formato de pesos | safetensors |
| Entrada | imagenes de 224x224 px (resolucion base de MobileNetV2) |
| Tarea | image-classification |
| Dataset de entrenamiento | LKPrajapati/KuSL2023-Dataset |
| Metricas declaradas | accuracy, precision, recall, f1 |

## Arquitectura y entrenamiento

El modelo parte de google/mobilenet_v2_1.0_224, una red neuronal convolucional con bloques residuales invertidos y conexiones de tipo cuello de botella, disenada originalmente para clasificacion en ImageNet con un coste computacional bajo. Sobre esa base se aplico un proceso de fine-tuning supervisado para la tarea de reconocimiento de senas kurda, sustituyendo la cabeza de clasificacion por una adaptada al numero de clases del dataset KuSL2023.

La model card no proporciona informacion sobre el numero de imagenes de entrenamiento, la composicion del dataset, las tecnicas de aumento de datos aplicadas, el numero de epocas, la tasa de aprendizaje ni si se congelaron capas del backbone. Tampoco se documenta el uso de tecnicas como RLHF, DPO o destilacion (no aplicables a un clasificador de vision). Toda esta informacion se considera no disponible.

## Capacidades

- Clasificacion de imagenes de lengua de signos kurda en categorias discretas definidas por el dataset de entrenamiento.
- Extraccion de caracteristicas visuales mediante un backbone MobileNetV2 preentrenado en ImageNet y ajustado al dominio.
- Inferencia ligera compatible con la libreria transformers y con endpoints de Hugging Face (tag endpoints_compatible).
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no aplica; el modelo no procesa lenguaje natural, solo imagenes.
- No dispone de modo thinking, vision generativa, audio ni otras capacidades especiales.

## Casos de uso

- Reconocimiento de senas kurda en tiempo real: el modelo puede clasificar fotogramas de video capturados por una webcam y mapear cada sena a su clase correspondiente, gracias a su bajo coste computacional (2,3 M de parametros).
- Aplicaciones educativas de aprendizaje de KuSL: integrado en una app movil, puede evaluar si el usuario realiza correctamente una sena comparando la prediccion del modelo con la etiqueta esperada.
- Accesibilidad en entornos publicos: clasificacion de senas captadas por camaras para activar avisos o subtitulos en pantallas informativas.
- Investigacion en lenguas de signos minoritarias: sirve como baseline reproducible para comparar futuros modelos de KuSL, dado que parte de un backbone estandar y un dataset publico identificado.
- Prototipado rapido en vision por computador: por su tamano y formato safetensors, se puede cargar con transformers en pocas lineas y desplegar en CPU para pruebas de concepto.
- Despliegue en dispositivos de borde: su reducido numero de parametros permite ejecucion en Raspberry Pi o moviles mediante exportacion a ONNX o TFLite, aunque estos formatos no se distribuyen en el repo.
- Filtrado o etiquetado asistido de corpus de imagenes de senas kurda para construir datasets mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara el uso de las metricas accuracy, precision, recall y f1, pero no incluye sus valores numericos ni la particion de evaluacion empleada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32; el modelo ocupa aproximadamente 9 MB en pesos (2,3 M de parametros x 4 bytes).
- GPU recomendadas: cualquier GPU moderna es sobredimensionada; una NVIDIA T4, RTX 3060 o incluso una GTX 1650 son mas que suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: transformers (PyTorch), Hugging Face Inference Endpoints (tag endpoints_compatible), exportacion a ONNX Runtime o TensorFlow Lite para movil y borde (no se distribuyen artefactos preexportados).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera latencia de milisegundos por imagen en GPU y decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de clasificacion de lengua de signos kurda en la documentacion proporcionada. Como referencia estructural, se compara con el backbone del que deriva:

| Modelo | Parametros | Tarea | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kurdish2023 | 2.301.538 | Clasificacion KuSL | Imagen 224x224 | cc-by-nc-4.0 | Hugging Face |
| google/mobilenet_v2_1.0_224 | ~3,5 M (cabeza ImageNet incluida) | Clasificacion ImageNet (1000 clases) | Imagen 224x224 | Apache 2.0 (segun modelo original) | Hugging Face / TF Hub |
| Alternativas especificas de KuSL | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia cc-by-nc-4.0: prohibido el uso comercial sin autorizacion expresa del autor.
- El modelo solo reconoce las clases presentes en LKPrajapati/KuSL2023-Dataset; cualquier sena fuera de ese vocabulario se clasificara erroneamente entre las clases conocidas (no hay clase de rechazo documentada).
- Riesgo elevado de sobreajuste y de baja generalizacion: se desconoce el tamano del dataset y no se documentan tecnicas de aumento ni validacion cruzada.
- Sensibilidad a condiciones de captura: iluminacion, angulo de camara, fondo y variabilidad entre signantes pueden degradar la precision; no se documenta robustez frente a estos factores.
- Sesgos demograficos potencialmente no medidos: al desconocerse la composicion del dataset, no se puede evaluar el sesgo por edad, genero, tono de piel o region.
- Ambito linguistico restringido: aunque la etiqueta de idioma es ku, el modelo no procesa texto ni lenguaje natural; la cobertura dialectal del kurdo en las senas no esta documentada.
- Sin datos de benchmarks publicados: no es posible verificar las metricas declaradas (accuracy, precision, recall, f1) ni comparar con alternativas.
- No apto para produccion critica sin una evaluacion propia sobre datos del dominio objetivo.
- El repositorio tiene un tamano de 0.0 GB y muy pocas descargas (63) y likes (1), lo que sugiere escasa validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LKPrajapati/kurdish2023
- Dataset de entrenamiento: https://huggingface.co/datasets/LKPrajapati/KuSL2023-Dataset
- Modelo base: https://huggingface.co/google/mobilenet_v2_1.0_224
- Paper de MobileNetV2 (Sandler et al., 2018): https://arxiv.org/abs/1801.04381
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos especificos del modelo.
