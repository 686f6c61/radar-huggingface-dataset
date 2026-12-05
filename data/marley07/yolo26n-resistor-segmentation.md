# Marley07/YOLO26n-Resistor-Segmentation

## Resumen

YOLO26n-Resistor-Segmentation es un modelo de segmentacion de instancias basado en la arquitectura YOLO26n-seg de Ultralytics, especializado en la deteccion, conteo, segmentacion y extraccion de resistencias electricas en fotografias de placas de circuito impreso. Lo desarrolla Dinesh Kumar (usuario Marley07 en Hugging Face) como contribucion individual a un proyecto de grupo de Vision por Maquina de la Universidad del Oeste de Inglaterra (UWE Bristol) y la Universidad de Bristol.

El modelo resuelve un problema concreto de vision industrial: localizar y aislar cada resistencia individual dentro de una imagen con multiples componentes electronicos, lidiando con variaciones de apariencia, orientacion, escala, iluminacion y solapamiento de patillas metalicas. Se distribuye como un pipeline hibrido que combina el modelo neuronal con tecnicas clasicas de procesamiento de imagen (umbralizado HSV, morfologia y analisis de componentes conectados) para refinar las mascaras y corregir la orientacion de cada resistencia extraida.

Es relevante porque demuestra que un modelo YOLO de escala "nano" (el mas pequeno de la familia) puede alcanzar un recall del 97,82% y un F1 de 98,90% en un dominio muy especifico con solo 181 imagenes de entrenamiento, superando ampliamente a un pipeline puramente clasico de OpenCV. El repositorio pesa 0,0 GB segun Hugging Face, lo que sugiere que los pesos finales podrian no estar subidos o son de tamano minimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26n-seg (Ultralytics, segmentacion de instancias) |
| Parametros totales | no disponible (variante "nano", sin cifra publicada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 960x960) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0, sujeta a los requisitos de licencia de Ultralytics |
| Formato de pesos | PyTorch (.pt, `Final_Resistor_Model.pt`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26n-seg de Ultralytics, una red de deteccion y segmentacion de instancias de una sola etapa. Se entreno durante 50 epocas con tamano de entrada 960, optimizador AdamW, tasa de aprendizaje 0,001 y batch de 8. El proceso comparo tres variantes (YOLOv8n-seg, YOLO11n-seg y YOLO26n-seg) y selecciono la mejor mediante validacion y optimizacion del umbral de confianza, fijado finalmente en 0,55.

El dataset es propio y consta de 181 fotografias con 1.286 instancias de resistencias anotadas: 116 imagenes (771 instancias) para entrenamiento, 27 (194) para validacion y 38 (321) para test. Se uso agrupacion por captura para reducir fugas de datos entre particiones. La innovacion tecnica principal no esta en la red sino en el pipeline hibrido: generacion automatica de poligonos de segmentacion, refinamiento por envolvente convexa, verificacion manual de anotaciones, refinamiento morfologico de mascaras, analisis de componentes conectados, extraccion individual de cada resistencia y correccion de orientacion basada en la mascara.

## Capacidades

- Deteccion de cuerpos de resistencia en fotografias con multiples componentes electronicos.
- Segmentacion de instancias a nivel de pixel (mascaras por objeto).
- Conteo automatico de resistencias presentes en la imagen.
- Extraccion individual de cada resistencia (recorte aislado con fondo eliminado).
- Enderezado de la resistencia extraida mediante correccion de orientacion basada en la mascara.
- Preprocesamiento para reconocimiento posterior de bandas de color (componente downstream separado).
- No soporta tool calling, agentes ni capacidades multilingues: es un modelo puramente visual.

## Casos de uso

- Inspeccion de calidad en fabricacion electronica: el modelo detecta y cuenta resistencias en imagenes de placas para verificar que el numero y la posicion coinciden con el diseno esperado, con una precision de conteo exacto del 84,21%.
- Inventario automatizado de componentes: a partir de fotografias de lotes o bandejas de resistencias, el pipeline segmenta y cuenta cada unidad, reduciendo el error absoluto medio de conteo a 0,184 frente a 2,000 del metodo clasico.
- Preprocesamiento para lectura de codigo de colores: al extraer y enderezar cada resistencia de forma aislada, se facilita la etapa posterior de reconocimiento de bandas de color, que el autor situa como componente separado del proyecto.
- Investigacion en vision por maquina educativa: sirve como caso de estudio reproducible de comparacion entre procesamiento clasico (OpenCV) y aprendizaje profundo para un dominio acotado.
- Generacion de datasets anotados: el pipeline de generacion automatica de poligonos y refinamiento por envolvente convexa puede reutilizarse para preanotar nuevas imagenes de componentes.
- Documentacion tecnica de placas: extraer cada resistencia con su mascara permite construir fichas visuales de componentes para manuales o auditorias.
- Control de montaje en linea: integrado en una camara fija, el modelo puede verificar la presencia y orientacion de resistencias tras la fase de inserccion.

## Benchmarks y rendimiento

Resultados en el conjunto de test reservado (38 imagenes, 321 instancias):

| Metrica | Resultado |
|---|---:|
| Detecciones correctas | 314 / 321 |
| Recall | 97,82% |
| F1-score | 98,90% |
| Box mAP50-95 | 83,29% |
| Mask mAP50-95 | 69,77% |
| MAE de conteo | 0,184 |
| Precision de conteo exacto | 84,21% |
| IoU de mascara normalizado por GT | 84,79% |

Comparacion con procesamiento clasico de OpenCV:

| Metrica | OpenCV clasico | Pipeline final |
|---|---:|---:|
| Recall | 82,55% | 97,82% |
| F1-score | 77,03% | 98,90% |
| MAE de conteo | 2,000 | 0,184 |
| Precision de conteo exacto | 36,84% | 84,21% |

No se han publicado resultados de benchmarks estandar (COCO, etc.) en la informacion disponible. Las metricas mAP describen el modelo YOLO26n en crudo; las de deteccion y conteo operativo describen el pipeline hibrido completo con umbral 0,55.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al ser una variante "nano" de YOLO con entrada 960, el consumo es bajo (tipicamente por debajo de 2-4 GB en FP32, estimacion orientativa no confirmada por el autor).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el entrenamiento se realizo en Google Colab.
- Cabe en GPU consumer: si, con alta probabilidad en GTX/RTX de gama media y en GPUs integradas modestas.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a ONNX/TensorRT segun el soporte de la libreria Ultralytics; el pipeline adicional requiere OpenCV y NumPy.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento en dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26n-Resistor-Segmentation | variante nano (no disponible) | imagen 960 | Recall 97,82%, F1 98,90% (test propio) | AGPL-3.0 | Hugging Face |
| YOLO11n-seg | variante nano | configurable | comparado en entrenamiento, sin cifras publicadas | AGPL-3.0 | Ultralytics |
| YOLOv8n-seg | variante nano | configurable | comparado en entrenamiento, sin cifras publicadas | AGPL-3.0 | Ultralytics |
| Pipeline OpenCV clasico | no aplica | no aplica | Recall 82,55%, F1 77,03% | no aplica | codigo abierto |

No se dispone de cifras de rendimiento de YOLO11n-seg ni YOLOv8n-seg en este dominio concreto; el autor solo indica que fueron entrenados para comparacion y que se selecciono YOLO26n-seg mediante validacion.

## Limitaciones y advertencias

- Cuerpos de resistencia pequenos o desenfocados pueden no detectarse.
- Algunas mascaras incluyen pequenas porciones de patillas metalicas adyacentes.
- El refinamiento morfologico aporto mejoras despreciables en la precision de segmentacion.
- El conjunto de test reservado solo contiene dos grupos de captura definidos, lo que limita la confianza en la generalizacion.
- Se requiere evaluacion adicional para condiciones de imagen sustancialmente distintas (iluminacion, fondo, camara).
- Licencia AGPL-3.0: el uso comercial exige cumplir los requisitos de distribucion de codigo fuente de Ultralytics; conviene revisar la licencia comercial de Ultralytics si se integra en producto propietario.
- El modelo se centra solo en el cuerpo de la resistencia; el reconocimiento de bandas de color es un componente separado desarrollado por el resto del grupo.
- El repositorio indica 0,0 GB y 0 descargas: verificar la disponibilidad real de los pesos antes de usarlo.
- Sin datos de sesgo, idioma ni alucinacion por tratarse de un modelo de vision acotado; no aplica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Marley07/YOLO26n-Resistor-Segmentation
- Dataset asociado: https://huggingface.co/datasets/Marley07/Resistor-Segmentation-V4-Dataset
- Ultralytics (framework): https://github.com/ultralytics/ultralytics
- Ultralytics (licencia): https://www.ultralytics.com/license
