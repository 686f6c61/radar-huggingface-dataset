# berkimren/aero-runway-markings-yolo11s-seg-640-v1

## Resumen

aero-runway-markings-yolo11s-seg-640-v1 es un modelo de segmentación de instancias basado en Ultralytics YOLO11S-SEG, entrenado por el usuario berkimren para segmentar pistas de aterrizaje y sus marcas (runway, aiming_point, threshold, touchdown_zone, chevron, threshold_bar, designation, displaced_threshold y arrow) en imágenes aéreas cenitales de aeropuertos. Resuelve el problema de la anotación automática de instalaciones aeroportuarias en fotografía aérea de alta resolución, un caso de uso relevante en aviación, planificación aeroportuaria y análisis geoespacial.

El modelo parte de pesos preentrenados en COCO y se ajusta a 640 px durante hasta 100 épocas sobre un único conjunto de datos de 433 imágenes de 1024x1024 px con 13.854 polígonos, dividido en 304/65/64 imágenes de entrenamiento, validación y test. La ventana de contexto no aplica aquí: se trata de un detector-segmentador de imágenes y no de un modelo de lenguaje. Su relevancia actual radica en que ofrece una línea base reproducible y de código abierto para una tarea de nicho, con métricas publicadas por el autor y una licencia AGPL-3.0 que condiciona su uso comercial.

Al tratarse de un modelo de segmentación de instancias de tamaño pequeño (variante S de YOLO11-SEG), su interés práctico está en el despliegue en entornos con recursos limitados y en la posibilidad de reentrenamiento sobre datos propios. Los resultados publicados son modestos (mAP@50 de caja del 40,2 %), lo que lo sitúa como punto de partida más que como solución lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S-SEG (Ultralytics, segmentación de instancias, variante pequeña) |
| Parametros totales | no disponible (no declarado en la model card) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrada 640 px) |
| Tipos de cuantizacion | no disponible (pesos en .pt; no se declaran variantes cuantizadas) |
| Idiomas soportados | no disponible / no aplica (modelo de imagen) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (.pt, best.pt) para la librería ultralytics |

## Arquitectura y entrenamiento

El modelo es una instancia de YOLO11S-SEG de Ultralytics, una arquitectura de tipo red convolucional moderna para detección y segmentación de instancias en una sola etapa, con extractor de características y cabezas de predicción de cajas y máscaras. Se entrenó a partir de pesos preentrenados en COCO, con entrada de 640 px y hasta 100 épocas en una sola GPU, según indica la model card.

El conjunto de datos de entrenamiento es berkimren/aero-runway-markings-yoloseg (CC BY 4.0, DOI 10.5281/zenodo.21094439), compuesto por 433 imágenes aéreas cenitales de aeropuertos de 1024x1024 px y 13.854 polígonos anotados en 9 clases. Los dos conjuntos de etiquetas originales (contornos de pista y marcas) se fusionaron sobre las mismas imágenes y se expandieron los nombres abreviados de clase. El particionado 304/65/64 mantiene juntas las imágenes cuyas posiciones de pista se solapan, aunque una vista recortada de forma distinta de un mismo aeropuerto puede aparecer en dos particiones. El entrenamiento se realizó en la plataforma EVREN. No se menciona uso de RLHF/DPO (no aplica) ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Segmentación de instancias en imágenes aéreas cenitales para 9 clases: runway, aiming_point, threshold, touchdown_zone, chevron, threshold_bar, designation, displaced_threshold y arrow.
- Detección y localización con cajas delimitadoras además de máscaras de segmentación por instancia.
- Inferencia sobre imágenes de alta resolución con redimensionado a 640 px (se recomienda entrenar/evaluar a mayor resolución por el tamaño de las marcas).
- Integración directa con la librería Ultralytics (API Python `YOLO(...).predict(...)`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo de razonamiento (etiquetas think) ni de entrada de audio o texto.

## Casos de uso

- Inventario automatizado de pistas y marcas en cartografía aeroportuaria: el modelo segmenta pistas y sus marcas sobre ortofotografías para generar capas vectoriales que alimentan bases de datos SIG, reduciendo la anotación manual.
- Monitorización de estado de marcas de pista: comparar segmentaciones entre campañas de vuelo para detectar marcas ausentes o degradadas (por ejemplo, thresholds o chevrons) como parte de mantenimiento preventivo.
- Planificación y estudios de capacidad aeroportuaria: extraer geometría de pistas y zonas de toma de contacto para análisis de trazados y simulaciones de operaciones.
- Análisis de seguridad y conformidad: verificar la presencia y posición de marcas reglamentarias (aiming_point, touchdown_zone, threshold_bar) en auditorías de instalaciones.
- Etiquetado asistido (pre-anotación): usar las máscaras del modelo como propuesta inicial para acelerar la creación de nuevos datasets anotados por revisores humanos.
- Despliegue en drones o plataformas de borde para reconocimiento aéreo: al ser un YOLO11S-SEG de tamaño pequeño, es adecuado para inferencia en GPUs de consumo o sistemas embebidos con imágenes aéreas de baja altitud.
- Investigación en detección de marcas en imágenes aéreas: línea base reproducible para comparar con enfoques como AERO-DETR citado en la fuente del dataset.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el conjunto berkimren/aero-runway-markings-yoloseg (9 clases).

| Metrica | Caja (box) | Mascara (mask) |
|---|---|---|
| mAP@50 | 40,2 % (0,40176) | 30,0 % |
| mAP@50-95 | 23,8 % (0,23837) | 11,4 % |
| Precision | 48,4 % | 36,8 % |
| Recall | 44,6 % | 37,6 % |

Desglose por clase (caja):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| runway | 85,3 % | 50,1 % | 89,8 % |
| aiming_point | 75,4 % | 72,9 % | 71,8 % |
| threshold | 63,4 % | 62,0 % | 73,4 % |
| touchdown_zone | 44,6 % | 76,9 % | 35,2 % |
| chevron | 33,4 % | 39,8 % | 56,9 % |
| threshold_bar | 21,8 % | 31,0 % | 29,2 % |
| designation | 16,8 % | 58,6 % | 16,1 % |
| displaced_threshold | 11,4 % | 25,9 % | 15,2 % |
| arrow | 7,8 % | 23,6 % | 5,4 % |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no declarada por el autor. Para un YOLO11S-SEG a 640 px en FP32/FP16, el requisito típico es inferior a 2 GB de VRAM en FP16; considérese una estimación orientativa, no un dato publicado.
- GPU recomendadas: no disponibles. Por el tamaño de la variante S, cabe en GPUs de consumo como RTX 3060/4070/4090 y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM; no se especifican modelos concretos en la documentación.
- Opciones de despliegue: librería Ultralytics (PyTorch) como vía principal; exportación a otros formatos (ONNX, TensorRT, OpenVINO) es posible por la propia librería, aunque no se documenta en la model card. No se mencionan vLLM, llama.cpp ni Ollama (no aplican a modelos de visión de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| aero-runway-markings-yolo11s-seg-640-v1 | YOLO11S-SEG, segmentación de instancias | no disponible | 640 px | box mAP@50 40,2 % (declarado) | AGPL-3.0 | Hugging Face |
| AERO-DETR (citado en la fuente del dataset) | Detección de pistas y marcas en imágenes aéreas | no disponible | no disponible | no disponible | no disponible | Dataset en Zenodo, DOI 10.5281/zenodo.21094439 |
| Otras variantes YOLO11-SEG de Ultralytics (n, m, l, x) | YOLO11-SEG | no disponible | 640 px | no disponible | AGPL-3.0 | Repositorio de Ultralytics |
| Otros modelos de segmentación aérea | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; el modelo depende de la distribución de aeropuertos y condiciones de imagen del dataset de entrenamiento.
- Riesgo de alucinación de máscaras: al tratarse de un segmentador, puede generar falsos positivos en escenas aéreas no aeroportuarias o con aeropuertos no representados en el entrenamiento.
- Rendimiento muy desigual por clase: las clases pequeñas (arrow, displaced_threshold, designation) muestran AP bajos (7,8 %, 11,4 % y 16,8 %), lo que limita el uso en aplicaciones críticas que dependan de esas marcas.
- Resolución: las marcas ocupan pocos píxeles; se recomienda entrenar/inferir a mayor resolución para mejorar la detección.
- Fugas potenciales entre particiones: aunque el split 304/65/64 agrupa imágenes con pistas solapadas, una vista recortada distinta de un mismo aeropuerto puede aparecer en dos particiones, lo que puede inflar las métricas.
- Licencia: los pesos son AGPL-3.0 por haberse producido con Ultralytics YOLO; el uso comercial requiere una licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y su uso obliga a citar a sus autores.
- En producción: el modelo se presenta como línea base; las métricas publicadas son modestas y no verificadas. No se dispone de datos de robustez ante cambios de estación, iluminación, resolución, sensores o view angles.
- No aplica a tareas de texto, lenguaje ni agentes; no soporta tool calling ni generación textual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/aero-runway-markings-yolo11s-seg-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/aero-runway-markings-yoloseg
- DOI del dataset (AERO-DETR Runway Dataset): https://doi.org/10.5281/zenodo.21094439
- Registro de entrenamiento en EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/hava-fotograflarinda-pist-ve-pist-isareti-bol-yolo11s-seg
- Ultralytics YOLO (documentación y repositorio): https://github.com/ultralytics/ultralytics
