# berkimren/birchlogs-lowlight-yolo26s-seg-640-v1

## Resumen

birchlogs-lowlight-yolo26s-seg-640-v1 es un modelo de segmentación de instancias basado en Ultralytics YOLO26S-SEG, desarrollado por el usuario berkimren, especializado en la detección y segmentación de troncos de abedul en condiciones de baja luminosidad (crepúsculo). Está pensado para su uso en maquinaria forestal autónoma, concretamente en forwarders (transportadores forestales) que operan en entornos con poca luz. El modelo es de una sola clase ("log") y se entrenó a partir de pesos preentrenados en COCO durante 100 épocas a una resolución de 640 píxeles en una única GPU.

El modelo se entrenó sobre el conjunto de datos "Instance Segmentation of Birch Logs under Low-Light Conditions" (CC BY 4.0, DOI 10.5281/zenodo.23889493), dividido por fecha de captura: 320 imágenes de entrenamiento (2025-11-03 y 2025-11-07) y 240 de validación (2025-10-30). Es relevante porque aborda un caso de uso industrial muy específico —la percepción en robótica forestal bajo condiciones de iluminación adversas— con métricas de validación muy altas, aunque con la advertencia de que todas las imágenes provienen del mismo emplazamiento.

Al ser un modelo de visión por computador y no un modelo de lenguaje, no dispone de parámetros en el sentido habitual de los LLM, ni de contexto textual ni de soporte multilingüe. Su formato de pesos es el nativo de Ultralytics (`.pt`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S-SEG (Ultralytics, segmentación de instancias) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `.pt` (Ultralytics) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26S-SEG de Ultralytics, una red de detección y segmentación de instancias en una sola etapa, inicializada desde pesos preentrenados en COCO. Se entrenó durante 100 épocas a una resolución de entrada de 640 píxeles, en una sola GPU, sobre un conjunto de datos de una única clase ("log"). No se especifica en la información disponible si se aplicaron técnicas de aumento de datos, funciones de pérdida concretas ni estrategias de regularización más allá de las propias del framework Ultralytics.

El conjunto de datos de entrenamiento se dividió por fecha de captura para evitar fugas de información: las imágenes del 3 y 7 de noviembre de 2025 (320 imágenes) se usaron para entrenamiento y las del 30 de octubre de 2025 (240 imágenes) para validación. El entrenamiento se realizó en la plataforma EVREN con la versión 1.0 del conjunto de datos "Düşük Işıkta Huş Kütüğü Bölütleme - Otonom Orman Makinesi (1 Sınıf, CC BY 4.0)".

## Capacidades

- Segmentación de instancias de troncos de abedul en imágenes de baja luminosidad (crepúsculo).
- Detección de cajas delimitadoras (box) y máscaras de segmentación (mask) para la clase "log".
- Inferencia sobre imágenes individuales a 640 píxeles mediante la API de Ultralytics (`model.predict("image.jpg", imgsz=640)`).
- Integración con el ecosistema Ultralytics y carga directa desde Hugging Face mediante `hf_hub_download`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking) ni de capacidades de audio.

## Casos de uso

- Percepción para forwarders forestales autónomos: el modelo segmenta troncos de abedul en imágenes crepusculares para que el sistema de navegación o manipulación del vehículo identifique la posición y extensión de cada tronco antes de recogerlo.
- Automatización de la carga en maquinaria forestal: integrado en el pipeline de visión de una grúa o brazo hidráulico, permite localizar troncos individuales y planificar la trayectoria de agarre en condiciones de poca luz.
- Inventario y conteo de troncos en patio o cargadero: el modelo puede contar y medir troncos apilados en imágenes nocturnas o con iluminación deficiente, sustituyendo el recuento manual.
- Monitorización de la producción en tiempo real: al ejecutarse en la propia máquina (edge), permite registrar cuántos troncos se procesan por turno sin depender de iluminación artificial.
- Sistemas de seguridad en operaciones forestales: la detección de troncos en zonas de trabajo con poca visibilidad puede alimentar alertas para operarios o vehículos auxiliares.
- Investigación en robótica forestal: sirve como línea base (baseline) reproducible para comparar algoritmos de segmentación en condiciones de baja luminosidad, dado que el conjunto de datos y las métricas son públicos.
- Control de calidad en aserraderos o plantas de procesado: segmentación de troncos en cintas transportadoras con iluminación variable para verificar el flujo y la separación entre piezas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Box | Mask |
|---|---|---|
| mAP@50 | 99.1% | 95.4% |
| mAP@50-95 | 84.0% | 68.9% |
| Precision | 98.6% | 93.2% |
| Recall | 95.4% | 90.9% |

Resultados por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| log | 99.3% | 98.1% | 97.0% |

En el model-index oficial figuran además `box mAP@50 = 0.99083` y `box mAP@50-95 = 0.84023`, coherentes con la tabla anterior. No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con otros detectores) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño del modelo (variante "s" de YOLO26-SEG a 640 px) es previsible que quepa en GPU de consumo, pero no se confirma con datos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: Ultralytics (Python, `ultralytics.YOLO`), con carga de pesos mediante `huggingface_hub.hf_hub_download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. Como referencia de categoría, el modelo pertenece a la familia Ultralytics YOLO26-SEG, por lo que podría compararse con otras variantes de YOLO (por ejemplo, YOLOv8-SEG o YOLO11-SEG) y con modelos de segmentación de instancias genéricos como Mask R-CNN, pero no hay datos de rendimiento de esos modelos en la información proporcionada para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| birchlogs-lowlight-yolo26s-seg-640-v1 | no disponible | no disponible | box mAP@50 99.1%, mask mAP@50 95.4% | AGPL-3.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Todas las imágenes de entrenamiento y validación provienen del mismo emplazamiento; el propio autor advierte de que la precisión puede caer en otros bosques.
- El modelo es de una sola clase ("log"); no distingue especies, calidades ni estados de los troncos.
- Riesgo de alucinación en el sentido de falsos positivos o máscaras imprecisas en escenas con iluminación muy distinta a la de entrenamiento o con oclusiones severas; no hay datos de evaluación fuera de dominio.
- Licencia AGPL-3.0 en los pesos: el uso comercial requiere una licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y exigen citar a los autores (Pääkkölä et al., 2026).
- El modelo está entrenado específicamente para condiciones de baja luminosidad (crepúsculo); su comportamiento en luz diurna o nocturna con iluminación artificial no está documentado.
- No se han publicado datos de latencia, throughput ni requisitos de hardware, por lo que el despliegue en producción requiere validación propia.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un modelo recién publicado y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/berkimren/birchlogs-lowlight-yolo26s-seg-640-v1
- Plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/birchlogs-lowlight-yolo26s-seg-640-v1
- Conjunto de datos (Zenodo): https://doi.org/10.5281/zenodo.23889493
- Artículo asociado: https://doi.org/10.1080/14942119.2026.2770255
- Ultralytics (framework): no se proporciona enlace en la información disponible.
