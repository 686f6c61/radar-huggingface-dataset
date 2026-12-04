# jorge6404/sam_mejillonera

## Resumen

sam_mejillonera es un modelo de segmentación de imágenes del tipo box → mask, desarrollado por el usuario jorge6404 y publicado en Hugging Face. Su función es recibir las cajas delimitadoras generadas por un detector de objetos (concretamente el modelo YOLO del mismo autor, jorge6404/yolo_marine_detections) y devolver una máscara binaria por cada objeto detectado. Está especializado en un dominio muy concreto: objetos de una batea de mejillones sumergida, con cuatro clases (barrel, plastic_box, column y black_box).

Técnicamente deriva de EfficientSAM3 RepViT-M (checkpoint stage1_all_converted/efficient_sam3_repvit_m_geo_ft.pt), del que conserva únicamente la ruta interactiva de SAM, es decir, el codificador de imagen y el decodificador de máscaras a partir de cajas. El resultado es un modelo de 28,9 M de parámetros frente a los 431,6 M del original, lo que lo convierte en una pieza muy ligera dentro de un pipeline de visión submarina. Se distribuye en formato ONNX (opset 17) con dos grafos separados, encoder y decoder, y un tamaño de repositorio de 0,1 GB.

El modelo se ha ajustado sobre imágenes sintéticas de agua clara y turbia renderizadas con Blender, lo que explica su buen rendimiento en validación sintética (mIoU de 0,929) pero también su principal limitación: no se ha entrenado con imágenes reales, por lo que su precisión en vídeo submarino real puede degradarse. Es relevante para quienes construyan sistemas de monitorización acuícola de bajo coste, ya que permite segmentar objetos con latencias muy bajas (13,6 ms de encoder en TensorRT FP16) en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientSAM3 RepViT-M (ruta interactiva SAM, encoder + decoder) |
| Parametros totales | 28,9 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | FP32 (ONNX Runtime); FP16 en TensorRT |
| Idiomas soportados | no disponible (modelo de visión, sin texto) |
| Licencia | SAM License (license: other, license_name: sam-license) |
| Formato de pesos | ONNX (opset 17): encoder_fp32.onnx y decoder_fp32.onnx |

## Arquitectura y entrenamiento

El modelo es un segmentador de imágenes basado en la arquitectura EfficientSAM3, en su variante RepViT-M, que combina un backbone ligero tipo RepViT con la ruta interactiva de SAM. Se han eliminado las rutas no interactivas del modelo original, dejando solo el codificador de imagen y el decodificador que transforma cajas en máscaras. El encoder recibe una imagen RGB de 1008×1008 píxeles y produce tres tensores de características: emb [1, 256, 72, 72], alta [1, 32, 288, 288] y media [1, 64, 144, 144]. El decoder toma esos tensores más un conjunto dinámico de N cajas [N, 4] y devuelve logits [N, 1, 288, 288] y una predicción de IoU [N, 1].

El ajuste fino se realizó exclusivamente sobre imágenes sintéticas de una batea de mejillones, con condiciones de agua clara y turbia, renderizadas con Blender. No se dispone de información sobre el número de imágenes de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables en un modelo de segmentación). La innovación principal es la reducción drástica de parámetros (de 431,6 M a 28,9 M) manteniendo la ruta box → mask, lo que permite ejecutar el encoder una sola vez por imagen y el decoder una sola vez con todas las cajas de esa imagen, optimizando el coste computacional en pipelines con múltiples detecciones.

## Capacidades

- Segmentación de imágenes mediante cajas delimitadoras (box → mask) para las clases barrel, plastic_box, column y black_box.
- Generación de una máscara binaria por cada caja de entrada, con umbral logits > 0.
- Predicción de IoU por máscara, útil para filtrar detecciones de baja calidad.
- Procesamiento por lotes de cajas: el decoder acepta un número dinámico N de cajas en una sola pasada.
- Ejecución en ONNX Runtime con providers CUDA y CPU, y conversión a TensorRT FP16.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es un modelo puramente visual.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Monitorización de bateas de mejillón: el modelo recibe las cajas del detector YOLO marino y devuelve máscaras precisas de barriles, cajas de plástico, columnas y cajas negras, permitiendo cuantificar y localizar cada objeto en la estructura sumergida.
- Control de inventario acuícola: al segmentar cada objeto, se puede medir su área y posición para estimar ocupación, detectar objetos faltantes o desplazados y generar informes periódicos del estado de la batea.
- Limpieza de detecciones en pipelines de visión: la predicción de IoU por máscara permite descartar cajas con segmentaciones poco fiables antes de enviar los resultados a un sistema de alertas o a una base de datos.
- Procesamiento en tiempo real a bordo: con 13,6 ms de encoder y 1,1 ms por caja en TensorRT FP16 sobre una RTX 5060 Ti, el modelo puede ejecutarse en un equipo de consumo embarcado para analizar vídeo submarino en directo.
- Análisis offline de grabaciones: en CPU, el encoder tarda 723 ms y el decoder 35 ms por caja, lo que permite procesar vídeos pregrabados en servidores sin GPU para auditorías o estudios retrospectivos.
- Integración en sistemas de inspección con ROV: el modelo se puede encadenar tras el detector YOLO para generar máscaras que alimenten herramientas de medición geométrica o de seguimiento de objetos entre fotogramas.
- Generación de datasets anotados: las máscaras producidas sobre imágenes reales pueden servir como preanotaciones para revisión humana, acelerando la creación de datasets de segmentación en dominio submarino.

## Benchmarks y rendimiento

Resultados sobre 163 imágenes de validación sintéticas (agua clara y turbia), con mIoU de la máscara dada la caja ground-truth. Latencias medidas en una RTX 5060 Ti y en la CPU del mismo equipo.

| Variante | mIoU clara | mIoU turbia | mIoU total | encoder ms | decoder ms/caja |
|---|---|---|---|---|---|
| EfficientSAM3 sin ajuste fino | 0,862 | 0,843 | 0,853 | no disponible | no disponible |
| Este modelo, ONNX Runtime CUDA FP32 | 0,932 | 0,925 | 0,929 | 36,7 | 6,1 |
| Este modelo, ONNX Runtime CPU FP32 | 0,932 | 0,925 | 0,929 | 723 | 35 |
| Este modelo, TensorRT FP16 | 0,932 | 0,925 | 0,929 | 13,6 | 1,1 |

## Requisitos de hardware

- VRAM estimada: el modelo completo ocupa 0,1 GB en FP32, por lo que cabe holgadamente en cualquier GPU con al menos 1 GB de VRAM libre.
- GPU recomendadas: RTX 5060 Ti (referencia de las mediciones), así como cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) o profesional (A100, H100) para mayor throughput.
- Cabe en GPU consumer: sí, en cualquier GPU con soporte CUDA y al menos 1 GB de VRAM; también funciona en CPU.
- Opciones de despliegue: ONNX Runtime (providers CUDAExecutionProvider y CPUExecutionProvider), TensorRT (conversión a FP16), y cualquier runtime compatible con ONNX (por ejemplo, integración en pipelines de Python con onnxruntime).
- Latencia y throughput: encoder 36,7 ms y decoder 6,1 ms por caja en ONNX Runtime CUDA FP32; encoder 13,6 ms y decoder 1,1 ms por caja en TensorRT FP16; encoder 723 ms y decoder 35 ms por caja en CPU FP32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mIoU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sam_mejillonera | 28,9 M | imagen 1008×1008 + cajas | 0,929 (sintético) | SAM License | Hugging Face (ONNX) |
| EfficientSAM3 RepViT-M (original) | 431,6 M | imagen + cajas | 0,853 (sintético, sin ajuste) | SAM License | Hugging Face / GitHub |
| SAM 3 (Meta) | no disponible | imagen + prompts | no disponible | SAM License | GitHub / Hugging Face |

La comparativa se limita a los modelos citados en la información disponible; no se dispone de datos de otros segmentadores box → mask especializados en dominio submarino para establecer una comparación más amplia.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos renderizados en Blender: se espera una precisión menor en vídeo submarino real, con posible degradación por cambios de iluminación, turbidez real, partículas en suspensión o reflejos.
- El dominio está restringido a cuatro clases de objetos de una batea de mejillones; no generaliza a otras categorías ni a otros entornos.
- No es un modelo de texto: no soporta idiomas, tool calling, agentes ni razonamiento; cualquier uso en esos ámbitos queda fuera de su alcance.
- La licencia SAM License impone condiciones de uso; es necesario revisar el enlace de licencia antes de un despliegue comercial.
- La predicción de IoU es una estimación interna y no debe interpretarse como una medida calibrada de calidad en dominio real.
- El preprocesado exige estirar la imagen a 1008×1008 sin mantener la relación de aspecto y reescalar las cajas en consecuencia; un error en este paso degrada las máscaras.
- El decoder asume que las cajas están en píxeles de la imagen de 1008×1008; cajas fuera de rango o mal escaladas producen segmentaciones incorrectas.
- No se han publicado métricas en imágenes reales ni comparativas con otros segmentadores del mismo dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jorge6404/sam_mejillonera
- Detector YOLO asociado: https://huggingface.co/jorge6404/yolo_marine_detections
- Licencia SAM 3: https://github.com/facebookresearch/sam3/blob/main/LICENSE
- Repositorio SAM 3 (Meta): https://github.com/facebookresearch/sam3
