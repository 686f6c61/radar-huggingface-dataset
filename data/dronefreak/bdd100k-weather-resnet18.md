# dronefreak/bdd100k-weather-resnet18

## Resumen

`dronefreak/bdd100k-weather-resnet18` es un clasificador de imagenes basado en ResNet-18, afinado sobre el dataset BDD100K Weather Classification para predecir la condicion meteorologica de una escena de conduccion en siete clases: clear, partly cloudy, overcast, rainy, snowy, foggy y unknown. Lo desarrolla el usuario dronefreak como parte del proyecto BDD100K-Toolkit, un conjunto de herramientas para preparar BDD100K, entrenar modelos sobre el y evaluarlos con las mismas metricas y particiones.

El modelo parte de los pesos preentrenados `timm/resnet18.a1_in1k` y se distribuye en formato safetensors con 11.189.703 parametros (11,2 M), un tamano de repositorio de 0,1 GB y licencia Apache 2.0. Se integra de forma nativa con la libreria `timm` mediante `timm.create_model("hf-hub:...")`, lo que permite cargarlo con una sola linea y obtener la configuracion de preprocesado (tamano de entrada, media, desviacion tipica y nombres de etiquetas) directamente desde el `config.json` del repositorio.

Su relevancia es practica: la clasificacion meteorologica por imagen es un componente habitual en pipelines de conduccion autonoma y vision para vehiculos, donde las condiciones de iluminacion y climatologia condicionan la decision de otros modulos (deteccion, planificacion, activacion de sistemas de asistencia). El modelo es pequeno, rapido y facil de desplegar en hardware modesto, aunque con un rendimiento desigual por clase que conviene tener en cuenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (red neuronal convolucional con conexiones residuales) |
| Parametros totales | 11.189.703 (11,2 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF u ONNX) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pesos principales) y `best.pt` (checkpoint de entrenamiento con pesos EMA y metadatos) |

## Arquitectura y entrenamiento

La arquitectura es una ResNet-18 clasica, compuesta por un tronco convolucional con bloques residuales y una cabeza de clasificacion lineal adaptada a siete clases de salida. El modelo base es `timm/resnet18.a1_in1k`, preentrenado en ImageNet-1k, sobre el que se realiza un ajuste fino supervisado con el dataset BDD100K Weather Classification.

El dataset de entrenamiento deriva del campo `attributes.weather` de BDD100K, una tarea no oficial que sigue el dataset de Kaggle del mismo nombre. La evaluacion se realiza sobre la particion `test` de 10.000 imagenes. La model card no detalla el numero de tokens ni la composicion exacta del conjunto de entrenamiento, ni si se aplicaron tecnicas de aumento de datos o regularizacion mas alla del ajuste fino estandar. El checkpoint `best.pt` conserva pesos EMA y metadatos de entrenamiento, lo que sugiere el uso de media movil exponencial de pesos durante el entrenamiento.

## Capacidades

- Clasificacion de imagenes en siete clases meteorologicas: clear, partly cloudy, overcast, rainy, snowy, foggy y unknown.
- Prediccion de probabilidades por clase mediante softmax, con acceso a la etiqueta ganadora y su confianza.
- Integracion directa con `timm` y `torchvision` para preprocesado estandarizado (redimensionado, normalizacion con media y desviacion tipica configuradas).
- Inferencia sobre imagenes RGB individuales o lotes, adecuada para pipelines de vision por computador.
- Capacidad de servir como modulo auxiliar en sistemas de conduccion autonoma para condicionar el comportamiento de otros componentes.
- Soporte de carga desde Hugging Face Hub mediante `hf-hub:dronefreak/bdd100k-weather-resnet18`.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni procesamiento de audio.

## Casos de uso

- Clasificacion meteorologica en tiempo real para vehiculos autonomos: el modelo procesa cada fotograma de camara y etiqueta la condicion climatica, permitiendo que el sistema de planificacion ajuste la velocidad o active modos de conduccion conservadores en lluvia o nieve.
- Preprocesado de datasets de conduccion: se puede usar para etiquetar automaticamente grandes colecciones de imagenes de carretera por condicion meteorologica, filtrando o estratificando datos antes de entrenar otros modelos de deteccion o segmentacion.
- Sistemas de asistencia a la conduccion (ADAS): integrado en el pipeline de percepcion, informa a los modulos de control sobre visibilidad reducida o calzada deslizante, activando alertas al conductor o ajustando los sistemas de frenado.
- Monitorizacion de flotas y logistica: clasificacion de imagenes de camaras de vehiculos para analizar las condiciones meteorologicas encontradas en rutas y correlacionarlas con incidencias o retrasos.
- Investigacion en vision por computador: modelo de referencia ligero para experimentos de clasificacion de escenas de conduccion, con metricas reproducibles sobre una particion de test fija.
- Despliegue en dispositivos de borde: con 11,2 M de parametros y un repositorio de 0,1 GB, es viable en GPUs de consumo, sistemas embebidos con aceleracion y CPUs, lo que facilita su uso en vehiculos o unidades de computo limitadas.
- Filtrado de contenido en plataformas de video o imagen: clasificacion de escenas de trafico por clima para organizar o moderar contenido audiovisual.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre la particion `test` (10.000 imagenes) del dataset BDD100K Weather Classification. No verificados de forma independiente.

| Metrica | Valor |
|---|---|
| Top-1 accuracy | 82,19 % |
| Top-5 accuracy | 99,85 % |
| Macro F1 | 64,30 % |
| Balanced accuracy | 62,97 % |
| Macro precision | 66,08 % |
| Macro recall | 62,97 % |

Rendimiento por clase:

| Clase | Precision | Recall | F1 | Imagenes de test |
|---|---|---|---|---|
| clear | 89,68 % | 92,93 % | 91,27 % | 5346 |
| foggy | 0,00 % | 0,00 % | 0,00 % | 13 |
| overcast | 67,44 % | 67,72 % | 67,58 % | 1239 |
| partly cloudy | 68,19 % | 62,74 % | 65,35 % | 738 |
| rainy | 83,90 % | 67,07 % | 74,55 % | 738 |
| snowy | 83,33 % | 73,47 % | 78,09 % | 769 |
| unknown | 70,06 % | 76,84 % | 73,29 % | 1157 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32, dado el tamano de 11,2 M de parametros y una entrada de imagen estandar de ResNet (224x224). En FP16 o cuantizacion INT8 el consumo es aun menor.
- GPU recomendadas: cualquier GPU moderna sirve; para produccion con alto throughput, una NVIDIA T4, L4, A10 o A100. Para desarrollo y pruebas, una RTX 3060, RTX 4060 o superior es mas que suficiente.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo con al menos 2 GB de VRAM, e incluso en CPU con latencia aceptable para aplicaciones no criticas.
- Opciones de despliegue: `timm` con PyTorch (recomendado), exportacion a ONNX Runtime o TensorRT para inferencia optimizada, TorchScript y despliegue en servicios tipo Triton Inference Server. No se documentan variantes GGUF ni soporte nativo en Ollama o llama.cpp, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera una latencia de milisegundos por imagen en GPU y de decenas de milisegundos en CPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

El autor publica un model zoo con otros clasificadores entrenados sobre la misma particion de test. La siguiente tabla compara el modelo con las alternativas mejor posicionadas:

| Modelo | Top-1 | Macro F1 | Balanced accuracy | Macro precision |
|---|---|---|---|---|
| TinyViT-21M | 83,90 % | 68,65 % | 67,15 % | 74,81 % |
| EfficientViT-B3 | 83,51 % | 68,17 % | 66,34 % | 81,75 % |
| EfficientViT-B2 | 83,46 % | 66,07 % | 65,04 % | 67,54 % |
| EfficientFormerV2-L | 83,27 % | 65,93 % | 65,03 % | 67,12 % |
| RepViT-M1.5 | 83,19 % | 67,78 % | 65,71 % | 81,56 % |
| EfficientViT-L1 | 83,13 % | 65,70 % | 65,11 % | 66,46 % |
| RepViT-M2.3 | 83,02 % | 65,46 % | 64,33 % | 67,02 % |
| ConvNeXt-Atto | 83,00 % | 67,44 % | 65,25 % | 81,38 % |
| EfficientFormerV2-S2 | 82,90 % | 65,50 % | 64,68 % | 66,98 % |
| EfficientViT-B0 | 82,79 % | 65,10 % | 63,62 % | 67,11 % |
| EfficientViT-B1 | 82,67 % | 64,95 % | 63,50 % | 66,98 % |

El modelo evaluado (ResNet-18) obtiene 82,19 % de Top-1 y 64,30 % de Macro F1, por debajo de las alternativas listadas en el model zoo. TinyViT-21M y EfficientViT-B3 son las opciones con mejor rendimiento global. No se dispone de informacion sobre parametros, contexto ni licencia de estos modelos comparables en la informacion proporcionada, salvo que comparten la misma tarea y particion de evaluacion.

## Limitaciones y advertencias

- La clase `foggy` no se clasifica correctamente en ninguna de las 13 imagenes de test (precision, recall y F1 del 0 %); debe considerarse una clase no soportada en la practica.
- El rendimiento es muy desigual: la clase `clear` alcanza un F1 de 91,27 %, mientras que `partly cloudy` y `overcast` se quedan en torno al 65-67 %, lo que indica confusion entre condiciones de nubosidad.
- El Macro F1 de 64,30 % es notablemente inferior al Top-1 de 82,19 %, reflejo del desequilibrio de clases y del fallo en clases minoritarias.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si existe riesgo de clasificaciones erroneas con alta confianza en condiciones visualmente ambiguas o con baja iluminacion.
- Los resultados son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).
- La tarea es no oficial y deriva de una anotacion secundaria de BDD100K (`attributes.weather`), lo que puede introducir ruido en las etiquetas de referencia.
- No se documentan sesgos demograficos ni geograficos, pero al entrenarse sobre BDD100K el modelo puede estar sesgado hacia las condiciones de camara, climatologia y geografia de ese dataset (principalmente escenas urbanas y de carretera de determinadas regiones).
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion, con la obligacion de incluir el aviso de licencia y la atribucion correspondiente. Conviene revisar las condiciones de uso del dataset BDD100K original para usos derivados.
- Para produccion en conduccion autonoma, no debe usarse como unico componente de decision; su precision en clases minoritarias y la ausencia de soporte para niebla lo desaconsejan en escenarios criticos de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-weather-resnet18
- Repositorio BDD100K-Toolkit: https://github.com/dronefreak/bdd100k-toolkit
- Dataset BDD100K Weather Classification: https://huggingface.co/datasets/dronefreak/BDD100K-Weather-Classification
- Paper de ResNet (Deep Residual Learning for Image Recognition): https://arxiv.org/abs/1512.03385
- Paper de BDD100K (BDD100K: A Diverse Driving Dataset for Heterogeneous Multitask Learning): https://arxiv.org/abs/1805.04687
- Modelo base en timm: https://huggingface.co/timm/resnet18.a1_in1k
