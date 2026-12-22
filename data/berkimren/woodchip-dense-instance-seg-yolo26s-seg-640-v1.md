# berkimren/woodchip-dense-instance-seg-yolo26s-seg-640-v1

## Resumen

woodchip-dense-instance-seg-yolo26s-seg-640-v1 es un modelo de segmentación de instancias basado en Ultralytics YOLO26S-SEG, desarrollado por el usuario berkimren, especializado en la detección y segmentación densa de astillas de madera (wood chips) en imágenes industriales de biomasa. El modelo parte de pesos preentrenados en COCO y se ha ajustado fino a resolución de 640 px durante hasta 100 épocas sobre un conjunto de datos de una sola clase (wood_chip).

Su relevancia radica en que aborda una tarea de inspección industrial muy concreta: contar y segmentar individualmente astillas de madera densamente apiladas en una bandeja de aluminio capturada por una cámara fija. Con 6.845 polígonos anotados sobre 229 imágenes, el modelo ofrece una línea base reproducible para aplicaciones de monitorización de biomasa, control de calidad y estimación de volumen en entornos industriales. Es un modelo de visión por computador de tamaño pequeño (variante "s" de YOLO26-SEG), pensado para inferencia en tiempo real y despliegue en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S-SEG (Ultralytics), red de detección y segmentación de instancias de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrada 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (.pt, best.pt) cargado mediante Ultralytics |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S-SEG de Ultralytics, una red de una etapa que combina detección de cajas delimitadoras y predicción de máscaras de instancia. Se inicializó desde pesos preentrenados en COCO y se ajustó fino a 640 px durante hasta 100 épocas en una única GPU sobre la plataforma EVREN.

Los datos de entrenamiento provienen del conjunto WoodChip-Detection (DOI 10.5281/zenodo.24201023), compuesto por 229 imágenes de 1920x1080 y 640x480 capturadas con una cámara industrial fija sobre una bandeja de aluminio, con 6.845 polígonos etiquetados en LabelMe y convertidos a formato YOLO. El split se realizó por grupo de captura para evitar fuga de datos: 136 imágenes de entrenamiento (fuente 1 + fuente 2 lote 1), 43 de validación (fuente 2 lote 2) y 50 de test (fuente 3). No se documenta el uso de RLHF, DPO ni técnicas de aumento específicas más allá del entrenamiento estándar de Ultralytics.

## Capacidades

- Segmentación de instancias densa de astillas de madera en imágenes industriales (clase única: wood_chip).
- Detección de cajas delimitadoras junto con máscaras por instancia.
- Inferencia a resolución de 640 px, adecuada para tiempo real en hardware consumer.
- Integración directa con la librería Ultralytics (`YOLO(...).predict()`).
- Carga de pesos desde Hugging Face mediante `hf_hub_download`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).
- No dispone de modo "thinking" ni capacidades de audio o vídeo documentadas.

## Casos de uso

- Control de calidad en plantas de biomasa: el modelo segmenta cada astilla para estimar tamaño, distribución y presencia de fragmentos fuera de especificación sobre la cinta o bandeja de inspección.
- Estimación de volumen y conteo automático: al segmentar instancias individuales en imágenes de 640 px, permite contar astillas y aproximar el área ocupada para monitorizar el flujo de material.
- Monitorización continua con cámara fija: su resolución de 640 px y arquitectura YOLO26S-SEG lo hacen apto para procesar fotogramas en tiempo real desde una cámara industrial montada sobre la bandeja de aluminio.
- Detección de anomalías en la línea de producción: al comparar la segmentación esperada con la observada, se pueden señalar atascos, acumulaciones anómalas o material extraño.
- Automatización de informes de inspección: las máscaras y cajas generadas se pueden exportar a pipelines de análisis para generar métricas por lote.
- Investigación en visión industrial: sirve como línea base reproducible (pesos públicos, dataset público y métricas declaradas) para comparar nuevos modelos de segmentación densa en escenarios de biomasa.
- Integración en sistemas de visión embebidos: al ser una variante "s" de YOLO26-SEG, es candidato para despliegue en GPUs consumer o dispositivos edge en planta.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Box | Mask |
|---|---|---|
| mAP@50 | 71,2 % | 69,3 % |
| mAP@50-95 | 50,3 % | 38,1 % |
| Precision | 65,0 % | 63,8 % |
| Recall | 67,7 % | 66,3 % |

Por clase (wood_chip): AP@50 71,2 %, Precision 65,0 %, Recall 67,7 %.

En el model-index oficial solo se registran las métricas de caja: box mAP@50 = 0,71198 y box mAP@50-95 = 0,50291, ambas marcadas como no verificadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño de la variante "s" de YOLO26-SEG a 640 px, es esperable que quepa en GPUs consumer de gama media, aunque no se aportan cifras concretas.
- GPU recomendadas: no disponible; el entrenamiento se realizó en 1 GPU sin especificar modelo.
- Compatibilidad con GPU consumer: no confirmada explícitamente, pero el tamaño del repositorio (0,0 GB) y la variante "s" sugieren que es viable en GPUs consumer.
- Opciones de despliegue: Ultralytics (Python), con carga vía `hf_hub_download`; no se documentan exportaciones a ONNX, TensorRT, OpenVINO ni otros formatos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| woodchip-dense-instance-seg-yolo26s-seg-640-v1 | Segmentación de instancias (1 clase) | no disponible | 640 px | box mAP@50 71,2 %; mask mAP@50 69,3 % | AGPL-3.0 | Hugging Face |
| YOLO26S-SEG (COCO pretrained) | Segmentación de instancias (80 clases) | no disponible | 640 px | no disponible en esta ficha | AGPL-3.0 | Ultralytics |
| Otros modelos de segmentación densa de biomasa | Segmentación de instancias | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos con alternativas específicas de segmentación de astillas de madera en la información proporcionada.

## Limitaciones y advertencias

- Entrenado con una única clase (wood_chip) y un único escenario de captura (cámara fija sobre bandeja de aluminio); la generalización a otras condiciones de iluminación, materiales o cámaras no está garantizada.
- El conjunto de datos es pequeño (229 imágenes, 50 de test), por lo que las métricas pueden tener alta varianza y sobreajuste al dominio.
- Riesgo de alucinación visual: en aglomeraciones muy densas puede fusionar o dividir instancias incorrectamente, afectando al conteo.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics.
- Los datos de entrenamiento son CC BY 4.0, por lo que se debe citar a los autores del dataset (Eskorouchi et al., 2026).
- Las métricas del model-index están marcadas como no verificadas.
- No se documentan cuantizaciones ni exportaciones a formatos optimizados, lo que limita el despliegue en entornos sin PyTorch.
- No apto para tareas fuera del dominio visual industrial de biomasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/woodchip-dense-instance-seg-yolo26s-seg-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/woodchip-dense-instance-seg-yoloseg
- DOI del dataset: https://doi.org/10.5281/zenodo.24201023
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/endustriyel-biyokutlede-yogun-talas-parcasi-b-yolo26s-seg
- Ultralytics: https://github.com/ultralytics/ultralytics
