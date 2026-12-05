# iaac-maai/day4-group4-rc-damage-segmentation

## Resumen

El modelo `iaac-maai/day4-group4-rc-damage-segmentation` es un modelo de segmentación de instancias basado en YOLO26n-seg, desarrollado por el grupo 4 del curso AI Methods I del programa MaAI del IAAC (Instituto de Arquitectura Avanzada de Cataluña) durante el curso 2026/27. Su propósito es detectar y delimitar cinco tipos de daño en estructuras de hormigón armado: fisuras, desprendimientos, armaduras expuestas, armaduras corroídas y aplastamiento del hormigón. El modelo no pretende sustituir la inspección de un ingeniero, sino priorizar y ordenar fotografías de inspección para que un profesional revise primero las imágenes con daños más relevantes.

Se trata de un modelo pequeño (3,1 millones de parámetros) obtenido mediante fine-tuning de `yolo26n-seg.pt`, preentrenado en COCO, sobre el dataset público *Reinforced concrete structure segmentation dataset 2119* (Wang, 2026). La entrada es una imagen RGB redimensionada a 640 píxeles en su lado mayor, y la salida incluye para cada daño detectado una máscara de contorno, una caja delimitadora, la clase y la confianza.

El modelo es relevante por su carácter práctico y su enfoque en un caso de uso real de inspección de patrimonio construido, con métricas publicadas honestas que distinguen entre clases frecuentes (fisura, corrosión, con AP50 en torno a 0,8) y clases raras (desprendimiento, exposición de armadura, aplastamiento, con AP50 entre 0,22 y 0,28). Su licencia AGPL-3.0 y su reducido tamaño lo hacen desplegable en hardware modesto, aunque con limitaciones claras de precisión en las clases menos representadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26n-seg (Ultralytics), red de segmentación de instancias |
| Parametros totales | 3,1 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin componente lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | no disponible (repo de 0,0 GB; se infiere formato Ultralytics `.pt`, no confirmado) |

## Arquitectura y entrenamiento

La arquitectura es YOLO26n-seg de Ultralytics, una red de segmentación de instancias de tipo one-stage que produce simultáneamente cajas, clases y máscaras por objeto. El modelo parte de los pesos `yolo26n-seg.pt` preentrenados en COCO y se ajusta finamente sobre el dataset de daño en hormigón armado. La entrada se redimensiona a 640 píxeles en el lado mayor. El entorno de entrenamiento fue ultralytics 8.4.210, torch 2.15.0 y Python 3.12.

El entrenamiento se realizó durante 50 épocas (paciencia 15, mejor época 47), con batch de 16, tamaño de imagen 640, optimizador `auto` de Ultralytics, tasa de aprendizaje inicial de 0,01, momento 0,937, weight decay de 0,0005, aumento de datos por defecto de Ultralytics y semilla 42, sobre la GPU de un portátil Apple M4 en 90 minutos. Se probó también un tamaño de imagen de 416, que resultó 0,024 de mask mAP50 peor en validación, por lo que se mantuvo 640. El dataset de entrenamiento contiene 2.119 fotos con 3.124 polígonos (fisura 1.833, desprendimiento 282, exposición de armadura 89, corrosión de armadura 832, aplastamiento 88), dividido por grupos de duplicados (hash perceptual y características ResNet18) en 1.513 de entrenamiento, 303 de validación y 303 de test. El 77 % de las imágenes pertenecen a algún grupo de copias (volteadas, rotadas o recortadas), y se mantuvo cada grupo íntegro en un único split para evitar fuga de datos.

## Capacidades

- Segmentación de instancias de cinco clases de daño en hormigón armado: `crack`, `spalling`, `rebar_exposure`, `rebar_corrosion` y `crushing`.
- Detección y delimitación simultánea: para cada daño devuelve máscara de contorno, caja delimitadora, clase y confianza.
- Funciona sobre fotografías RGB de inspección, principalmente primeros planos de estructuras, con diversas cámaras e iluminaciones.
- Capacidad de priorización: ordena imágenes por presencia y confianza de daño para triaje previo a revisión humana.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un modelo puramente visual.
- No dispone de modo de razonamiento (thinking), visión general, audio ni otras capacidades especiales más allá de la segmentación descrita.

## Casos de uso

- Triaje de inspecciones de aparcamientos y edificios: el modelo procesa lotes de fotografías y ordena las que contienen daño con mayor confianza para que el ingeniero revise primero las más graves, reduciendo el tiempo de revisión manual.
- Monitorización de puentes y estructuras viarias: se integra en un pipeline que recibe fotos de campo y marca automáticamente fisuras y corrosión de armadura, que son las clases con mejor AP50 (0,83 y 0,78), para priorizar inspecciones in situ.
- Investigación en patologías del hormigón: permite etiquetar y cuantificar de forma preliminar la presencia de cada tipo de daño en corpus de imágenes, sirviendo como herramienta de exploración antes de la anotación manual.
- Mantenimiento preventivo de patrimonio construido: un facility manager puede cargar imágenes periódicas de un mismo elemento y detectar la aparición de fisuras o corrosión, usando el modelo como filtro previo.
- Generación de informes preliminares asistidos: el modelo produce máscaras y cajas que se superponen a las fotos originales para acompañar el informe del inspector, siempre con revisión humana de cada imagen.
- Docencia y formación en inspección estructural: sirve como ejemplo práctico de aplicación de segmentación de instancias a un problema real, con métricas publicadas y código disponible en GitHub para reproducir el flujo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test de 303 imágenes:

| Conjunto de test (303 imágenes) | mask mAP50 | mask mAP50-95 |
|---|---|---|
| YOLO26n-seg preentrenado, sin fine-tuning | 0,00 | 0,00 |
| Este modelo | 0,478 | 0,301 |

Con el umbral recomendado de 0,30: precisión 0,75 y recall 0,69.

Resultados por clase en test:

| Clase (polígonos en test) | mask AP50 | mask AP50-95 |
|---|---|---|
| crack (283) | 0,83 | 0,50 |
| spalling (34) | 0,28 | 0,16 |
| rebar_exposure (12) | 0,28 | 0,20 |
| rebar_corrosion (98) | 0,78 | 0,52 |
| crushing (11) | 0,22 | 0,12 |

En el análisis de resultados con umbral 0,30, las clases raras suelen quedar contorneadas pero mal nombradas (a menudo como corrosión de armadura): contabilizadas con cualquier clase, se encuentran 20 de 34 zonas de desprendimiento, 9 de 12 barras expuestas y 8 de 11 zonas aplastadas. De 400 contornos marcados, 62 no corresponden a ningún daño anotado, 40 de ellos fisuras (juntas, bordes, sombras). No se han publicado comparaciones con otros modelos de segmentación de daño en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida por el tamaño del modelo (3,1 M de parámetros); no se dispone de cifra oficial, pero es compatible con GPUs de gama baja y con CPU.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es sobrada; el modelo se entrenó en la GPU de un Apple M4, lo que indica que la inferencia cabe en hardware de portátil.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual e incluso en CPU para lotes pequeños.
- Opciones de despliegue: librería Ultralytics (Python), exportación a formatos soportados por Ultralytics (ONNX, TensorRT, etc., no confirmados en la información disponible); no se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el entrenamiento de 50 épocas sobre 1.513 imágenes en una GPU Apple M4 requirió 90 minutos, lo que sugiere inferencia rápida por imagen en hardware similar.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de segmentación de daño en hormigón armado en la documentación proporcionada. Como referencia interna, el propio modelo se compara con el YOLO26n-seg preentrenado sin fine-tuning (mask mAP50 de 0,00 frente a 0,478), pero no se aportan comparaciones con otras arquitecturas o modelos especializados.

| Modelo | Parámetros | Contexto | mask mAP50 (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (YOLO26n-seg fine-tuned) | 3,1 M | no aplica | 0,478 | AGPL-3.0 | Hugging Face |
| YOLO26n-seg preentrenado (sin fine-tuning) | 3,1 M | no aplica | 0,00 | AGPL-3.0 (Ultralytics) | Ultralytics |
| Otros modelos de segmentación de daño | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las clases raras (desprendimiento, exposición de armadura, aplastamiento) tienen AP50 bajo (0,22-0,28) y a menudo se confunden entre sí, especialmente con corrosión de armadura; son además las más graves, por lo que el modelo no es fiable para priorizar esos casos sin revisión humana.
- El modelo puede marcar como fisura elementos que no lo son (juntas, bordes, sombras): 40 de 62 falsos positivos corresponden a fisuras.
- No debe usarse para decisiones de seguridad estructural ni de capacidad portante, ni para declarar un elemento seguro: la ausencia de detección no implica ausencia de daño.
- No mide anchos de fisura ni áreas dañadas en m², al no haber escala en las imágenes.
- Solo aplica a hormigón armado; no es válido para fábrica, acero, madera, asfalto, ni para imágenes aéreas, térmicas o nocturnas.
- No debe usarse para tomar decisiones sobre personas.
- La licencia AGPL-3.0 impone obligaciones de copyleft para uso comercial y distribución de derivados; conviene revisar su compatibilidad con el producto o servicio.
- El modelo se entrenó con un dataset limitado (2.119 fotos, mayoritariamente primeros planos) y muestra signos de sobreajuste (la pérdida de validación se estanca mientras la de entrenamiento sigue bajando), por lo que su generalización a nuevas estructuras e iluminaciones no está garantizada.
- No se han publicado datos sobre sesgos demográficos ni geográficos del dataset más allá de su origen en datasets públicos.
- El repositorio tiene 0,0 GB y no se confirma el formato exacto de los pesos; verificar antes de desplegar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iaac-maai/day4-group4-rc-damage-segmentation
- Código del proyecto en GitHub: https://github.com/iaac-maai/Group4-day4-assignment
- Dataset de entrenamiento (Wang, 2026, Mendeley Data): https://doi.org/10.17632/2vkm6k4cfg.1
- Ultralytics (librería y modelo base YOLO26n-seg): https://github.com/ultralytics/ultralytics
