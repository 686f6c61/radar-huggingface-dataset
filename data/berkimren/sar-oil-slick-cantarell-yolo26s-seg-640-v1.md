# berkimren/sar-oil-slick-cantarell-yolo26s-seg-640-v1

## Resumen

`berkimren/sar-oil-slick-cantarell-yolo26s-seg-640-v1` es un modelo de segmentación de instancias basado en Ultralytics YOLO26S-SEG, ajustado a 640 px de resolución para detectar y segmentar manchas de petróleo en imágenes Sentinel-1 SAR del campo Cantarell (golfo de México). Lo publica el usuario de Hugging Face `berkimren` como línea base (*baseline*) experimental, no como detector listo para producción: el propio autor advierte de que las métricas son bajas.

El problema que aborda es la vigilancia marítima y la monitorización de vertidos: segmentar manchas de petróleo (derrames y filtraciones naturales, agrupadas en una única clase `oil_slick`) sobre radar de apertura sintética, donde la nube y la noche no impiden la observación. Se entrenó partiendo de pesos preentrenados en COCO, con 100 épocas máximas y 1 GPU, sobre un conjunto de 173 imágenes de 800×600 px y 1.834 polígonos anotados.

Su relevancia es limitada pero concreta: sirve como referencia reproducible para quien quiera construir un pipeline de detección de vertidos con YOLO26 y datos SAR, y como punto de partida para *fine-tuning* con datasets mayores. No es un modelo de propósito general ni tiene capacidades de texto, visión general o razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S-SEG (red de segmentación de instancias de la familia YOLO26, variante S) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica; entrada de imagen fija a 640 px (`imgsz=640`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | AGPL-3.0 en los pesos; datos de entrenamiento en CC BY 4.0 |
| Formato de pesos | `best.pt` (checkpoint de Ultralytics/PyTorch) |

## Arquitectura y entrenamiento

Es un detector-segmentador de instancias de la familia YOLO26 en su variante pequeña (S), con salida de cajas y máscaras por instancia, inicializado desde pesos preentrenados en COCO y ajustado a resolución de 640 px. El repositorio no detalla la arquitectura interna más allá de la etiqueta `yolo26` y la librería `ultralytics`; no consta número de parámetros ni detalles de cabezas, *neck* o funciones de pérdida.

El entrenamiento se realizó en la plataforma EVREN, con un máximo de 100 épocas y una sola GPU. Los datos son 173 imágenes Sentinel-1 SAR de 800×600 px del campo Cantarell (enero–septiembre de 2020), con 1.834 polígonos de manchas de petróleo que mezclan derrames y filtraciones naturales en una sola clase. Las máscaras se convirtieron a polígonos descartando partes de menos de 20 px, los huecos se unieron al contorno mediante un puente y se mantuvo una partición por escena de 108/43/22 (entrenamiento/validación/prueba). La mediana de IoU entre polígonos y máscaras originales es de 0,94, y es menor para manchas finas y fragmentadas. No se documenta uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Segmentación de instancias de una única clase (`oil_slick`) sobre imágenes Sentinel-1 SAR.
- Predicción conjunta de caja delimitadora y máscara por instancia, con métricas separadas de *box* y *mask*.
- Inferencia a 640 px mediante la API de Ultralytics (`model.predict(image, imgsz=640)`).
- Carga directa desde el Hub con `huggingface_hub.hf_hub_download` sobre el archivo `best.pt`.
- No soporta *tool calling*, agentes, razonamiento multi-paso, texto, audio ni diálogo; no es un modelo multimodal generativo.
- No consta soporte multilingüe ni procesamiento de metadatos SAR (polarización, ángulo de incidencia, georreferenciación).

## Casos de uso

- Prototipado de vigilancia de vertidos: el modelo permite iterar rápidamente sobre pipelines de detección en imágenes Sentinel-1 y validar si el enfoque YOLO26 es viable antes de invertir en un dataset mayor.
- Línea base de comparación en investigación: al estar entrenado con un protocolo explícito (640 px, 100 épocas, partición por escena 108/43/22), sirve como referencia reproducible frente a nuevas arquitecturas o datos ampliados.
- *Fine-tuning* con datasets regionales: los pesos COCO-YOLO26S-SEG son un punto de partida razonable para reentrenar con más escenas del golfo de México o de otras zonas costeras.
- Filtrado previo en un pipeline de alertas: aunque la precisión es baja (34,5 % en máscara), la salida puede usarse como primer filtro para priorizar revisión humana de escenas candidatas.
- Investigación académica sobre segmentación de manchas finas y fragmentadas: el propio autor documenta que el IoU polígono-máscara cae en manchas delgadas, lo que convierte al modelo en un caso de estudio de esa limitación.
- Integración en demos educativas de teledetección: la carga con `ultralytics` y `huggingface_hub` permite montar un cuaderno de demostración de segmentación SAR en pocas líneas.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` y en la model card (métricas no verificadas externamente):

| Metrica | Box | Mask |
|---|---|---|
| mAP@50 | 26,7 % (0,26692 en model-index) | 24,5 % |
| mAP@50-95 | 10,8 % (0,10778 en model-index) | 9,3 % |
| Precision | 38,4 % | 34,5 % |
| Recall | 32,6 % | 30,2 % |

Resultado por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| oil_slick | 26,8 % | 38,6 % | 32,4 % |

El autor no publica comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el YOLO26S-SEG es una variante pequeña de segmentación y se entrenó con una sola GPU, pero no se indica el modelo de GPU ni el consumo de memoria.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado explícitamente, pero la variante S de la familia YOLO26 está pensada para inferencia ligera; el dato no está documentado en la ficha.
- Opciones de despliegue: Ultralytics (librería `ultralytics` con `YOLO("best.pt")`) y carga del checkpoint desde el Hub con `huggingface_hub.hf_hub_download`. Exportaciones a otros formatos (ONNX, TensorRT, CoreML) no están documentadas en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos en la información proporcionada para comparar con alternativas de segmentación de vertidos en SAR ni con otras variantes de YOLO26; no hay cifras de benchmarks de terceros ni enlaces a modelos comparables en la búsqueda web.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sar-oil-slick-cantarell-yolo26s-seg-640-v1 | no disponible | no aplica (imagen 640 px) | box mAP@50 26,7 %; mask mAP@50 24,5 % | AGPL-3.0 | Hugging Face (0 descargas, 0 likes) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Métricas bajas: el propio autor indica que los resultados son escasos y que el modelo debe tratarse como línea base, no como detector terminado (recall de máscara del 30,2 %).
- Sesgo geográfico y temporal: entrenado exclusivamente con el campo Cantarell (golfo de México, enero–septiembre de 2020); el rendimiento en otras regiones, años, satélites o condiciones de mar no está evaluado.
- Etiquetado ambiguo: una sola clase `oil_slick` mezcla derrames de petróleo y filtraciones naturales, por lo que el modelo no distingue su origen.
- Calidad del anotado: los polígonos se derivaron de máscaras descartando partes de menos de 20 px y puenteando huecos; la mediana de IoU polígono-máscara es 0,94, pero cae en manchas finas y quebradas, que son precisamente las más difíciles.
- Riesgo de falsos positivos y negativos: con precision y recall por debajo del 40 %, cualquier uso operativo requiere revisión humana y umbrales de confianza conservadores.
- Licencia AGPL-3.0 en los pesos por haberse producido con Ultralytics YOLO: el uso comercial exige una licencia Enterprise de Ultralytics. Los datos de entrenamiento son CC BY 4.0 y requieren atribución a sus autores.
- Sin información sobre robustez frente a speckle, cambios de polarización, ángulos de incidencia, ni sobre rendimiento en imágenes de distinta resolución a 640 px.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia de uso o validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/sar-oil-slick-cantarell-yolo26s-seg-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/sar-oil-slick-cantarell-yoloseg
- DOI del dataset (Zenodo, CC BY 4.0): https://doi.org/10.5281/zenodo.22728926
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/sar-uydu-goruntusunde-petrol-tabakasi-bolutle-yolo26s-seg
