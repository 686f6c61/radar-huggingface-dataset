# MaHaWo/rodent_classifier_test

## Resumen

Rodent classifier yolo-m-224 (version 0.1) es un modelo de clasificación de imágenes desarrollado por MaHaWo como parte del proyecto sentinel-rat-ml-pipeline. Se trata de un clasificador que recibe un recorte (crop) de un animal detectado previamente y lo asigna a una de 20 clases taxonómicas, que incluyen roedores (Mus musculus, Rattus norvegicus, Rattus rattus), serpientes venenosas y no venenosas, aves y otros vertebrados, además de una clase "Car" para descartes.

El modelo se construye mediante fine-tuning del checkpoint preentrenado `yolo26m-cls.pt` de Ultralytics, exportado a ONNX (opset 20) para su despliegue. Trabaja sobre entradas RGB de 224 x 224 píxeles y produce un vector de 20 probabilidades tras una capa softmax. Su relevancia es limitada: el propio autor lo etiqueta explícitamente como modelo de prueba para validar la infraestructura del pipeline, no para uso en producción.

No dispone de información sobre composición del dataset de entrenamiento, calibración ni resultados en test independiente. Las métricas publicadas (top-1 de 0,89176) proceden del split de validación empleado para seleccionar el checkpoint, por lo que están optimistamente sesgadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de clasificación (Ultralytics YOLO26m-cls, exportada a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224 x 224) |
| Tipos de cuantizacion | no disponible (solo se distribuye el grafo ONNX en float32) |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (opset 20) |

## Arquitectura y entrenamiento

El modelo es una red convolucional de clasificación derivada de la familia YOLO26 de Ultralytics, en su variante `m` (medium) para tarea de clasificación. La entrada es un tensor `images` float32 de forma `[1, 3, 224, 224]`; el preprocesado indicado consiste en redimensionar el lado corto a 224, recorte central a 224 x 224 y escalado de píxeles a `[0, 1]`. La salida es el tensor `output0` de forma `[1, 20]` con probabilidades tras softmax.

El entrenamiento se realizó con Ultralytics 8.4.102 durante 60 épocas con early stopping (paciencia 20), batch y optimizador automáticos y semilla 0 determinista. El mejor checkpoint corresponde a la época 56. La composición del dataset de entrenamiento no está documentada, ya que el autor lo declara explícitamente como modelo de prueba. No se reporta uso de RLHF, DPO ni técnicas de alineación, algo esperable en un clasificador de visión.

## Capacidades

- Clasificación de imágenes en 20 clases taxonómicas (roedores, serpientes, aves, cánidos, félidos, varánidos y una clase "Car").
- Entrada de un único crop RGB de 224 x 224 con recorte central.
- Salida de distribución de probabilidad sobre las 20 clases (softmax).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión general, audio ni otras modalidades.
- No incluye clase "unknown" ni "empty": siempre asigna probabilidad a alguna de las 20 clases.

## Casos de uso

- Validación de pipelines de camera-trap: el modelo sirve como componente de prueba en sentinel-rat-ml-pipeline para verificar el flujo detección-recorte-clasificación antes de sustituirlo por un modelo de producción.
- Clasificación de roedores en imágenes de trampa cámara: distingue entre Mus musculus, Rattus norvegicus y Rattus rattus en crops bien encuadrados, útil como primer filtro en estudios de fauna.
- Descarte de falsos positivos del detector: la clase "Car" permite etiquetar recortes que corresponden a vehículos y no a animales, ayudando a limpiar detecciones espurias.
- Identificación preliminar de ofidios: puede separar especies venenosas (Naja naja, Daboia russelii, Bungarus caeruleus, Vipera berus) de no venenosas en contextos de monitorización, siempre con validación humana.
- Monitorización de biodiversidad en entornos urbanos y periurbanos: clasificación de aves (Ardea cinerea, Ciconia ciconia, Pavo cristatus, Centropus sinensis) y mamíferos (Vulpes vulpes, Felis catus, Canis familiaris) en estudios ecológicos exploratorios.
- Pruebas de integración de exportación ONNX: útil para verificar que el runtime ONNX del pipeline carga correctamente grafos exportados desde Ultralytics con opset 20.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Top-1 accuracy (validación) | 0,89176 |
| Top-5 accuracy (validación) | 0,98901 |
| Validation loss | 0,47456 |
| Epoca del mejor checkpoint | 56 de 60 |

Estos resultados proceden del split de validación usado para seleccionar el checkpoint, por lo que no constituyen una evaluación independiente. No se han publicado resultados en test independiente ni comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, en torno a 0,5-1 GB para el grafo ONNX en float32 con batch 1 (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime, incluidas NVIDIA T4, L4, A10, A100 y H100; también funciona en CPU.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y similares, e incluso en iGPU.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), TensorRT previa conversión, OpenVINO; no se distribuyen pesos GGUF ni plantillas para vLLM, llama.cpp, Ollama o TGI (no aplicables a un clasificador de visión).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rodent_classifier_test (este) | no disponible | 224 x 224 | 20 | AGPL-3.0 | Hugging Face (ONNX) |
| YOLO26m-cls (Ultralytics, base) | no disponible | 224 x 224 | 1000 (ImageNet) | AGPL-3.0 | Ultralytics / Hugging Face |
| MegaDetector (Microsoft) | no disponible | variable | detección de animales/personas/vehículos | MIT | GitHub |
| SpeciesNet (Google) | no disponible | variable | miles de especies | no disponible | Kaggle / GitHub |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de prueba: el autor lo declara explícitamente no apto para producción y no validado para decisiones ecológicas, de control de plagas o de seguridad.
- Riesgo de identificación errónea de serpientes venenosas: el modelo puede confundir especies con implicaciones de seguridad; requiere validación por expertos.
- Métricas sesgadas: la accuracy reportada se calcula sobre el split de validación usado para seleccionar el checkpoint, sin test independiente.
- Sesgo de dominio: no se documenta la distribución del dataset de entrenamiento, por lo que se desconoce la cobertura geográfica, de iluminación, de ángulos de cámara o de calidad de imagen.
- Restricción de encuadre: requiere que el recorte muestre rasgos de cara o cabeza; ángulos que los oculten degradan el rendimiento.
- Sin clase "unknown": siempre asigna una de las 20 clases, lo que provoca falsos positivos ante especies fuera del catálogo.
- Sin calibración: las probabilidades no están calibradas, por lo que no deben interpretarse como confianza fiable.
- Sin identificación individual: no está diseñado para seguimiento ni reidentificación de individuos.
- Licencia AGPL-3.0: el uso comercial en servicios en red exige liberar el código fuente derivado bajo la misma licencia; revisar implicaciones antes de integrarlo en productos propietarios.
- Idiomas y texto: no aplica; no procesa lenguaje natural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MaHaWo/rodent_classifier_test
- Ultralytics (framework y checkpoints YOLO26): https://github.com/ultralytics/ultralytics
- Documentación de Ultralytics sobre clasificación: https://docs.ultralytics.com/tasks/classify/
- ONNX Runtime: https://onnxruntime.ai/
- Licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.html
