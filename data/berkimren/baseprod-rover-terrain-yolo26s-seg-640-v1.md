# berkimren/baseprod-rover-terrain-yolo26s-seg-640-v1

## Resumen

baseprod-rover-terrain-yolo26s-seg-640-v1 es un modelo de segmentación de instancias para terrenos off-road, desarrollado por el usuario de Hugging Face berkimren y entrenado con la librería Ultralytics. Está orientado a la navegación de vehículos terrestres no tripulados (UGV, por sus siglas en inglés) y clasifica siete clases de terreno: compact, grass, bedrock, sandy, pebble, rock y vegetation. El autor lo publica como línea base ("baseline") dentro de la familia YOLO26S-SEG, no como un detector terminado.

El modelo se entrenó a partir de pesos preentrenados en COCO, con resolución de entrada de 640 px y hasta 100 épocas en una única GPU. Los datos proceden del conjunto BASE PROD, compuesto por 950 imágenes a color de 1.280x720 px capturadas por una cámara de róver en Bardenas Reales (España), con 14.882 polígonos anotados. La ficha resulta relevante ahora porque documenta un caso real de segmentación semántica de terreno con anotaciones abiertas (CC BY 4.0) y cuantifica explícitamente sus métricas modestas, lo cual facilita evaluar si sirve como punto de partida antes de invertir en un entrenamiento propio.

Las prestaciones declaradas son bajas: 0,36177 de mAP@50 en cajas y 0,21004 de mAP@50-95, con un mAP@50 de máscara del 35,7%. Conviene tratarlo, por tanto, como artefacto de referencia y prototipo, no como un modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S-SEG (variante de segmentación de instancias de la familia YOLO26) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de visión; etiquetas de clase en inglés) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (best.pt, librería Ultralytics) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de segmentación de instancias de Ultralytics en su variante "S" de la familia YOLO26. Se trata de un detector y segmentador de una sola etapa que produce simultáneamente cajas delimitadoras y máscaras por instancia; el autor no proporciona en la información disponible detalles sobre capas, número de parámetros ni innovaciones específicas de decodificación o atención.

El entrenamiento parte de pesos preentrenados en COCO, se ejecuta a 640 px y tiene una duración máxima de 100 épocas sobre una sola GPU. El conjunto de datos BASE PROD contiene 950 imágenes a color (1.280x720 px) de la cámara de un róver en Bardenas Reales (España), con 14.882 polígonos anotados y reparto 730/93/127 (entrenamiento/validación/prueba). El reparto mantiene juntas partes consecutivas de un mismo recorrido y fotogramas similares, lo que reduce la fuga de información entre particiones. Algunas imágenes presentan huecos negros por el alineamiento con la cámara de profundidad, y cerca del 8% de los píxeles no tiene clase en el origen (cielo y zonas lejanas). No se documenta en la información disponible el uso de RLHF, DPO ni ninguna fase de refinamiento posterior.

## Capacidades

- Segmentación de instancias de terreno en imágenes de cámara de róver, con máscaras y cajas para siete clases: compact, grass, bedrock, sandy, pebble, rock y vegetation.
- Detección de obstáculos y superficies transitables como entrada para planificación de trayectorias en vehículos terrestres no tripulados.
- Inferencia en tiempo real en una GPU modesta gracias a la variante "S" y a la entrada de 640 px.
- Integración directa con la API de Ultralytics (`YOLO(model.predict(..., imgsz=640))`).
- Capacidad de servir como línea base para reentrenamiento con datos propios mediante ajuste fino.
- No dispone de soporte documentado de tool calling, agentes, razonamiento multi-paso, modalidad de audio ni modo de pensamiento.
- El modelo es solo de visión: no procesa texto ni mantiene contexto conversacional.

## Casos de uso

- Navegación autónoma de UGVs en entornos semiáridos: el modelo etiqueta suelo compactado, grava, roca y vegetación a 640 px, lo que permite construir mapas de transitabilidad locales para el planificador de rutas. Es adecuado como punto de partida porque reproduce un entrenamiento reproducible con licencia de datos abierta.
- Detección de zonas peligrosas en inspección industrial o agrícola: las clases bedrock y rock permiten marcar terrenos irregulares o de riesgo en un recorrido de rover, si bien su recall actual (41,5% y 44,4%) obliga a combinarlo con sensores adicionales.
- Ciência ciudadana y recolección de campo: researchers que quieran etiquetar automáticamente terrenos de su propia zona pueden usar el modelo como preetiquetador y corregir a mano, dado que las máscaras reducen el trabajo de anotación.
- Benchmark interno y referencia reproducible: sirve para comparar variantes YOLO26S-SEG frente a YOLO11, YOLOv8 o SAM en segmentación de suelos no estructurados, ya que las métricas están publicadas clase por clase en la model card.
- Entrenamiento de segundo nivel: el modelo puede ser inicializado con los pesos COCO o con los pesos de este mismo checkpoint para fine-tuning en nuevas regiones, usando el pipeline de Ultralytics y datos anotados en formato YOLO.
- Prototipado de sistemas de vigilancia medioambiental: la clase vegetation (56,6% de AP@50) es la mejor detectada, lo que permite usarlo en tareas de seguimiento aproximado de cobertura vegetal en fotogramas de vídeo.

## Benchmarks y rendimiento

Datos declarados por el autor (métricas no verificadas):

| Metrica | Cajas | Mascaras |
|---|---|---|
| mAP@50 | 36,2% | 35,7% |
| mAP@50-95 | 21,0% | 15,2% |
| Precision | 50,3% | 50,3% |
| Recall | 39,1% | 37,9% |

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| vegetation | 56,6% | 55,2% | 56,7% |
| compact | 45,9% | 79,6% | 42,4% |
| bedrock | 45,7% | 78,7% | 41,5% |
| rock | 34,9% | 39,4% | 44,4% |
| grass | 27,6% | 29,3% | 40,6% |
| sandy | 24,9% | 45,4% | 26,9% |
| pebble | 15,4% | 31,1% | 22,1% |

No se han publicado resultados de benchmarks en la información disponible fuera de los anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible oficialmente. Para una variante YOLO26S-SEG a 640 px con tamaño de lote 1 se espera un consumo del orden de 1-3 GB en FP16/FP32, pero el autor no publica cifras.
- GPU recomendadas: no indicadas por el autor; el entrenamiento se realizó en una sola GPU sin modelo específico.
- ¿Cabe en GPU de consumo? Sí, es razonable esperarlo en superficies como RTX 3060 12 GB, RTX 4070 o RTX 4090 por el tamaño "S" y la resolución 640, aunque sin cifras verificadas del autor.
- Opciones de despliegue: Ultralytics Python API (la única documentada), exportación a PyTorch o a formatos ONNX/TensorRT mediante las utilidades de Ultralytics (posible, no documentado en la model card), inferencia con TorchServe o un servicio personalizado. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado que es un modelo de visión y no de texto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Contexto / entrada | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| baseprod-rover-terrain-yolo26s-seg-640-v1 | YOLO26S-SEG (instancia) | 7 clases de terreno | 640 px | mAP@50 36,2% (cajas), mAP@50-95 21,0% | AGPL-3.0 (pesos) | Hugging Face, 0 descargas |
| YOLO26S-SEG COCO (Ultralytics) | YOLO26S-SEG | 80 clases generales | 640 px | No disponible en la información proporcionada | AGPL-3.0 | Ultralytics |
| YOLOv8S-SEG (Ultralytics) | YOLOv8S-SEG | 80 clases generales | 640 px | No disponible en la información proporcionada | AGPL-3.0 | Ultralytics |
| SAM / Segment Anything (Meta) | Modelo de segmentación de propósito general | Clases abiertas | 1024 px | No disponible en la información proporcionada | Apache-2.0 (según variantes) | Meta AI |

No hay otros modelos comparables de segmentación de terreno específicamente publicados en la información disponible. Las comparaciones con COCO o SAM son orientativas: la tarea y las clases no son equivalentes.

## Limitaciones y advertencias

- Métricas bajas y no verificadas: el propio autor advierte que las puntuaciones son bajas y que el modelo es una línea base, no un detector terminado. El mAP@50 de máscara es del 35,7% y el mAP@50-95 de máscara, del 15,2%.
- Sesgo geográfico y de dominio: todas las imágenes proceden de un único entorno (Bardenas Reales, España). El rendimiento en otros terrenos, iluminaciones o tipos de cámara no está validado.
- Riesgo de alucinación: como todo segmentador, puede producir máscaras donde no hay objeto; los recalls bajos en pebble (22,1%) y sandy (26,9%) indican falsos negativos frecuentes.
- Problemas de datos: aproximadamente el 8% de los píxeles no tiene clase (cielo, zonas lejanas) y algunas imágenes tienen huecos negros por alineamiento con la cámara de profundidad. Clases con pocos polígonos (bedrock: 273; sandy: 410) tienen estimaciones menos fiables.
- Restricciones de licencia: los pesos están bajo AGPL-3.0 porque se produjeron con Ultralytics YOLO. El uso comercial exige una licencia enterprise de Ultralytics. Los datos subyacentes son CC BY 4.0 y exigen atribución (cita indicada en la model card).
- Confusión entre clases: la frontera entre grass y vegetation, y entre pebble, rock y sandy, puede ser difusa en imágenes a 640 px; la precisión de compact y bedrock (aprox. 80%) contrasta con la de grass (29,3%).
- No adecuado para uso de seguridad crítica sin validación propia: el modelo no debe usar se solo en decisiones de navegación en las que un error tenga consecuencias físicas.
- Sin soporte multilingüe ni de texto: no es un modelo válido para tareas de lenguaje.
- Repositorio muy pequeño (0,0 GB) y cero descargas en el momento de la consulta, sin evidencia de uso por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/baseprod-rover-terrain-yolo26s-seg-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/baseprod-rover-terrain-yoloseg
- DOI del dataset: https://doi.org/10.5281/zenodo.20289198
- Plataforma EVREN (entrenamiento): https://evren.ssyz.org.tr/models/u9f8927a84422/insansiz-kara-araci-icin-arazi-bolutleme-base-yolo26s-seg
- Ultralytics (librería): https://github.com/ultralytics/ultralytics
