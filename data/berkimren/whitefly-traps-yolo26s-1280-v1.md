# berkimren/whitefly-traps-yolo26s-1280-v1

## Resumen

whitefly-traps-yolo26s-1280-v1 es un modelo de deteccion de objetos basado en Ultralytics YOLO26S, entrenado por el usuario berkimren para detectar mosca blanca (whitefly) y dos insectos depredadores beneficiosos (Macrolophus y Nesidiocoris) sobre trampas cromotropicas amarillas en entornos de invernadero. Resuelve un problema concreto de agricultura de precision: el monitoreo automatizado de plagas y fauna auxiliar mediante vision por computador, sustituyendo el recuento manual de insectos en trampas adhesivas.

El modelo parte de pesos preentrenados en COCO y se ha ajustado durante 200 epocas a resolucion de 1280 px sobre el dataset "Whitefly Sticky Traps - Revised Annotations" (227 imagenes de entrenamiento y 57 de validacion, con originales de 5184x3456 px). La arquitectura es la red de deteccion YOLO26S de Ultralytics, con tres clases de salida: Whitefly, Macrolophus y Nesidiocoris. Es relevante porque demuestra el uso de detectores YOLO de ultima generacion en un dominio de nicho con objetos extremadamente pequenos, donde la precision de caja (mAP50-95) es baja pero la deteccion a umbral IoU laxo (mAP50) alcanza el 84,6 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics), red de deteccion de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch `.pt`; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`), cargable con la libreria `ultralytics` |

## Arquitectura y entrenamiento

El modelo es un detector YOLO26S de Ultralytics, una red convolucional de deteccion de objetos de una sola etapa. Se inicializa desde pesos preentrenados en COCO y se ajusta ("fine-tuning") durante 200 epocas con imagenes redimensionadas a 1280 px, en una sola GPU. El entrenamiento se realizo en la plataforma EVREN sobre la version 1.0 del dataset "Sari Yapiskan Tuzaklarda Beyaz Sinek ve Yararli Bocek Tespiti (3 Sinif, CC BY 4.0)".

El dataset procede de "Whitefly Sticky Traps - Revised Annotations" (Nunes, 2026; DOI 10.5281/zenodo.23891420, licencia CC BY 4.0), a su vez derivado del trabajo original de Nieuwenhuizen et al. (2019, CC0). Se respeta el split del articulo fuente: 227 imagenes de entrenamiento y 57 de validacion, con resolucion original de 5184x3456 px. No se documentan tecnicas de aumento de datos, funciones de perdida especificas ni estrategias de regularizacion mas alla de las del pipeline estandar de Ultralytics.

## Capacidades

- Deteccion de objetos en imagenes con tres clases: Whitefly (mosca blanca), Macrolophus y Nesidiocoris (insectos depredadores beneficiosos).
- Localizacion mediante cajas delimitadoras (bounding boxes) con puntuacion de confianza por deteccion.
- Inferencia a resolucion configurable; el modelo se entreno a 1280 px y se recomienda predecir con `imgsz=1280`.
- Deteccion de insectos de tamano muy reducido sobre fondos de trampa adhesiva amarilla.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, por ser un modelo puramente de vision.
- No dispone de modo "thinking", vision generativa, audio ni generacion de texto.

## Casos de uso

- Monitoreo automatizado de plagas en invernadero: captura periodica de fotografias de trampas adhesivas amarillas y conteo automatico de moscas blancas mediante el modelo, reduciendo el trabajo manual de inspeccion.
- Seguimiento de fauna auxiliar: deteccion de Macrolophus y Nesidiocoris para evaluar la presencia de depredadores beneficiosos y ajustar estrategias de control biologico.
- Sistemas de alerta temprana: integracion del detector en una plataforma que dispare avisos cuando el recuento de mosca blanca supere un umbral configurable por parcela.
- Agricultura de precision y cuadernos de campo digitales: registro automatico de poblaciones por fecha y ubicacion para trazabilidad y cumplimiento normativo.
- Investigacion agronomica: procesamiento por lotes de grandes colecciones de imagenes de trampas para estudios de dinamica poblacional, aprovechando la inferencia por lotes de Ultralytics.
- Control de calidad en produccion de trampas: verificacion de la densidad de insectos capturados en lotes de trampas antes de su analisis en laboratorio.
- Integracion en robots o drones agricolas: despliegue del detector en equipos con GPU embebida para inspeccion en campo, dado el reducido coste computacional de un YOLO26S.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (conjunto de validacion de 57 imagenes, no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| mAP@50 (box) | 84,6 % (0,84578) |
| mAP@50-95 (box) | 37,6 % (0,37626) |
| Precision | 79,2 % |
| Recall | 80,7 % |
| F1 | 73,2 % |

Resultados por clase (AP@50, precision, recall):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| Nesidiocoris | 87,6 % | 55,8 % | 96,3 % |
| Whitefly | 83,5 % | 84,3 % | 77,2 % |
| Macrolophus | 70,9 % | 71,5 % | 65,4 % |

El propio autor advierte de que, al ser los insectos extremadamente pequenos, la precision de caja (mAP50-95) es mucho menor que el mAP50. No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de la variante S de YOLO y la resolucion de 1280 px, es un modelo ligero apto para GPUs de consumo, aunque no se aportan cifras concretas.
- GPU recomendadas: no se especifican; el entrenamiento se realizo en 1 GPU (modelo no identificado). Cualquier GPU NVIDIA moderna con CUDA es adecuada para inferencia.
- Cabe en GPU de consumo: previsiblemente si (variante S y resolucion 1280 px), aunque no se documenta la VRAM exacta.
- Opciones de despliegue: libreria `ultralytics` (PyTorch), con exportacion a formatos soportados por Ultralytics (ONNX, TensorRT, etc.) segun la documentacion de la libreria; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con otros detectores en la informacion proporcionada. Como referencia estructural, el modelo pertenece a la familia YOLO26S de Ultralytics y comparte categoria con otros detectores YOLO de una etapa (por ejemplo, variantes YOLOv8/YOLO11 de tamano S), pero no hay datos de rendimiento de esos modelos sobre este dataset en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento en este dataset | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whitefly-traps-yolo26s-1280-v1 | no disponible | no aplica | mAP50 84,6 %; mAP50-95 37,6 % | AGPL-3.0 | Hugging Face (berkimren) |
| Alternativas YOLO de tamano S | no disponible | no aplica | no disponible | AGPL-3.0 (Ultralytics) | no disponible |

## Limitaciones y advertencias

- Los insectos son extremadamente pequenos, por lo que la localizacion precisa de cajas (mAP50-95 = 37,6 %) es baja; el modelo es mas fiable para conteo que para localizacion fina.
- El conjunto de validacion es muy reducido (57 imagenes), lo que limita la robustez estadistica de las metricas declaradas.
- La clase Macrolophus presenta el peor rendimiento (AP@50 70,9 %, recall 65,4 %), con riesgo de falsos negativos en el recuento de depredadores.
- Nesidiocoris muestra una precision baja (55,8 %) pese a un recall alto (96,3 %), lo que indica tendencia a falsos positivos.
- El modelo esta especializado en trampas adhesivas amarillas y condiciones de invernadero; no se garantiza su generalizacion a otros fondos, iluminaciones o especies.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del dataset.
- No se documentan sesgos demograficos (no aplica), pero si posibles sesgos de dominio por el limitado conjunto de entrenamiento.
- Riesgo de alucinacion en sentido figurado: detecciones espurias en fondos con manchas o restos de insectos; se recomienda ajustar el umbral de confianza en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/whitefly-traps-yolo26s-1280-v1
- Dataset (Zenodo): https://doi.org/10.5281/zenodo.23891420
- Plataforma EVREN (entrenamiento): https://evren.ssyz.org.tr/models/u9f8927a84422/whitefly-traps-yolo26s-1280-v1
- Referencia original del dataset: Nieuwenhuizen et al. (2019), CC0 (sin enlace directo en la informacion disponible)
- Libreria Ultralytics: no se proporciona enlace en la informacion disponible
