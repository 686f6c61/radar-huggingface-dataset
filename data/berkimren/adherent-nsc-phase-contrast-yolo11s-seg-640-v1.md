# berkimren/adherent-nsc-phase-contrast-yolo11s-seg-640-v1

## Resumen

`adherent-nsc-phase-contrast-yolo11s-seg-640-v1` es un modelo de segmentacion de instancias basado en Ultralytics YOLO11S-SEG, entrenado por el usuario berkimren para detectar y segmentar celulas madre neurales adherentes (`nsc_cell`) en imagenes de microscopia de contraste de fase de celulas vivas. El modelo parte de pesos preentrenados en COCO y se ajusta a 640 px durante hasta 100 epocas en una unica GPU, resolviendo una tarea especifica de bioimagen: separar instancias individuales de celulas en cultivos, incluidas cocultivos con celulas endoteliales bEnd.3.

Se trata de un modelo de vision por computador de un solo dominio (microscopia), con una unica clase y un pipeline de `image-segmentation` de instancias. Su relevancia practica reside en que ofrece una linea base reproducible y ligera (variante "s" de YOLO11) para cuantificacion celular automatizada en ensayos de celulas madre neurales, con metricas de validacion publicadas y un dataset de entrenamiento abierto bajo CC BY 4.0. El repositorio ocupa 0.0 GB y no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S-SEG (Ultralytics, deteccion y segmentacion de instancias en una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada de 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `best.pt` (checkpoint PyTorch de Ultralytics) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11S-SEG de Ultralytics, un detector-segmentador de una sola etapa que predice cajas delimitadoras y mascaras de instancia (poligonos) de forma conjunta. Se inicializa desde pesos preentrenados en COCO y se ajusta a resolucion de 640 px durante hasta 100 epocas en una sola GPU. No se especifica en la informacion disponible el numero total de parametros, la composicion exacta del dataset de preentrenamiento ni si se aplicaron tecnicas de aumento de datos concretas.

Los datos de entrenamiento provienen del dataset `berkimren/adherent-nsc-phase-contrast-yoloseg` (CC BY 4.0, DOI 10.5281/zenodo.24634284), compuesto por 93 imagenes de microscopia de contraste de fase (Incucyte S3, 20x) con 5.831 instancias de celula completa de la clase `nsc_cell`, incluyendo cocultivos con celulas endoteliales bEnd.3. Las mascaras de instancia enteras se convirtieron a poligonos (ratio de area mediana de 1.00, descartando 4 fragmentos diminutos). Se mantuvo el split original `cell_pooled`: 71 imagenes de entrenamiento y 22 de validacion, divididas por campo de vision. El entrenamiento se realizo en la plataforma EVREN.

## Capacidades

- Segmentacion de instancias de celulas madre neurales adherentes en imagenes de contraste de fase.
- Deteccion de cajas delimitadoras y mascaras de poligono por instancia (una unica clase: `nsc_cell`).
- Funcionamiento en cocultivos con celulas endoteliales bEnd.3, segun los datos de entrenamiento.
- Inferencia sobre imagenes a 640 px mediante la API de Ultralytics (`model.predict(..., imgsz=640)`).
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento (thinking), vision multimodal, audio ni otras modalidades.

## Casos de uso

- Cuantificacion automatica de celulas madre neurales en ensayos de proliferacion: el modelo segmenta instancias individuales en imagenes de contraste de fase, permitiendo contar celulas y medir areas por campo de vision sin anotacion manual.
- Seguimiento en time-lapse de cultivos vivos: al estar entrenado con imagenes de Incucyte S3 (microscopia de celulas vivas), puede aplicarse cuadro a cuadro para estimar densidad y morfologia a lo largo del tiempo.
- Analisis de cocultivos con celulas endoteliales: el dataset incluye cocultivos con bEnd.3, por lo que el modelo es util para estudios de interaccion celula-celula donde solo interesa segmentar la poblacion `nsc_cell`.
- Control de calidad en laboratorio: integrado en un pipeline de adquisicion, permite marcar campos con baja densidad o morfologia anomala antes de experimentos posteriores.
- Generacion de mascaras para entrenamiento de modelos mayores: las predicciones pueden usarse como pseudoetiquetas para preanotar nuevas imagenes y reducir el coste de anotacion manual.
- Analisis de imagen en produccion cientifica: al ser un modelo ligero (variante "s"), puede ejecutarse en estaciones de trabajo con GPU de consumo para procesar lotes de imagenes de microscopia.
- Extraccion de caracteristicas morfologicas: las mascaras de instancia permiten calcular area, perimetro y forma celular para estudios fenotipicos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Box | Mask |
|---|---|---|
| mAP@50 | 68.3% (0.68294) | 67.5% |
| mAP@50-95 | 35.2% (0.35217) | 26.4% |
| Precision | 69.5% | 69.5% |
| Recall | 63.3% | 62.7% |

Por clase (unica clase `nsc_cell`):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| nsc_cell | 68.3% | 69.3% | 63.7% |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con otros modelos de segmentacion celular) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de la variante YOLO11S-SEG y la resolucion de 640 px, es esperable que quepa en GPU de consumo, aunque no se aportan cifras concretas.
- GPU recomendadas: no disponible. El entrenamiento se realizo en una unica GPU en la plataforma EVREN, sin especificar el modelo.
- Compatibilidad con GPU de consumo: no confirmada en la informacion proporcionada.
- Opciones de despliegue: Ultralytics (libreria `ultralytics`, carga de `best.pt` via `huggingface_hub`); no se mencionan exportaciones a ONNX, TensorRT, OpenVINO ni otros formatos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia de categoria, el modelo pertenece a la familia YOLO11-SEG de Ultralytics y comparte arquitectura con otras variantes de segmentacion de instancias de la misma familia, pero no se dispone de metricas de esas variantes en el contexto facilitado para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Entrenado con un dataset pequeno (93 imagenes, 71 de entrenamiento), lo que limita la generalizacion a otras lineas celulares, microscopios o condiciones de iluminacion.
- Una unica clase (`nsc_cell`): no distingue tipos celulares ni segmenta las celulas endoteliales bEnd.3 presentes en los cocultivos.
- El rendimiento en mAP@50-95 de mascara es moderado (26.4%), lo que indica precision limitada en la localizacion fina de contornos.
- Riesgo de falsos positivos y negativos en imagenes con baja densidad, solapamiento celular o artefactos de contraste de fase; no se han publicado analisis de sesgo.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del dataset (Carrillo-Barbera et al., 2026) en publicaciones derivadas.
- No se especifican requisitos de hardware, latencias ni formatos de exportacion para produccion.
- El modelo no tiene capacidades linguisticas ni multimodales; cualquier uso fuera de segmentacion de imagenes de microscopia no esta soportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/adherent-nsc-phase-contrast-yolo11s-seg-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/adherent-nsc-phase-contrast-yoloseg
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.24634284
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/faz-kontrast-mikroskobunda-yapiskan-sinir-kok-yolo11s-seg
