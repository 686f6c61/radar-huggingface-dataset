# connormccullough/weld-defect-yolo26s

## Resumen

weld-defect-yolo26s es un modelo de deteccion de objetos basado en la arquitectura YOLO26s de Ultralytics, entrenado por Connor McCullough para identificar defectos en fotografias de soldaduras tomadas con camaras convencionales (incluidos telefonos moviles). El modelo localiza mediante cajas delimitadoras cuatro tipos de defectos (grietas, porosidad, salpicaduras y sobre-refuerzo) y ademas clasifica la soldadura como buena o mala en seis clases en total.

Su relevancia principal es metodologica: el autor detecto que el dataset publico original de Roboflow (3.170 imagenes) contenia numerosos duplicados con fuga de datos entre train y test, los depuro mediante perceptual hashing y reentreno el modelo, ofreciendo metricas mucho mas honestas que el modelo original. Es un proyecto docente y de inspeccion asistida, no un sustituto de un inspector certificado. El repositorio pesa unos 0,1 GB y se distribuye en formato PyTorch (.pt) con la libreria Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s (Ultralytics), detector de objetos en una etapa |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplicable (modelo de vision, no LLM) |
| Tipos de cuantizacion | no disponible (solo pesos FP32/FP16 en .pt) |
| Idiomas soportados | no aplicable |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt), compatible con exportacion ONNX (tag onnx en el repo) |

## Arquitectura y entrenamiento

El modelo parte de YOLO26s preentrenado en COCO y se ajusta (fine-tuning) durante 100 epocas sobre imagenes de 640 px con batch size 16, semilla 42 y las aumentaciones por defecto de Ultralytics (desactivando mosaic en las ultimas 10 epocas). El entrenamiento completo tardo unos 35 minutos en una T4 gratuita de Google Colab, lo que da idea del coste computacional reducido.

El dato mas destacable esta en el tratamiento de datos: el dataset publico original tenia 3.170 imagenes de seis clases, pero el fingerprinting con perceptual hashing revelo que solo 1.217 eran unicas, con 150 grupos de duplicados presentes simultaneamente en train y test. Ademas, 45 ficheros de etiquetas mezclaban anotaciones de poligono y caja, lo que hace que YOLO los descarte silenciosamente. Tras limpiar y redividir los datos 70/15/15 (851 train, 183 validacion, 183 test), el modelo alcanza un mAP50 real de 0,585 frente al 50,3% inflado del modelo original del dataset.

## Capacidades

- Deteccion de objetos en imagenes de soldaduras con seis clases: Bad Welding, Spatters, Porosity, Crack, Good Welding y Excess Reinforcement.
- Funciona con fotos de camaras normales o telefonos moviles; no es compatible con imagenes de rayos X.
- Salida estandar de Ultralytics: cajas delimitadoras, clases y puntuaciones de confianza; exportable a ONNX.
- Umbral de confianza recomendado de 0,4 o superior para reducir falsos positivos.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un detector de vision puro.

## Casos de uso

- Inspeccion visual asistida de soldaduras en taller: un tecnico fotografía la cordón de soldadura con el movil y el modelo marca zonas sospechosas (grietas, porosidad, salpicaduras) como segunda opinion antes de la inspeccion formal.
- Control de calidad en pequenas talleres o fabricacion metalica: filtrado rapido de piezas con soldaduras claramente defectuosas antes de pasar por inspeccion no destructiva costosa.
- Documentacion y trazabilidad: generacion automatica de reportes con cajas sobre defectos detectados en fotos de obra o produccion.
- Formacion de inspectores junior: uso como herramienta pedagogica para discutir detecciones y falsos positivos en sesiones de entrenamiento.
- Prototipado de sistemas de vision industrial: base de partida para pipelines de deteccion de defectos en robots de inspeccion o estaciones fotograficas fijas, integrable con Ultralytics y ONNX.
- Investigacion sobre calidad de datasets: ejemplo practico de como la deduplicacion con perceptual hashing y la separacion correcta de splits cambia las metricas reales de un modelo.

## Benchmarks y rendimiento

Resultados sobre 171 imagenes de test nunca vistas durante el entrenamiento (tras la limpieza de duplicados):

| Clase | mAP50 | Precision | Recall |
|---|---|---|---|
| Bad Welding | 0,746 | 0,724 | 0,667 |
| Spatters | 0,706 | 0,737 | 0,623 |
| Porosity | 0,616 | 0,667 | 0,585 |
| Crack | 0,551 | 0,642 | 0,509 |
| Good Welding | 0,525 | 0,646 | 0,529 |
| Excess Reinforcement | 0,365 | 0,544 | 0,296 |
| Total | 0,585 | 0,660 | 0,535 |

mAP50-95: 0,326. En validacion obtuvo 0,582 de mAP50, coherente con el numero de test, lo que sugiere que la fuga de datos quedo sustancialmente mitigada. Latencia de inferencia: entre 5 y 11 ms por imagen en una NVIDIA T4.

## Requisitos de hardware

- VRAM para inferencia: minima; un detector YOLO de tamano "s" a 640 px funciona con menos de 4 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna; el autor reporta inferencia en T4 (5-11 ms/imagen). Tambien funciona en RTX 3060/4060 o superiores, e incluso en CPU con latencias mayores.
- Consumer GPUs: sobradamente compatible; no requiere A100 ni H100. El propio entrenamiento se hizo en una T4 gratuita de Colab.
- Despliegue: libreria Ultralytics (PyTorch) como via principal; exportacion ONNX posible segun los tags del repo (no documentada en la model card); compatible con espacios de Hugging Face (existe una demo en Spaces).
- Latencia: 5-11 ms por imagen en T4, suficiente para inspeccion en tiempo casi real.

## Comparativa con modelos similares

| Modelo | Tarea | Datos | mAP50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| weld-defect-yolo26s | Defectos de soldadura (6 clases) | 851 train (deduplicado) | 0,585 (test limpio) | AGPL-3.0 | Hugging Face + demo en Spaces |
| Modelo original del dataset Roboflow | Defectos de soldadura | 3.170 imagenes (con duplicados y fuga train/test) | 0,503 (inflado por contaminacion) | CC BY 4.0 (datos) | Roboflow Universe |
| YOLO26s base (Ultralytics, COCO) | Deteccion general de objetos | COCO | no aplicable a este dominio | AGPL-3.0 | Ultralytics |

No hay otros modelos comparables de deteccion de defectos de soldadura publicados con metricas auditadas en la informacion disponible.

## Limitaciones y advertencias

- La deduplicacion no fue perfecta: una segunda pasada detecto copias volteadas y rotadas que el hashing perceptual no capto (833 imagenes unicas reales frente a 1.217 estimadas), y algunas de esas copias siguen en el split de test, por lo que el rendimiento en el mundo real sera algo inferior al de la tabla.
- Excess Reinforcement es la clase mas debil: recall de solo 0,296 y tendencia a confundir salpicaduras con sobre-refuerzo.
- Las cajas de Crack suelen cubrir todo el cordon de soldadura en lugar de solo la linea de grieta, herencia del etiquetado original.
- El dataset contiene graficos web con flechas, texto o marcas de agua; en una imagen de test alguien habia escrito "Crack" con tiza junto a la soldadura, por lo que el modelo puede estar aprendiendo pistas espurias.
- No funciona con imagenes de rayos X ni con otras modalidades no destructivas; solo fotografia visible.
- Licencia AGPL-3.0 (heredada de Ultralytics): impone obligaciones de codigo fuente si se ofrece como servicio; verificar compatibilidad antes de uso comercial cerrado.
- Riesgo de sesgo por el tamano muy reducido del dataset (851 imagenes de entrenamiento) y por la composicion del mismo (fuente unica de Roboflow).
- El propio autor advierte: usar como segunda opinion; no sustituye a un inspector de soldadura certificado.

## Enlaces

- Model card: https://huggingface.co/connormccullough/weld-defect-yolo26s
- Demo interactiva: https://huggingface.co/spaces/connormccullough/weld-defect-demo
- Dataset original (Roboflow Universe, CC BY 4.0): https://universe.roboflow.com/weld-detection/weld-defect-zjejp/dataset/1
- Documentacion de Ultralytics YOLO26: https://docs.ultralytics.com/models/yolo26/
- Web del autor: https://connormccullough.me
