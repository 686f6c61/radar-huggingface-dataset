# KienNguyen2k1/DEIMv2_nano_license_plate

## Resumen

DEIMv2 Nano — License Plate Detection es un modelo de deteccion de objetos especializado en localizar matrículas de vehículos en imágenes. Lo desarrolla el usuario de Hugging Face KienNguyen2k1 y consiste en un fine-tune del detector DEIMv2 Nano (arquitectura DETR en tiempo real con backbone HGNetv2-B0 preentrenado en COCO), entrenado sobre el dataset License Plate Recognition de Roboflow Universe. El modelo predice únicamente cajas delimitadoras (bounding boxes) alrededor de la matrícula; no realiza lectura de caracteres (OCR).

El modelo es relevante para pipelines de visión artificial de bajo coste computacional: al emplear la variante Nano de DEIMv2, está pensado para inferencia en tiempo real sobre imágenes de 640 × 640 píxeles, lo que permite desplegarlo en hardware modesto o en el borde (edge). Su licencia MIT facilita la integración tanto en proyectos comerciales como de investigación.

La información disponible es limitada: el repositorio ocupa 0.0 GB en Hugging Face, no se publican datos de arquitectura detallados más allá del backbone, ni número de parámetros, ni composición exacta del dataset de entrenamiento. Los resultados reportados en validación son notables para su tamaño (mAP@50 de 97.2 %), aunque con margen de mejora en objetos pequeños (AP small de 49.3 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DEIMv2 Nano (DETR en tiempo real) con backbone HGNetv2-B0 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 640 × 640) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch; se exporta a ONNX segun tags) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch); exportacion a ONNX mencionada en tags |

## Arquitectura y entrenamiento

El modelo se basa en DEIMv2, una familia de detectores DETR orientados a tiempo real que emplea un backbone HGNetv2-B0 preentrenado en COCO. La variante Nano es la de menor coste computacional de la familia, lo que la hace adecuada para despliegues con recursos limitados. El fine-tune se realizó sobre el dataset License Plate Recognition de Roboflow Universe (identificador `license-plate-recognition-rxg4e`), con imágenes de entrada de 640 × 640 y un esquema de entrenamiento de 100 épocas, de las cuales la mejor fue la 90 según el `log.txt` citado en la model card.

No se dispone de información sobre el número de tokens o imágenes de entrenamiento, la composición exacta del dataset (proporción de matrículas europeas, asiáticas o americanas), ni sobre el uso de técnicas de aumento de datos o destilación. Tampoco se documentan innovaciones técnicas adicionales más allá de las propias de la arquitectura DEIMv2 (matching DETR y decodificación en tiempo real). El modelo base DEIMv2 está publicado por Intellindust-AI-Lab bajo licencia Apache-2.0.

## Capacidades

- Detección de matrículas de vehículos: genera cajas delimitadoras sobre la región de la matrícula en imágenes de 640 × 640.
- Detección en tiempo real: la variante Nano está optimizada para latencia baja en hardware consumer o embebido.
- Exportación a ONNX: los tags del repositorio indican compatibilidad con ONNX además de PyTorch, lo que facilita el despliegue en runtimes como ONNX Runtime o TensorRT.
- Detección multi-objeto: al ser un detector DETR, puede localizar varias matrículas en una misma imagen.
- No realiza OCR: no lee ni transcribe los caracteres de la matrícula.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Control de acceso en parkings y garajes: el modelo localiza la matrícula en la imagen de la cámara de entrada; la caja resultante se recorta y se pasa a un motor OCR independiente para el reconocimiento de caracteres. Su latencia baja permite procesar el flujo de vídeo en tiempo real.
- Peaje electrónico y telepeaje: detección de la matrícula en imágenes de cámaras de carril, con la caja delimitadora como paso previo al OCR y a la validación contra la base de datos de vehículos.
- Vigilancia de tráfico y seguridad ciudadana: procesamiento de imágenes de cámaras urbanas para localizar matrículas en vehículos infractores o en búsqueda de vehículos, integrado en un pipeline con OCR y lógica de negocio.
- Gestión de flotas y estaciones de servicio: detección automática de matrículas en surtidores o accesos para registrar entradas y salidas de vehículos sin intervención manual.
- Anonimización de imágenes: localización de matrículas para aplicar desenfoque o pixelado automático antes de publicar imágenes o vídeos, cumpliendo con la normativa de protección de datos.
- Preprocesado en sistemas de aparcamiento inteligente: integración en aplicaciones móviles o de borde que necesitan recortar la matrícula antes de enviar solo la región relevante al servidor, reduciendo ancho de banda y coste.
- Investigación en visión artificial: modelo de referencia ligero para experimentar con fine-tunes sobre datasets propios de matrículas, dado su tamaño reducido y licencia permisiva.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto de validación (COCO eval, `IoU metric: bbox`), mejor época (90/100):

| Metrica | Valor |
|---|---|
| mAP@50 | 97.2 % |
| mAP@75 | 83.1 % |
| mAP@50:95 | 69.9 % |
| AR@50:95 | 78.7 % |

Desglose por tamaño de objeto:

| Tamano de objeto | AP@50:95 | AR@50:95 |
|---|---|---|
| Small | 0.493 | 0.613 |
| Medium | 0.733 | 0.815 |
| Large | 0.783 | 0.878 |

No se han publicado comparaciones con otros detectores de matrículas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del checkpoint (55.1 MB) y la variante Nano, se estima un consumo bajo, del orden de 1-2 GB en FP32, aunque no se confirma en la documentación.
- GPU recomendadas: no especificadas; por tratarse de un modelo Nano de tiempo real, es apto para GPUs consumer como RTX 3060, RTX 4060 o RTX 4090, así como para GPUs de datacenter (A100, H100) si se procesan muchos flujos en paralelo.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 2 GB de VRAM, aunque el dato no está confirmado.
- Opciones de despliegue: PyTorch (script `torch_inf.py` del repositorio del autor), exportación a ONNX (según tags) para ONNX Runtime o TensorRT. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos alternativos de detección de matrículas en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa, el modelo se sitúa en la categoría de detectores DETR en tiempo real de tamaño Nano, comparable en concepto a variantes ligeras de RT-DETR o YOLO fine-tuneadas para matrículas, pero sin cifras publicadas para contrastar.

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| DEIMv2 Nano — License Plate | no disponible | 640 × 640 | MIT | Hugging Face |
| Alternativas de deteccion de matriculas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Baja precisión en matrículas pequeñas o lejanas: AP small de 49.3 %, muy inferior al rendimiento en objetos medianos y grandes.
- No realiza OCR: solo detecta la posición de la matrícula; la lectura de caracteres requiere un modelo adicional.
- Sensibilidad a condiciones fuera de distribución: iluminación adversa, ángulos de cámara inusuales o formatos de matrícula no representados en el dataset de entrenamiento pueden degradar la precisión.
- Dataset de entrenamiento no documentado en detalle: se desconoce la distribución geográfica de las matrículas, lo que puede introducir sesgos hacia determinados formatos (europeos, americanos o asiáticos).
- Riesgo de falsos positivos en imágenes con patrones similares a matrículas (textos, señales, carteles).
- Licencia MIT: permite uso comercial y modificación, pero se recomienda conservar el aviso de copyright y verificar la licencia del dataset de Roboflow, que puede tener condiciones propias.
- Repositorio con 0 descargas y 1 like: modelo sin validación comunitaria amplia, por lo que conviene evaluarlo sobre datos propios antes de usarlo en producción.
- Sin información sobre cuantización ni sobre rendimiento en ONNX/TensorRT más allá de la mención en tags.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KienNguyen2k1/DEIMv2_nano_license_plate
- Repositorio de código del autor: https://github.com/kienkk-0808/DEIMv2-nano-custom
- Modelo base DEIMv2: https://github.com/Intellindust-AI-Lab/DEIMv2
- Modelo base en Hugging Face: https://huggingface.co/Intellindust-AI-Lab/DEIMv2
- Dataset License Plate Recognition (Roboflow Universe): https://universe.roboflow.com/roboflow-universe-projects/license-plate-recognition-rxg4e
