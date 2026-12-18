# berkimren/grapeseg-yolo26s-seg-640-v1

## Resumen

`grapeseg-yolo26s-seg-640-v1` es un modelo de segmentacion de instancias basado en Ultralytics YOLO26S-SEG, desarrollado por el usuario berkimren y publicado en Hugging Face. Resuelve la tarea de segmentar racimos de uva en imagenes de vinedos, un problema relevante para viticultura de precision, estimacion de cosecha y conteo automatico de racimos.

El modelo parte de pesos preentrenados en COCO y se ha ajustado durante 100 epocas a resolucion de 640 px sobre el dataset GRAPE-Seg, compuesto por 2.386 imagenes capturadas en seis sesiones entre junio y octubre de 2025 en una misma fila de vinedo, con un total de 14.137 racimos anotados. La particion mantiene el criterio por posicion de la fuente: 1.432 imagenes de entrenamiento, 477 de validacion y 477 de test.

Es relevante porque demuestra un flujo completo de ajuste fino de un detector-segmentador YOLO moderno sobre datos agricolas abiertos (CC BY 4.0), con metricas de validacion publicadas y un pipeline de inferencia directo mediante la libreria `ultralytics`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S-SEG (Ultralytics), red de deteccion y segmentacion de instancias de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); resolucion de entrada 640 px |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `best.pt` (PyTorch, formato Ultralytics) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S-SEG de Ultralytics, una red de una etapa que predice simultaneamente cajas delimitadoras y mascaras de instancia. La variante "S" corresponde al tamano small de la familia YOLO26. Se inicializo desde pesos preentrenados en COCO y se ajusto durante 100 epocas a 640 px en una sola GPU.

Los datos de entrenamiento provienen del dataset GRAPE-Seg (DOI 10.5281/zenodo.22960131), con 2.386 imagenes y 14.137 racimos etiquetados, capturadas en seis sesiones entre junio y octubre de 2025 en una misma fila de vinedo. La particion respeta el criterio basado en posicion de la fuente: primer 60 % de la fila para entrenamiento (1.432 imagenes), 20 % para validacion (477) y 20 % para test (477). El entrenamiento se realizo en la plataforma EVREN. No se documentan tecnicas adicionales como aumento de datos, decodificacion especulativa ni estrategias de destilacion.

## Capacidades

- Segmentacion de instancias de racimos de uva (`grape_bunch`) en imagenes de vinedo.
- Deteccion de cajas delimitadoras ademas de mascaras por instancia.
- Conteo de racimos por imagen, util para estimacion de carga y cosecha.
- Medicion de area de mascara por racimo, orientada a estimacion de rendimiento.
- Inferencia a 640 px sobre imagenes RGB estandar.
- Integracion directa con la API de `ultralytics` (`YOLO(...).predict(...)`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al ser un modelo puramente visual.

## Casos de uso

- Estimacion de cosecha en viticultura de precision: el modelo cuenta racimos y mide el area de sus mascaras en cada imagen, lo que permite aproximar la carga por planta o por fila a partir de las detecciones.
- Monitorizacion fenologica en campo: al capturar imagenes periodicas de la misma fila, el modelo cuantifica la evolucion del numero y tamano de racimos entre fechas.
- Automatizacion de inventario en bodega o campo: fotografias de racimos cosechados para conteo y verificacion de volumen antes de procesado.
- Robots agricolas de recoleccion: la salida de mascaras por instancia sirve como entrada para planificacion de agarre y localizacion de racimos en brazos roboticos.
- Sistemas de vision embarcada en drones o tractores: el tamano "S" y la resolucion de 640 px permiten ejecucion en GPUs de consumo o dispositivos edge con latencia baja.
- Control de calidad en imagenes de campo: deteccion de racimos danados o faltantes comparando las mascaras predichas con las esperadas por posicion en la fila.
- Generacion de anotaciones asistidas: uso del modelo como preetiquetador para acelerar la creacion de nuevos datasets en otras variedades o vinedos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card sobre el conjunto de validacion de GRAPE-Seg (477 imagenes):

| Metrica | Caja | Mascara |
|---|---|---|
| mAP@50 | 88,7 % | 91,3 % |
| mAP@50-95 | 67,5 % | 66,4 % |
| Precision | 85,0 % | 86,8 % |
| Recall | 82,7 % | 86,1 % |

Metricas por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| grape_bunch | 88,7 % | 86,8 % | 82,3 % |

En el model-index del repositorio se declaran `box mAP@50 = 0.8868` y `box mAP@50-95 = 0.67504` sobre el dataset GRAPE-Seg (no verificados). El autor reporta tambien F1 de 0,845. No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con otros detectores) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano "S" de YOLO26 a 640 px, el modelo cabe holgadamente en GPUs de consumo (categorias de 4-8 GB), aunque el autor no publica cifras.
- GPU recomendadas: no especificadas por el autor; el entrenamiento se realizo en una sola GPU en la plataforma EVREN.
- Compatibilidad con GPU de consumo: previsiblemente si (RTX 3060, RTX 4060, RTX 4090), dado el tamano small y la resolucion de 640 px; no confirmado con mediciones publicadas.
- Opciones de despliegue: `ultralytics` (PyTorch), exportacion a ONNX, TensorRT, OpenVINO u otros formatos soportados por Ultralytics (no documentadas en la model card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Como referencia cualitativa de la misma categoria (segmentacion de instancias en agricultura), podrian considerarse variantes de YOLOv8-seg, YOLO11-seg o Mask R-CNN, pero no hay datos comparativos en la model card ni en el repositorio.

| Modelo | Parametros | Contexto / resolucion | Rendimiento en GRAPE-Seg | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| grapeseg-yolo26s-seg-640-v1 | no disponible | 640 px | mask mAP@50 91,3 %; box mAP@50 88,7 % | AGPL-3.0 | Hugging Face |
| Alternativas YOLO-seg / Mask R-CNN | no disponible | no disponible | no disponible | variable | no disponible |

## Limitaciones y advertencias

- Todos los datos provienen de una unica fila de vinedo y de un unico cultivar; el autor advierte explicitamente que debe revalidarse en otras variedades y vinedos antes de uso general.
- Riesgo de degradacion del rendimiento ante cambios de iluminacion, fondo, variedad de uva, densidad de racimos o condiciones de captura distintas a las de junio-octubre de 2025.
- El modelo solo detecta una clase (`grape_bunch`); no distingue variedades, estados de madurez ni enfermedades.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y obligan a citar a los autores del dataset.
- No se documentan sesgos especificos, pero al tratarse de un dataset de una sola localizacion existe sesgo geografico y de cultivar.
- No hay informacion sobre cuantizacion, latencia ni despliegue en produccion; cualquier uso en campo debe validarse con mediciones propias.
- El repositorio no incluye el conjunto de test en la model card; las metricas publicadas son de validacion.

## Enlaces

- Hugging Face: https://huggingface.co/berkimren/grapeseg-yolo26s-seg-640-v1
- Dataset GRAPE-Seg (Zenodo): https://doi.org/10.5281/zenodo.22960131
- Plataforma EVREN (modelo): https://evren.ssyz.org.tr/models/u9f8927a84422/grapeseg-yolo26s-seg-640-v1
- Ultralytics (libreria y licencia): https://github.com/ultralytics/ultralytics
