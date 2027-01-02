# berkimren/sar-oil-slick-cantarell-yolo11s-seg-640-v1

## Resumen

`berkimren/sar-oil-slick-cantarell-yolo11s-seg-640-v1` es un modelo de segmentación de instancias basado en Ultralytics YOLO11S-SEG, entrenado para detectar y delimitar manchas de petróleo (oil slicks) en imágenes de radar de apertura sintética (SAR) de Sentinel-1 sobre el campo Cantarell, en el golfo de México. Lo publica el usuario de Hugging Face `berkimren` como línea base reproducible, no como detector finalizado: el propio autor advierte de que las métricas son bajas.

El modelo resuelve una tarea concreta de vigilancia marítima: separar la mancha de hidrocarburo del fondo marino en imágenes SAR de 800x600 px, distinguiendo entre vertidos y afloramientos naturales (aunque ambos se agrupan en una única clase `oil_slick`). Se entrenó a 640 px desde pesos preentrenados en COCO, hasta 100 épocas, en una sola GPU sobre la plataforma EVREN, con un conjunto de 173 imágenes y 1.834 polígonos.

Su relevancia es la de un punto de partida abierto y documentado para quien quiera construir un sistema de detección de vertidos con SAR: publica dataset, pesos, métricas desglosadas por caja y máscara, y licencia AGPL-3.0 (con la implicación comercial que ello conlleva por el uso de Ultralytics).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S-SEG (Ultralytics), segmentación de instancias, backbone y cabeza en un solo modelo |
| Parametros totales | no disponible (variante "S" de YOLO11; el autor no publica el recuento exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrada 640 px) |
| Tipos de cuantizacion | no disponible (pesos `.pt` de PyTorch; cuantizaciones no publicadas) |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch `.pt` (`best.pt`), cargado con `ultralytics` |

## Arquitectura y entrenamiento

Se trata de un YOLO11S-SEG de Ultralytics, es decir, un detector de una sola etapa con rama de segmentación de instancias que predice cajas y máscaras por objeto en una única pasada. Se partió de pesos preentrenados en COCO y se ajustó a 640 px durante un máximo de 100 épocas en una sola GPU sobre la plataforma EVREN. No se documentan innovaciones técnicas adicionales, funciones de pérdida modificadas ni técnicas de post-procesado específicas.

Los datos provienen del dataset `berkimren/sar-oil-slick-cantarell-yoloseg` (CC BY 4.0, DOI 10.5281/zenodo.22728926): 173 imágenes Sentinel-1 SAR de 800x600 px del campo Cantarell (golfo de México), tomadas entre enero y septiembre de 2020, con 1.834 polígonos de manchas de petróleo que agrupan vertidos y afloramientos naturales en una sola clase. Las máscaras se convirtieron a polígonos descartando partes menores de 20 px, los huecos se unieron al contorno mediante un puente y se mantuvo la partición por escena original (108 / 43 / 22 imágenes de train / val / test). La mediana de IoU entre polígonos y máscaras originales es 0,94, y baja en manchas finas o fragmentadas. El número total de tokens o de pasos de entrenamiento no está disponible.

## Capacidades

- Segmentación de instancias de manchas de petróleo en imágenes SAR de Sentinel-1, con una única clase `oil_slick`.
- Predicción simultánea de cajas delimitadoras y máscaras binarias por instancia.
- Inferencia sobre imágenes de 640 px con la API de Ultralytics (`YOLO(...).predict(...)`).
- Ejecución en una sola GPU, incluida GPU de consumo, dado el tamaño de la variante S.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de texto.
- No hay soporte multilingüe ni procesamiento de lenguaje: es exclusivamente un modelo de visión.
- Capacidad de integración en pipelines de datos geoespaciales mediante descarga desde Hugging Face con `hf_hub_download`.

## Casos de uso

- Vigilancia marítima de vertidos: el modelo segmenta manchas de hidrocarburo en escenas Sentinel-1 de 800x600 px, lo que permite generar alertas tempranas sobre episodios de contaminación en zonas de extracción como el campo Cantarell.
- Línea base para investigación en detección SAR: al publicar código de carga, dataset y métricas desglosadas, sirve como referencia reproducible para comparar arquitecturas o estrategias de aumento de datos en segmentación de manchas.
- Etiquetado asistido (pre-anotación): las máscaras predichas pueden usarse como propuesta inicial para anotadores humanos, reduciendo el tiempo de creación de nuevos conjuntos de datos, siempre que se revise manualmente dada la precisión moderada.
- Monitorización de plataformas y buques en zonas de extracción: combinando las máscaras con metadatos de escena (fecha, georreferenciación) se pueden construir series temporales de superficie afectada por manchas.
- Detección de afloramientos naturales frente a vertidos: aunque el modelo no distingue la causa, la segmentación de manchas sirve como primer filtro en estudios que después aplican criterios geométricos o de contexto para separar origen natural y antropogénico.
- Prototipado en entornos con recursos limitados: al ser una variante S de YOLO11 entrenada a 640 px, puede desplegarse en una estación de trabajo con GPU de consumo para validar un flujo completo antes de invertir en modelos mayores.
- Integración en cuadros de mando geoespaciales: las salidas de Ultralytics (cajas y máscaras) se exportan a GeoJSON o GeoPackage para superponerlas en un SIG junto a límites de concesiones y trayectorias de buques.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Métrica | Box | Mask |
|---|---|---|
| mAP@50 | 32,3 % | 28,0 % |
| mAP@50-95 | 15,1 % | 11,6 % |
| Precision | 40,5 % | 37,5 % |
| Recall | 36,8 % | 30,6 % |

Por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| oil_slick | 32,4 % | 40,8 % | 37,0 % |

Conjunto de evaluación: `berkimren/sar-oil-slick-cantarell-yoloseg`, partición de validación con 43 imágenes (partición por escena). Los valores de `model-index` coinciden con los de la tabla para box mAP@50 (0,32284) y box mAP@50-95 (0,15069). No se han publicado resultados de benchmarks en la información disponible para comparar con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para una variante S de YOLO11 a 640 px cabe holgadamente en GPU de consumo (del orden de pocos GB, aunque el autor no publica mediciones).
- GPU recomendadas: cualquier GPU con soporte CUDA; el entrenamiento se realizó en una sola GPU (modelo no especificado).
- Cabe en GPU de consumo: sí, al tratarse de YOLO11S-SEG; no se detalla el modelo exacto ni la VRAM medida.
- Opciones de despliegue: Ultralytics (`ultralytics` con PyTorch); exportación a otros formatos (ONNX, TensorRT) no está documentada en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado en la información disponible modelos comparables de segmentación de manchas de petróleo en SAR con los que contrastar parámetros, contexto, rendimiento o licencia. Alternativas genéricas de segmentación de instancias (por ejemplo, otras variantes de YOLO11-SEG o modelos tipo Mask R-CNN) no están evaluadas sobre este dataset en la documentación facilitada, por lo que no se ofrece tabla comparativa.

## Limitaciones y advertencias

- Métricas bajas: el autor indica explícitamente que debe tratarse como línea base y no como detector terminado (box mAP@50 del 32,3 % y mask mAP@50 del 28,0 %).
- Clase única: agrupa vertidos y afloramientos naturales bajo la etiqueta `oil_slick`, por lo que no distingue el origen de la mancha.
- Generalización limitada: entrenado y evaluado solo con imágenes del campo Cantarell (enero-septiembre de 2020) y con 173 imágenes; no hay evidencia de rendimiento en otras zonas, sensores o condiciones.
- Datos de entrenamiento de pequeño tamaño y con artefactos de anotación: partes menores de 20 px descartadas, huecos unidos mediante puente y mediana de IoU polígono-máscara de 0,94, menor en manchas finas o rotas, lo que introduce ruido en las etiquetas.
- Riesgo de alucinación en el sentido de falsos positivos y falsos negativos: con precisión y recall alrededor del 37-40 % en box, se esperan tanto detecciones espurias como manchas no detectadas.
- Licencia restrictiva para uso comercial: los pesos son AGPL-3.0 por haber sido producidos con Ultralytics YOLO; el uso comercial requiere una licencia Enterprise de Ultralytics.
- Datos bajo CC BY 4.0: si se reutiliza el dataset o se cita el modelo, debe atribuirse a los autores del dataset (Garcia, J. R. M., 2026, DOI 10.5281/zenodo.22728926).
- No se documentan cuantizaciones ni formatos de exportación, por lo que el despliegue en entornos sin PyTorch no está soportado en la información disponible.
- Repositorio sin descargas ni likes en el momento de la consulta y tamaño de repo de 0,0 GB, lo que sugiere una publicación muy reciente o incompleta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/sar-oil-slick-cantarell-yolo11s-seg-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/sar-oil-slick-cantarell-yoloseg
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.22728926
- Ficha del entrenamiento en EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/sar-uydu-goruntusunde-petrol-tabakasi-bolutle-yolo11s-seg
