# berkimren/cervspine-c1-c7-xray-yolo11s-seg-640-v1

## Resumen

cervspine-c1-c7-xray-yolo11s-seg-640-v1 es un modelo de segmentación de instancias basado en Ultralytics YOLO11S-SEG, desarrollado por el usuario berkimren, especializado en la detección y segmentación de los procesos espinosos cervicales (C1-C7) en radiografías laterales de columna cervical. El modelo se entrenó a partir de pesos preentrenados en COCO, a una resolución de 640 píxeles y durante hasta 100 épocas sobre una única GPU.

El problema que resuelve es la identificación precisa, a nivel de píxel, de las siete vértebras cervicales en imágenes radiográficas, una tarea relevante para investigación médica, desarrollo de herramientas de asistencia diagnóstica y automatización de flujos de análisis radiológico. Su relevancia actual radica en que ofrece una línea base reproducible y ligera (variante "s") con métricas declaradas muy altas (mAP@50 de 98,4 % en caja y máscara) sobre un conjunto de datos público con anotaciones manuales.

El modelo se publica bajo licencia AGPL-3.0 (con datos de entrenamiento CC BY 4.0) y está pensado exclusivamente para uso en investigación, no para diagnóstico clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO11S-SEG (red de segmentación de instancias de una etapa, CNN) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrada 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades lingüísticas) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | .pt (checkpoint Ultralytics PyTorch; best.pt) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11S-SEG de Ultralytics, una red convolucional de una etapa para detección y segmentación de instancias que predice simultáneamente cajas delimitadoras y máscaras poligonales por objeto. Se partió de pesos preentrenados en COCO y se afinó a resolución de 640 píxeles durante hasta 100 épocas en una sola GPU, sobre la plataforma EVREN (evren.ssyz.org.tr).

El conjunto de entrenamiento es CervSpineNet-CSXA-500 (DOI 10.5281/zenodo.23538718), compuesto por 500 radiografías laterales de columna cervical con 3.500 polígonos (exactamente un objeto por nivel C1-C7 en cada imagen). Las máscaras enteras originales se convirtieron a polígonos y se mantuvo la partición original: 400 imágenes de entrenamiento y 100 de validación (provenientes del conjunto de test original). No se reporta uso de RLHF, DPO ni técnicas de decodificación especulativa, por tratarse de un modelo de visión.

## Capacidades

- Detección y segmentación de instancias de los siete procesos espinosos cervicales (C1 a C7) en radiografías laterales.
- Salida conjunta de cajas delimitadoras y máscaras poligonales por vértebra.
- Inferencia sobre imágenes individuales a 640 px mediante la API de Ultralytics (`model.predict`).
- Clasificación por nivel vertebral (7 clases), con un objeto por nivel en el dominio de entrenamiento.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).
- No dispone de modo de razonamiento, visión general, audio ni otras modalidades fuera de la segmentación de rayos X.

## Casos de uso

- Investigación en segmentación médica: servir como línea base reproducible para comparar nuevos modelos de segmentación de columna cervical sobre el conjunto CervSpineNet-CSXA-500.
- Etiquetado asistido de radiografías: preanotar polígonos de C1-C7 para acelerar la revisión manual por parte de anotadores expertos en estudios de investigación.
- Herramientas de educación radiológica: visualizar la localización de cada nivel vertebral en imágenes de ejemplo para formación, siempre con fines no clínicos.
- Automatización de pipelines de análisis de imagen: integrar la inferencia en un script de procesamiento por lotes para calcular métricas geométricas de vértebras en conjuntos de datos de investigación.
- Validación de calidad de anotaciones: detectar discrepancias entre las máscaras predichas y las anotaciones existentes para auditar conjuntos de datos.
- Prototipado rápido de aplicaciones de visión: al ser un modelo "s" ligero y de una sola etapa, permite desplegar demos interactivas de segmentación en tiempo casi real en hardware modesto.
- Benchmarking de modelos de visión médica: usar sus métricas declaradas (mAP@50 de 98,4 %) como referencia para evaluar arquitecturas alternativas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el conjunto de validación de CervSpineNet-CSXA-500 (100 imágenes):

| Metrica | Caja | Mascara |
|---|---|---|
| mAP@50 | 98,4 % | 98,4 % |
| mAP@50-95 | 82,0 % | 75,1 % |
| Precision | 97,7 % | 97,7 % |
| Recall | 98,2 % | 98,2 % |

Resultados por clase (AP@50 / Precision / Recall):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| C1 | 98,8 % | 98,8 % | 99,0 % |
| C2 | 99,0 % | 98,6 % | 99,0 % |
| C3 | 99,0 % | 98,5 % | 99,0 % |
| C4 | 98,4 % | 98,9 % | 99,0 % |
| C5 | 98,7 % | 97,6 % | 98,0 % |
| C6 | 97,5 % | 96,0 % | 95,2 % |
| C7 | 97,2 % | 95,9 % | 98,0 % |

En el `model-index` de la model card se declaran box mAP@50 = 0,9835 y box mAP@50-95 = 0,82007. No se han publicado resultados de benchmarks frente a modelos comparables en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; al ser un modelo YOLO11S-SEG a 640 px, es de esperar un consumo reducido (del orden de 1-2 GB en FP16), pero el autor no publica la cifra.
- GPU recomendadas: no especificadas. El entrenamiento se realizó en una única GPU (modelo no indicado).
- Compatibilidad con GPU de consumo: no confirmada en la información disponible, aunque el tamaño "s" y la resolución 640 px sugieren que cabría en tarjetas de gama media (RTX 3060/4060 o superiores); dato no verificado por el autor.
- Opciones de despliegue: Ultralytics (librería oficial, vía `YOLO(...).predict`); exportación a otros formatos (ONNX, TensorRT, etc.) no documentada en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la model card no incluye comparaciones con otros modelos de segmentación de columna cervical ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Uso exclusivamente en investigación: el autor indica explícitamente "research use only, not for clinical diagnosis"; no debe emplearse en decisiones clínicas.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia empresarial de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0 y exigen citar a sus autores (Nair, Sawant & Mitchell, 2026; imágenes originales de Ran et al., 2024).
- Las métricas declaradas no están verificadas (`verified: false` en el model-index) y provienen de un conjunto de validación de solo 100 imágenes.
- El modelo está entrenado con exactamente un objeto por nivel C1-C7 por imagen; su comportamiento ante imágenes con anatomía incompleta, artefactos, implantes o vistas no laterales no está documentado.
- Rendimiento ligeramente inferior en C6 y C7 (AP@50 de 97,5 % y 97,2 % frente a más del 98,4 % en niveles superiores), lo que puede reflejar mayor dificultad anatómica o menor representación.
- Riesgo de falsos positivos/negativos en dominios distintos al de entrenamiento (otros equipos de rayos X, poblaciones o resoluciones); no se documenta evaluación de generalización.
- No se especifican sesgos demográficos ni composición poblacional del conjunto de datos.
- El repositorio figura con tamaño 0.0 GB y 0 descargas, lo que sugiere una publicación muy reciente y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/berkimren/cervspine-c1-c7-xray-yolo11s-seg-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/cervspine-c1-c7-xray-yoloseg
- DOI del dataset: https://doi.org/10.5281/zenodo.23538718
- Artículo de origen de las imágenes: https://doi.org/10.1038/s41597-024-03383-0
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/boyun-omurgasi-rontgeninde-c1c7-dikenli-cikin-yolo11s-seg
