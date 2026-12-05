# iaac-maai/2627-t1-aim1-g01-building-defect-detector

## Resumen

El Building defect detector es un modelo de detección de objetos basado en YOLO26n (variante nano de Ultralytics) especializado en identificar defectos en edificios a partir de fotografías y vídeos de paredes y techos. Lo desarrolla el equipo 1 del curso AI Methods I del máster MaAI del IAAC (Institute for Advanced Architecture of Catalonia) durante el curso 2026/27, y se publica bajo licencia AGPL-3.0. Detecta cinco clases: grietas, grietas escalonadas en fábrica de ladrillo, moho, pintura desconchada y filtraciones de agua.

El modelo parte de los pesos `yolo26n.pt` preentrenados en COCO y se afina sobre 2.060 imágenes etiquetadas de defectos procedentes del dataset `senthilsk/crack_detection_dataset`. Con solo 2,5 millones de parámetros y 5,4 GFLOPs, está pensado para precribar grandes volúmenes de fotos de inspección y vídeos de recorrido, de modo que el técnico vea primero las imágenes con defectos probables. Su utilidad práctica se concentra en las dos clases de grieta, que alcanzan un rendimiento fiable (AP50 de 0,93 y 0,77); las tres clases superficiales son experimentales.

Es relevante ahora porque demuestra que un detector nano, entrenado con un conjunto de datos pequeño y ejecutable en CPU, puede sustituir filtros heurísticos clásicos en tareas de inspección del entorno construido, con una mejora sustancial frente a la línea base de OpenCV (recall de grietas de 0,92 frente a 0,45) y frente al YOLO26s sin afinar, que no detecta ninguna clase del dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26n (detector de objetos de una etapa) |
| Parametros totales | 2,5 millones (2,4 M tras la fusión de capas) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada RGB redimensionada a 640 × 640 píxeles) |
| Tipos de cuantizacion | no disponible (solo se publican pesos `model.pt` en precisión original) |
| Idiomas soportados | no aplica (modelo de visión sin componente de texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `model.pt` (Ultralytics/PyTorch, 5,5 MB) |

## Arquitectura y entrenamiento

YOLO26n es un detector de objetos de una sola etapa de la familia YOLO de Ultralytics, con 2,5 millones de parámetros y 5,4 GFLOPs por imagen a 640 × 640. El modelo base `yolo26n.pt` se preentrenó en COCO (80 clases cotidianas, ninguna de ellas un defecto de edificación) y después se afinó sobre 2.060 imágenes etiquetadas de defectos. El repositorio incluye `results.csv` (registro de entrenamiento, una fila por época) y `experiments.csv` (comparación de tres ejecuciones sobre validación), aunque la model card no detalla hiperparámetros, número de épocas ni composición exacta del dataset.

El conjunto de datos procede de `senthilsk/crack_detection_dataset` y no incluye reglas escritas de anotación; las definiciones de las cinco clases las estableció el propio equipo a partir de cómo se dibujaron las cajas. En el pipeline completo, el detector se combina con un filtro de líneas de grieta y con MobileSAM para convertir las cajas en máscaras de segmentación, lo que permite pasar de la detección a la delimitación fina del defecto en vídeo. No se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa, por tratarse de un modelo de visión.

## Capacidades

- Detección de objetos con caja delimitadora, clase y confianza para cinco clases de defecto: `crack`, `stairstep_crack`, `mold`, `water_seepage` y `peeling_paint`.
- Entrada de imagen RGB de cualquier tamaño, redimensionada internamente a 640 × 640 píxeles.
- Procesamiento de vídeo: el repositorio incluye tres vídeos anotados (`video_*.mp4`) y el pipeline integra el detector con MobileSAM para segmentar las grietas detectadas.
- Detección fiable de las dos clases de grieta (soportadas); las tres clases superficiales funcionan como indicador genérico de "posible daño superficial".
- Ejecución sin GPU: aproximadamente 30 ms por imagen en una CPU de portátil de gama alta reciente (AMD Ryzen AI 9 HX 375).
- No soporta tool calling, function calling, razonamiento multi-paso ni generación de texto: es exclusivamente un modelo de visión para detección.

## Casos de uso

- Precribado de informes de inspección: el detector procesa lotes de fotos de paredes y techos y ordena las imágenes por presencia y confianza de grietas, de modo que el inspector revisa primero las candidatas; encaja porque el recall de grietas es de 0,92.
- Análisis de vídeos de recorrido de edificios: combinado con MobileSAM en el pipeline del repositorio, convierte las cajas de grieta en máscaras para revisar un recorrido completo sin visionado manual previo.
- Mantenimiento de fachadas e interiores en facility management: se ejecuta sobre fotos periódicas de las mismas paredes para señalar posibles grietas nuevas o persistentes que requieran inspección presencial.
- Triaje en obra y reforma: sobre fotos tomadas con móvil, marca grietas en yeso, mortero, hormigón y fábrica para decidir qué zonas requieren visita de un técnico cualificado.
- Docencia y prototipado en inspección del entorno construido: al ser un modelo nano de 5,5 MB ejecutable en CPU, sirve como base para asignaturas y proyectos que necesiten un detector de defectos funcional sin infraestructura GPU.
- Filtro previo en aplicaciones móviles de campo: con unos 30 ms por imagen en CPU de portátil, puede integrarse en una app que descarte imágenes sin defectos antes de subirlas a un servidor.
- Investigación sobre detección de daño superficial: las clases `mold`, `water_seepage` y `peeling_paint` sirven como punto de partida para ampliar el dataset y mejorar su anotación, dado su rendimiento experimental actual.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test (446 imágenes), según la model card:

| Modelo (test, 446 imágenes) | Recall grieta | Precisión grieta | Recall todas las clases | mAP50 |
|---|---|---|---|---|
| Línea base: YOLO26s preentrenado en COCO, sin afinar | 0,00 | 0,00 | 0,00 | 0,00 |
| Línea base: detector de grietas por reglas (OpenCV black-hat + Otsu) | 0,45 | 0,41 | 0,34 | – |
| **Este modelo** (confianza 0,15) | **0,92** | **0,71** | **0,81** | **0,46** |

Precisión media por clase (AP50 en test):

| Clase | AP50 |
|---|---|
| `crack` | 0,93 |
| `stairstep_crack` | 0,77 |
| `mold` | 0,29 |
| `water_seepage` | 0,28 |
| `peeling_paint` | 0,05 |

Recall y precisión por clase a umbral de confianza 0,15:

| Clase | Recall | Precisión |
|---|---|---|
| `crack` | 0,92 | 0,71 |
| `stairstep_crack` | 0,74 | 0,60 |
| `mold` | 0,33 | 0,32 |
| `water_seepage` | 0,29 | 0,39 |
| `peeling_paint` | 0,21 | 0,17 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo pesa 5,5 MB y consume 5,4 GFLOPs por imagen a 640 × 640, por lo que cabe holgadamente en cualquier GPU consumer actual.
- GPU recomendadas: cualquiera con soporte CUDA; la model card reporta unos 2 ms por imagen en una RTX 5080 de portátil. GPUs de datacenter (A100, H100) no son necesarias para este tamaño de modelo.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna; también funciona sin GPU.
- CPU: unos 30 ms por imagen en un AMD Ryzen AI 9 HX 375; CPUs más antiguas o ligeras serán más lentas pero el modelo nano sigue siendo usable.
- Opciones de despliegue: la librería Ultralytics (versión 8.4.190 documentada, con torch 2.14.1 y Python 3.12) es la vía nativa; el pipeline del repositorio de GitHub añade el filtro de líneas de grieta y MobileSAM para segmentación.
- Latencia y throughput: aproximadamente 2 ms/imagen en GPU de portátil y 30 ms/imagen en CPU de gama alta reciente, según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento en grietas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (YOLO26n afinado) | 2,5 M | 640 × 640 px | Recall 0,92; precisión 0,71; AP50 0,93 | AGPL-3.0 | Hugging Face |
| YOLO26s preentrenado en COCO (sin afinar) | no disponible | 640 × 640 px | Recall 0,00; precisión 0,00 | AGPL-3.0 (Ultralytics) | Ultralytics |
| Detector de grietas por reglas (OpenCV black-hat + Otsu) | no aplica | imagen completa | Recall 0,45; precisión 0,41 | no aplica | Código propio |

No se dispone de datos de otros detectores de defectos de edificación comparables en la información proporcionada.

## Limitaciones y advertencias

- No sirve para evaluaciones de seguridad estructural: no informa de anchura, profundidad, causa ni peligrosidad de una grieta.
- Ninguna decisión sobre una propiedad (legal, de seguro, venta o alquiler) debe tomarse sin que una persona cualificada revise cada resultado; "sin detección" significa "no encontrado", nunca "sin defecto".
- Las clases superficiales (`mold`, `water_seepage`, `peeling_paint`) no son fiables: a menudo señalan la zona correcta pero con el tipo equivocado, y ningún umbral les da un recall útil; deben tratarse conjuntamente como una marca de "posible daño superficial".
- No debe usarse para contar o medir defectos superficiales individuales.
- Rendimiento degradado en imágenes muy distintas al entrenamiento: vistas de dron o satélite, imágenes térmicas, nocturnas, fachadas vistas desde lejos, o materiales como madera, metal o vidrio.
- El modelo se entrenó con 2.060 imágenes de un único dataset sin reglas de anotación documentadas; las definiciones de clase las fijó el equipo, lo que puede introducir ambigüedad en los límites entre clases.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el código que use el modelo en red; conviene revisar su compatibilidad antes de un uso comercial cerrado.
- Riesgo de alucinación en sentido de falsos positivos: el modelo puede marcar sombras, juntas entre baldosas o paneles como grietas, aunque la definición de clase excluye explícitamente esos casos.
- No se documentan sesgos demográficos ni geográficos, pero la diversidad del dataset de entrenamiento es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iaac-maai/2627-t1-aim1-g01-building-defect-detector
- Repositorio del pipeline completo en GitHub: https://github.com/iaac-maai/group1_day4_assignment
- Dataset de entrenamiento: https://huggingface.co/datasets/senthilsk/crack_detection_dataset
- Ultralytics (librería y familia YOLO): https://github.com/ultralytics/ultralytics
