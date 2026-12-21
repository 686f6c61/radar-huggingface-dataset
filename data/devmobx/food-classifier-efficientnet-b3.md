# devmobx/food-classifier-efficientnet-b3

## Resumen

Food Classifier — EfficientNet-B3 es un modelo de clasificacion de imagenes desarrollado por el usuario devmobx que fine-tunea la arquitectura EfficientNet-B3 (partiendo de los pesos preentrenados `timm/efficientnet_b3.ra2_in1k` sobre ImageNet) para clasificar fotografias de comida en 101 categorias del dataset Food-101. El entrenamiento se realizo con la libreria fastai 2.7.17 sobre PyTorch 2.4.1 en una unica sesion de Google Colab con GPU T4, con un coste aproximado de 4 horas.

El modelo resuelve una tarea acotada de vision por computador: dado un recorte de imagen de 192 x 192 pixeles, devuelve una distribucion softmax sobre 101 clases de platos (desde `apple_pie` hasta `waffles`). Se distribuye en formato fastai (`.pkl`) y ONNX, lo que permite inferencia tanto en Python con fastai como en runtimes ONNX ligeros.

Es relevante como ejemplo reproducible de fine-tuning de bajo coste: alcanza un 77,78 % de accuracy top-1 en validacion, lo que lo situa unos 15 puntos porcentuales por debajo del estado del arte en Food-101 (~93 %), una brecha que el propio autor atribuye a usar un modelo mas pequeno, sin aumento de datos agresivo y con un calendario de entrenamiento corto. Su interes practico es mas didactico y de prototipado que de produccion a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B3 (`timm/efficientnet_b3.ra2_in1k`) |
| Parametros totales | no disponible (EfficientNet-B3 estandar: ~12,2 M, dato no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 192 x 192) |
| Tipos de cuantizacion | no disponible (se distribuye en fastai `.pkl` y ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (las etiquetas de clase estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | fastai `.pkl` y ONNX (`food_classifier.onnx`) |

## Arquitectura y entrenamiento

El modelo es una red convolucional EfficientNet-B3, una arquitectura de la familia EfficientNet que escala de forma compuesta profundidad, anchura y resolucion mediante bloques MBConv con atencion squeeze-and-excitation. Se parte de los pesos `timm/efficientnet_b3.ra2_in1k` preentrenados en ImageNet y se sustituye la cabeza por una capa de 101 clases con softmax. La entrada se redimensiona a 192 x 192 mediante `Resize(192, method=ResizeMethod.Squish)` y se normaliza con las estadisticas de ImageNet (media `[0.485, 0.456, 0.406]`, desviacion `[0.229, 0.224, 0.225]`).

El entrenamiento se realizo con `vision_learner` de fastai y `fine_tune(20)`: primero una epoca con la cabeza congelada y despues 20 epocas con toda la red descongelada usando learning rates discriminativos. Se uso el split oficial de Food-101 (75.750 imagenes de entrenamiento) con una division interna aleatoria 80/20 (semilla 42) para validacion, dejando el conjunto de test oficial (25.250 imagenes) completamente reservado. El mejor checkpoint se guardo en la epoca 19 con un error rate de validacion del 22,22 % (accuracy 77,78 %). No se documenta uso de tecnicas como RLHF, DPO ni aumento de datos avanzado; el autor describe el entrenamiento como un ejercicio de aprendizaje en una sola sesion de Colab.

## Capacidades

- Clasificacion de imagenes de comida en 101 categorias concretas (platos, postres, bebidas y aperitivos del dataset Food-101).
- Salida de probabilidades por clase (softmax de 101 dimensiones), lo que permite extraer el top-k de predicciones y umbralizar la confianza.
- Inferencia en dos formatos: fastai (`.pkl`) y ONNX, lo que facilita integracion en distintos entornos.
- Entrada de imagen fija de 192 x 192 pixeles con redimensionado tipo squish.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es un clasificador puro de vision.
- Capacidades multilingues: no aplica; las etiquetas de clase estan en ingles.
- No dispone de modo thinking, vision generativa, audio ni otras modalidades.

## Casos de uso

- Clasificacion automatica de fotos en aplicaciones de recetas o dietas: el modelo etiqueta una foto de un plato en una de las 101 categorias, permitiendo sugerir recetas, informacion nutricional o filtros por tipo de comida en una app movil o web.
- Moderacion y organizacion de contenido en plataformas gastronomicas: dado un flujo de imagenes subidas por usuarios, el modelo asigna una categoria para indexar, buscar y recomendar contenido sin intervencion manual.
- Prototipado rapido de pipelines de vision: al estar disponible en ONNX, se puede integrar en un servicio de inferencia ligero (por ejemplo, con ONNX Runtime) para validar la viabilidad de una funcionalidad de reconocimiento de comida antes de invertir en un modelo mayor.
- Etiquetado asistido de datasets: el modelo puede pre-anotar imagenes de comida con su categoria top-1 y top-5, acelerando la creacion de conjuntos de datos propios que luego se revisan manualmente.
- Control de calidad en cocinas industriales o cadenas de restaurantes: clasificar fotos de platos preparados para verificar que el plato servido corresponde a la categoria esperada en auditorias visuales.
- Educacion y demos de fine-tuning: sirve como referencia reproducible para ensenar a estudiantes como fine-tunear EfficientNet-B3 con fastai en un entorno gratuito (Colab T4) y comparar curvas de entrenamiento.
- Analisis de menus y catalogos fotograficos: procesar lotes de imagenes de un catalogo de restaurante para agrupar platos por categoria y detectar imagenes mal etiquetadas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy top-1 (validacion) | 77,78 % |
| Error rate top-1 (validacion) | 22,22 % |
| Estado del arte en Food-101 | ~93 % |
| Brecha frente al estado del arte | ~15 puntos porcentuales |

No se han publicado resultados de benchmarks adicionales (por ejemplo, en el conjunto de test oficial) en la informacion disponible. Las cifras anteriores corresponden al mejor checkpoint en el split de validacion interno (20 % del conjunto de entrenamiento oficial).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de EfficientNet-B3 (~12 M de parametros) y una entrada de 192 x 192, la inferencia cabe holgadamente en GPUs consumer con 4-8 GB de VRAM.
- GPU recomendadas: el entrenamiento se realizo en una GPU T4 de Google Colab (~11 minutos por epoca, ~4 horas en total). Para inferencia son suficientes GPUs consumer como RTX 3060, RTX 4070 o superiores; tambien es viable en CPU con ONNX Runtime para cargas moderadas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna; el modelo es pequeno y la resolucion de entrada es baja (192 x 192).
- Opciones de despliegue: fastai (`load_learner`), ONNX Runtime, y potencialmente exportacion a otros runtimes compatibles con ONNX. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de vision).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El unico dato de tiempo es el entrenamiento (~11 min/epoca en T4).

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Accuracy Food-101 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| devmobx/food-classifier-efficientnet-b3 | ~12,2 M (EfficientNet-B3, no confirmado en card) | 192 x 192 | 77,78 % (validacion) | Apache 2.0 | Hugging Face (fastai + ONNX) |
| EfficientNet-B3 preentrenado en ImageNet (`timm/efficientnet_b3.ra2_in1k`) | ~12,2 M | 300 x 300 tipico | no aplica (no entrenado en Food-101) | Apache 2.0 (segun timm) | timm / Hugging Face |
| Estado del arte en Food-101 (~93 %) | no disponible | no disponible | ~93 % | no disponible | no disponible |

No se dispone de datos detallados de modelos comparables concretos (por ejemplo, otros clasificadores de Food-101 publicados en Hugging Face) en la informacion proporcionada.

## Limitaciones y advertencias

- Distribucion de entrada: el modelo se entreno con la distribucion de Food-101; el rendimiento se degrada fuera de esa distribucion (fotos de comida con iluminacion, angulos o estilos muy distintos a los del dataset).
- Brecha de rendimiento: 77,78 % de accuracy frente al ~93 % del estado del arte; no es adecuado para aplicaciones donde se exija alta precision sin revision humana.
- Etiquetas ruidosas: Food-101 incluye intencionadamente algunas imagenes mal etiquetadas en entrenamiento, lo que introduce ruido en el aprendizaje.
- Clases cerradas: solo reconoce las 101 categorias de Food-101; cualquier plato fuera de esa lista se forzara a una de las clases existentes, con riesgo de predicciones erroneas de alta confianza.
- Contexto y formato: la entrada debe redimensionarse a 192 x 192 con metodo squish, lo que puede distorsionar la relacion de aspecto de imagenes no cuadradas.
- Idiomas: las etiquetas estan en ingles; no hay soporte multilingue documentado.
- Licencia: Apache 2.0, permisiva para uso comercial, pero conviene verificar las condiciones del dataset Food-101 y de los pesos base de timm/ImageNet antes de un despliegue comercial.
- Caveat de produccion: el autor lo describe como un ejercicio de aprendizaje; no hay evidencia de evaluacion en el conjunto de test oficial ni de pruebas de robustez, calibracion o sesgo.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse sobre Food-101, hereda los sesgos de representacion del dataset (predominio de cocina occidental y estadounidense).

## Enlaces

- Hugging Face: https://huggingface.co/devmobx/food-classifier-efficientnet-b3
- Dataset Food-101: https://data.vision.ee.ethz.ch/cvl/datasets_extra/food-101/
- Modelo base en timm: `timm/efficientnet_b3.ra2_in1k` (referenciado en la model card; no se proporciona URL directa)
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
