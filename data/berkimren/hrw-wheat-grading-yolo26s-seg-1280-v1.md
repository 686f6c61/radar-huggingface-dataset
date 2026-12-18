# berkimren/hrw-wheat-grading-yolo26s-seg-1280-v1

## Resumen

El modelo `hrw-wheat-grading-yolo26s-seg-1280-v1`, publicado por el usuario berkimren, es un modelo de segmentación de instancias basado en la arquitectura YOLO26S-SEG de Ultralytics, entrenado específicamente para la clasificación de calidad de granos de trigo rojo duro de invierno (HRW, por sus siglas en inglés). El modelo segmenta y clasifica cada grano o material extraño presente en una imagen en un total de 10 clases: piedras, granos encogidos, trigo HRW, HRS, HW, SRW, trigo duro, sorgo, granos dañados y materias extrañas (dockage).

El modelo se entrenó a partir de pesos preentrenados en COCO durante 200 épocas con imágenes de resolución 1280 píxeles en una única GPU. Su relevancia radica en que ofrece una solución de visión por computador muy especializada para el sector agrícola y de control de calidad de granos, con métricas de validación muy altas (mAP@50 de caja del 98,1 %), aunque su aplicación práctica está condicionada por el método de captura de las imágenes de entrenamiento y por la licencia AGPL-3.0 que hereda de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S-SEG (Ultralytics), segmentación de instancias |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, no de texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`, librería Ultralytics) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S-SEG de Ultralytics, una red de segmentación de instancias de una sola etapa que extiende el detector YOLO con cabezas de máscara para producir polígonos por instancia. Se partió de pesos preentrenados en COCO y se realizó un ajuste fino durante 200 épocas a resolución de 1280 píxeles, en una única GPU, sobre el conjunto de datos "Annotated Image Dataset: VRI-YOLO11 - An Optimized YOLO-Based Model for Hard Red Winter Wheat Grading" (CC BY 4.0, DOI 10.5281/zenodo.22905434).

El conjunto de datos conserva la partición original de fuente (624 imágenes de entrenamiento, 111 de validación y 30 de test, tras eliminar 5 copias idénticas byte a byte), con 38.018 polígonos anotados. Se excluyeron 40 imágenes sin etiquetar que no eran de trigo y se corrigió un error tipográfico en el nombre de la clase "Shrunken" (originalmente "Shruken"). El entrenamiento y la preparación del conjunto de datos se realizaron en la plataforma EVREN. No se dispone de información sobre técnicas de aumento de datos, función de pérdida específica ni otros detalles de entrenamiento más allá de los indicados.

## Capacidades

- Segmentación de instancias de granos de trigo y materiales extraños en imágenes, con máscaras por instancia y clasificación en 10 clases.
- Detección de objetos (cajas delimitadoras) además de máscaras de segmentación.
- Clasificación de variedades de trigo: HRW, HRS, HW, SRW y trigo duro.
- Detección de defectos y materias extrañas: piedras, granos encogidos, granos dañados, sorgo y dockage (materias extrañas).
- Inferencia sobre imágenes de alta resolución (1280 píxeles) gracias al tamaño de entrada con el que fue entrenado.
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling, agentes ni procesamiento de audio o vídeo (más allá del procesamiento fotograma a fotograma).

## Casos de uso

- **Control de calidad en silos y plantas de recepción de grano**: el modelo puede analizar fotografías de muestras de trigo tomadas sobre fondo negro mate para estimar la proporción de granos dañados, encogidos y materias extrañas, sustituyendo parte de la inspección manual.
- **Clasificación varietal en laboratorio**: permite distinguir entre trigo HRW, HRS, HW, SRW y trigo duro en muestras fotografiadas, lo que resulta útil para verificar la pureza varietal de lotes.
- **Detección de contaminantes en cadenas de suministro**: la segmentación de piedras, sorgo y dockage permite cuantificar la presencia de impurezas antes de la molienda o la exportación.
- **Automatización de la inspección en básculas de recepción**: integrado en una cámara fija sobre una tolva o cinta, el modelo puede generar alertas cuando la proporción de granos dañados o materias extrañas supera un umbral.
- **Generación de datasets etiquetados de forma semiautomática**: las máscaras producidas por el modelo pueden servir como preanotaciones para revisión humana en nuevos conjuntos de datos agrícolas.
- **Monitorización de la calidad en la cadena de almacenamiento**: el modelo permite comparar la evolución de la calidad del grano almacenado mediante muestreos fotográficos periódicos.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo en la model card (no verificados):

| Metrica | Caja | Mascara |
|---|---|---|
| mAP@50 | 98,1 % | 98,3 % |
| mAP@50-95 | 88,4 % | 81,9 % |
| Precision | 96,3 % | 96,3 % |
| Recall | 96,4 % | 96,5 % |

Resultados por clase (AP@50, precisión, exhaustividad):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| Stones | 99,4 % | 97,7 % | 99,2 % |
| Sorghum | 99,1 % | 97,9 % | 99,3 % |
| Durum_wheat | 99,1 % | 95,3 % | 98,5 % |
| SRW_wheat | 99,0 % | 97,7 % | 96,4 % |
| HRS_wheat | 98,7 % | 98,2 % | 95,9 % |
| HW_wheat | 98,7 % | 98,9 % | 97,8 % |
| HRW_wheat | 98,5 % | 96,8 % | 96,4 % |
| Damaged_kernels | 97,5 % | 96,9 % | 91,9 % |
| Dockage | 96,2 % | 93,0 % | 97,9 % |
| Shrunken | 95,2 % | 90,3 % | 90,4 % |

La clase más débil es Shrunken (granos encogidos), con un AP@50 del 95,2 %.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible en la información proporcionada; por el tamaño de entrada (1280 píxeles) y la arquitectura YOLO26S-SEG, es esperable que requiera varios GB de VRAM, pero no se especifica.
- **GPU recomendadas**: no disponible; el entrenamiento se realizó en una única GPU sin especificar el modelo.
- **Compatibilidad con GPU de consumo**: no confirmada en la información disponible.
- **Opciones de despliegue**: la model card muestra únicamente inferencia con la librería `ultralytics` en Python mediante `YOLO(...).predict("image.jpg", imgsz=1280)`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia, el propio autor cita el trabajo "VRI-YOLO11 - An Optimized YOLO-Based Model for Hard Red Winter Wheat Grading", que da nombre al conjunto de datos, pero no se ofrecen métricas de ese modelo ni de otros alternativos para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- **Condiciones de captura muy específicas**: las imágenes de entrenamiento se tomaron con un único teléfono móvil sobre fondo negro mate; el autor recomienda revalidar el modelo con otras iluminaciones y fondos antes de usarlo en producción.
- **Clase más débil**: Shrunken (granos encogidos) presenta el peor rendimiento (AP@50 del 95,2 %, precisión del 90,3 % y exhaustividad del 90,4 %).
- **Riesgo de alucinación**: como todo modelo de detección/segmentación, puede producir falsos positivos y máscaras imprecisas en escenas fuera de su dominio de entrenamiento.
- **Licencia AGPL-3.0**: los pesos heredan la licencia AGPL-3.0 de Ultralytics YOLO26; el uso comercial requiere una licencia Enterprise de Ultralytics.
- **Licencia de los datos**: el conjunto de datos de entrenamiento es CC BY 4.0 y exige citar a los autores (Olagunju, Caragea y Li, 2026).
- **Tamaño del conjunto de test reducido**: solo 30 imágenes de test, lo que limita la robustez estadística de las métricas reportadas.
- **Sin información sobre cuantización ni requisitos de hardware**: no se proporcionan datos para planificar despliegues en dispositivos concretos.
- **Idiomas**: no aplica (modelo de visión); no se indica soporte multilingüe ni de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/hrw-wheat-grading-yolo26s-seg-1280-v1
- Plataforma EVREN (modelo): https://evren.ssyz.org.tr/models/u9f8927a84422/hrw-wheat-grading-yolo26s-seg-1280-v1
- Conjunto de datos (Zenodo): https://doi.org/10.5281/zenodo.22905434
- Repositorio Ultralytics: no incluido en la información proporcionada.
