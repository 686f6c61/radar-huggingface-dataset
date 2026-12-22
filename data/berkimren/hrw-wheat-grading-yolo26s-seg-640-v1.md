# berkimren/hrw-wheat-grading-yolo26s-seg-640-v1

## Resumen

`hrw-wheat-grading-yolo26s-seg-640-v1` es un modelo de segmentación de instancias basado en Ultralytics YOLO26S-SEG, entrenado por el usuario `berkimren` para clasificar y segmentar granos de trigo y materiales extraños en muestras de trigo rojo duro de invierno (HRW, hard red winter wheat). El modelo distingue 10 clases: cinco variedades de trigo (SRW, Durum, HW, HRW, HRS), dos defectos del grano (`Damaged_kernels`, `Shrunken`) y tres categorías de impurezas (`Stones`, `Sorghum`, `Dockage`).

Se entrenó a partir de pesos preentrenados en COCO, a resolución de 640 px y durante hasta 100 épocas en una sola GPU, sobre el conjunto `berkimren/hrw-wheat-grading-yoloseg` (628 imágenes de entrenamiento, 112 de validación y 30 de test, con unos 38 000 polígonos anotados). Es relevante porque automatiza una tarea de inspección de calidad agroalimentaria que tradicionalmente se realiza de forma manual, con métricas de detección altas (mAP@50 de caja del 96,7 %).

El modelo se distribuye en formato nativo de Ultralytics (`best.pt`) y su licencia AGPL-3.0 condiciona el uso comercial, que requiere licencia Enterprise de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S-SEG (Ultralytics, segmentación de instancias, variante small) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (entrada de imagen) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch Ultralytics (`best.pt`) |
| Resolucion de entrada | 640 px |
| Numero de clases | 10 |
| Pipeline | image-segmentation |
| Libreria | ultralytics |

## Arquitectura y entrenamiento

El modelo es un detector-segmentador de una sola etapa de la familia YOLO26 de Ultralytics, en su variante S-SEG, que produce simultáneamente cajas delimitadoras y máscaras de instancia por objeto. Se inicializó desde pesos preentrenados en COCO y se ajustó a resolución de 640 px durante hasta 100 épocas en una única GPU sobre la plataforma EVREN.

El conjunto de entrenamiento proviene de `berkimren/hrw-wheat-grading-yoloseg` (CC BY 4.0, DOI 10.5281/zenodo.22905434), con partición original de 628/112/30 imágenes y aproximadamente 38 000 polígonos. El autor indica que el archivo contiene cinco copias idénticas byte a byte del conjunto (eliminadas en EVREN, quedando 624/111/30), que se excluyeron 40 imágenes sin etiquetar de no-trigo y que se corrigió una errata en el nombre de clase (`Shruken` a `Shrunken`). No se documentan detalles sobre aumentos de datos, función de pérdida ni hiperparámetros más allá de los indicados.

## Capacidades

- Segmentación de instancias y detección de cajas sobre imágenes de granos de trigo y materiales extraños.
- Clasificación en 10 clases: `SRW_wheat`, `Durum_wheat`, `HW_wheat`, `HRW_wheat`, `HRS_wheat`, `Damaged_kernels`, `Shrunken`, `Stones`, `Sorghum` y `Dockage`.
- Salida simultánea de máscaras por instancia y cajas delimitadoras con puntuaciones de confianza.
- Inferencia a 640 px mediante la API de Ultralytics (`model.predict`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual de una sola pasada.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Inspección de calidad en silos y cooperativas: el modelo segmenta cada grano y cada impureza de una muestra fotografiada, permitiendo calcular proporciones de grano dañado, encogido y materias extrañas para decidir la aceptación del lote.
- Clasificación de variedades en laboratorio: distingue SRW, Durum, HW, HRW y HRS sobre la misma imagen, lo que agiliza la verificación de la variedad declarada por el proveedor.
- Control de impurezas en línea de recepción: con las máscaras de `Stones`, `Sorghum` y `Dockage` se puede estimar el porcentaje de materias extrañas exigido por las normas de comercialización.
- Automatización de la inspección visual manual: sustituye el conteo manual de granos dañados o encogidos sobre bandejas de muestra, reduciendo el tiempo por muestra y la variabilidad entre operadores.
- Análisis de imágenes de campo o de cámara móvil: al ser un modelo small a 640 px, puede desplegarse en equipos con GPU modesta o en dispositivos de borde para capturas puntuales.
- Generación de datasets anotados: las máscaras predichas pueden servir como preanotación para revisión humana en nuevos lotes o variedades, acelerando la ampliación del conjunto de datos.
- Integración en pipelines de trazabilidad: las métricas por clase (proporción de `Damaged_kernels`, `Shrunken`, `Dockage`) pueden registrarse por lote para auditorías de calidad.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Caja | Mascara |
|---|---|---|
| mAP@50 | 96,7 % | 95,3 % |
| mAP@50-95 | 83,0 % | 62,5 % |
| Precision | 93,3 % | 92,4 % |
| Recall | 91,3 % | 90,5 % |

Resultados por clase (AP@50, precision, recall):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| SRW_wheat | 99,2 % | 99,5 % | 86,9 % |
| Durum_wheat | 98,8 % | 91,4 % | 98,5 % |
| Stones | 98,8 % | 95,7 % | 97,4 % |
| Sorghum | 98,7 % | 98,3 % | 97,1 % |
| HW_wheat | 97,7 % | 91,4 % | 97,6 % |
| HRW_wheat | 96,5 % | 95,9 % | 80,7 % |
| Dockage | 94,5 % | 85,8 % | 90,8 % |
| Damaged_kernels | 93,9 % | 96,9 % | 79,8 % |
| Shrunken | 93,1 % | 90,8 % | 84,3 % |
| HRS_wheat | 89,2 % | 78,3 % | 78,3 % |

El model-index solo registra las métricas de caja (mAP@50 = 0,96659 y mAP@50-95 = 0,8303) sobre el conjunto `berkimren/hrw-wheat-grading-yoloseg`. No se han publicado comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de la variante S y la resolución de 640 px, es un modelo ligero apto para GPU de gama media, aunque el dato exacto no está documentado.
- GPU recomendadas: no disponibles en la documentación; el entrenamiento se realizó en una sola GPU no especificada.
- Compatibilidad con GPU de consumo: previsiblemente sí (variante small a 640 px), aunque no se confirma en la información proporcionada.
- Opciones de despliegue: Ultralytics (PyTorch), con exportación a los formatos soportados por Ultralytics (ONNX, TensorRT, etc.) no documentada en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de otros modelos de segmentación de trigo comparables en la información proporcionada. Como referencia de categoría, el propio autor cita el trabajo VRI-YOLO11 (Olagunju, Caragea y Li, 2026) como origen del conjunto de datos, pero no se ofrecen métricas de ese modelo para comparar.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hrw-wheat-grading-yolo26s-seg-640-v1 | no disponible | no aplica | mAP@50 caja 96,7 %; máscara 95,3 % | AGPL-3.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics, según indica el propio autor.
- Las métricas son declaradas por el autor y figuran como no verificadas en el model-index.
- El conjunto de validación es pequeño (112 imágenes) y el de test muy reducido (30 imágenes), lo que limita la fiabilidad estadística de los resultados, especialmente en clases con recall bajo como `HRS_wheat` (78,3 %) y `HRW_wheat` (80,7 %).
- La clase `HRW_wheat`, que da nombre al modelo, presenta el recall más bajo entre las variedades de trigo (80,7 %), lo que puede infrarrepresentar granos de esa variedad en producción.
- El modelo está especializado en una única tarea y dominio (granos de trigo rojo duro de invierno sobre fondo controlado); no se documenta su comportamiento con otras condiciones de iluminación, fondos o especies.
- No se documentan sesgos, riesgos de alucinación (no aplica a un modelo de visión) ni límites de idioma (no aplica).
- El archivo del conjunto de datos contiene copias duplicadas byte a byte según el autor, lo que puede afectar a la reproducibilidad si se reentrena sin depurar.
- No se especifican requisitos de hardware ni latencias, por lo que el dimensionamiento en producción debe medirse empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/hrw-wheat-grading-yolo26s-seg-640-v1
- Conjunto de datos: https://huggingface.co/datasets/berkimren/hrw-wheat-grading-yoloseg
- DOI del conjunto de datos: https://doi.org/10.5281/zenodo.22905434
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/sert-kirmizi-kislik-bugday-tane-siniflandirma-yolo26s-seg
