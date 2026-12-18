# berkimren/taco-yolo26m-seg-1280-v1

## Resumen

taco-yolo26m-seg-1280-v1 es un modelo de segmentación de instancias basado en la arquitectura YOLO26M-SEG de Ultralytics, desarrollado por el usuario berkimren y publicado en Hugging Face. Su objetivo es la detección y segmentación de residuos y basura en entornos naturales ("in the wild") sobre el conjunto de datos TACO (Trash Annotations in Context), que contiene 60 clases granulares de desechos.

El modelo parte de pesos preentrenados en COCO y se ha ajustado fino durante 200 épocas a una resolución de 1280 píxeles sobre un split aleatorio de 1500 imágenes del dataset TACO. Está pensado como línea base de segmentación para aplicaciones medioambientales, como sistemas de monitorización de residuos o robots de limpieza, donde la identificación precisa de objetos pequeños y dispersos es crítica.

Es relevante porque demuestra el uso de la nueva generación YOLO26 en una tarea de segmentación de instancias con clases altamente desbalanceadas (long-tailed), y porque ofrece pesos exportables a PyTorch, ONNX y TFLite, lo que facilita su despliegue en dispositivos de borde. No obstante, los resultados globales son bajos (mAP50 en caja del 18,3 %), lo que refleja la dificultad del dataset más que la capacidad potencial de la arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26M-SEG (Ultralytics YOLO26, variante medium de segmentación) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, resolución de entrada 1280 px) |
| Tipos de cuantizacion | no disponible (exportable a PyTorch, ONNX y TFLite) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente de texto) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (.pt), ONNX, TFLite |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26M-SEG de Ultralytics, un detector-segmentador de una sola etapa que produce simultáneamente cajas delimitadoras y máscaras de instancia por objeto. Se inicializó desde pesos preentrenados en COCO y se ajustó fino durante 200 épocas con resolución de entrada de 1280 píxeles, entrenado en una única GPU. El dataset de entrenamiento es TACO (Trash Annotations in Context), con licencia CC BY 4.0 y DOI 10.48550/arXiv.2003.06975, usando un split aleatorio de 1500 imágenes. La preparación y el entrenamiento se realizaron en la plataforma EVREN (versión del dataset "TACO — Doğada Atık Tespiti ve Segmentasyonu (CC BY 4.0)" v1.0).

No se dispone de información sobre el número exacto de tokens o imágenes de entrenamiento, la composición detallada del dataset, ni si se aplicaron técnicas de aumento de datos o regularización específicas. Tampoco se documenta el uso de RLHF/DPO (no aplica a un modelo de visión). La innovación destacable es el uso de la arquitectura YOLO26 en segmentación de instancias con clases de cola larga, y la exportación a múltiples formatos (PyTorch, ONNX, TFLite) para despliegue en producción y borde.

## Capacidades

- Segmentación de instancias de residuos en imágenes naturales, con 60 clases granulares (botellas, latas, tapas, bolsas, envases, etc.).
- Detección de objetos (cajas delimitadoras) y máscaras de segmentación por instancia.
- Inferencia a resolución de 1280 píxeles, adecuada para objetos pequeños y dispersos.
- Exportación a PyTorch, ONNX y TFLite para despliegue en CPU, GPU y dispositivos de borde.
- Integración con la librería Ultralytics (`YOLO(...).predict(...)`), con API estándar de detección/segmentación.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).
- No dispone de modo "thinking", visión generativa ni audio.

## Casos de uso

- Monitorización ambiental en playas y parques: el modelo puede procesar imágenes capturadas por cámaras fijas o drones para localizar y segmentar residuos (botellas, latas, envoltorios) y generar mapas de concentración de basura. Su resolución de 1280 px permite detectar objetos pequeños en escenas amplias.
- Robots de limpieza autónomos: integrado en un robot con cámara, el modelo identifica y segmenta residuos para que el brazo o el sistema de recogida actúe sobre ellos; la exportación a ONNX/TFLite facilita el despliegue en hardware embebido.
- Clasificación y recuento de residuos en plantas de reciclaje: aunque el mAP global es bajo, las clases mejor detectadas (botellas de plástico transparente, latas, tapas) permiten un recuento aproximado en cintas transportadoras o zonas de acopio.
- Aplicaciones ciudadanas de ciencia participativa: una app móvil que use el modelo (vía TFLite) para que usuarios fotografíen residuos y obtengan una etiqueta y máscara, contribuyendo a mapas colaborativos de contaminación.
- Análisis de imágenes satelitales o aéreas de baja altitud: para detectar vertidos ilegales o acumulaciones de basura en zonas rurales, usando la segmentación para estimar área afectada.
- Sistemas de alerta en entornos urbanos: cámaras de vigilancia que detectan acumulación de residuos en contenedores o calles y envían alertas a servicios de limpieza, priorizando por clase y confianza.
- Investigación en visión por computador: como línea base reproducible para experimentos de segmentación de instancias en datasets de cola larga, comparando con otras arquitecturas (Mask R-CNN, YOLOv8-seg, etc.).

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (dataset TACO, split de validación):

| Metrica | Box | Mask |
|---|---|---|
| mAP@50 | 18,3 % | 17,5 % |
| mAP@50-95 | 15,8 % | 13,7 % |
| Precision | 23,8 % | 23,0 % |
| Recall | 24,8 % | 23,6 % |

Resultados por clase (selección de las mejores y peores, según la model card):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| Aluminium blister pack | 99,5 % | 74,6 % | 100,0 % |
| Six pack rings | 82,8 % | 100,0 % | 0,0 % |
| Clear plastic bottle | 60,2 % | 43,8 % | 68,7 % |
| Wrapping paper | 49,6 % | 46,1 % | 50,0 % |
| Drink can | 48,4 % | 32,2 % | 62,2 % |
| Glass bottle | 45,4 % | 29,7 % | 54,7 % |
| Plastic bottle cap | 43,9 % | 44,1 % | 47,1 % |
| Corrugated carton | 32,1 % | 11,7 % | 50,0 % |
| Food Can | 31,8 % | 44,0 % | 50,0 % |
| Cigarette | 31,0 % | 31,8 % | 36,1 % |
| Paper cup | 30,6 % | 28,4 % | 50,0 % |
| Plastic film | 29,9 % | 22,5 % | 43,5 % |
| Foam food container | 29,0 % | 16,4 % | 25,0 % |
| Plastic straw | 28,4 % | 25,1 % | 30,0 % |
| Plastic glooves | 24,9 % | 100,0 % | 0,0 % |
| Pop tab | 22,8 % | 24,8 % | 20,0 % |
| Styrofoam piece | 19,8 % | 14,6 % | 25,0 % |
| Other plastic wrapper | 19,1 % | 19,7 % | 35,1 % |
| Single-use carrier bag | 18,2 % | 18,0 % | 27,3 % |
| Crisp packet | 18,0 % | 24,7 % | 33,3 % |
| Aluminium foil | 18,0 % | 13,4 % | 15,4 % |
| Meal carton | 17,5 % | 13,8 % | 14,3 % |
| Metal lid | 16,6 % | 13,5 % | 100,0 % |
| Aerosol | 16,6 % | 0,0 % | 0,0 % |
| Plastic lid | 16,2 % | 32,8 % | 24,4 % |
| Tissues | 15,6 % | 11,4 % | 25,0 % |
| Metal bottle cap | 12,9 % | 23,3 % | 30,0 % |
| Other carton | 11,0 % | 13,4 % | 27,3 % |
| Drink carton | 10,5 % | 15,3 % | 11,1 % |
| Unlabeled litter | 9,3 % | 12,9 % | 12,2 % |
| Disposable plastic cup | 7,8 % | 13,6 % | 16,0 % |
| Other plastic | 4,5 % | 4,7 % | 6,3 % |
| Foam cup | 4,2 % | 0,0 % | 0,0 % |
| Normal paper | 4,0 % | 7,4 % | 11,8 % |
| Plastic utensils | 3,5 % | 7,1 % | 9,1 % |
| Disposable food container | 3,4 % | 0,0 % | 0,0 % |
| Rope & strings | 3,1 % | 0,0 % | 0,0 % |
| Other plastic bottle | 2,9 % | 6,8 % | 12,5 % |
| Paper bag | 2,6 % | 0,0 % | 0,0 % |
| Squeezable tube | 1,3 % | 0,0 % | 0,0 % |
| Garbage bag | 0,1 % | 0,0 % | 0,0 % |
| Broken glass | 0,0 % | 0,0 % | 0,0 % |
| Egg carton | 0,0 % | 0,0 % | 0,0 % |
| Pizza box | 0,0 % | 0,0 % | 0,0 % |
| Plastified paper bag | 0,0 % | 0,0 % | 0,0 % |
| Other plastic container | 0,0 % | 0,0 % | 0,0 % |
| Shoe | 0,0 % | 100,0 % | 0,0 % |
| Battery | 0,0 % | 0,0 % | 0,0 % |
| Glass jar | 0,0 % | 0,0 % | 0,0 % |
| Glass cup | 0,0 % | 100,0 % | 0,0 % |
| Paper straw | 0,0 % | 100,0 % | 0,0 % |
| Tupperware | 0,0 % | 100,0 % | 0,0 % |
| Scrap metal | 0,0 % | 0,0 % | 0,0 % |
| Magazine paper | 0,0 % | 100,0 % | 0,0 % |
| Toilet tube | 0,0 % | 0,0 % | 0,0 % |
| Food waste | 0,0 % | 0,0 % | 0,0 % |
| Carded blister pack | 0,0 % | 0,0 % | 0,0 % |
| Polypropylene bag | 0,0 % | 100,0 % | 0,0 % |
| Spread tub | 0,0 % | 0,0 % | 0,0 % |
| Other plastic cup | 0,0 % | 0,0 % | 0,0 % |

La model card advierte explícitamente de que se trata de 60 clases granulares de cola larga, por lo que el mAP global es bajo; las mejores clases son six-pack rings, botellas de plástico transparente, botellas de vidrio y tapas de botella.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un modelo YOLO de segmentación de tamaño "medium" a 1280 px, se suele requerir entre 2 y 4 GB de VRAM en FP16/FP32, pero este dato no está confirmado por el autor.
- GPU recomendadas: no disponible. El entrenamiento se realizó en 1 GPU, pero no se especifica el modelo. Para inferencia, cualquier GPU consumer moderna (RTX 3060 o superior) debería ser suficiente; para despliegue en borde, TFLite permite CPU/NPU.
- Cabe en GPU consumer: sí, previsiblemente en GPUs con al menos 4 GB de VRAM (no confirmado).
- Opciones de despliegue: Ultralytics (PyTorch), ONNX Runtime, TFLite (TensorFlow Lite), y potencialmente TensorRT u OpenVINO mediante exportación desde Ultralytics.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como alternativas de la misma categoría (segmentación de instancias de residuos en TACO) podrían considerarse YOLOv8-seg, YOLOv11-seg o Mask R-CNN ajustados al mismo dataset, pero no se han encontrado resultados publicados en la información disponible para comparar directamente.

| Modelo | Parametros | Contexto/Resolucion | mAP@50 (TACO) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| taco-yolo26m-seg-1280-v1 | no disponible | 1280 px | 18,3 % (box) | AGPL-3.0 | Hugging Face |
| YOLOv8-seg (TACO) | no disponible | no disponible | no disponible | AGPL-3.0 | no disponible |
| YOLOv11-seg (TACO) | no disponible | no disponible | no disponible | AGPL-3.0 | no disponible |
| Mask R-CNN (TACO) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- mAP global muy bajo (18,3 % en caja, 17,5 % en máscara a IoU 0,5), lo que limita su uso en producción sin un ajuste adicional o un dataset más equilibrado.
- Sesgo hacia clases mayoritarias o con más ejemplos: muchas clases tienen AP@50 de 0,0 % (battery, glass jar, food waste, etc.), y algunas muestran precision 100 % con recall 0 % (six pack rings, plastic glooves, shoe, glass cup, paper straw, tupperware, magazine paper, polypropylene bag), lo que indica sobreajuste o falta de ejemplos positivos.
- Riesgo de alucinación en detección: al ser un detector, puede generar falsos positivos en escenas con objetos similares a residuos (especialmente en clases con precisión baja como corrugated carton, 11,7 %).
- Limitación de idioma: no aplica, es un modelo de visión; no procesa texto.
- Restricción de licencia: los pesos están bajo AGPL-3.0, lo que obliga a liberar el código fuente de las aplicaciones que los usen si se distribuyen. El uso comercial requiere una licencia Enterprise de Ultralytics.
- Los datos de entrenamiento (TACO) están bajo CC BY 4.0, por lo que se debe citar a los autores del dataset (Proença & Simões, 2020) si se usa el modelo.
- El modelo se entrenó con un split aleatorio de 1500 imágenes, lo que puede no representar bien la distribución real de residuos en otros entornos; se recomienda validar en el dominio de aplicación antes de desplegar.
- No se documentan técnicas de calibración de confianza ni umbrales recomendados; el usuario debe ajustar los umbrales de confianza y NMS según su caso de uso.

## Enlaces

- Hugging Face: https://huggingface.co/berkimren/taco-yolo26m-seg-1280-v1
- Dataset TACO (paper): https://doi.org/10.48550/arXiv.2003.06975
- Plataforma EVREN (entrenamiento): https://evren.ssyz.org.tr/models/u9f8927a84422/taco-yolo26m-seg-1280-v1
- Ultralytics (librería): https://github.com/ultralytics/ultralytics
- Licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.html
