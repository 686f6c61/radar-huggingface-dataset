# Beijuka/uterine-fibroid-yolo-v2

## Resumen

Uterine-fibroid-yolo-v2 es un detector de objetos basado en YOLO, desarrollado por el usuario Beijuka, especializado en la localización de fibromas uterinos en imágenes de ecografía. El modelo parte del checkpoint base yolo26s.pt de la familia Ultralytics y se ha afinado sobre el dataset Beijuka/uterine-fibroid-ultrasound-detection-v2, que combina imágenes de Mendeley UF (licencia CC BY 4.0) y UFUV (licencia MIT). Su propósito es servir como herramienta de investigación para la detección automática de miomas en ecografías, un caso de uso de visión artificial médica donde la localización precisa de lesiones resulta crítica.

El modelo se entrenó durante 85 épocas (de 150 solicitadas) con un tamaño de imagen de 640 píxeles, semilla 42 y un tiempo total de entrenamiento de aproximadamente 22,9 minutos sobre una GPU NVIDIA RTX 2000 Ada Generation. En el conjunto de test alcanza un AP50 de 0,729 y un AP50-95 de 0,376, con una precisión de 0,709 y una sensibilidad (recall) de 0,649 en el punto de operación elegido (confianza 0,272, seleccionada sobre validación). El modelo está publicado con licencia AGPL-3.0 y solo contempla uso de investigación.

La relevancia de esta ficha radica en que se trata de un modelo muy específico de dominio médico, con métricas desglosadas por fuente de datos y por tamaño de lesión, lo que permite evaluar su comportamiento real antes de integrarlo en cualquier pipeline. No obstante, el propio autor advierte que las imágenes de test provienen del mismo hospital que las de entrenamiento y contienen calibradores del ecografista quemados en la imagen, por lo que las métricas son optimistas para ecografías sin calibradores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO (Ultralytics, base yolo26s.pt), detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en formato .pt de PyTorch; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | .pt (PyTorch, Ultralytics) |

## Arquitectura y entrenamiento

El modelo es un detector de objetos YOLO de la familia Ultralytics, inicializado desde el checkpoint yolo26s.pt y afinado para una única clase (fibroma uterino) sobre imágenes de ecografía a 640×640 píxeles. El entrenamiento se realizó con Ultralytics 8.4.227 y torch 2.8.0+cu129 sobre una NVIDIA RTX 2000 Ada Generation, durante 85 épocas con semilla 42 y un tiempo total de 22,948 minutos. El conjunto de datos de entrenamiento y validación se define en data.yaml y proviene del dataset v2, que agrega Mendeley UF (CC BY 4.0) y UFUV (MIT).

No se documentan en la información disponible detalles sobre aumentos de datos, función de pérdida concreta, ni técnicas de regularización más allá de los valores por defecto de Ultralytics. El punto de operación se fijó en una confianza de 0,272, elegida por el mejor F1 sobre validación y aplicada sin cambios al conjunto de test. El autor reporta métricas tanto con definición COCO (pycocotools) como con el validador propio de Ultralytics, que usa su propia interpolación y hasta 300 detecciones por imagen, por lo que los valores de mAP difieren ligeramente entre ambas referencias.

## Capacidades

- Detección y localización de fibromas uterinos en imágenes de ecografía, con una única clase de objeto.
- Salida de cajas delimitadoras con puntuación de confianza por detección.
- Métricas de calibración favorables: ECE de 0,025 en test, lo que indica que las confidencias se aproximan a la precisión observada.
- Funcionamiento a tamaño de imagen 640×640 con un coste de inferencia de 4,568 ms por imagen sobre RTX 2000 Ada Generation.
- Integración con el ecosistema Ultralytics (carga mediante `YOLO` y `hf_hub_download`).
- Compatibilidad con la API Myoma MAL mediante la variable `MAL_DETECTOR_WEIGHTS=hf://<repo>/model.pt`, leyendo imgsz y confianza desde deploy.json.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo.

## Casos de uso

- Apoyo a la revisión de ecografías en investigación: el modelo puede prelocalizar candidatos a fibroma sobre imágenes de ecografía a 640×640, sirviendo como segunda lectura para el investigador; su AP50 de 0,729 en test lo hace útil como filtro inicial, no como diagnóstico autónomo.
- Anotación asistida de nuevos datasets: dado su coste de inferencia bajo (4,568 ms por imagen en RTX 2000 Ada), puede preanotar grandes volúmenes de ecografías para revisión humana, acelerando la creación de conjuntos etiquetados.
- Análisis retrospectivo de cohortes: integrado en un pipeline por lotes, permite procesar estudios históricos y estimar la prevalencia de lesiones detectables, con la cautela de que la sensibilidad en test es 0,649 en el punto de operación.
- Validación de pipelines de despliegue médico: su formato .pt y su integración con Ultralytics y con la API Myoma MAL permiten probar flujos de inferencia y monitorización antes de incorporar modelos más complejos.
- Estudio de calibración y umbrales: con un ECE de 0,025 y curvas FROC publicadas (sensibilidad 0,705 a 0,5 FP/imagen; 0,764 a 1 FP/imagen), es adecuado para experimentar con la selección de umbrales según el compromiso sensibilidad/falsos positivos deseado.
- Comparación entre fuentes de datos: las métricas desglosadas por origen (Mendeley AP50 0,968 frente a UFUV AP50 0,490) permiten usar el modelo como banco de pruebas para estudiar el impacto de la variabilidad entre equipos y protocolos de ecografía.
- Investigación sobre detección de lesiones de distinto tamaño: los resultados por tamaño (AP50 0,645 en grandes, 0,963 en medianas, 1,000 en pequeñas con solo 5 cajas) sirven para analizar el comportamiento del detector según la escala de la lesión.

## Benchmarks y rendimiento

Resultados en test (definición COCO, pycocotools) y en validación, según la model card:

| Metrica | Val | Test |
|---|---|---|
| Imagenes / cajas GT | 262 / 345 | 304 / 390 |
| AP50 | 0,732 | 0,729 |
| AP75 | 0,386 | 0,350 |
| AP50-95 | 0,393 | 0,376 |
| Precision | 0,767 | 0,709 |
| Recall (sensibilidad) | 0,658 | 0,649 |
| F1 | 0,708 | 0,677 |
| Falsos positivos / imagen | 0,263 | 0,342 |
| FROC CPM | 0,760 | 0,754 |
| AUROC a nivel de imagen | 0,088 | 0,518 |
| IoU medio de fibromas encontrados | 0,700 | 0,656 |
| Error de calibracion (ECE) | 0,028 | 0,025 |

Metricas COCO adicionales en test:

| Metrica | Valor |
|---|---|
| AP_small | 0,415 |
| AP_medium | 0,537 |
| AP_large | 0,319 |
| AR1 | 0,350 |
| AR10 | 0,535 |
| AR100 | 0,560 |

Resultados por fuente en test:

| Grupo | Imagenes | Cajas GT | AP50 | Precision | Recall | F1 | FP / imagen |
|---|---|---|---|---|---|---|---|
| mendeley | 134 | 132 | 0,968 | 0,970 | 0,977 | 0,974 | 0,030 |
| ufuv | 170 | 258 | 0,490 | 0,554 | 0,481 | 0,515 | 0,588 |

Resultados por tamaño de caja mayor en test:

| Grupo | Imagenes | Cajas GT | AP50 | Precision | Recall | F1 | FP / imagen |
|---|---|---|---|---|---|---|---|
| background | 2 | 0 | – | 0,000 | 0,000 | 0,000 | 0,500 |
| large | 228 | 316 | 0,645 | 0,646 | 0,573 | 0,607 | 0,434 |
| medium | 69 | 69 | 0,963 | 0,944 | 0,971 | 0,957 | 0,058 |
| small | 5 | 5 | 1,000 | 1,000 | 1,000 | 1,000 | 0,000 |

Curva FROC en test (sensibilidad frente a falsos positivos por imagen): 0,505 a 0,125 FP/imagen; 0,585 a 0,25; 0,705 a 0,5; 0,764 a 1; 0,854 a 2; 0,913 a 4; 0,951 a 8. CPM medio: 0,754.

Validador de Ultralytics (referencia, interpolación propia y hasta 300 detecciones por imagen):

| Metrica | Val | Test |
|---|---|---|
| Precision | 0,744 | 0,709 |
| Recall | 0,687 | 0,630 |
| mAP50 | 0,747 | 0,726 |
| mAP75 | 0,378 | 0,365 |
| mAP50-95 | 0,396 | 0,375 |

No se han publicado en la información disponible comparaciones con otros modelos en forma de tabla de benchmarks frente a alternativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la model card; por el tamaño del checkpoint base (yolo26s, variante small) y el tamaño de imagen 640, es esperable que quepa en GPUs de consumo, pero el autor no publica cifras de VRAM.
- GPU de referencia del autor: NVIDIA RTX 2000 Ada Generation (entrenamiento e inferencia).
- GPU recomendadas: cualquier GPU compatible con CUDA y torch 2.8.0+cu129; el autor no documenta otras configuraciones.
- Despliegue: ecosistema Ultralytics (carga con `YOLO` y `hf_hub_download`), y API Myoma MAL mediante `MAL_DETECTOR_WEIGHTS=hf://<repo>/model.pt` con parámetros leídos de deploy.json.
- Latencia medida en RTX 2000 Ada Generation: preprocesado 0,904 ms/imagen, inferencia 4,568 ms/imagen, postprocesado 0,424 ms/imagen.
- Throughput estimado: no disponible de forma explícita; a partir de los tiempos por etapa, la inferencia pura ronda las 219 imágenes por segundo en esa GPU, sin contar pre y postprocesado.

## Comparativa con modelos similares

No se han publicado en la información disponible comparaciones con modelos alternativos de detección de fibromas uterinos en ecografía. Como referencia de categoría, el modelo se basa en la familia YOLO de Ultralytics (checkpoint yolo26s.pt), pero no se dispone de datos de otros detectores comparables entrenados sobre el mismo dataset ni de sus métricas, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Uso exclusivo de investigación: el autor indica explícitamente "Research use only"; no está validado para uso clínico ni diagnóstico.
- Sesgo de dominio: las imágenes de test provienen del mismo hospital que las de entrenamiento y contienen calibradores del ecografista quemados en la imagen, por lo que las métricas son optimistas para ecografías sin calibradores.
- Rendimiento desigual por fuente: AP50 de 0,968 en Mendeley frente a 0,490 en UFUV, lo que sugiere una fuerte dependencia del equipo, protocolo o estilo de imagen de cada fuente.
- Especificidad no fiable: el cálculo a nivel de imagen se apoya en solo 2 imágenes de fondo, por lo que la especificidad de 0,500 es meramente indicativa.
- AUROC a nivel de imagen en validación de 0,088, un valor anómalo que conviene interpretar con cautela y que contrasta con el 0,518 en test.
- Umbrales de IoU altos superan la precisión de las etiquetas: las anotaciones duplicadas del dataset coinciden a IoU 0,92–0,95, por lo que AP por encima de ~0,9 no es interpretable.
- Recall limitado en el punto de operación: sensibilidad de 0,649 en test, con 137 falsos negativos sobre 390 cajas GT; para cribado habría que desplazar el umbral hacia mayor sensibilidad, aceptando más falsos positivos.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el código que use o modifique el modelo en servicios en red; conviene revisar su compatibilidad con el producto antes de cualquier uso comercial.
- Sin datos de cuantización ni de despliegue en CPU documentados por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Beijuka/uterine-fibroid-yolo-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/Beijuka/uterine-fibroid-ultrasound-detection-v2
- Repositorio Ultralytics (librería utilizada): https://github.com/ultralytics/ultralytics
- No se han encontrado en la información disponible enlaces a papers, blogs, demos ni repositorios adicionales del autor.
