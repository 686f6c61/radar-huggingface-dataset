# adityabhatkar23/platevision-yolov8-plate-detector

## Resumen

PlateVision YOLOv8 plate detector es un detector de matrículas de vehículo de una sola clase, desarrollado por Aditya Bhatkar y publicado en Hugging Face bajo el identificador `adityabhatkar23/platevision-yolov8-plate-detector`. Se trata de un checkpoint de la familia YOLOv8m de Ultralytics, afinado sobre el Chinese City Parking Dataset (CCPD) para predecir cajas delimitadoras de matrículas que posteriormente se pasan a un reconocedor OCR (un CRNN-CTC separado). El modelo no realiza reconocimiento de caracteres por sí mismo: su salida es exclusivamente geométrica (coordenadas y confianza), y forma parte de un pipeline ANPR (reconocimiento automático de matrículas) en dos etapas.

El artefacto publicado es un único fichero `detector.pt` de 46.753.687 bytes en formato de objeto PyTorch de Ultralytics 8.3.0, con hash SHA-256 documentado para carga verificada. El autor empaqueta además un runtime de inferencia en CPU (`platevision-0.1.0`) con dependencias fijadas mediante `pylock.cpu.toml`, pensado para ejecución local en Linux x86-64 sin GPU. La relevancia del proyecto es acotada: es un modelo de nicho con cero descargas y cero likes en el momento de la consulta, orientado a quien necesite un detector de matrículas rápido y verificable en CPU, no a un uso generalista.

La licencia es AGPL-3.0, heredada del aviso original de Ultralytics, lo que impone obligaciones copyleft de red para despliegues como servicio. El modelo no declara idiomas soportados ni datos de benchmarks end-to-end, y las métricas publicadas corresponden únicamente a la validación histórica del detector sobre CCPD.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLOv8m (familia Ultralytics 8.3.0), detector de objetos de una sola clase |
| Parámetros totales | no disponible (checkpoint de 46.753.687 bytes; el recuento de parámetros no se publica) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | FP32 por defecto; no se documentan otras precisiones (FP16, INT8) en la model card |
| Idiomas soportados | no disponible (modelo de visión; no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `detector.pt` (checkpoint de objeto de modelo PyTorch de Ultralytics); no se publican GGUF, safetensors ni ONNX |
| Clase detectada | `0` = `license_plate` (una única clase) |
| Resolución de entrada | `imgsz=640` con letterboxing alineado a stride |
| Umbral de confianza | 0.25 por defecto |
| Umbral NMS IoU | 0.70 por defecto |
| Coordenadas de salida | cajas en coordenadas de la imagen original |
| Hash SHA-256 | `369ab47e8175f6cf7aa1d61e9ee617f906c8f607661d33e2ce232dbd75da514e` |

## Arquitectura y entrenamiento

El modelo es un detector YOLOv8 de la variante media (YOLOv8m), una arquitectura CNN de detección de objetos en una sola etapa con cabeza de predicción anclada libremente (anchor-free) y asignación dinámica de etiquetas, tal como la implementa Ultralytics 8.3.0. La salida es una lista de cajas con puntuación de confianza tras supresión de no máximos (NMS) con IoU 0.70. El checkpoint se distribuye como objeto de modelo PyTorch serializado, no como pesos en safetensors, y el autor incluye `inference_config.json` y `detector_architecture.json` para fijar el contrato de inferencia y el grafo.

El entrenamiento se realizó mediante fine-tuning sobre una partición convertida del Chinese City Parking Dataset (CCPD), citado como MIT-licensed en su repositorio upstream, con atribución a Zhenbo Xu et al. (ECCV 2018). El autor reconoce explícitamente que la composición exacta del subconjunto convertido y el archivo upstream no han sido verificados. Una ejecución anterior del detector usó el dataset License Plate Recognition v13 de Roboflow Universe, bajo CC BY 4.0, con auto-orientación EXIF y aumento de imágenes documentados; el vínculo entre esa ejecución y el inicializador exacto del Experimento 2 tampoco está verificado. No se documentan número de tokens, composición del dataset, ni fases de RLHF/DPO (no aplicables a un detector). El bundle excluye datasets, imágenes originales, anotaciones y registros de predicción.

## Capacidades

- Detección de cajas delimitadoras de matrículas de vehículo en imágenes, con una única clase de salida (`license_plate`).
- Devolución de coordenadas en el sistema de la imagen original, listas para recorte y paso a un reconocedor OCR externo.
- Puntuación de confianza por caja, con umbral configurable (0.25 por defecto).
- Ejecución en CPU con runtime propio y dependencias fijadas por hash, pensado para entornos Linux x86-64.
- Integración con el reconocedor CRNN-CTC separado del mismo proyecto para detección más texto (comando `platevision predict`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, ni capacidades multilingües: es un modelo puramente visual de detección.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Control de acceso en parkings y garajes: el detector localiza la matrícula en la imagen de la cámara y entrega el recorte al OCR para decidir la apertura de la barrera; su ejecución en CPU abarata el despliegue en dispositivos de borde.
- Peajes y vías de pago automatizado: como primera etapa de un pipeline ANPR, identifica la región de la matrícula en fotogramas de cámara fija y reduce el área que procesa el reconocedor.
- Auditoría de flotas y registro de entrada/salida: en cámaras de aparcamiento corporativo, el detector permite indexar imágenes por presencia de matrícula antes de aplicar OCR y almacenamiento.
- Preprocesado para OCR de matrículas en imágenes de tráfico: al devolver cajas en coordenadas originales, facilita el recorte exacto y mejora la tasa de acierto del reconocedor CRNN-CTC del mismo proyecto.
- Prototipado e investigación en ANPR: sirve como detector de referencia verificable por hash para reproducir experimentos sobre CCPD sin depender de servicios en la nube.
- Despliegue en entornos sin GPU: el runtime CPU con `pylock` permite ejecutar el detector en servidores modestos o en contenedores Linux, útil para pruebas de integración y pipelines de CI que validen el contrato de inferencia.
- Verificación de integridad en cadena de suministro: el hash SHA-256 publicado permite comprobar que el checkpoint cargado es el esperado antes de deserializar el objeto PyTorch.

## Benchmarks y rendimiento

Métricas de validación histórica del Experimento 2 sobre la partición de validación de CCPD (1.850 imágenes), según la model card:

| Métrica | Valor |
|---|---:|
| Precision | 0.99353 |
| Recall | 0.99624 |
| mAP50 | 0.99359 |
| mAP50–95 | 0.88107 |

El autor advierte que estas mediciones provienen de la ejecución histórica y no establecen la precisión del detector en dominio indio ni la precisión end-to-end del reconocimiento. No se publican comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica; el checkpoint pesa unos 46,8 MB en FP32 y el modelo está pensado para ejecución en CPU.
- GPU recomendadas: no documentadas; al ser un YOLOv8m de ~47 MB, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) podría alojarlo con holgura, pero el autor no lo especifica.
- Cabe en GPU consumer: previsiblemente sí por tamaño, aunque no hay confirmación ni requisitos publicados.
- Opciones de despliegue: runtime propio `platevision` sobre CPU con `uv`, Python 3.10.20, Linux x86-64 y librerías OpenCV del sistema (por ejemplo, `libGL.so.1`); también es cargable con Ultralytics 8.3.0. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector de objetos).
- Latencia y throughput: no disponibles. La única verificación publicada es cualitativa: sobre una imagen sintética de vehículo de 800 × 480 generó una caja con confianza 0.8453 en CPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PlateVision YOLOv8 plate detector | no disponible (checkpoint 46,8 MB) | no aplica | mAP50 0.99359 en CCPD (histórico) | AGPL-3.0 | Hugging Face, 0 descargas |
| Alternativas de detección de matrículas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo detecta la región de la matrícula; no reconoce caracteres. Requiere un OCR externo (el CRNN-CTC del mismo proyecto) para obtener el texto.
- Las métricas de validación son históricas y sobre CCPD; el autor advierte que no establecen precisión en dominio indio ni precisión end-to-end.
- Puede fallar en formatos de matrícula desconocidos, matrículas diminutas u oblicuas, desenfoque y mala iluminación.
- Las puntuaciones del detector no son probabilidades OCR; no deben interpretarse como confianza en el texto reconocido.
- La composición exacta del subconjunto de CCPD y el vínculo con el inicializador del Experimento 2 no están verificados, lo que limita la reproducibilidad.
- La licencia AGPL-3.0 impone obligaciones copyleft, incluida la de red, para uso como servicio; el checkpoint conserva el aviso AGPL-3.0 de Ultralytics.
- El modelo tiene cero descargas y cero likes, sin validación externa conocida; la compatibilidad con inferencia alojada no está establecida.
- El formato de pesos es un objeto PyTorch serializado, lo que exige confiar en el cargador o verificar el hash SHA-256 antes de deserializar.
- No se documentan sesgos específicos, pero el entrenamiento sobre CCPD (matrículas chinas) puede degradar el rendimiento en otros países y formatos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adityabhatkar23/platevision-yolov8-plate-detector
- Licencia: https://huggingface.co/adityabhatkar23/platevision-yolov8-plate-detector/blob/main/LICENSE
- NOTICE: https://huggingface.co/adityabhatkar23/platevision-yolov8-plate-detector/blob/main/NOTICE
- Índice de código fuente correspondiente: https://huggingface.co/adityabhatkar23/platevision-yolov8-plate-detector/blob/main/source/README.md
- Dataset CCPD: https://github.com/detectRecog/CCPD/tree/02aaea15137c4d2fe662e57d257c6822356e9304
- Licencia CCPD: https://github.com/detectRecog/CCPD/blob/02aaea15137c4d2fe662e57d257c6822356e9304/LICENSE
- Paper CCPD (ECCV 2018): https://openaccess.thecvf.com/content_ECCV_2018/html/Zhenbo_Xu_Towards_End-to-End_License_ECCV_2018_paper.html
- Dataset Roboflow License Plate Recognition v13: https://universe.roboflow.com/roboflow-universe-projects/license-plate-recognition-rxg4e/dataset/13
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
