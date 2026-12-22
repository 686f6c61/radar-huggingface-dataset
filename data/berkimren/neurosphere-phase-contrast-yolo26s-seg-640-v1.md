# berkimren/neurosphere-phase-contrast-yolo26s-seg-640-v1

## Resumen

`neurosphere-phase-contrast-yolo26s-seg-640-v1` es un modelo de segmentación de instancias basado en Ultralytics YOLO26S-SEG, desarrollado por el usuario berkimren y publicado en Hugging Face. Resuelve la detección y segmentación automática de neuroesferas (agregados de células madre neurales de ratón) en imágenes de microscopía de contraste de fase de células vivas, una tarea habitual en cultivos de células madre donde el etiquetado manual es costoso y subjetivo.

El modelo se entrenó desde pesos preentrenados en COCO a una resolución de 640 px durante hasta 100 épocas en una única GPU, sobre un conjunto de 96 imágenes de un Incucyte S3 (10x, 2,48 µm/px, día 4 in vitro) con 1.200 neuroesferas anotadas. Es relevante porque ofrece una línea base reproducible y ligera para pipelines de análisis de imagen en biología, con métricas de validación publicadas (mAP@50 de caja del 94,9 % y de máscara del 90,2 %).

Su licencia AGPL-3.0 (derivada del uso de Ultralytics YOLO) condiciona el uso comercial, que requiere una licencia Enterprise de Ultralytics. El modelo tiene un tamaño de repositorio de 0,0 GB según los metadatos de Hugging Face y 13 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S-SEG (Ultralytics, segmentación de instancias) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades de texto) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | best.pt (formato Ultralytics PyTorch) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S-SEG de Ultralytics, una red de segmentación de instancias de una sola etapa que predice simultáneamente cajas delimitadoras y máscaras de instancia a partir de una imagen de entrada de 640 px. Se inicializó desde pesos preentrenados en COCO y se ajustó durante hasta 100 épocas en una única GPU sobre el conjunto `berkimren/neurosphere-phase-contrast-yoloseg`.

Los datos de entrenamiento provienen de imágenes de contraste de fase de células madre neurales de ratón (Incucyte S3, 10x, 2,48 µm/px, día 4 in vitro) con 96 imágenes y 1.200 neuroesferas. Las máscaras de instancia enteras se convirtieron a polígonos (ratio mediano de área polígono/máscara de 1,00). Se mantuvo la partición original por pocillos: 64 imágenes de entrenamiento y 32 de validación (pocillos B4 y B6, el conjunto de test original). Solo se etiquetaron como neuroesferas los agregados compactos y de bordes suaves. El entrenamiento se realizó en la plataforma EVREN. No se detallan en la información disponible innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Segmentación de instancias de neuroesferas en imágenes de microscopía de contraste de fase.
- Detección de cajas delimitadoras asociadas a cada instancia segmentada.
- Clasificación de una única clase: `neurosphere`.
- Procesamiento de imágenes a resolución de 640 px.
- Inferencia mediante la librería Ultralytics (API `YOLO.predict`).
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo, al ser un modelo específico de visión para segmentación.

## Casos de uso

- Cuantificación automática de neuroesferas en cultivos de células madre neurales: el modelo detecta y segmenta cada agregado en imágenes de contraste de fase a 640 px, permitiendo contar y medir neuroesferas sin etiquetado manual.
- Seguimiento de crecimiento de cultivos in vitro: al procesar imágenes de días consecutivos (el conjunto de entrenamiento corresponde al día 4), se puede monitorizar la evolución del número y tamaño de neuroesferas a lo largo del tiempo.
- Control de calidad en laboratorio: integrado en un pipeline de adquisición de Incucyte S3, el modelo puede filtrar y validar automáticamente imágenes de pocillos para detectar la formación de neuroesferas.
- Cribado de fármacos o condiciones experimentales: la segmentación por instancia permite comparar el número y área de neuroesferas entre pocillos tratados y controles de forma objetiva.
- Análisis de imágenes de alto rendimiento: con 96 imágenes de entrenamiento y una arquitectura ligera YOLO26S-SEG, el modelo es adecuado para procesar lotes de imágenes de microscopía en una GPU de consumo.
- Investigación reproducible en biología: el modelo y el dataset asociado (DOI 10.5281/zenodo.24634284, CC BY 4.0) permiten reproducir y comparar resultados de segmentación de neuroesferas en estudios de células madre neurales.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Caja | Mascara |
|---|---|---|
| mAP@50 | 94,9 % (0,94914) | 90,2 % |
| mAP@50-95 | 58,7 % (0,58688) | 44,2 % |
| Precision | 88,5 % | 88,1 % |
| Recall | 88,6 % | 83,7 % |

Por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| neurosphere | 94,9 % | 88,6 % | 88,5 % |

El model-index oficial solo declara las métricas de caja (box mAP@50 = 0,94914 y box mAP@50-95 = 0,58688); las métricas de máscara, precisión y recall provienen de la tabla de validación de la model card. No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por tratarse de un YOLO26S-SEG a 640 px, es un modelo ligero apto para GPU de consumo, aunque no se especifica una cifra concreta.
- GPU recomendadas: no disponible; el entrenamiento se realizó en 1 GPU sin especificar el modelo.
- Cabe en GPU de consumo: no se confirma explícitamente en la información disponible, aunque el tamaño del modelo (variante S de YOLO26) sugiere que sí.
- Opciones de despliegue: librería Ultralytics (`YOLO.predict`), con carga de `best.pt` mediante `hf_hub_download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia de categoría, el modelo pertenece a la familia YOLO de segmentación de instancias (Ultralytics), pero no se dispone de métricas de alternativas para una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores del dataset (Carrillo-Barberà et al., 2026, Zenodo, DOI 10.5281/zenodo.24634284).
- El conjunto de entrenamiento es pequeño (96 imágenes, 1.200 neuroesferas) y procede de una única configuración de adquisición (Incucyte S3, 10x, 2,48 µm/px, día 4 in vitro), lo que limita la generalización a otras condiciones, aumentos o equipos.
- Solo se etiquetaron como neuroesferas los agregados compactos y de bordes suaves; los agregados irregulares o dispersos pueden no detectarse correctamente.
- Clase única (`neurosphere`): no distingue subtipos ni otras estructuras celulares.
- No hay información sobre sesgos, riesgo de alucinación (no aplica a un modelo de segmentación) ni sobre rendimiento fuera del dominio de entrenamiento.
- Las métricas declaradas no están verificadas (`verified: false` en el model-index).
- El repositorio figura con 0,0 GB de tamaño y 13 descargas, lo que indica un modelo de reciente publicación y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/neurosphere-phase-contrast-yolo26s-seg-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/neurosphere-phase-contrast-yoloseg
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.24634284
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/faz-kontrast-mikroskobunda-norosfer-bolutleme-yolo26s-seg
