# berkimren/bubblyflow-yolo26s-seg-640-v1

## Resumen

bubblyflow-yolo26s-seg-640-v1 es un modelo de segmentación de instancias basado en Ultralytics YOLO26S-SEG, desarrollado por el usuario berkimren, especializado en la detección y segmentación de burbujas en flujos bifásicos gas-líquido. El modelo parte de pesos preentrenados en COCO y se ha ajustado durante 100 épocas a resolución de 640 píxeles sobre un conjunto de imágenes científicas de dinámica de fluidos, con una única clase objetivo ("bubble").

El modelo resuelve un problema concreto de imagen científica: la segmentación automática de burbujas individuales en experimentos de flujo bifásico, una tarea relevante para caracterizar regímenes de flujo, tamaño de burbuja y fracción de vacío en investigación en mecánica de fluidos. Su relevancia radica en que aplica un detector de instancias moderno y ligero (variante "s") a un dominio muy específico con resultados declarados muy altos en el conjunto de validación.

No es un modelo de lenguaje ni multimodal: es un modelo de visión por computador para segmentación de instancias, con arquitectura convolucional tipo YOLO y entrenado sobre un dataset de 2.000 imágenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S-SEG (Ultralytics), red convolucional de detección y segmentación de instancias |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrada 640 px) |
| Tipos de cuantizacion | no disponible (pesos en formato PyTorch `.pt`) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | PyTorch (`best.pt`), cargable con la librería `ultralytics` |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S-SEG de Ultralytics, una red convolucional de una sola etapa que predice simultáneamente cajas delimitadoras y máscaras de instancia por objeto. Se inicializó desde pesos preentrenados en COCO y se ajustó ("fine-tuning") durante 100 épocas a 640 píxeles de resolución de entrada, en una única GPU, sobre una única clase ("bubble").

El conjunto de entrenamiento es el "Annotated Gas-Liquid Bubbly Flow Image Dataset for Deep Learning-Based Bubble Instance Segmentation" (Abrar & Liu, 2026, Zenodo DOI 10.5281/zenodo.24124953, CC BY 4.0), con 2.000 imágenes. El autor aplicó una partición aleatoria 70/20/10 (1.400 / 400 / 200 imágenes) en la plataforma EVREN. No se menciona uso de RLHF, DPO ni técnicas de aumento de datos específicas. La innovación principal es la aplicación de un detector de instancias ligero y moderno a un dominio científico muy concreto, con un ajuste fino sobre un dataset pequeño.

## Capacidades

- Segmentación de instancias de burbujas en imágenes de flujo bifásico gas-líquido (una única clase: "bubble").
- Predicción simultánea de cajas delimitadoras y máscaras de instancia por burbuja.
- Inferencia a resolución de 640 píxeles mediante `model.predict(..., imgsz=640)`.
- Integración directa con la librería `ultralytics` y descarga vía `huggingface_hub`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo "thinking", visión general, audio ni otras modalidades fuera de la segmentación de imágenes.

## Casos de uso

- Caracterización de flujo bifásico en laboratorio: el modelo segmenta cada burbuja de una imagen o secuencia de vídeo, permitiendo medir tamaño, forma, número y distribución de burbujas para clasificar regímenes de flujo (burbujeo, slug, etc.).
- Cálculo de fracción de vacío (void fraction): a partir de las máscaras de instancia se puede estimar el área ocupada por fase gaseosa en cada fotograma, un parámetro clave en diseño de reactores y columnas de burbujeo.
- Monitorización de experimentos en tiempo casi real: al ser un modelo YOLO "s" ligero, puede ejecutarse en GPU de consumo o incluso CPU para procesar vídeo de cámaras de laboratorio y detectar cambios de régimen.
- Análisis de dinámica de burbujas (velocidad, coalescencia, ruptura): el seguimiento de instancias entre fotogramas permite estudiar trayectorias y eventos de interacción entre burbujas.
- Procesado por lotes de datasets científicos: para investigadores que necesitan anotar automáticamente grandes volúmenes de imágenes de flujo bifásico antes de un análisis estadístico.
- Validación cruzada de simulaciones CFD: comparar la distribución de burbujas segmentadas en imágenes experimentales con los resultados de simulaciones numéricas de flujo bifásico.
- Docencia y demostraciones de visión por computador aplicada: ejemplo reproducible de ajuste fino de YOLO26-SEG sobre un dataset científico pequeño con licencia abierta.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de validación (400 imágenes) del dataset de flujo bifásico:

| Metrica | Box | Mask |
|---|---|---|
| mAP@50 | 98,7 % | 97,1 % |
| mAP@50-95 | 92,2 % | 82,2 % |
| Precision | 97,2 % | 96,5 % |
| Recall | 95,4 % | 92,2 % |

Métricas por clase (clase única "bubble"):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| bubble | 98,7 % | 97,3 % | 95,2 % |

En el model-index oficial se declaran `box mAP@50 = 0,98689` y `box mAP@50-95 = 0,92194`, marcados como no verificados (`verified: false`). El propio autor advierte que la partición fue aleatoria, por lo que fotogramas consecutivos del mismo experimento pueden aparecer tanto en entrenamiento como en validación, y la generalización real puede ser inferior a estas cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al tratarse de un YOLO26S-SEG a 640 px, el consumo esperado es bajo (del orden de 1-2 GB en FP32/FP16), aunque el dato no está confirmado en la información proporcionada.
- GPU recomendadas: no especificadas por el autor; por el tamaño "s" del modelo, es adecuado para GPU de consumo (RTX 3060, RTX 4090) y para GPU de datacenter (A100, H100) si se requiere alto throughput.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM, aunque no hay cifra oficial.
- Opciones de despliegue: librería `ultralytics` (PyTorch); exportación a otros formatos (ONNX, TensorRT, etc.) es posible a través de Ultralytics, aunque no se documenta en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia cualitativa, este modelo es una variante "small" de YOLO26-SEG ajustada a un dominio muy específico (burbujas en flujo bifásico) y no se dispone de datos de otros modelos comparables entrenados sobre el mismo dataset.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bubblyflow-yolo26s-seg-640-v1 | no disponible | no aplica (visión, 640 px) | box mAP@50 98,7 % / mask mAP@50 97,1 % (val. propio) | AGPL-3.0 | Hugging Face |
| YOLO26S-SEG base (COCO) | no disponible | no aplica | no disponible en esta ficha | AGPL-3.0 | Ultralytics |
| Otros modelos de segmentación de burbujas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre un único dataset de flujo bifásico, el modelo puede no generalizar a otras condiciones de iluminación, cámaras, fluidos o regímenes de flujo distintos a los del dataset original.
- Riesgo de sobreajuste: la partición aleatoria 70/20/10 permite que fotogramas consecutivos del mismo experimento aparezcan en entrenamiento y validación, por lo que las métricas declaradas pueden sobreestimar la generalización real (advertencia explícita del autor).
- Limitaciones de contexto o idioma: no aplica como modelo de lenguaje; es un modelo de visión con una única clase ("bubble") y resolución de entrada de 640 px.
- Restricciones de licencia: los pesos están bajo AGPL-3.0 (heredada de Ultralytics YOLO26), lo que implica obligaciones de copyleft para uso en red y requiere licencia Enterprise de Ultralytics para uso comercial. Los datos de entrenamiento son CC BY 4.0 y exigen atribución a Abrar & Liu (2026).
- Caveat para producción: el modelo no está verificado por un tercero (`verified: false` en el model-index), tiene 0 descargas y 0 likes en el momento de la ficha, y no se documentan pruebas fuera del conjunto de validación propio.

## Enlaces

- Hugging Face: https://huggingface.co/berkimren/bubblyflow-yolo26s-seg-640-v1
- Dataset (Zenodo): https://doi.org/10.5281/zenodo.24124953
- Plataforma EVREN (modelo): https://evren.ssyz.org.tr/models/u9f8927a84422/bubblyflow-yolo26s-seg-640-v1
- Repositorio Ultralytics (librería): https://github.com/ultralytics/ultralytics
- Cita del dataset: Abrar, K. N., & Liu, Y. (2026). Annotated Gas–Liquid Bubbly Flow Image Dataset for Deep Learning-Based Bubble Instance Segmentation [Data set]. Zenodo.
