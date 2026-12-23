# berkimren/fish-ras-yolo11s-1280-v1

## Resumen

`fish-ras-yolo11s-1280-v1` es un detector de objetos basado en Ultralytics YOLO11S, entrenado por el usuario de Hugging Face `berkimren` para la deteccion de peces en tanques de sistemas de acuicultura de recirculacion (RAS). El modelo parte de pesos preentrenados en COCO y se entrena a una resolucion de 1280 px durante hasta 200 epocas en una unica GPU, sobre el conjunto de datos `berkimren/fish-ras-yolo`.

Se trata de un baseline experimental, no de un detector listo para produccion: el propio autor advierte en la model card que las metricas son bajas (mAP@50 del 24,6 % y mAP@50-95 del 13,2 %). Su interes es doble: por un lado, documenta un punto de partida reproducible para vision artificial aplicada a acuicultura; por otro, sirve como referencia de como se ven las metricas cuando el conjunto de datos tiene clases mal pobladas o anotaciones incompletas.

El modelo se distribuye con licencia AGPL-3.0 por estar producido con la libreria Ultralytics, lo que condiciona su uso comercial. El repositorio ocupa 0,0 GB, lo que sugiere que los pesos pueden no estar subidos o son de tamano minimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S (Ultralytics, CNN de deteccion en una etapa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`.pt`, `best.pt`) |
| Resolucion de entrada | 1280 px |
| Tarea | Deteccion de objetos (object-detection) |
| Libreria | Ultralytics |
| Dataset | `berkimren/fish-ras-yolo` |
| Epocas de entrenamiento | hasta 200 |
| Hardware de entrenamiento | 1 GPU |

## Arquitectura y entrenamiento

YOLO11S es un detector de objetos de una sola etapa de la familia Ultralytics, con backbone CNN, cuello de agregacion de caracteristicas y cabeza de deteccion. El modelo se inicializa con pesos preentrenados en COCO y se ajusta a 1280 px de resolucion de entrada durante hasta 200 epocas sobre una unica GPU. No se documenta en la informacion disponible el numero de parametros exacto, el numero de tokens (no aplica a vision), ni detalles de aumento de datos o funciones de perdida mas alla de las estandar de Ultralytics.

El conjunto de datos de entrenamiento es `berkimren/fish-ras-yolo`, derivado del dataset de segmentacion de instancias de peces en RAS publicado en Zenodo (Fred, Krogh y Pastell, 2026; DOI 10.5281/zenodo.21844451) bajo licencia CC BY 4.0. La model card no detalla la composicion ni el split del dataset. El entrenamiento se realizo en la plataforma EVREN.

## Capacidades

- Deteccion de objetos en imagenes, con una clase principal `fish` y dos clases adicionales (`sinif_1`, `sinif_2`) que no obtienen detecciones.
- Salida de cajas delimitadoras con puntuaciones de confianza por clase.
- Inferencia a 1280 px de resolucion, adecuada para objetos pequenos o escenas con muchos peces.
- Integracion directa con la API de Ultralytics (`YOLO(...).predict(...)`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- **Monitoreo de biomasa en tanques RAS**: el modelo puede ejecutarse sobre fotogramas de camaras fijas para contar peces y estimar densidad, aunque las metricas actuales (mAP@50 del 24,6 %) limitan su uso a prototipos y validacion de pipeline.
- **Base para fine-tuning especifico**: al ser un baseline con pesos COCO y script de entrenamiento reproducible en Ultralytics, sirve como punto de partida para reentrenar con un dataset mejor anotado o con clases depuradas.
- **Investigacion en vision acuicola**: util como referencia para comparar tecnicas de aumento de datos, resolucion de entrada o arquitecturas en el dominio RAS.
- **Pipelines de etiquetado asistido**: las detecciones de la clase `fish` (AP@50 del 74,3 %) pueden usarse para preanotar imagenes y acelerar la creacion de nuevos datasets.
- **Integracion en sistemas de alerta temprana**: combinado con reglas de conteo por umbral, puede disparar avisos cuando la densidad estimada cae o sube de un rango, siempre con validacion humana.
- **Benchmark interno de despliegue**: permite medir latencia y throughput de YOLO11S a 1280 px en el hardware objetivo antes de invertir en un modelo definitivo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,24622 (24,6 %) |
| box mAP@50-95 | 0,13188 (13,2 %) |
| Precision | 25,0 % |
| Recall | 20,5 % |

Desglose por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| fish | 74,3 % | 74,2 % | 63,5 % |
| sinif_1 | 0,0 % | 0,0 % | 0,0 % |
| sinif_2 | 0,0 % | 0,0 % | 0,0 % |

Las clases `sinif_1` y `sinif_2` no obtienen detecciones, lo que arrastra las metricas globales. El autor califica explicitamente el modelo como baseline, no como detector terminado.

## Requisitos de hardware

- **VRAM estimada**: no disponible en la informacion proporcionada. Como referencia general de YOLO11S a 1280 px, la inferencia suele requerir entre 1 y 3 GB de VRAM en FP16, pero este dato no esta confirmado por el autor.
- **GPU recomendadas**: no disponibles. El entrenamiento se realizo en 1 GPU sin especificar modelo.
- **Consumer GPU**: por el tamano tipico de YOLO11S, es probable que quepa en GPUs consumer como RTX 3060 o superiores, pero no hay dato oficial.
- **Opciones de despliegue**: Ultralytics (Python), exportacion a ONNX/TensorRT/OpenVINO mediante la propia libreria (no documentada en la model card). No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a modelos de vision de este tipo.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fish-ras-yolo11s-1280-v1 | YOLO11S | 1280 px | mAP@50 24,6 % | AGPL-3.0 | Hugging Face |
| YOLO11S COCO (Ultralytics) | YOLO11S | configurable | no comparable (dominio distinto) | AGPL-3.0 | Ultralytics |
| YOLOv8S (Ultralytics) | YOLOv8S | configurable | no comparable (dominio distinto) | AGPL-3.0 | Ultralytics |

No se dispone de modelos comparables especificos de deteccion de peces en RAS en la informacion proporcionada. La comparativa con variantes generales de YOLO no es directa porque el dominio y el dataset son distintos.

## Limitaciones y advertencias

- **Metricas bajas**: mAP@50 del 24,6 % y mAP@50-95 del 13,2 %, con precision del 25,0 % y recall del 20,5 %. El autor lo declara explicitamente como baseline.
- **Clases vacias**: `sinif_1` y `sinif_2` tienen AP@50 del 0,0 %, lo que sugiere etiquetas mal definidas, ausencia de ejemplos o un problema de anotacion.
- **Sesgo de dominio**: entrenado solo en tanques RAS con condiciones de iluminacion y camara concretas; no se espera buena generalizacion fuera de ese entorno.
- **Licencia AGPL-3.0**: el uso comercial requiere una licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y exigen cita a los autores del dataset.
- **Repositorio de 0,0 GB**: no se confirma que los pesos `best.pt` esten efectivamente subidos; conviene verificar antes de integrar.
- **Sin datos de cuantizacion ni despliegue**: no se documentan formatos exportados ni requisitos de hardware.
- **Riesgo de alucinacion**: no aplica en el sentido de texto, pero si en falsos positivos y falsos negativos derivados del bajo recall.
- **Sin soporte multilingue ni de texto**: es un modelo exclusivamente de vision.

## Enlaces

- Hugging Face: https://huggingface.co/berkimren/fish-ras-yolo11s-1280-v1
- Dataset: https://huggingface.co/datasets/berkimren/fish-ras-yolo
- DOI del dataset: https://doi.org/10.5281/zenodo.21844451
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/kapali-devre-akuakulturde-balik-tespiti-yolo11s
- Ultralytics (libreria): https://github.com/ultralytics/ultralytics
