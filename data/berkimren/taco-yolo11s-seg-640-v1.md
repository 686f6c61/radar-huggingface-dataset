# berkimren/taco-yolo11s-seg-640-v1

## Resumen

taco-yolo11s-seg-640-v1 es un modelo de segmentacion de instancias basado en Ultralytics YOLO11S-SEG, entrenado por el usuario berkimren para la deteccion y segmentacion de residuos y basura en entornos naturales. El modelo parte de pesos preentrenados en COCO y se ajusta durante hasta 100 epocas a 640 px sobre el conjunto de datos TACO (Trash Annotations in Context), que contiene 1.500 imagenes y 4.784 anotaciones repartidas en 60 categorias de residuos.

Se trata de un baseline experimental, no de un detector listo para produccion: el propio autor advierte que las metricas son bajas (mAP@50 de caja del 16,3 % y mAP@50-95 del 14,3 %). Su interes radica en que fija una linea base reproducible sobre un dataset publico de residuos con licencia CC BY 4.0 y en que demuestra el flujo completo de entrenamiento y publicacion en la plataforma EVREN con la libreria Ultralytics.

El modelo se distribuye en formato de pesos de Ultralytics (`.pt`) y su licencia es AGPL-3.0, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S-SEG (Ultralytics, segmentacion de instancias) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 (pesos); dataset CC BY 4.0 |
| Formato de pesos | `.pt` (Ultralytics) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11S-SEG de Ultralytics, una red de deteccion y segmentacion de instancias de una sola etapa con cabeza de mascaras. Se inicializa desde pesos preentrenados en COCO y se ajusta a resolucion de 640 px durante un maximo de 100 epocas sobre una unica GPU.

El conjunto de entrenamiento es `berkimren/taco-litter-exif-fixed-coco`, una version corregida del dataset TACO original (DOI 10.48550/arXiv.2003.06975) en la que la orientacion EXIF se ha horneado en los pixeles para que imagenes y anotaciones se alineen en herramientas que ignoran EXIF, y en la que las carpetas por lotes se han aplanado en una unica carpeta `images`. Contiene las 1.500 imagenes y 4.784 anotaciones oficiales en 60 categorias, sin split incluido. El entrenamiento se realizo en la plataforma EVREN.

## Capacidades

- Segmentacion de instancias y deteccion de cajas sobre imagenes de residuos en entornos naturales.
- Clasificacion en 60 categorias de basura (latas, botellas, cartones, envoltorios, colillas, etc.).
- Inferencia a 640 px con la API de Ultralytics (`model.predict`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual.
- Rendimiento muy desigual por clase: destaca en Food Can (AP@50 80,9 %), Aerosol (66,2 %) y Foam food container (50,2 %), mientras que decenas de clases quedan en 0 %.

## Casos de uso

- Linea base para experimentos de deteccion de residuos: sirve como punto de partida reproducible para comparar mejoras (mas epocas, aumento de datos, modelos mayores) sobre el mismo dataset TACO.
- Auditoria de calidad de datasets: permite visualizar rapidamente que clases del conjunto TACO son aprendibles con un backbone pequeno y cuales requieren mas datos o anotaciones.
- Prototipado de aplicaciones de limpieza urbana: en un entorno de laboratorio, puede usarse para segmentar residuos frecuentes (latas, envases de espuma) en imagenes de prueba antes de invertir en un modelo de produccion.
- Investigacion academica sobre contaminacion: util para generar estadisticas preliminares de presencia de residuos en imagenes abiertas, siempre que se validen manualmente los resultados.
- Educacion y demostraciones: ejemplo didactico de fine-tuning de YOLO11-SEG con Ultralytics y publicacion en Hugging Face.
- Integracion en pipelines de vision con Ultralytics: al cargarse con `YOLO(hf_hub_download(...))`, puede insertarse en scripts existentes de inferencia por lotes para pruebas de concepto.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el dataset `berkimren/taco-litter-exif-fixed-coco`:

| Metrica | Caja | Mascara |
|---|---|---|
| mAP@50 | 16,3 % | 16,3 % |
| mAP@50-95 | 14,3 % | 12,1 % |
| Precision | 35,4 % | 35,8 % |
| Recall | 19,1 % | 19,1 % |

Clases con mejor AP@50: Food Can 80,9 %, Aerosol 66,2 %, Foam food container 50,2 %, Foam cup 49,9 %, Drink can 48,1 %, Corrugated carton 47,4 %, Clear plastic bottle 42,2 %. Clases con AP@50 de 0 %: Battery, Glass jar, Spread tub, Tupperware, Paper straw, Other plastic cup, Carded blister pack, Plastified paper bag, entre otras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el tamano del backbone (variante S) y la resolucion de 640 px, es previsible que quepa en GPU de consumo, pero no hay datos confirmados.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: Ultralytics (Python), con exportacion potencial a otros formatos soportados por la libreria (no documentada en la model card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia cualitativa, el propio autor lo describe como un baseline YOLO11S-SEG; no hay metricas de otras variantes (YOLO11M/L, YOLOv8-SEG) en la informacion suministrada.

## Limitaciones y advertencias

- Metricas bajas: mAP@50 de caja del 16,3 % y recall del 19,1 %; el autor lo califica explicitamente como baseline, no como detector terminado.
- Rendimiento nulo en numerosas clases (Battery, Glass jar, Tupperware, Paper straw, etc.), lo que limita su uso a un subconjunto de categorias.
- Riesgo alto de falsos negativos por el recall bajo.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0 y las fotos provienen de fuentes de licencia abierta; debe verificarse la licencia de cada imagen individual antes de reutilizarla.
- No se incluye split en el dataset, por lo que la reproducibilidad de la evaluacion depende de como se haya particionado.
- No hay informacion sobre sesgos, dominios de imagen cubiertos ni robustez ante condiciones de iluminacion o resolucion distintas de las de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/taco-yolo11s-seg-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/taco-litter-exif-fixed-coco
- Paper TACO (DOI): https://doi.org/10.48550/arXiv.2003.06975
- Plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/taco-yolo11s-seg-640-v1
