# kenantabak/yolo26s-highway-heavy-vehicle-truck-tr

## Resumen

`yolo26s-highway-heavy-vehicle-truck-tr` es un modelo de detección de objetos basado en la arquitectura YOLO26S de Ultralytics, ajustado por Kenan Tabak dentro de la plataforma EVREN (SSYZ) para la detección de vehículos pesados y camiones en imágenes de carretera. El modelo resuelve un problema acotado pero crítico en visión artificial aplicada a tráfico: identificar y localizar vehículos de gran tonelaje en corredores logísticos y autopistas turcas, con cuatro clases activas entrenadas sobre un conjunto de datos de aproximadamente 9.900 imágenes y más de 117.000 cajas anotadas.

El entrenamiento se realizó con hiperparámetros específicos para el dominio (resolución de 512×512, 50 épocas, batch de 32) y alcanzó un mAP@50 del 93,78 %, un mAP@50-95 del 67,33 % y un F1 del 88,97 % sobre el conjunto de validación. El resultado es un detector compacto (19,3 MB de pesos) y ligero, pensado para inferencia en tiempo real en entornos de tráfico y conducción autónoma, no para razonamiento multimodal ni generación de texto.

Su relevancia actual radica en la combinación de un modelo de detección de última generación (familia YOLO26, sucesora de YOLO11) con un dataset regional especializado en turco e inglés, publicado bajo licencia CC BY 4.0, lo que facilita su reutilización en investigación y prototipos de monitorización de carreteras.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO26S (familia Ultralytics YOLO26, detector de una etapa) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin ventana de texto) |
| Tipos de cuantización | no disponible (pesos distribuidos en formato nativo Ultralytics; exportable a ONNX según tags) |
| Idiomas soportados | tr, en (etiquetas y documentación) |
| Licencia | CC BY 4.0 (componente Ultralytics bajo AGPL-3.0) |
| Formato de pesos | `.pt` (Ultralytics); exportación a ONNX indicada en tags |
| Tamaño de pesos | 19,3 MB |
| Resolución de entrenamiento | 512×512 |
| Clases | 4 (etiquetas: `3 truck`, `2 n`, `7`, `5`) |
| Tarea | object-detection |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S de Ultralytics, un detector de objetos de una sola etapa basado en red neuronal convolucional (CNN) con las mejoras propias de la familia YOLO26 respecto a YOLO11 (según los tags del repositorio). No se dispone de información detallada sobre el backbone, la cabeza de detección ni el número de parámetros en la información proporcionada.

El ajuste se realizó sobre el dataset "Geniş Ölçekli Karayolu Araç ve Kamyon Tespiti" (4 clases), con aproximadamente 9.900 imágenes y más de 117.000 cajas. Los hiperparámetros clave fueron: `imgsz=512`, `epochs=50`, `batch=32`, `patience=16`, `cos_lr=True`, con aumento de datos mediante mosaic (0,75), close_mosaic a las 12 épocas, flip horizontal (0,5), rotación de 5 grados, escala 0,35 y ajustes HSV. El mejor resultado se obtuvo en la época 49 de 50, con un coste declarado de 0,396 horas-GPU. No se indica si hubo fases de RLHF, DPO ni técnicas de decodificación especulativa (no aplicables a un detector).

## Capacidades

- Detección de objetos en imágenes de carretera, con cuatro clases activas orientadas a vehículos pesados y camiones.
- Localización con cajas delimitadoras y puntuaciones de confianza por clase (salida estándar de Ultralytics).
- Inferencia en tiempo real gracias al tamaño reducido del modelo (19,3 MB) y a la resolución de trabajo moderada.
- Soporte de ajuste de umbrales de confianza (`conf`) e IoU (`iou`) en la predicción.
- Compatibilidad con el ecosistema Ultralytics (`YOLO(...).predict(...)`) y exportación a ONNX.
- Capacidades multilingües limitadas a etiquetas/documentación en turco e inglés; no es un modelo de lenguaje.
- No dispone de tool calling, function calling, razonamiento multi-paso, visión generativa, audio ni modo de pensamiento.

## Casos de uso

- Monitorización de tráfico en autopistas: el modelo detecta camiones y vehículos pesados en flujos de vídeo, permitiendo contar y clasificar el tráfico por carril con un detector ligero apto para tiempo real.
- Peajes y control de acceso: integración en cámaras de peaje para identificar vehículos de gran tonelaje y aplicar tarifas diferenciadas según la clase detectada.
- Corredores logísticos: análisis de la circulación de camiones en rutas de mercancías para estudios de capacidad y planificación de infraestructuras.
- Sistemas de asistencia a la conducción (ADAS): detección de camiones en el entorno del vehículo como módulo de percepción complementario, dado el enfoque declarado en conducción autónoma.
- Auditoría de aforos y estadísticas viales: procesamiento por lotes de imágenes de carretera para generar informes de ocupación y composición del tráfico.
- Prototipos de investigación en visión por computador: base preentrenada para fine-tuning en dominios de tráfico similares, gracias a la licencia CC BY 4.0 y al tamaño compacto de los pesos.
- Vigilancia de infraestructuras: detección de vehículos pesados en zonas restringidas o carriles específicos, con umbrales de confianza ajustables.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el conjunto de validación del dataset "Geniş Ölçekli Karayolu Araç ve Kamyon Tespiti (4 clases)":

| Métrica | Valor |
|---|---|
| mAP@50 (%) | 93,78 |
| mAP@50-95 (%) | 67,33 |
| Precisión (%) | 89,64 |
| Recall (%) | 88,64 |
| F1 (%) | 88,97 |

Rendimiento por clase (mAP@50 / Precisión / Recall / F1):

| Clase | mAP@50 (%) | Precisión (%) | Recall (%) | F1 (%) |
|---|---|---|---|---|
| `3 truck` | 96,02 | 92,09 | 88,84 | 90,44 |
| `2 n` | 94,17 | 89,37 | 89,66 | 89,52 |
| `7` | 92,65 | 85,86 | 90,89 | 88,30 |
| `5` | 92,13 | 90,40 | 85,02 | 87,63 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; un modelo de 19,3 MB en FP32 requiere del orden de decenas de MB de memoria, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna es suficiente; para lotes grandes o vídeo en tiempo real se recomiendan RTX 3060/4060 o superiores, y para despliegues de servidor A100/H100 si se procesan muchos flujos en paralelo.
- Cabe en GPU consumer: sí, en prácticamente todas (GTX 1650 en adelante), e incluso en CPU para inferencia por lotes no críticos.
- Opciones de despliegue: Ultralytics (Python), exportación a ONNX (indicada en tags), TensorRT, OpenVINO y otros backends compatibles con el ecosistema Ultralytics; no se mencionan vLLM, llama.cpp ni Ollama (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada; el tamaño del modelo y la resolución de 512×512 sugieren latencias de milisegundos en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia cualitativa de la misma categoría (detección de objetos de una etapa):

| Modelo | Familia | Tamaño | Contexto/resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo26s-highway-heavy-vehicle-truck-tr | YOLO26S (Ultralytics) | 19,3 MB | 512×512 | CC BY 4.0 (Ultralytics AGPL-3.0) | Hugging Face |
| YOLO11 (variantes) | YOLO11 (Ultralytics) | no disponible | no disponible | AGPL-3.0 | Ultralytics / Hugging Face |
| YOLOv8 (variantes) | YOLOv8 (Ultralytics) | no disponible | no disponible | AGPL-3.0 | Ultralytics / Hugging Face |

No se han publicado resultados comparativos de rendimiento frente a estas alternativas en la información disponible.

## Limitaciones y advertencias

- Modelo especializado en un dominio concreto (carreteras turcas, vehículos pesados); su rendimiento fuera de ese dominio no está validado.
- Las etiquetas de clase no están documentadas con nombres semánticos claros (`2 n`, `7`, `5`), lo que dificulta su interpretación y reutilización.
- Los resultados de benchmarks son declarados por el autor y no están verificados (`verified: false`).
- Riesgo de falsos positivos/negativos en condiciones de iluminación adversa, oclusión o ángulos no representados en el dataset de entrenamiento.
- No se documentan sesgos específicos, pero al entrenarse con datos regionales puede tener un sesgo geográfico hacia el tráfico turco.
- Licencia CC BY 4.0 para el modelo, pero el componente Ultralytics está bajo AGPL-3.0, lo que impone obligaciones de copyleft en el uso del framework; revisar antes de uso comercial en producción.
- No es un modelo generativo: no soporta texto, razonamiento, tool calling ni agentes.
- No se dispone de información sobre cuantización, latencia ni throughput en producción.

## Enlaces

- Hugging Face: https://huggingface.co/kenantabak/yolo26s-highway-heavy-vehicle-truck-tr
- Página del modelo en EVREN: https://evren.ssyz.org.tr/models/u19979974710e/genis-olcekli-karayolu-agir-vasita-ve-kamyon-tespiti-4-sinif
- Dataset de entrenamiento en EVREN: https://evren.ssyz.org.tr/datasets/u19979974710e/genis-olcekli-karayolu-arac-ve-kamyon-tespiti-4-sinif
- Perfil del desarrollador en EVREN: https://evren.ssyz.org.tr/users/u19979974710e
- Catálogo de datasets de visión por computador turca: https://huggingface.co/datasets/kenantabak/evren-turkish-computer-vision-316-datasets
