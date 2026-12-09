# dronefreak/bdd100k-scenario-efficientvit_b3

## Resumen

EfficientViT-B3 finetuned on BDD100K Scenario Classification es un clasificador de imagenes de escenas de conduccion desarrollado por el usuario dronefreak dentro del proyecto BDD100K-Toolkit. Se trata de un ajuste fino del modelo EfficientViT-B3 preentrenado en ImageNet-1k (timm/efficientvit_b3.r224_in1k) sobre la tarea de clasificacion de escenarios de conduccion en 7 clases: calle urbana, autopista, zona residencial, aparcamiento, gasolinera, tunel y desconocido. La tarea deriva del campo attributes.scene por imagen de BDD100K y sigue el dataset de Kaggle del mismo nombre.

El modelo resuelve un problema concreto en el pipeline de vision para conduccion autonoma: dada una imagen de camara frontal, asignar una etiqueta de escenario que permita al sistema adaptar su comportamiento (por ejemplo, cambiar la politica de deteccion o los parametros de planificacion segun el entorno). Con 46,15 millones de parametros y una licencia Apache-2.0, esta pensado como componente ligero y desplegable en entornos con recursos limitados.

Es relevante ahora porque ofrece un punto de referencia reproducible dentro de un ecosistema de herramientas (BDD100K-Toolkit) que normaliza la preparacion de datos, el entrenamiento y la evaluacion sobre los mismos splits, algo poco habitual en tareas derivadas no oficiales. Su repo ocupa 0,4 GB y se distribuye en formato safetensors compatible con timm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientViT (vision transformer eficiente con atencion lineal por bloques), variante B3 |
| Parametros totales | 46.150.791 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen 224x224 segun pretrained_cfg) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; admite cuantizacion generica de PyTorch/timm) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (pesos principales) y best.pt (checkpoint original de entrenamiento con pesos EMA y metadatos) |

## Arquitectura y entrenamiento

El modelo parte de EfficientViT-B3, una familia de vision transformers disenada para reducir el coste computacional de la atencion mediante mecanismos lineales por bloques y un diseno de etapas con resolucion decreciente. El backbone se preentreno en ImageNet-1k (variante r224_in1k, entrada de 224x224) y posteriormente se ajusto fino sobre el dataset BDD100K Scenario Classification, una tarea de 7 clases derivada de las anotaciones por imagen de BDD100K.

El entrenamiento se realizo dentro de BDD100K-Toolkit, un conjunto de herramientas sin dependencias pesadas para preparar BDD100K, entrenar modelos y evaluarlos con las mismas metricas sobre los mismos splits. El checkpoint publicado como best.pt incluye pesos EMA y metadatos de entrenamiento; los pesos exportados a safetensors son los que consume timm. No se detallan en la informacion disponible el numero de tokens de imagen vistos, la composicion exacta del dataset de ajuste ni si se aplicaron tecnicas de aumento de datos o regularizacion especificas. Tampoco se documenta el uso de RLHF/DPO, algo no aplicable a un clasificador de vision.

## Capacidades

- Clasificacion de imagenes de escenas de conduccion en 7 clases: city street, highway, residential, parking lot, gas stations, tunnel y unknown.
- Inferencia sobre imagenes RGB individuales con preprocesado estandar de timm (redimensionado, normalizacion con media y desviacion tipica del pretrained_cfg).
- Integracion directa con timm mediante hf-hub, incluyendo label_names y metadatos de preprocesado en config.json.
- Salida de probabilidades por clase (softmax) util para umbrales de confianza y filtrado de baja certeza.
- Capacidad de ejecucion en CPU y GPU por su tamano reducido (46,1 M de parametros).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un clasificador de vision puro.
- No dispone de modo thinking, vision generativa, audio ni generacion de texto.

## Casos de uso

- Clasificacion de escenarios en tiempo real para conduccion autonoma: el modelo etiqueta cada fotograma de camara frontal como calle urbana, autopista o tunel, permitiendo al planificador cambiar de politica (por ejemplo, reducir velocidad en tuneles o activar logica de autopista) con un coste de 46,1 M de parametros.
- Enrutamiento de datos en pipelines de anotacion: preetiquetar grandes volumenes de imagenes de flota para que los anotadores humanos solo revisen las clases minoritarias o de baja confianza, reduciendo el coste de etiquetado.
- Segmentacion de datasets por escenario: separar automaticamente clips de video en carpetas por entorno (urbano, residencial, aparcamiento) para entrenar o evaluar otros modelos especificos por dominio.
- Monitorizacion de flotas y analitica: agregar la distribucion de escenarios recorridos por un vehiculo para informes de operacion, con top-1 del 79,32% en el split de test.
- Deteccion de cambios de contexto en sistemas ADAS: usar la clase predicha y su probabilidad como senal para conmutar entre modulos de percepcion especializados (por ejemplo, activar deteccion de senales en autopista).
- Prototipado y docencia en vision para conduccion: el modelo sirve como baseline reproducible dentro de BDD100K-Toolkit, con metricas y splits normalizados, para comparar arquitecturas ligeras (YOLO, MobileNetV4, TinyViT) en la misma tarea.
- Filtrado previo en busqueda de escenas raras: localizar imagenes de tunel o gasolinera en un corpus masivo para construir conjuntos de validacion especificos, aunque con recall bajo en clases minoritarias.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split test (10.000 imagenes). No verificados de forma independiente.

| Metrica | Valor |
|---|---|
| Top-1 accuracy | 79,32% |
| Top-5 accuracy | 99,97% |
| Macro F1 | 57,70% |
| Balanced accuracy | 53,59% |
| Macro precision | 71,54% |
| Macro recall | 53,59% |

Rendimiento por clase en test:

| Clase | Precision | Recall | F1 | Imagenes test |
|---|---|---|---|---|
| city street | 81,10% | 88,30% | 84,55% | 6112 |
| gas stations | 66,67% | 28,57% | 40,00% | 7 |
| highway | 79,15% | 70,63% | 74,65% | 2499 |
| parking lot | 70,00% | 42,86% | 53,16% | 49 |
| residential | 68,66% | 57,70% | 62,71% | 1253 |
| tunnel | 85,19% | 85,19% | 85,19% | 27 |
| unknown | 50,00% | 1,89% | 3,64% | 53 |

Comparativa del model zoo del autor (mismo split test, ordenado por top-1):

| Modelo | Top-1 | Macro F1 | Balanced acc | Macro precision |
|---|---|---|---|---|
| EfficientViT-B3 | 79,32% | 57,70% | 53,59% | 71,54% |
| YOLO11n | 78,58% | 49,47% | 46,05% | 60,98% |
| YOLO11s | 78,58% | 49,18% | 45,24% | 61,98% |
| MobileNetV4-Conv-Small | 78,20% | 52,89% | 48,69% | 61,41% |
| MobileNetV4-Conv-Large | 78,15% | 50,00% | 45,48% | 63,03% |
| EfficientViT-B1 | 78,01% | 54,15% | 49,41% | 70,13% |
| TinyViT-21M | 77,99% | 62,52% | 66,21% | 59,66% |
| YOLO26s | 77,81% | 52,24% | 49,23% | 58,28% |
| ConvNeXt-Atto | 77,44% | 61,06% | 60,34% | 67,92% |
| YOLOv8s | 77,15% | 48,43% | 46,64% | 51,16% |
| ResNet-18 | 77,14% | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,2-0,4 GB en fp32 para los pesos (46,1 M de parametros) mas el espacio de activaciones de una imagen 224x224; en fp16 se reduce a aproximadamente la mitad.
- GPU recomendadas: cualquier GPU moderna sirve; para lotes grandes se recomienda A100, H100 o L4. Para despliegue en el borde, RTX 4090, RTX 3060 o incluso GPUs integradas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con 2 GB o mas de VRAM, y tambien en CPU para inferencia por imagen.
- Opciones de despliegue: timm con PyTorch nativo, exportacion a TorchScript u ONNX, y ejecucion en CPU con torch. No se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI, que no aplican a un clasificador de vision.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera una latencia por imagen en el orden de milisegundos en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Top-1 (BDD100K Scenario) | Macro F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EfficientViT-B3 (este) | 46,1 M | 79,32% | 57,70% | Apache-2.0 | Hugging Face (timm) |
| EfficientViT-B1 | no disponible | 78,01% | 54,15% | Apache-2.0 | timm / model zoo del autor |
| TinyViT-21M | 21 M (aprox.) | 77,99% | 62,52% | no disponible en la informacion | model zoo del autor |
| MobileNetV4-Conv-Small | no disponible | 78,20% | 52,89% | no disponible en la informacion | model zoo del autor |
| ConvNeXt-Atto | no disponible | 77,44% | 61,06% | no disponible en la informacion | model zoo del autor |

EfficientViT-B3 lidera en top-1 accuracy, pero TinyViT-21M y ConvNeXt-Atto obtienen mejor macro F1 y balanced accuracy, lo que sugiere un mejor equilibrio entre clases minoritarias a costa de menor precision global. La comparativa se limita a los modelos del mismo model zoo; no se dispone de datos de otros clasificadores de escenas de conduccion ajenos al proyecto.

## Limitaciones y advertencias

- Fuerte desequilibrio de clases: city street (6112 imagenes) y highway (2499) dominan el test, mientras que gas stations (7), tunnel (27), parking lot (49) y unknown (53) tienen muy pocas muestras, lo que hace que las metricas macro sean poco fiables y el recall en clases minoritarias sea bajo (unknown: 1,89%).
- Riesgo de sobreajuste a la distribucion de BDD100K: el modelo puede degradarse en paises, condiciones meteorologicas o camaras distintas a las del dataset original.
- Tarea no oficial: la clasificacion de escenarios se deriva del campo attributes.scene de BDD100K, no es una tarea oficial del benchmark; los resultados no son comparables con literatura externa.
- Metricas no verificadas: los resultados del model-index estan marcados como verified: false y proceden del propio autor.
- Licencia Apache-2.0 permite uso comercial, pero el dataset BDD100K tiene sus propios terminos que deben respetarse al redistribuir datos derivados.
- Sin capacidades de lenguaje, tool calling ni agentes: no debe confundirse con un modelo generativo.
- Alucinacion: no aplica en el sentido de generacion de texto, pero el modelo puede asignar con alta confianza una clase incorrecta en escenas ambiguas o nocturnas.
- No se documentan sesgos demograficos ni geograficos especificos, pero la composicion del dataset BDD100K (principalmente entornos urbanos de determinadas regiones) condiciona el comportamiento.
- Para produccion se recomienda calibrar umbrales de confianza y validar con datos propios antes de usar la salida como senal de control.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-scenario-efficientvit_b3
- Repositorio BDD100K-Toolkit: https://github.com/dronefreak/bdd100k-toolkit
- Dataset de clasificacion: https://huggingface.co/datasets/dronefreak/BDD100K-Scenario-Classification
- Modelo base en timm: https://huggingface.co/timm/efficientvit_b3.r224_in1k
- Paper de EfficientViT: https://arxiv.org/abs/2205.14756
- Paper de BDD100K: https://arxiv.org/abs/1805.04687
- Demo (video en la model card): https://huggingface.co/dronefreak/bdd100k-scenario-efficientvit_b3/resolve/main/assets/demo_banner.mp4
