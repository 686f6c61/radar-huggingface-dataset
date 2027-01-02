# berkimren/satellite-streaks-space-surveillance-yolo11s-640-v1

## Resumen

Modelo de detección de objetos basado en Ultralytics YOLO11S, desarrollado por el usuario berkimren, especializado en una única clase: estelas de satélites (satellite streaks) en imágenes de cielo nocturno de larga exposición. El modelo parte de pesos preentrenados en COCO y se ha reentrenado a una resolución de 640 píxeles durante hasta 100 épocas sobre una GPU, empleando un conjunto de 363 imágenes de 1.000 x 1.000 píxeles capturadas por una cámara terrestre con 417 cajas etiquetadas.

La relevancia del modelo reside en su aplicación a vigilancia espacial (space surveillance) y astronomía: la proliferación de constelaciones de satélites genera trazas luminosas que contaminan las observaciones astronómicas y requieren detección automatizada. Se distribuye como un checkpoint `best.pt` de Ultralytics (0,0 GB en el repositorio) y utiliza licencia AGPL-3.0, lo que condiciona su uso comercial. No dispone de datos publicados sobre número de parámetros, contexto (no aplica, es un detector de objetos) ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S (Ultralytics, deteccion de objetos en una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (detector de objetos; resolucion de entrada 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (vision por computador; metadatos de idioma no disponibles) |
| Licencia | AGPL-3.0 (pesos); CC BY 4.0 (datos de entrenamiento) |
| Formato de pesos | PyTorch (.pt, checkpoint de Ultralytics `best.pt`) |

## Arquitectura y entrenamiento

El modelo es un detector YOLO11S de la familia Ultralytics, una arquitectura de detección de objetos en una sola etapa con backbone CNN y cabezal de predicción de cajas, entrenado a una resolución de entrada de 640 píxeles. Se parte de pesos preentrenados en COCO y se realiza un ajuste fino supervisado durante un máximo de 100 épocas en una única GPU sobre la plataforma EVREN.

Los datos de entrenamiento provienen del conjunto `berkimren/satellite-streaks-space-surveillance-yolo` (CC BY 4.0, DOI 10.5281/zenodo.22721585), compuesto por 363 imágenes de cielo nocturno de larga exposición (1.000 x 1.000 píxeles) con 417 cajas y 2 imágenes sin etiquetas. El autor aplica suavizado de luz y estirado de contraste para hacer visibles las estelas tenues. El particionado utilizado es 261 / 48 / 54 (entrenamiento / validación / prueba), agrupando imágenes similares. La única clase detectada es `satellite_streak`. No se documenta el uso de RLHF, DPO ni innovaciones técnicas adicionales; las cajas de estelas diagonales incluyen mayoritariamente cielo vacío y algunas estelas muy tenues pueden estar sin etiquetar.

## Capacidades

- Detección de objetos de una sola clase: estelas de satélites en imágenes de cielo nocturno.
- Predicción de cajas delimitadoras con puntuaciones de confianza (box mAP@50 de 0,59898 y mAP@50-95 de 0,34683 según el autor).
- Inferencia sobre imágenes de entrada a 640 píxeles con la librería `ultralytics`.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües (no aplica a un detector de visión).
- No se documentan capacidades de visión más allá de la detección de estelas; no hay modo thinking, audio ni otras modalidades.

## Casos de uso

- Monitorización de contaminación lumínica por satélites en observatorios astronómicos: el modelo detecta automáticamente estelas en imágenes de larga exposición a 640 px, permitiendo descartar o enmascarar fotogramas afectados antes del procesamiento científico.
- Vigilancia espacial desde estaciones terrestres: detección de pasos de satélites en secuencias de cielo nocturno para catalogar y registrar trazas; la clase única `satellite_streak` simplifica la integración en pipelines de seguimiento.
- Automatización de control de calidad en telescopios: procesamiento por lotes de archivos históricos de imágenes (1.000 x 1.000 px) para etiquetar fotogramas contaminados, aprovechando la baja resolución de entrada que reduce coste computacional.
- Investigación sobre el impacto de constelaciones de satélites: cuantificación de la frecuencia de estelas por noche y por campo de visión para estudios de astronomía afectada, usando las cajas detectadas como métrica objetiva.
- Base para modelos de segmentación o clasificación posteriores: el checkpoint `best.pt` puede servir como inicialización en tareas relacionadas de vigilancia espacial o como referencia de baseline en comparativas con arquitecturas como Spike-driven Transformer.
- Demostraciones y prototipos en entornos con recursos limitados: al ser un modelo YOLO11S de 640 px, puede ejecutarse en GPU de consumo para pruebas de concepto de detección de estelas en tiempo casi real.
- Educación y divulgación en astronomía: integración en cuadernos de Jupyter con `ultralytics` para ilustrar la detección automática de trazas de satélites en imágenes del cielo.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,59898 (59,9%) |
| box mAP@50-95 | 0,34683 (34,7%) |
| Precision (box) | 66,4% |
| Recall (box) | 51,7% |

Resultados por clase (validación):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| satellite_streak | 59,3% | 59,3% | 60,8% |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño de entrada (640 px) y la familia YOLO11S, es un modelo ligero apto para GPU de consumo, aunque no se especifica una cifra.
- GPU recomendadas: no disponibles; el entrenamiento se realizó en 1 GPU (modelo no especificado).
- Compatibilidad con GPU de consumo: previsiblemente sí (familia YOLO11S, entrada 640 px), sin datos concretos de VRAM en la ficha.
- Opciones de despliegue: librería `ultralytics` (ejemplo oficial con `hf_hub_download` y `YOLO.predict`); no se documentan otras opciones como vLLM, llama.cpp u Ollama (no aplican a un detector de visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada para establecer una comparativa cuantitativa. Como referencia cualitativa, el propio autor cita el trabajo de Filimon y Danescu (2026) sobre un Spike-driven Transformer para segmentación de estelas de satélites, pero no se aportan métricas de ese modelo en la ficha.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| satellite-streaks-space-surveillance-yolo11s-640-v1 | Detector YOLO11S (1 clase) | no disponible | no aplica (640 px) | AGPL-3.0 | Hugging Face |
| Spike-driven Transformer (Filimon & Danescu, 2026) | Segmentacion de estelas | no disponible | no disponible | no disponible | Zenodo (dataset) |
| Alternativas YOLO11S preentrenadas en COCO | Detector generico (80 clases) | no disponible | no aplica | AGPL-3.0 | Ultralytics |

## Limitaciones y advertencias

- Rendimiento moderado: mAP@50 de 59,9% y recall del 51,7%, lo que implica que aproximadamente la mitad de las estelas presentes pueden no detectarse en condiciones similares a las de validación.
- Riesgo de falsos negativos en estelas muy tenues: el autor advierte de que algunas estelas tenues pueden estar sin etiquetar en el conjunto de datos.
- Cajas imprecisas en estelas diagonales: las cajas de estelas diagonales contienen mayoritariamente cielo vacío, lo que puede degradar la localización fina (mAP@50-95 de 34,7%).
- Sesgo de dominio: entrenado con 363 imágenes de una única cámara terrestre, con suavizado y estirado de contraste aplicados; la generalización a otras cámaras, condiciones atmosféricas o resoluciones no está validada.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics; los datos de entrenamiento son CC BY 4.0 y exigen citar a Filimon y Danescu (2026).
- Repositorio sin actividad: 0 descargas y 0 likes en el momento de la ficha; el modelo es un baseline experimental y no una solución de producción consolidada.
- No se documentan cuantizaciones, latencias ni requisitos de hardware, lo que dificulta planificar despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/satellite-streaks-space-surveillance-yolo11s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/satellite-streaks-space-surveillance-yolo
- DOI del dataset: https://doi.org/10.5281/zenodo.22721585
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/gece-gokyuzunde-uydu-izi-tespiti-yolo11s
