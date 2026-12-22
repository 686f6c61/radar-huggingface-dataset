# berkimren/taco-yolo26s-det-640-v1

## Resumen

taco-yolo26s-det-640-v1 es un modelo de deteccion de objetos basado en la arquitectura YOLO26S de Ultralytics, entrenado por el usuario berkimren para detectar residuos y basura en imagenes del mundo real. El modelo se ha entrenado sobre el dataset TACO (Trash Annotations in Context), que contiene 1.500 imagenes y 4.784 anotaciones distribuidas en 60 categorias de residuos, con un pipeline de deteccion de objetos a 640 pixeles de resolucion.

El modelo parte de pesos preentrenados en COCO y se ha ajustado durante hasta 100 epocas en una unica GPU. Su proposito es servir como linea base reproducible para tareas de deteccion de basura y monitorizacion medioambiental, no como un detector listo para produccion: el propio autor advierte que las metricas son bajas (mAP@50 del 14,9% y mAP@50-95 del 11,3%) y recomienda tratarlo como punto de partida para futuros ajustes.

Es relevante ahora porque los modelos YOLO de Ultralytics siguen siendo el estandar de facto para deteccion en tiempo real en dispositivos con recursos limitados, y este modelo demuestra el flujo de trabajo completo de ajuste fino sobre un dataset especifico de residuos con licencia abierta, ademas de exponer de forma transparente las limitaciones de un entrenamiento corto en una sola GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics, familia YOLO de deteccion de objetos en una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en formato PyTorch `.pt`) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`), cargable con la libreria Ultralytics |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S de Ultralytics, un detector de objetos en una sola etapa que combina un backbone de extraccion de caracteristicas con una cabeza de deteccion que predice cajas delimitadoras y clases en una unica pasada. Se entrena a una resolucion de entrada de 640 pixeles, partiendo de pesos preentrenados en COCO y realizando ajuste fino sobre el dataset TACO durante un maximo de 100 epocas en una sola GPU.

El dataset de entrenamiento es `berkimren/taco-litter-exif-fixed-coco`, derivado del TACO original (Proença y Simoes, 2020). Contiene 1.500 imagenes y 4.784 anotaciones en 60 categorias de residuos. El autor aplico una correccion de orientacion EXIF horneando la rotacion en los pixeles para que imagenes y anotaciones se alineen en herramientas que ignoran EXIF, y aplanó las carpetas de lotes en una unica carpeta `images`. No se incluye una particion train/val explicita en el dataset. El entrenamiento se realizo en la plataforma EVREN. No se documenta el uso de tecnicas de aumento de datos, decodificacion especulativa ni otras innovaciones tecnicas mas alla del ajuste estandar de Ultralytics.

## Capacidades

- Deteccion de objetos en imagenes a 640 pixeles de resolucion, con 60 clases de residuos (botellas, latas, bolsas, cartones, colillas, etc.).
- Salida de cajas delimitadoras con clase y puntuacion de confianza por objeto detectado.
- Capacidad de segmentacion de instancias declarada en los tags del modelo, aunque las metricas publicadas son exclusivamente de deteccion (box).
- Inferencia en tiempo real gracias a la arquitectura YOLO en una sola etapa.
- Integracion directa con la libreria Ultralytics para carga y prediccion.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al ser un modelo puramente de vision.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Monitorizacion de residuos en espacios publicos: el modelo puede desplegarse en camaras fijas de parques, playas o calles para detectar la presencia de basura y activar alertas de limpieza, aprovechando la inferencia en tiempo real de YOLO a 640 px.
- Clasificacion de residuos en plantas de reciclaje: como linea base para separar visualmente categorias como botellas de plastico, latas o cartones en cintas transportadoras, aunque las metricas actuales requieren ajuste adicional antes de produccion.
- Analisis de imagenes ciudadanas para ciencia ciudadana: procesar fotografias subidas por voluntarios para cuantificar tipos de residuos en entornos naturales, usando las 60 clases del dataset TACO.
- Deteccion de colillas y residuos pequenos en entornos urbanos: el modelo incluye clases como "Cigarette" y "Pop tab", adecuadas para campanas de limpieza de alto detalle, siempre que se acepte su baja recall actual.
- Prototipado rapido de aplicaciones medioambientales: servir como punto de partida para desarrolladores que quieran ajustar un detector de residuos con sus propios datos, aprovechando la compatibilidad con Ultralytics y el formato `.pt`.
- Investigacion en deteccion de basura en entornos no controlados: linea base reproducible para comparar tecnicas de aumento de datos, resoluciones o arquitecturas sobre el dataset TACO.
- Integracion en drones o robots de limpieza: la arquitectura YOLO26S es lo suficientemente ligera para ejecutarse en hardware embarcado, permitiendo detectar residuos en vuelo o en movimiento.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el dataset `berkimren/taco-litter-exif-fixed-coco` (TACO, 60 clases):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,14908 (14,9%) |
| box mAP@50-95 | 0,1134 (11,3%) |
| Precision | 39,8% |
| Recall | 16,3% |

Rendimiento por clase destacado (AP@50):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| Pizza box | 99,5% | 100,0% | 0,0% |
| Aerosol | 66,3% | 100,0% | 0,0% |
| Clear plastic bottle | 59,1% | 54,4% | 65,7% |
| Food Can | 58,5% | 45,3% | 75,0% |
| Foam cup | 49,7% | 77,1% | 50,0% |
| Crisp packet | 42,4% | 23,4% | 55,6% |
| Drink can | 38,0% | 37,2% | 46,0% |
| Plastic glooves | 33,2% | 100,0% | 0,0% |
| Paper bag | 29,1% | 18,8% | 40,0% |
| Foam food container | 25,9% | 14,1% | 25,0% |

Numerosas clases presentan AP@50 del 0,0% (Shoe, Battery, Glass jar, Egg carton, Food waste, Tupperware, Paper straw, Scrap metal, Toilet tube, Wrapping paper, Other plastic cup, Carded blister pack, Plastified paper bag, Other plastic container). El autor advierte explicitamente que las puntuaciones son bajas y que el modelo debe tratarse como una linea base, no como un detector terminado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de la familia YOLO26S (modelo "small") es esperable un consumo bajo, pero el dato no esta publicado.
- GPU recomendadas: no disponible; el entrenamiento se realizo en una unica GPU de la plataforma EVREN sin especificar modelo.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible, aunque la familia YOLO "S" suele caber en GPUs de consumo; no obstante, no se aporta dato verificado.
- Opciones de despliegue: la unica via documentada es la libreria Ultralytics (`YOLO(...).predict(...)`). No se mencionan exportaciones a ONNX, TensorRT, OpenVINO ni integraciones con vLLM, llama.cpp u Ollama (no aplicables a un detector de vision).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| taco-yolo26s-det-640-v1 | no disponible | no aplica | mAP@50 14,9% (TACO) | AGPL-3.0 | Hugging Face |
| YOLO26S preentrenado en COCO (Ultralytics) | no disponible | no aplica | no disponible en esta ficha | AGPL-3.0 | Ultralytics |
| Detector TACO de referencia (Proença y Simoes, 2020) | no disponible | no aplica | no disponible en esta ficha | no disponible | arXiv / TACO project |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas concretas; los modelos comparables de la misma categoria (detectores YOLO ajustados a TACO) no aportan metricas verificadas en esta ficha.

## Limitaciones y advertencias

- Metricas muy bajas: mAP@50 del 14,9% y mAP@50-95 del 11,3%, con recall global del 16,3%; el autor lo califica explicitamente como linea base y no como detector terminado.
- Clases con AP@50 del 0,0%: 14 categorias no se detectan en absoluto, lo que limita gravemente su uso en produccion.
- Precision baja en varias clases (por ejemplo, Paper cup con 5,9% o Drink carton con 6,6%), lo que implica alta tasa de falsos positivos.
- Recall nulo en clases con precision alta (Pizza box, Aerosol, Plastic glooves, Six pack rings, Aluminium blister pack, Squeezable tube, Glass cup, Food waste, Tupperware, Paper straw, Scrap metal, Toilet tube, Polypropylene bag), indicando que el modelo apenas recupera instancias reales.
- Sesgos conocidos: no documentados en la informacion disponible; el dataset TACO procede de fuentes de licencia abierta y puede no representar todos los contextos geograficos o tipos de residuos.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero si existe riesgo de falsos positivos por la baja precision en varias clases.
- Limitaciones de contexto o idioma: no aplica (modelo de vision); la resolucion de entrada esta fijada en 640 px.
- Restricciones de licencia: los pesos son AGPL-3.0 por haberse producido con Ultralytics YOLO; el uso comercial requiere una licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y las fotos individuales pueden tener licencias distintas, por lo que hay que verificar la licencia de cada imagen antes de reutilizarla.
- Caveat para produccion: no usar sin un ajuste adicional y una evaluacion sobre datos propios; el dataset no incluye una particion train/val explicita, lo que dificulta la reproducibilidad de la evaluacion.
- Entrenamiento realizado en una unica GPU durante 100 epocas como maximo, lo que limita la calidad del ajuste fino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/taco-yolo26s-det-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/taco-litter-exif-fixed-coco
- Paper TACO (DOI): https://doi.org/10.48550/arXiv.2003.06975
- Plataforma EVREN (entrenamiento): https://evren.ssyz.org.tr/models/u9f8927a84422/taco-yolo26s-det-640-v1
- Libreria Ultralytics: no se proporciona enlace en la informacion disponible.
